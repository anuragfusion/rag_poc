"""Merge the trained LoRA adapter into Qwen3-8B.

LoRA weights are a delta on top of the base model. Serving runtimes like
llama.cpp and Ollama want one set of weights, so the delta has to be folded
in first. The result is a normal HuggingFace model directory.

Memory is the constraint: this holds the full fp16 model (~16.4 GB) in RAM.
Inference afterwards needs about 6 GB at 4-bit, so a machine that cannot
merge can still serve. If this step fails on memory, run the same merge in a
Kaggle session (30 GB RAM) and bring back only the quantized file.

Usage:
    python local/merge_adapter.py --adapter ~/Downloads/adapter-epoch2
    python local/merge_adapter.py --adapter ... --out ./merged --dtype float16
"""

from __future__ import annotations

import argparse
import pathlib
import shutil
import sys

BASE = "Qwen/Qwen3-8B"


def human(n: float) -> str:
    return f"{n / 1e9:.1f} GB"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", required=True,
                    help="unzipped adapter dir (contains adapter_config.json)")
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--out", default="./qwen3-8b-insurance-merged")
    ap.add_argument("--dtype", default="float16",
                    choices=["float16", "bfloat16", "float32"])
    args = ap.parse_args()

    adapter = pathlib.Path(args.adapter).expanduser()
    if not (adapter / "adapter_config.json").exists():
        # A zip usually unpacks into a nested folder; find it rather than fail.
        found = list(adapter.rglob("adapter_config.json"))
        if not found:
            sys.exit(f"no adapter_config.json under {adapter}")
        adapter = found[0].parent
        print(f"using adapter at {adapter}")

    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    dtype = getattr(torch, args.dtype)
    out = pathlib.Path(args.out).expanduser()

    print(f"base    : {args.base}")
    print(f"adapter : {adapter}")
    print(f"out     : {out}")
    print(f"dtype   : {args.dtype}\n")
    print("Downloading/loading the base model (~16 GB on first run).")
    print("This is the memory-hungry step; everything after it is cheap.\n")

    # CPU, not MPS: merging is a one-off arithmetic pass and Metal gives no
    # benefit, while device_map='auto' on a Mac can shard in ways that make
    # merge_and_unload fail. low_cpu_mem_usage loads shard by shard rather
    # than materialising a second full copy.
    model = AutoModelForCausalLM.from_pretrained(
        args.base,
        dtype=dtype,
        low_cpu_mem_usage=True,
        device_map="cpu",
        trust_remote_code=True,
    )
    print(f"loaded base: {human(model.get_memory_footprint())}")

    model = PeftModel.from_pretrained(model, str(adapter), dtype=dtype)
    print("adapter attached; merging ...")
    model = model.merge_and_unload()
    print("merged.")

    out.mkdir(parents=True, exist_ok=True)
    # 2 GB shards keep peak memory down while writing and stay well under
    # any single-file limits in the conversion tools downstream.
    model.save_pretrained(out, safe_serialization=True, max_shard_size="2GB")

    # The tokenizer travels with the adapter (we saved it there); fall back
    # to the base if it is missing, so the output dir is always complete.
    try:
        tok = AutoTokenizer.from_pretrained(str(adapter), trust_remote_code=True)
        print("tokenizer: from adapter dir")
    except Exception:
        tok = AutoTokenizer.from_pretrained(args.base, trust_remote_code=True)
        print("tokenizer: from base model")
    tok.save_pretrained(out)

    total = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    print(f"\nwrote {out}  ({human(total)})")
    print("\nnext: bash local/make_gguf.sh")

    free = shutil.disk_usage(out).free
    if free < 25e9:
        print(f"\nNote: {human(free)} free. GGUF conversion needs ~16 GB more"
              " for the f16 intermediate before quantizing down to ~4.9 GB.")


if __name__ == "__main__":
    main()
