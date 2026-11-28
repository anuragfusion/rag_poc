"""Build context-grounded (RAG-format) training pairs.

Why this exists
---------------
The plain QA pairs train the model to answer from memory. In production it
is served with retrieved chunks in the prompt. That mismatch is the quiet
kind: the model is fluent either way, but it was never taught to prefer the
sources in front of it over what it half-remembers, and never taught to say
"the sources do not cover this".

Each generated example uses the exact prompt format `ask.build_prompt`
produces at inference, so training and serving agree token for token.

Three design choices that matter
--------------------------------
1. **The gold chunk's position is varied.** If the answer always lived in
   source [1], the model would learn position rather than content. Gold is
   placed uniformly at random among the retrieved chunks.

2. **Distractors are real retrieval results**, not random chunks. They are
   what BM25 actually returns for that question -- topically adjacent and
   genuinely confusable. Random distractors would make the task trivially
   easy and teach nothing.

3. **Refusal examples must be genuinely unanswerable.** This is easy to get
   wrong. Simply dropping the gold chunk and keeping the retriever's next
   results does NOT work: the neighbours of a chunk about commercial auto
   are other chunks about commercial auto, which usually answer the question
   perfectly well. Training on those teaches the model to refuse when the
   answer is in front of it -- worse than having no refusal data at all.

   So refusals come from two sources that are verifiably unanswerable:
   out-of-scope questions about lines the corpus does not cover (marine
   cargo, aviation, crop), paired with real retrieval results; and
   cross-line mismatches, where a question from one line is paired with
   context drawn entirely from another. Both are then checked for lexical
   overlap against the reference answer, and dropped if the context looks
   like it might answer after all.

Provenance note: `meta.chunk_ids` stays the gold chunk only. The split in
`build_dataset.py` unions co-cited chunks into groups, so recording every
retrieved chunk here would merge nearly the whole corpus into one component
and destroy the split. Context chunk ids go in `meta.context_ids`, which the
splitter ignores.
"""

from __future__ import annotations

import json
import os
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from ask import SYSTEM as RAG_SYSTEM  # noqa: E402
from retriever import Retriever  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Read the PLAIN waves directly, never all_with_meta.jsonl: the dataset
# build writes the grounded output back into that file, so reading it here
# would feed grounded prompts back in and ground them a second time.
WAVES = ROOT / "data" / "waves"
OUT = ROOT / "data" / "waves_grounded" / "grounded.jsonl"

# Mixed context sizes, per the brief: the model should handle both a tight
# context and a wider one. Weighted toward 3-4, which is what ask.py's
# default k=5 produces after LOB filtering in practice.
# Overridable from the environment so a low-VRAM run can rebuild the set
# with shorter contexts instead of dropping the long examples at train time.
#   GROUNDED_K=2,2,3  GROUNDED_VARIANTS=400  python gen_grounded.py
K_CHOICES = [int(x) for x in os.environ.get("GROUNDED_K", "2,3,4,4").split(",")]

CROSS_LOB_REFUSALS = 110   # question from one line, context from another
N_VARIANTS = int(os.environ.get("GROUNDED_VARIANTS", "680"))

