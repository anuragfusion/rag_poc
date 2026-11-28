"""Verify that figures asserted in answers actually appear in their sources.

The failure mode that matters for this corpus is a confident wrong number:
a limit, percentage, class code, state payroll minimum or form number that
reads plausibly but was never in the training material. Once such a figure
is in the weights it is very hard to detect at inference time, so it is
cheaper to catch it here.

For each QA record, every figure in the answer is checked against the text of
the chunks that record was grounded in. Figures that do not appear are
reported as unsupported. This is deliberately strict: it flags candidates for
human review, it does not prove an answer wrong.

Usage:
    python verify.py ../data/qa_raw.jsonl
    python verify.py ../data/qa_starter_converted.jsonl --no-provenance
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import load_chunks, numeric_claims  # noqa: E402


def normalize(text: str) -> str:
    """Make figures comparable across formatting differences.

    "$1,000,000", "$1,000,000.00" and "1000000" should all match the same
    source figure, and "80 %" should match "80%".
    """
    text = text.lower().replace(",", "")
    text = re.sub(r"\s+%", "%", text)
    text = re.sub(r"\.00\b", "", text)
    return text


def figure_in(fig: str, haystack: str) -> bool:
    f = normalize(fig)
    if f in haystack:
        return True
    # $400,000 written in the source as "400,000" without the sign, or as $400K
    bare = f.lstrip("$")
    if bare and bare in haystack:
        return True
    if bare.endswith("k") and bare[:-1].isdigit():
        return str(int(bare[:-1]) * 1000) in haystack
    if bare.endswith("m") and bare[:-1].replace(".", "").isdigit():
        return str(int(float(bare[:-1]) * 1_000_000)) in haystack
    return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--no-provenance", action="store_true",
                    help="record has no chunk_ids; check against the whole corpus")
    ap.add_argument("--show", type=int, default=12, help="how many flags to print")
    args = ap.parse_args()

    chunks = load_chunks()
    whole_corpus = normalize(" ".join(c["text"] for c in chunks.values()))

    records = [json.loads(l) for l in pathlib.Path(args.path).open(encoding="utf-8")]

    total_figs = 0
    unsupported: list[tuple[str, str]] = []
    clean_records = 0

    for rec in records:
        answer = rec["messages"][2]["content"]
        if args.no_provenance:
            haystack = whole_corpus
        else:
            ids = rec["meta"]["chunk_ids"]
            haystack = normalize(" ".join(chunks[i]["text"] for i in ids))

        figs = numeric_claims(answer)
        total_figs += len(figs)
        bad = [f for f in figs if not figure_in(f, haystack)]
        if bad:
            unsupported.append((rec["messages"][1]["content"], ", ".join(sorted(bad))))
        else:
            clean_records += 1

    n = len(records)
    print(f"file     : {args.path}")
    print(f"records  : {n}")
    print(f"figures  : {total_figs} checked"
          f"{' against the whole corpus' if args.no_provenance else ' against their source chunks'}")
    print(f"clean    : {clean_records}/{n} ({100*clean_records/n:.1f}%)")
    print(f"flagged  : {len(unsupported)} records with at least one unsupported figure")

    if unsupported:
        print("\nFLAGGED (review these before training):")
        for q, figs in unsupported[:args.show]:
            print(f"  [{figs}]")
            print(f"     Q: {q[:100]}")
        if len(unsupported) > args.show:
            print(f"  ... and {len(unsupported)-args.show} more")

    if not args.no_provenance:
        by_lob = Counter(r["meta"]["lob"] for r in records)
        print("\nby LOB:", dict(by_lob.most_common()))


if __name__ == "__main__":
    main()
