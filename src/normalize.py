"""Normalize the raw chunk file: fix the broken `lob` labels and add metadata.

The original chunker fell back to the filename for three source documents, so
`lob` contained values like "Homeowners Guide 1 (1) 6 9 2 1.pdf". We map every
source document to a canonical line-of-business label and a course part.

Input :  data/chunks.jsonl
Output:  data/chunks_clean.jsonl
"""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "chunks.jsonl"
OUT = ROOT / "data" / "chunks_clean.jsonl"

# Canonical LOB per source document. Keys are matched as substrings.
SOURCE_TO_LOB = {
    "Auto- Training": "Commercial Auto",
    "GL- Training": "General Liability",
    "GL - Training": "General Liability",
    "WC - Training": "Workers Compensation",
    "WC Training": "Workers Compensation",
    "PL- Training": "Professional Liability",
    "Property - Training": "Commercial Property",
    "Umbrella - Training": "Umbrella & Excess",
    "Cyber - Training": "Cyber",
    "EPLI- Training": "EPLI",
    "D&O - Training": "D&O",
    "Crime - Training": "Crime",
    "Surety Bonds": "Surety Bonds",
    "Homeowners Guide": "Homeowners",
    "Homeowners Construction Type": "Homeowners",
    "Personal Auto Guide": "Personal Auto",
}

# Finer-grained topic for the multi-part WC/GL courses.
SOURCE_TO_PART = {
    "Coverage Fundamentals": "Coverage Fundamentals",
    "Account Management": "Account Management",
    "Final Audit Processing": "Final Audit",
    "Claims Management": "Claims Management",
    "NCCI Class Code Look Up": "NCCI Class Codes",
    "Part 1 and Part 2": "Fundamentals & Account Management",
}

COMMERCIAL = {
    "Commercial Auto", "General Liability", "Workers Compensation",
    "Professional Liability", "Commercial Property", "Umbrella & Excess",
    "Cyber", "EPLI", "D&O", "Crime", "Surety Bonds",
}


def lob_for(source: str) -> str:
    for key, val in SOURCE_TO_LOB.items():
        if key in source:
            return val
    raise ValueError(f"no LOB mapping for source: {source!r}")


def part_for(source: str) -> str:
    for key, val in SOURCE_TO_PART.items():
        if key in source:
            return val
    return "General"


def clean_text(text: str) -> str:
    # Collapse runs of blank lines and trailing whitespace left by the
    # pptx/pdf extraction, without touching intentional line structure.
    text = text.replace("\r\n", "\n").replace("\xa0", " ")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def main() -> None:
    rows = [json.loads(line) for line in RAW.open(encoding="utf-8")]

    seen_text: set[str] = set()
    out: list[dict] = []
    dropped = 0

    for row in rows:
        text = clean_text(row["text"])
        if not text or len(text) < 120:
            dropped += 1
            continue
        if text in seen_text:          # exact duplicate chunk
            dropped += 1
            continue
        seen_text.add(text)

        source = row["source"]
        lob = lob_for(source)
        out.append({
            "chunk_id": f"c{len(out):04d}",
            "orig_chunk_id": row["chunk_id"],
            "source": source,
            "lob": lob,
            "part": part_for(source),
            "market": "Commercial" if lob in COMMERCIAL else "Personal",
            "n_chars": len(text),
            "text": text,
        })

    with OUT.open("w", encoding="utf-8") as fh:
        for row in out:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"in  {len(rows)} chunks")
    print(f"out {len(out)} chunks  (dropped {dropped}: duplicates / too short)")
    by_lob: dict[str, int] = {}
    for row in out:
        by_lob[row["lob"]] = by_lob.get(row["lob"], 0) + 1
    for lob, n in sorted(by_lob.items(), key=lambda kv: -kv[1]):
        print(f"  {n:4d}  {lob}")


if __name__ == "__main__":
    main()
