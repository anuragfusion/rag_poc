"""Recall@k harness for the retriever.

Each probe pairs a realistic user query with a string that must appear in at
least one retrieved chunk for the retrieval to be useful. This measures
whether the answer-bearing text was actually fetched, rather than whether a
plausible-looking chunk ranked first.
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retriever import Retriever  # noqa: E402

# (query, must-appear-substring, note)
PROBES: list[tuple[str, str, str]] = [
    ("What does coverage Symbol 7 mean?", "specifically described", "exact symbol"),
    ("Which ACORD form goes to a mortgagee or lender?", "acord 27", "form code"),
    ("employee used their own car for a work errand and crashed", "non-owned", "paraphrase"),
    ("minimum ERISA 401k bond limit", "10%", "numeric rule"),
    ("claims made reported versus incident sensitive", "incident sensitive", "acronym"),
    ("clerical office class code", "8810", "class code"),
    ("which states are monopolistic for workers comp", "wyoming", "list recall"),
    ("80% coinsurance penalty on a building", "co-insurance", "concept"),
    ("bid bond is what percent of the bid", "bid bond", "surety"),
    ("estimate target renewal premium formula", "target renewal", "workflow"),
    ("what is an experience modification factor", "1.00", "benchmark value"),
    ("difference between a deductible and an SIR", "retention", "compare"),
    ("tail coverage after a policy is cancelled", "extended reporting", "synonym"),
    ("drive other car endorsement", "broadened coverage", "endorsement alias"),
    ("business income deductible is measured in hours", "72", "time deductible"),
    ("what does Side A cover in D&O", "side a", "section recall"),
    ("gap between ACV payout and the loan balance", "gap", "scenario"),
    ("waiver of subrogation for a staffing agency", "waiver of subrogation", "scenario"),
    ("documents needed for a workers comp audit", "941", "doc list"),
    ("perils covered only by special form open perils", "open peril", "property form"),
]


def main() -> None:
    r = Retriever.load()
    print(f"dense={'on' if r.has_dense else 'off'}  chunks={len(r.chunks)}\n")

    for k in (1, 3, 5, 10):
        hits = 0
        misses: list[str] = []
        for query, needle, _ in PROBES:
            got = r.search(query, k=k)
            blob = " ".join(c["text"].lower() for c in got)
            blob = re.sub(r"\s+", " ", blob)
            if needle.lower() in blob:
                hits += 1
            else:
                misses.append(query)
        pct = 100 * hits / len(PROBES)
        print(f"recall@{k:<2d} {hits:2d}/{len(PROBES)}  {pct:5.1f}%")
        if k == 5 and misses:
            for m in misses:
                print(f"            MISS: {m}")


if __name__ == "__main__":
    main()
