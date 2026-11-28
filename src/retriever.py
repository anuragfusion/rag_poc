"""Hybrid retriever over the insurance training corpus.

Two scorers, fused with Reciprocal Rank Fusion:

  * BM25 (pure Python, no dependencies) -- strong on the exact tokens that
    dominate insurance queries: "Symbol 7", "ACORD 27", "8810", "CMIS".
  * Dense embeddings (optional) -- strong on paraphrases: "what if my
    employee crashes their own car on a work errand" -> Non-Owned Auto.

The dense half is optional on purpose. If `sentence-transformers` and the
model weights are available it is used automatically; if not, the retriever
runs BM25-only and says so. That keeps the pipeline runnable in a sandbox
with no model-hub access, and better on a machine that has one.
"""

from __future__ import annotations

import json
import math
import pathlib
import pickle
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHUNKS = ROOT / "data" / "chunks_clean.jsonl"
INDEX_DIR = ROOT / "index"
DENSE_MODEL = "BAAI/bge-small-en-v1.5"

# BM25 parameters. k1=1.2/b=0.75 are the standard defaults and are a
# reasonable fit here: chunks are near-uniform length (median ~1.9k chars),
# so length normalisation does little work either way.
K1 = 1.2
B = 0.75

# Domain synonyms. Insurance training decks use the abbreviation and the
# expansion interchangeably; a user will type whichever they know. Expanding
# the *query* (not the documents) keeps the index honest and the recall high.
SYNONYMS: dict[str, list[str]] = {
    "gl": ["general", "liability"],
    "wc": ["workers", "compensation", "comp"],
    "comp": ["compensation"],
    "epli": ["employment", "practices", "liability"],
    "eo": ["errors", "omissions", "professional", "liability"],
    "e&o": ["errors", "omissions", "professional", "liability"],
    "d&o": ["directors", "officers"],
    "do": ["directors", "officers"],
    "bi": ["business", "income", "bodily", "injury"],
    "pd": ["property", "damage"],
    "acv": ["actual", "cash", "value"],
    "rc": ["replacement", "cost"],
    "als": ["actual", "loss", "sustained"],
    "csl": ["combined", "single", "limit"],
    "sir": ["self", "insured", "retention"],
    "erp": ["extended", "reporting", "period", "tail"],
    "tail": ["extended", "reporting", "period"],
    "emr": ["experience", "modification", "rating", "mod"],
    "mod": ["modification", "experience"],
    "mvr": ["motor", "vehicle", "report"],
    "coi": ["certificate", "insurance"],
    "epi": ["evidence", "property", "insurance"],
    "ai": ["additional", "insured"],
    "pnc": ["primary", "non", "contributory"],
    "wos": ["waiver", "subrogation"],
    "subro": ["subrogation"],
    "doc": ["drive", "other", "car"],
    "hnoa": ["hired", "non", "owned", "auto"],
    "bop": ["business", "owners", "policy"],
    "cmr": ["claims", "made", "reported"],
    "cmis": ["claims", "made", "incident", "sensitive"],
    "ncci": ["national", "council", "compensation", "insurance"],
    "erisa": ["employee", "retirement", "income", "security", "act"],
    "bpp": ["business", "personal", "property"],
    "ho": ["homeowners"],
    "deduct": ["deductible"],
    "retro": ["retroactive"],
}

# Light stemming: collapse the plural/possessive forms that otherwise split
# a term's statistics across two entries ("deductible" vs "deductibles").
_TOKEN = re.compile(r"[a-z0-9&/]+")


def tokenize(text: str) -> list[str]:
    toks: list[str] = []
    for tok in _TOKEN.findall(text.lower()):
        if len(tok) > 3 and tok.endswith("ies"):
            tok = tok[:-3] + "y"
        elif len(tok) > 3 and tok.endswith("es") and not tok.endswith("ses"):
            tok = tok[:-2]
        elif len(tok) > 3 and tok.endswith("s") and not tok.endswith("ss"):
            tok = tok[:-1]
        toks.append(tok)
    return toks


def expand_query(tokens: list[str]) -> list[str]:
    out = list(tokens)
    for tok in tokens:
        out.extend(SYNONYMS.get(tok, ()))
    return out


@dataclass
class BM25:
    doc_len: list[int] = field(default_factory=list)
    avg_len: float = 0.0
    postings: dict[str, list[tuple[int, int]]] = field(default_factory=dict)
    idf: dict[str, float] = field(default_factory=dict)
    n_docs: int = 0

    @classmethod
    def build(cls, docs: list[str]) -> "BM25":
        self = cls()
        self.n_docs = len(docs)
        postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        for i, doc in enumerate(docs):
            toks = tokenize(doc)
            self.doc_len.append(len(toks))
            for term, tf in Counter(toks).items():
                postings[term].append((i, tf))
        self.avg_len = sum(self.doc_len) / max(1, self.n_docs)
        self.postings = dict(postings)
        for term, plist in self.postings.items():
            df = len(plist)
            # Robertson/Sparck-Jones idf with the +1 guard so common terms
            # cannot go negative and flip the ranking.
            self.idf[term] = math.log(1 + (self.n_docs - df + 0.5) / (df + 0.5))
        return self

    def score(self, query: str) -> dict[int, float]:
        toks = expand_query(tokenize(query))
        scores: dict[int, float] = defaultdict(float)
        for term, qtf in Counter(toks).items():
            plist = self.postings.get(term)
            if not plist:
                continue
            idf = self.idf[term]
            for doc_id, tf in plist:
                norm = 1 - B + B * self.doc_len[doc_id] / self.avg_len
                scores[doc_id] += qtf * idf * (tf * (K1 + 1)) / (tf + K1 * norm)
        return dict(scores)