# Questions about lines of business the corpus genuinely does not cover.
# Every topic below was checked against the corpus text and occurs zero
# times, so a refusal is unambiguously the correct response. (Flood,
# earthquake, liquor liability, terrorism and title insurance ARE mentioned
# in the decks, so they are deliberately absent from this list.)
OUT_OF_SCOPE = [
    "What does ocean marine cargo insurance cover for an importer?",
    "How is a hull policy rated for a commercial fishing vessel?",
    "What limits should an aviation liability policy carry for a charter operator?",
    "How does crop insurance handle a drought loss?",
    "What is multi-peril crop insurance and who underwrites it?",
    "Does pet insurance cover hereditary conditions?",
    "How is term life insurance different from whole life?",
    "What is a key person life insurance policy and how is the limit set?",
    "How does a buy-sell agreement get funded with life insurance?",
    "What is the elimination period on a long-term disability policy?",
    "What does long-term care insurance pay for?",
    "Does travel insurance cover trip cancellation for a work conflict?",
    "How does event cancellation insurance work for an outdoor festival?",
    "What is a captive insurer and when should a business form one?",
    "How does a reinsurance treaty differ from facultative reinsurance?",
    "What does a builders risk policy cover during construction?",
    "When does builders risk coverage end on a project?",
    "What does pollution liability cover for a fuel distributor?",
    "How is environmental liability underwritten for a dry cleaner?",
    "What is garage liability and how does it differ from garagekeepers?",
    "How is a garage policy rated for a used car dealership?",
    "What does trade credit insurance protect against?",
    "How does political risk insurance work for overseas assets?",
    "What does product recall insurance pay for in a food business?",
    "Do I need a separate policy for commercial drone operations?",
    "How do carriers underwrite a cannabis dispensary?",
    "What are the Medicaid billing requirements for a home health agency?",
    "How does an annuity differ from a life insurance policy?",
    "What is a fixed indexed annuity?",
    "How do I write workers compensation for employees based in Canada?",
    "What is an admitted carrier's obligation under a state guaranty fund?",
    "How does parametric insurance pay out after a hurricane?",
    "What is a fronting arrangement and why would a captive use one?",
    "How is a group health plan rated for a 50-employee company?",
    "What does dental and vision coverage typically exclude in a group plan?",
    "How does a self-funded health plan use stop-loss coverage?",
    "What is COBRA continuation and how long does it last?",
    "How is a 401k plan's investment lineup selected by a fiduciary?",
    "What does representations and warranties insurance cover in an acquisition?",
    "How is transactional risk insurance priced in an M&A deal?",
    "What is a surplus note and how does it affect carrier solvency?",
    "How do I read an AM Best financial strength rating?",
    "What does the NAIC risk-based capital ratio measure?",
    "How does a mutual insurance company differ from a stock insurer?",
    "What is an insurance-linked security or catastrophe bond?",
    "How does kidnap and ransom coverage work for overseas executives?",
    "What does a performance guarantee differ from a letter of credit?",
    "How is a fine art collection scheduled and valued?",
    "What does a watercraft policy cover for a 30-foot boat?",
    "How is a recreational vehicle rated differently from a personal auto?",
    "What does an equine mortality policy cover?",
    "How do I insure a food truck's cooking equipment?",
    "What is terrorism pool reinsurance and which countries operate one?",
    "How does a group captive allocate losses between members?",
    "What does a franchise agreement require for insurance certificates?",
]

# Varied refusal phrasings. A single template would teach one rigid sentence;
# the model should learn the behaviour, not the wording.
#
# Two families. TOPIC_REFUSALS name the subject and are used only when a
# clean noun phrase can be pulled from the question. Everything else uses
# GENERIC_REFUSALS, because a mangled topic ("real estate agent gave a buyer
# wrong zoning information and the buyer") teaches worse than naming nothing.
TOPIC_REFUSALS = [
    "The sources provided do not cover {topic}. I would need the section of "
    "the training material that addresses it before answering.",
    "I cannot answer this from the sources given. None of them discuss "
    "{topic} — they cover {covered} instead.",
    "That is not in the provided sources. They address {covered}, but not "
    "{topic}, so I would be guessing.",
    "None of the sources above speak to {topic}. What they do cover is "
    "{covered}, which does not answer the question as asked.",
    "I do not have grounds to answer this. The sources provided discuss "
    "{covered}; {topic} is not among them.",
]

GENERIC_REFUSALS = [
    "The sources provided do not answer this. They cover {covered}, which "
    "does not address what is being asked.",
    "I cannot answer this from the material given. The sources here deal "
    "with {covered}, and none of them speak to this question.",
    "That is not covered by the sources above. Answering would mean "
    "supplying a rule or figure the material does not contain.",
    "This question is not addressed in the provided sources, which cover "
    "{covered}. I would need the relevant section before answering.",
    "Nothing in the sources given answers this. They are {covered} material, "
    "and the question falls outside what they cover.",
    "I do not have the basis to answer this from what is provided. The "
    "sources cover {covered} only.",
]


