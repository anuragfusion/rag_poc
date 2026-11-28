"""Schema, validation and provenance tracking for the QA training set.

Every generated pair carries the chunk ids it was written from. That
provenance is what makes the verification pass possible: a numeric claim in
an answer can be checked against the text it supposedly came from, instead
of being trusted because it looks plausible.

The training file and the provenance file are written separately so the
trainer sees clean `messages` records with no extra keys.
"""

from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHUNKS = ROOT / "data" / "chunks_clean.jsonl"
QA_RAW = ROOT / "data" / "waves" / "wave_00.jsonl"

SYSTEM = ("You are an expert insurance training assistant. Answer accurately "
          "and concisely based on standard US commercial and personal "
          "insurance practices.")

QTYPES = {
    "definition",     # what is X
    "compare",        # X vs Y
    "numeric",        # limits, percentages, class codes, deadlines
    "scenario",       # a situation -> which coverage responds
    "workflow",       # how an agent actually does the task
    "endorsement",    # what a named endorsement does
    "exclusion",      # what is not covered
    "form",           # ACORD forms, declarations, documents
}


def load_chunks() -> dict[str, dict]:
    return {c["chunk_id"]: c
            for c in (json.loads(l) for l in CHUNKS.open(encoding="utf-8"))}


def make(question: str, answer: str, chunk_ids: list[str], lob: str,
         qtype: str) -> dict:
    assert qtype in QTYPES, f"bad qtype {qtype}"
    return {
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question.strip()},
            {"role": "assistant", "content": answer.strip()},
        ],
        "meta": {"chunk_ids": chunk_ids, "lob": lob, "qtype": qtype},
    }


# Numbers that carry meaning in this domain and must be traceable to a chunk.
NUM = re.compile(
    r"\$[\d,]+(?:\.\d+)?(?:[KMB])?|\b\d+(?:\.\d+)?%|\b\d{4}\b|\b\d+(?:\.\d+)?\b"
)


def numeric_claims(text: str) -> set[str]:
    """Extract figures worth verifying, skipping list markers and prose counts."""
    out = set()
    for m in NUM.finditer(text):
        tok = m.group(0)
        # Skip bare small integers: "(1)", "two of the three", enumerations.
        if re.fullmatch(r"\d{1,2}", tok):
            continue
        out.add(tok)
    return out


def validate(rec: dict, chunks: dict[str, dict]) -> list[str]:
    """Return a list of problems; empty means the record is well-formed."""
    problems: list[str] = []
    msgs = rec.get("messages", [])
    if len(msgs) != 3:
        problems.append("expected 3 messages")
        return problems
    if [m["role"] for m in msgs] != ["system", "user", "assistant"]:
        problems.append("bad role order")
    q, a = msgs[1]["content"], msgs[2]["content"]
    if len(q) < 10:
        problems.append("question too short")
    if len(a) < 60:
        problems.append("answer too short")
    if not q.endswith(("?", ".")):
        problems.append("question has no terminal punctuation")
    for cid in rec["meta"]["chunk_ids"]:
        if cid not in chunks:
            problems.append(f"unknown chunk {cid}")
    return problems


def append(records: list[dict], path: pathlib.Path = QA_RAW) -> int:
    chunks = load_chunks()
    bad = 0
    with path.open("a", encoding="utf-8") as fh:
        for rec in records:
            probs = validate(rec, chunks)
            if probs:
                bad += 1
                print(f"  SKIP: {probs} :: {rec['messages'][1]['content'][:60]}")
                continue
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return len(records) - bad


def covered_chunks(path: pathlib.Path = QA_RAW) -> set[str]:
    if not path.exists():
        return set()
    out: set[str] = set()
    for line in path.open(encoding="utf-8"):
        out.update(json.loads(line)["meta"]["chunk_ids"])
    return out
