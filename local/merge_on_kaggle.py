"""Merge + quantize on Kaggle, for Macs that cannot hold the fp16 model.

Run this in a Kaggle notebook (30 GB RAM, internet on). It produces a single
~4.9 GB .gguf that you download and run locally. No GPU needed — merging is
arithmetic, not training — but a GPU session is fine too.

Add your adapter zip as a Kaggle Dataset first, then paste this into a cell:

    !python merge_on_kaggle.py --adapter /kaggle/input/<your-dataset>

The output lands in /kaggle/working and appears in the Output panel.
"""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys
import zipfile

BASE = "Qwen/Qwen3-8B"
WORK = pathlib.Path("/kaggle/working")


def sh(cmd: str) -> None:
    print(f"\n$ {cmd}")
    subprocess.run(cmd, shell=True, check=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", required=True,
                    help="dir containing the adapter, or the .zip itself")
    ap.add_argument("--quant", default="Q4_K_M",
                    help="Q4_K_M (~4.9GB) or Q5_K_M (~5.7GB, slightly better)")
    ap.add_argument("--name", default="qwen3-8b-insurance")
    args = ap.parse_args()

    src = pathlib.Path(args.adapter)
    staged = WORK / "adapter"
    staged.mkdir(parents=True, exist_ok=True)

    # Accept a zip, a folder holding a zip, or an already-unpacked folder.
    zips = [src] if src.suffix == ".zip" else list(src.glob("*.zip"))
    if zips:
        print(f"unzipping {zips[0]}")
        with zipfile.ZipFile(zips[0]) as z:
            z.extractall(staged)
    else:
        import shutil
        shutil.copytree(src, staged, dirs_exist_ok=True)

    found = list(staged.rglob("adapter_config.json"))
    if not found:
        sys.exit(f"no adapter_config.json under {staged}")
    adapter = found[0].parent
    print(f"adapter: {adapter}")

    sh("pip install -q -U transformers peft accelerate")

    merged = WORK / "merged"
    print("\n=== merging (holds ~16 GB in RAM) ===")
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer

    model = AutoModelForCausalLM.from_pretrained(
        BASE, dtype=torch.float16, low_cpu_mem_usage=True,
        device_map="cpu", trust_remote_code=True)
    model = PeftModel.from_pretrained(model, str(adapter), dtype=torch.float16)
    model = model.merge_and_unload()
    model.save_pretrained(merged, safe_serialization=True, max_shard_size="2GB")

    try:
        tok = AutoTokenizer.from_pretrained(str(adapter), trust_remote_code=True)
    except Exception:
        tok = AutoTokenizer.from_pretrained(BASE, trust_remote_code=True)
    tok.save_pretrained(merged)

    del model
    import gc
    gc.collect()
    print("merged ->", merged)

    print("\n=== converting to GGUF ===")
    lcpp = WORK / "llama.cpp"
    if not lcpp.exists():
        sh(f"git clone --depth 1 https://github.com/ggml-org/llama.cpp {lcpp}")
    sh(f"pip install -q -r {lcpp}/requirements/requirements-convert_hf_to_gguf.txt")

    f16 = WORK / f"{args.name}-f16.gguf"
    sh(f"python {lcpp}/convert_hf_to_gguf.py {merged} "
       f"--outfile {f16} --outtype f16")

    print("\n=== building the quantizer ===")
    sh(f"cmake -S {lcpp} -B {lcpp}/build -DCMAKE_BUILD_TYPE=Release "
       f"-DLLAMA_CURL=OFF")
    sh(f"cmake --build {lcpp}/build --config Release -j4 --target llama-quantize")

    out = WORK / f"{args.name}-{args.quant}.gguf"
    sh(f"{lcpp}/build/bin/llama-quantize {f16} {out} {args.quant}")

    # Free the intermediates: Kaggle caps the output directory at 20 GB.
    f16.unlink(missing_ok=True)
    import shutil
    shutil.rmtree(merged, ignore_errors=True)
    shutil.rmtree(lcpp, ignore_errors=True)

    size = out.stat().st_size / 1e9
    print(f"\nDONE: {out}  ({size:.1f} GB)")
    print("Download it from the Output panel, then on your Mac run:")
    print(f"  bash local/install_ollama_model.sh {out.name}")


if __name__ == "__main__":
    main()