def _rrf(rankings: list[list[int]], k: int = 60) -> dict[int, float]:
    """Reciprocal Rank Fusion.

    Fuses rankings by position rather than by score, so BM25's unbounded
    scores and cosine similarity's [-1,1] never need calibrating against
    each other. k=60 is the value from the original Cormack et al. paper.
    """
    fused: dict[int, float] = defaultdict(float)
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking):
            fused[doc_id] += 1.0 / (k + rank + 1)
    return dict(fused)


class Retriever:
    def __init__(self, chunks: list[dict], bm25: BM25, dense=None, emb=None):
        self.chunks = chunks
        self.bm25 = bm25
        self._dense = dense
        self._emb = emb

    @property
    def has_dense(self) -> bool:
        return self._emb is not None

    # ---------------------------------------------------------------- build

    @classmethod
    def build(cls, use_dense: bool = True) -> "Retriever":
        chunks = [json.loads(l) for l in CHUNKS.open(encoding="utf-8")]
        # Index the LOB alongside the body so a query naming the line of
        # business biases toward the right deck without a metadata filter.
        docs = [f"{c['lob']} {c['part']}\n{c['text']}" for c in chunks]
        bm25 = BM25.build(docs)

        dense = emb = None
        if use_dense:
            dense, emb = _try_build_dense([c["text"] for c in chunks])

        return cls(chunks, bm25, dense, emb)

    def save(self) -> None:
        INDEX_DIR.mkdir(exist_ok=True)
        with (INDEX_DIR / "bm25.pkl").open("wb") as fh:
            pickle.dump({"bm25": self.bm25, "chunks": self.chunks}, fh)
        if self._emb is not None:
            import numpy as np
            np.save(INDEX_DIR / "dense.npy", self._emb)

    @classmethod
    def load(cls) -> "Retriever":
        with (INDEX_DIR / "bm25.pkl").open("rb") as fh:
            blob = pickle.load(fh)
        dense = emb = None
        dense_path = INDEX_DIR / "dense.npy"
        if dense_path.exists():
            try:
                import numpy as np
                from sentence_transformers import SentenceTransformer
                # float32: NumPy accumulates fp16 matmuls in fp16, which
                # overflows to inf/NaN and silently corrupts the ranking.
                emb = np.load(dense_path).astype(np.float32)
                dense = SentenceTransformer(DENSE_MODEL)
            except Exception:
                dense = emb = None
        return cls(blob["chunks"], blob["bm25"], dense, emb)

    # ------------------------------------------------------------- retrieve

    def search(self, query: str, k: int = 5, lob: str | None = None) -> list[dict]:
        pool = 40
        bm_scores = self.bm25.score(query)
        bm_rank = sorted(bm_scores, key=bm_scores.get, reverse=True)[:pool]
        rankings = [bm_rank]

        if self._emb is not None:
            import numpy as np
            qv = self._dense.encode([query], normalize_embeddings=True)[0]
            qv = qv.astype(np.float32)
            sims = self._emb @ qv
            rankings.append(list(np.argsort(-sims)[:pool]))

        fused = _rrf(rankings)
        order = sorted(fused, key=fused.get, reverse=True)

        hits: list[dict] = []
        for doc_id in order:
            chunk = self.chunks[int(doc_id)]
            if lob and chunk["lob"] != lob:
                continue
            hits.append({**chunk, "score": round(fused[doc_id], 5),
                         "bm25": round(bm_scores.get(doc_id, 0.0), 3)})
            if len(hits) >= k:
                break
        return hits


def _try_build_dense(texts: list[str]):
    """Return (model, embeddings) or (None, None) if unavailable.

    Model weights come from the HuggingFace hub. In a sandbox with no hub
    access this fails, and the retriever falls back to BM25-only rather
    than refusing to build.
    """
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        print("[dense] sentence-transformers not installed -- BM25 only")
        return None, None
    try:
        model = SentenceTransformer(DENSE_MODEL)
    except Exception as exc:
        print(f"[dense] could not load {DENSE_MODEL} ({type(exc).__name__}) -- BM25 only")
        return None, None
    print(f"[dense] encoding {len(texts)} chunks with {DENSE_MODEL} ...")
    emb = model.encode(texts, normalize_embeddings=True,
                       batch_size=32, show_progress_bar=False)
    emb = emb.astype('float32')
    return model, emb