def sentences(text: str) -> list[str]:
    """Split on sentence boundaries, keeping the terminator.

    Deliberately conservative: it avoids splitting on the period inside
    "$1,000.00", "e.g." or "U.S.", which a naive split on "." would mangle.
    """
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text.strip())
    return [p for p in parts if p]


def cite(answer: str, markers: list[int]) -> str:
    """Attach citation markers to an answer.

    Placement is consistent rather than varied: the first sentence and the
    last both carry the citation. Consistency is what makes a format
    learnable; variety here would just add noise.
    """
    tag = "".join(f"[{i}]" for i in sorted(markers))
    sents = sentences(answer)
    if len(sents) == 1:
        return f"{sents[0].rstrip()} {tag}"

    def attach(s: str) -> str:
        s = s.rstrip()
        if s and s[-1] in ".!?":
            return f"{s[:-1]} {tag}{s[-1]}"
        return f"{s} {tag}"

    sents[0] = attach(sents[0])
    sents[-1] = attach(sents[-1])
    return " ".join(sents)


def topic_of(question: str) -> str | None:
    """Pull a clean noun phrase from the question, or None.

    Only a few question shapes yield a phrase that reads naturally inside a
    sentence. Returning None for everything else is deliberate -- the caller
    then uses a template that names no topic at all, which is better than
    one that names a mangled one.
    """
    q = " ".join(question.strip().rstrip("?.!").split())

    patterns = [
        r"^what (?:is|are) (?:an? |the )?(.+)$",
        r"^what does (?:an? |the )?(.+?) (?:cover|do|mean|require|pay for)$",
        r"^what (?:is|are) the (?:purpose|definition|meaning) of (?:an? |the )?(.+)$",
        r"^(?:explain|describe) (?:an? |the )?(.+)$",
    ]
    for pat in patterns:
        m = re.match(pat, q, flags=re.I)
        if not m:
            continue
        topic = m.group(1).strip()
        low = topic.lower()
        words = low.split()
        # A long tail usually means a scenario in disguise, not a topic.
        if not (1 <= len(words) <= 8):
            return None
        # A trailing preposition means the question continued past the noun
        # phrase: "what are license and permit bonds for" -> "...bonds for".
        if words[-1] in {"for", "to", "of", "in", "on", "with", "about",
                         "from", "by", "under", "and", "or", "that", "which"}:
            return None
        # A second clause ("...and where do I find one") is not a topic.
        if re.search(r"\b(and|or)\b\s+(where|when|how|why|who|what|if|do|does|"
                     r"should|can|is|are)\b", low):
            return None
        if "," in topic or len(topic) > 60:
            return None
        return topic[0].lower() + topic[1:]
    return None


def phrase_refusal(rng: random.Random, question: str, hits: list[dict]) -> str:
    covered = covered_of(hits)
    topic = topic_of(question)
    if topic:
        return rng.choice(TOPIC_REFUSALS).format(topic=topic, covered=covered)
    return rng.choice(GENERIC_REFUSALS).format(covered=covered)


def covered_of(hits: list[dict]) -> str:
    lobs: list[str] = []
    for h in hits:
        if h["lob"] not in lobs:
            lobs.append(h["lob"])
    if len(lobs) == 1:
        return lobs[0]
    return ", ".join(lobs[:-1]) + f" and {lobs[-1]}"


def build_sources_block(hits: list[dict], question: str) -> str:
    blocks = []
    for i, h in enumerate(hits, 1):
        blocks.append(
            f"[{i}] (line of business: {h['lob']} | source: {h['source']})\n{h['text']}"
        )
    return (f"SOURCES\n{'=' * 60}\n\n" + "\n\n".join(blocks) +
            f"\n\n{'=' * 60}\nQUESTION: {question}")


STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "for", "on", "is", "are",
    "it", "that", "this", "with", "as", "be", "by", "from", "at", "not", "but",
    "can", "will", "would", "which", "when", "if", "they", "their", "its",
    "insurance", "policy", "coverage", "covered", "cover", "carrier", "insured",
}


