"""Print the full text of a range of chunks, for QA authoring.

Usage:
    python show_chunks.py c0000 c0024
    python show_chunks.py --ids c0018,c0131
"""

import argparse
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHUNKS = ROOT / "data" / "chunks_clean.jsonl"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("start", nargs="?")
    ap.add_argument("end", nargs="?")
    ap.add_argument("--ids", help="comma-separated chunk ids")
    args = ap.parse_args()

    rows = [json.loads(l) for l in CHUNKS.open(encoding="utf-8")]

    if args.ids:
        wanted = set(args.ids.split(","))
        rows = [r for r in rows if r["chunk_id"] in wanted]
    else:
        rows = [r for r in rows if args.start <= r["chunk_id"] <= args.end]

    for r in rows:
        print(f"\n{'#'*70}")
        print(f"# {r['chunk_id']} | LOB: {r['lob']} | part: {r['part']}")
        print(f"# source: {r['source']}")
        print(f"{'#'*70}")
        print(r["text"])

    print(f"\n[{len(rows)} chunks shown]")


if __name__ == "__main__":
    main()
