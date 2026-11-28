"""Merge the generation waves into a train/eval dataset.

Three things happen here, in order, and the order matters:

1. Near-duplicate removal. Independent waves working adjacent chunks produce
   overlapping questions. A duplicate that survives into training inflates
   the apparent eval score, because the model has already seen the test item
   in a slightly different wording.

2. Split by SOURCE CHUNK, not by record. If two paraphrases of one question
   land on opposite sides of the split, the eval set is leaking. Grouping the
   split by chunk id means everything derived from a given passage stays on
   one side.

3. Stratification by line of business, so the eval set is not accidentally
   80% Workers Compensation just because that is the largest LOB.

Usage:
    python build_dataset.py --eval-frac 0.1
"""

from __future__ import annotations

import argparse
import json
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

ROOT = pathlib.Path(__file__).resolve().parent.parent
WAVES = ROOT / "data" / "waves"
OUT = ROOT / "data"

STOP = {
    "what", "is", "a", "an", "the", "of", "and", "or", "in", "on", "to", "for",
    "does", "do", "how", "when", "which", "that", "it", "are", "be", "with",
    "my", "i", "you", "can", "if", "this", "between", "difference",
}


def shingles(text: str, n: int = 3) -> set[str]:
    toks = [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP]
    if len(toks) < n:
        return {" ".join(toks)} if toks else set()
    return {" ".join(toks[i:i + n]) for i in range(len(toks) - n + 1)}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def unigrams(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


def question_of(rec: dict) -> str:
    """The user's actual question.

    For a grounded record the user message is the whole SOURCES block with
    the question appended, and the retrieved text dwarfs the question. Two
    grounded examples that happen to share context chunks would then look
    like duplicates of each other whatever they ask, so compare only the
    part after the QUESTION marker.
    """
    text = rec["messages"][1]["content"]
    marker = "\nQUESTION: "
    return text.rsplit(marker, 1)[-1] if marker in text else text


def dedupe(records: list[dict], tri_threshold: float = 0.6,
           uni_threshold: float = 0.7) -> tuple[list[dict], int]:
    """Drop records whose question nearly repeats an earlier one.

    Two passes, because they catch different things. Trigram overlap catches
    copied phrasing. Unigram overlap catches the same question reworded --
    "what does proper claims management mean" vs "what is proper claims
    management in a workers compensation context" share almost no trigrams
    but are the same training item.

    Comparison is bucketed by LOB: two questions in different lines of
    business are not duplicates of each other even when they share wording
    ("what is a waiver of subrogation" means something different in WC than
    in GL), and bucketing keeps this O(n^2 / buckets) rather than O(n^2).
    """
    kept: list[dict] = []
    seen_tri: dict[str, list[set[str]]] = defaultdict(list)
    seen_uni: dict[str, list[set[str]]] = defaultdict(list)
    dropped = 0

    for rec in records:
        # Bucket on format and refusal-ness as well as LOB. The grounded set
        # reuses the plain set's questions on purpose -- the same question
        # with sources attached is a different training item, and a
        # cross-line refusal reuses it again to teach that the answer
        # depends on the context supplied. Deduping across those buckets
        # would delete exactly the contrast we are trying to teach.
        meta = rec["meta"]
        lob = (f"{meta['lob']}|{meta.get('format', 'plain')}"
               f"|{'refusal' if meta['qtype'] == 'refusal' else 'ans'}")
        q = question_of(rec)
        tri, uni = shingles(q), unigrams(q)
        if any(jaccard(tri, p) >= tri_threshold for p in seen_tri[lob]) or \
           any(jaccard(uni, p) >= uni_threshold for p in seen_uni[lob]):
            dropped += 1
            continue
        seen_tri[lob].append(tri)
        seen_uni[lob].append(uni)
        kept.append(rec)

    return kept, dropped


class Union:
    """Minimal union-find, to group chunks that are cited together."""

    def __init__(self) -> None:
        self.parent: dict[str, str] = {}

    def find(self, x: str) -> str:
        self.parent.setdefault(x, x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: str, b: str) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def split(records: list[dict], val_frac: float, test_frac: float,
          seed: int = 13):
    """Group-aware, LOB-stratified three-way split.

    Three splits, not two, because they answer different questions:

      train -- fits the adapter
      val   -- watched during training; you choose a checkpoint by it, and
               stop when it turns up
      test  -- touched exactly once, at the end

    Collapsing val and test into one set is the common shortcut and it
    quietly inflates the number you report: a checkpoint selected on a set
    has already been fitted to it, however indirectly, so scoring on that
    same set is no longer an estimate of unseen performance.

    Grouping is over connected components of co-cited chunks, not over the
    primary chunk alone. A record citing [c0296, c0297] ties those two
    chunks together; without that, c0297 could land in test while another
    record grounded in c0297 sits in train, which is exactly the leak the
    grouping exists to prevent.
    """
    rng = random.Random(seed)

    def group_key_ids(rec: dict, idx: int) -> list[str]:
        """Which chunk ids decide this record's split group.

        `group_ids` wins when present: a cross-line refusal is not grounded
        in any chunk, but it reuses a question whose answerable version is
        grounded somewhere, and the two must not be separated. A record with
        neither (an out-of-scope refusal) gets a group of its own so those
        spread across the split instead of landing together.
        """
        ids = rec["meta"].get("group_ids") or rec["meta"]["chunk_ids"]
        return list(ids) if ids else [f"solo:{idx}"]

    uf = Union()
    for idx, rec in enumerate(records):
        ids = group_key_ids(rec, idx)
        for other in ids[1:]:
            uf.union(ids[0], other)

    # Group records globally first, then assign each whole group to one LOB
    # for stratification. A chunk cited from two lines of business must still
    # land entirely on one side of the split.
    groups: dict[str, list[dict]] = defaultdict(list)
    for idx, rec in enumerate(records):
        groups[uf.find(group_key_ids(rec, idx)[0])].append(rec)

    by_lob: dict[str, dict[str, list[dict]]] = defaultdict(dict)
    for key, recs in groups.items():
        dominant = Counter(r["meta"]["lob"] for r in recs).most_common(1)[0][0]
        by_lob[dominant][key] = recs

    train: list[dict] = []
    val: list[dict] = []
    test: list[dict] = []

    for lob, lob_groups in by_lob.items():
        keys = sorted(lob_groups)
        rng.shuffle(keys)
        total = sum(len(lob_groups[k]) for k in keys)

        # Whole groups must move together, so the split sizes can only be
        # approximated. Filling each split to a quota in turn overshoots
        # badly when a late group is large -- one 40-record group landing
        # in a 20-record quota takes the whole lot.
        #
        # Instead: largest group first, each one going to whichever split
        # is furthest below its target share. Placing the awkward groups
        # while there is still room to absorb them keeps the realised
        # fractions close to the requested ones.
        targets = {"train": 1.0 - val_frac - test_frac,
                   "val": val_frac, "test": test_frac}
        buckets: dict[str, list[dict]] = {"train": [], "val": [], "test": []}
        counts = {"train": 0, "val": 0, "test": 0}

        for key in sorted(keys, key=lambda k: -len(lob_groups[k])):
            deficit = {name: targets[name] * total - counts[name]
                       for name in buckets}
            pick = max(deficit, key=lambda name: deficit[name])
            buckets[pick].extend(lob_groups[key])
            counts[pick] += len(lob_groups[key])

        train.extend(buckets["train"])
        val.extend(buckets["val"])
        test.extend(buckets["test"])

    rng.shuffle(train)
    rng.shuffle(val)
    rng.shuffle(test)
    return train, val, test


def strip_meta(rec: dict) -> dict:
    return {"messages": rec["messages"]}


def write(path: pathlib.Path, records: list[dict], keep_meta: bool) -> None:
    with path.open("w", encoding="utf-8") as fh:
        for rec in records:
            payload = rec if keep_meta else strip_meta(rec)
            fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--val-frac", type=float, default=0.10,
                    help="watched during training, used to pick a checkpoint")
    ap.add_argument("--test-frac", type=float, default=0.10,
                    help="held back; score on it once, at the end")
    ap.add_argument("--dup-threshold", type=float, default=0.6)
    ap.add_argument("--no-grounded", action="store_true",
                    help="plain QA only; exclude the context-grounded set")
    args = ap.parse_args()

    sources = sorted(WAVES.glob("wave_*.jsonl"))
    grounded_dir = ROOT / "data" / "waves_grounded"
    if not args.no_grounded and grounded_dir.exists():
        sources += sorted(grounded_dir.glob("*.jsonl"))

    records: list[dict] = []
    for path in sources:
        n = 0
        for line in path.open(encoding="utf-8"):
            records.append(json.loads(line))
            n += 1
        print(f"  {path.name:18s} {n:4d}")

    print(f"\nmerged           {len(records):4d}")

    records, dropped = dedupe(records, args.dup_threshold)
    print(f"after dedupe     {len(records):4d}  (dropped {dropped} near-duplicates)")

    train, val, test = split(records, args.val_frac, args.test_frac)
    n = len(records)
    for name, part in (("train", train), ("val", val), ("test", test)):
        print(f"{name:16s} {len(part):4d}  ({100*len(part)/n:4.1f}%)")

    # No source chunk may appear in more than one split. Checked pairwise
    # across all three, and printed every run: if this is ever non-zero the
    # numbers that come out of the eval do not mean what they claim to.
    chunks_of = lambda part: {c for r in part for c in r["meta"]["chunk_ids"]}
    tr_c, va_c, te_c = chunks_of(train), chunks_of(val), chunks_of(test)
    leaks = {"train/val": tr_c & va_c, "train/test": tr_c & te_c,
             "val/test": va_c & te_c}
    total_leak = sum(len(v) for v in leaks.values())
    print(f"chunk leakage    {total_leak} "
          f"{ {k: len(v) for k, v in leaks.items()} }"
          f"{'  <-- OK' if not total_leak else '  <-- CHECK'}")

    write(OUT / "train.jsonl", train, keep_meta=False)
    write(OUT / "val.jsonl", val, keep_meta=False)
    write(OUT / "test.jsonl", test, keep_meta=False)
    write(OUT / "train_with_meta.jsonl", train, keep_meta=True)
    write(OUT / "val_with_meta.jsonl", val, keep_meta=True)
    write(OUT / "test_with_meta.jsonl", test, keep_meta=True)
    write(OUT / "all_with_meta.jsonl", records, keep_meta=True)

    print("\nby LOB (train / val / test):")
    tr = Counter(r["meta"]["lob"] for r in train)
    va = Counter(r["meta"]["lob"] for r in val)
    te = Counter(r["meta"]["lob"] for r in test)
    for lob in sorted(set(tr) | set(va) | set(te),
                      key=lambda k: -(tr[k] + va[k] + te[k])):
        print(f"  {lob:24s} {tr[lob]:4d} / {va[lob]:3d} / {te[lob]:3d}")

    print("\nformat mix per split:")
    for name, part in (("train", train), ("val", val), ("test", test)):
        mix = Counter(r["meta"].get("format", "plain") for r in part)
        print(f"  {name:6s} {dict(sorted(mix.items()))}")

    print("\nby format:")
    for fmt, n in Counter(r["meta"].get("format", "plain") for r in records).most_common():
        print(f"  {fmt:14s} {n:4d}")

    print("\nby question type:")
    for qt, n in Counter(r["meta"]["qtype"] for r in records).most_common():
        print(f"  {qt:14s} {n:4d}")

    chars = [len(r["messages"][2]["content"]) for r in records]
    chars.sort()
    print(f"\nanswer length (chars): med {chars[len(chars)//2]} "
          f"p10 {chars[len(chars)//10]} p90 {chars[9*len(chars)//10]}")


if __name__ == "__main__":
    main()