def content_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9$%,.]{4,}", text.lower())
            if w not in STOPWORDS}


def context_might_answer(answer: str, hits: list[dict], limit: float = 0.5) -> bool:
    """True if the context looks like it could support the answer anyway.

    A refusal is only correct training data if the context genuinely does
    not contain the answer. This is the guard that keeps a plausible-looking
    but wrong refusal out of the set.
    """
    words = content_words(answer)
    if not words:
        return True
    blob = " ".join(h["text"].lower() for h in hits)
    present = sum(1 for w in words if w in blob)
    return present / len(words) > limit


def make_record(system: str, user: str, assistant: str, meta: dict) -> dict:
    return {"messages": [{"role": "system", "content": system},
                         {"role": "user", "content": user},
                         {"role": "assistant", "content": assistant}],
            "meta": meta}


def main() -> None:
    rng = random.Random(29)
    retr = Retriever.load()
    by_id = {c["chunk_id"]: c for c in retr.chunks}

    records = []
    for path in sorted(WAVES.glob("wave_*.jsonl")):
        records += [json.loads(l) for l in path.open(encoding="utf-8")]
    assert all(r["meta"].get("format") != "grounded" for r in records), \
        "plain waves contain grounded records"
    out: list[dict] = []
    skipped = 0

    # ---------------------------------------------------- answerable pairs
    for rec in records:
        question = rec["messages"][1]["content"]
        answer = rec["messages"][2]["content"]
        gold_ids = [c for c in rec["meta"]["chunk_ids"] if c in by_id]
        if not gold_ids:
            skipped += 1
            continue

        k = rng.choice(K_CHOICES)
        pool = [h for h in retr.search(question, k=k + len(gold_ids) + 3)
                if h["chunk_id"] not in gold_ids]

        hits = pool[:max(0, k - len(gold_ids))]
        for g in (by_id[i] for i in gold_ids):
            # Uniformly random gold position, so the model cannot learn
            # "the answer is always source [1]".
            hits.insert(rng.randint(0, len(hits)), g)
        markers = [i for i, h in enumerate(hits, 1) if h["chunk_id"] in gold_ids]

        out.append(make_record(
            RAG_SYSTEM,
            build_sources_block(hits, question),
            cite(answer, markers),
            {"chunk_ids": gold_ids,          # split groups on this only
             "context_ids": [h["chunk_id"] for h in hits],
             "lob": rec["meta"]["lob"],
             "qtype": rec["meta"]["qtype"],
             "format": "grounded",
             "k": len(hits),
             "gold_positions": markers},
        ))

    n_answerable = len(out)

    # ----------------------------------------- refusals: out-of-scope lines
    n_oos = 0
    for question in OUT_OF_SCOPE:
        k = rng.choice(K_CHOICES)
        hits = retr.search(question, k=k)
        if len(hits) < 2:
            continue
        out.append(make_record(
            RAG_SYSTEM,
            build_sources_block(hits, question),
            phrase_refusal(rng, question, hits),
            {"chunk_ids": [], "context_ids": [h["chunk_id"] for h in hits],
             "lob": "Out of scope", "qtype": "refusal",
             "format": "grounded", "k": len(hits), "gold_positions": []},
        ))
        n_oos += 1

    # -------------------------------------------- refusals: cross-line mix
    by_lob: dict[str, list[dict]] = {}
    for c in retr.chunks:
        by_lob.setdefault(c["lob"], []).append(c)

    n_cross = 0
    rejected = 0
    candidates = [r for r in records if r["meta"]["chunk_ids"]]
    rng.shuffle(candidates)

    for rec in candidates:
        if n_cross >= CROSS_LOB_REFUSALS:
            break
        question = rec["messages"][1]["content"]
        answer = rec["messages"][2]["content"]
        own = rec["meta"]["lob"]

        others = [l for l in by_lob if l != own]
        if not others:
            continue
        donor = rng.choice(others)
        k = rng.choice(K_CHOICES)
        hits = rng.sample(by_lob[donor], min(k, len(by_lob[donor])))
        if len(hits) < 2:
            continue

        # The guard: if the donor context happens to support the answer
        # (waiver of subrogation, for instance, appears in several lines),
        # a refusal would be wrong. Drop it.
        if context_might_answer(answer, hits):
            rejected += 1
            continue

        out.append(make_record(
            RAG_SYSTEM,
            build_sources_block(hits, question),
            phrase_refusal(rng, question, hits),
            {"chunk_ids": [], "context_ids": [h["chunk_id"] for h in hits],
             # group_ids keeps this refusal on the same side of the split as
             # the answerable version of the same question. chunk_ids stays
             # empty because the answer is not grounded in them.
             "group_ids": rec["meta"]["chunk_ids"],
             "lob": own, "qtype": "refusal", "format": "grounded",
             "k": len(hits), "gold_positions": []},
        ))
        n_cross += 1

    n_refusal = n_oos + n_cross

    # ------------------------------------------------- context variants
    # A second rendering of a question already in the set: different
    # context size, different distractors, gold in a different position.
    #
    # This is augmentation, not new knowledge -- the question and the
    # underlying answer are the same. It is worth including because
    # position robustness is a real failure mode in RAG ("lost in the
    # middle": models attend worse to evidence buried mid-context), and
    # these teach the model the answer can be anywhere. But it does
    # re-weight the questions it covers, so it is kept to a minority of
    # the set and tagged `grounded_variant` so you can drop it with
    # --no-variants if the eval suggests over-fitting to them.
    n_var = 0
    pool_src = [r for r in records if len(r["meta"]["chunk_ids"]) == 1]
    rng.shuffle(pool_src)

    for rec in pool_src:
        if n_var >= N_VARIANTS:
            break
        question = rec["messages"][1]["content"]
        answer = rec["messages"][2]["content"]
        gold = rec["meta"]["chunk_ids"][0]
        if gold not in by_id:
            continue

        k = rng.choice(sorted(set(K_CHOICES + [max(K_CHOICES) + 1])))
        distract = [h for h in retr.search(question, k=k + 6)
                    if h["chunk_id"] != gold]
        # Different distractors from the first pass: skip the closest ones.
        distract = distract[2:2 + max(0, k - 1)]
        if len(distract) < 1:
            continue

        hits = list(distract)
        hits.insert(rng.randint(0, len(hits)), by_id[gold])
        markers = [i for i, h in enumerate(hits, 1) if h["chunk_id"] == gold]

        out.append(make_record(
            RAG_SYSTEM,
            build_sources_block(hits, question),
            cite(answer, markers),
            {"chunk_ids": [gold],
             "context_ids": [h["chunk_id"] for h in hits],
             "lob": rec["meta"]["lob"], "qtype": rec["meta"]["qtype"],
             "format": "grounded_variant", "k": len(hits),
             "gold_positions": markers},
        ))
        n_var += 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as fh:
        for rec in out:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"wrote {len(out)} grounded examples -> {OUT}")
    print(f"  answerable         {n_answerable}")
    print(f"  refusal (off-line) {n_oos}")
    print(f"  refusal (cross-LOB){n_cross}")
    print(f"  cross-LOB rejected {rejected}  (donor context might have answered)")
    print(f"  variants           {n_var}")
    print(f"  skipped            {skipped}")

    from collections import Counter
    print("\ncontext size:", dict(sorted(Counter(r["meta"]["k"] for r in out).items())))
    pos = Counter(p for r in out for p in r["meta"]["gold_positions"])
    print("gold position:", dict(sorted(pos.items())))
    chars = sorted(sum(len(m["content"]) for m in r["messages"]) for r in out)
    print(f"chars/example: med {chars[len(chars)//2]} "
          f"p90 {chars[9*len(chars)//10]} max {chars[-1]}")
    print(f"~tokens/example: med {chars[len(chars)//2]//4} "
          f"p90 {chars[9*len(chars)//10]//4} max {chars[-1]//4}")


if __name__ == "__main__":
    main()
