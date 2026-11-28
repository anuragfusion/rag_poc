"""Grounded question answering over the insurance corpus.

Assembles a retrieval-augmented prompt whose system message forbids answering
from parametric memory. This matters more here than in a typical RAG app:
the corpus is full of exact figures (limits, class codes, state payroll
minimums, ACORD form numbers) where a confident-but-wrong answer is worse
than no answer.

The generator is pluggable. With no LLM configured this prints the assembled
prompt and the retrieved citations, which is also the fastest way to inspect
what the model would have been given.

Usage:
    python ask.py "what does symbol 7 cover"
    python ask.py --lob "Workers Compensation" "what documents does audit need"
    python ask.py --show-context "ERISA bond limit"
"""

from __future__ import annotations

import argparse
import pathlib
import sys
import textwrap

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retriever import Retriever  # noqa: E402

SYSTEM = textwrap.dedent("""\
    You are an insurance training assistant for a US retail agency. You answer
    questions about commercial and personal lines using ONLY the numbered
    sources provided below.

    Rules:
    - Use only the sources. Do not add figures, limits, form numbers, class
      codes, state rules or deadlines that are not written in them.
    - Draw on EVERY source that is relevant, not just one. If several sources
      each cover part of the answer, combine them and cite each one.
    - For a broad question, cover each item the sources describe rather than
      only naming them.
    - Cite the sources you used as [1], [2] inline.
    - If the sources do not contain the answer, say so in one or two sentences
      and STOP. Do not then explain what the answer would typically be, do not
      add background, and do not offer general industry knowledge. Ending the
      reply there is the correct and complete response.
    - Figures that are state-specific or year-specific should be quoted with
      the state and year the source gives, not presented as universal.
    - Lead with the direct answer, then the detail that matters.
    """)


def build_prompt(query: str, hits: list[dict]) -> tuple[str, str]:
    blocks = []
    for i, h in enumerate(hits, 1):
        blocks.append(
            f"[{i}] (line of business: {h['lob']} | source: {h['source']})\n{h['text']}"
        )
    user = f"SOURCES\n{'=' * 60}\n\n" + "\n\n".join(blocks) + \
           f"\n\n{'=' * 60}\nQUESTION: {query}"
    return SYSTEM, user


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("-k", type=int, default=5, help="chunks to retrieve")
    ap.add_argument("--lob", default=None, help="restrict to one line of business")
    ap.add_argument("--show-context", action="store_true",
                    help="print the full assembled prompt")
    args = ap.parse_args()

    r = Retriever.load()
    hits = r.search(args.query, k=args.k, lob=args.lob)
    if not hits:
        print("No matching sources found.")
        return

    system, user = build_prompt(args.query, hits)

    if args.show_context:
        print(system)
        print(user)
        return

    print(f"QUERY: {args.query}")
    print(f"retrieval: dense={'on' if r.has_dense else 'off'}  k={len(hits)}\n")
    print("RETRIEVED SOURCES")
    for i, h in enumerate(hits, 1):
        print(f"  [{i}] {h['lob']:22s} {h['chunk_id']}  score={h['score']:.4f}")
        print(f"      {h['source']}")
    print("\nPrompt assembled ({} chars). Plug a generator into generate() "
          "or run with --show-context to inspect it.".format(len(system) + len(user)))


def generate(system: str, user: str) -> str:
    """Hook for your model.

    Swap in whichever endpoint you settle on, e.g. a local vLLM server
    hosting the fine-tuned Qwen3-8B:

        from openai import OpenAI
        client = OpenAI(base_url="http://localhost:8000/v1", api_key="x")
        return client.chat.completions.create(
            model="qwen3-8b-insurance",
            messages=[{"role": "system", "content": system},
                      {"role": "user", "content": user}],
            temperature=0.1,
        ).choices[0].message.content
    """
    raise NotImplementedError("configure a generator in ask.generate()")


if __name__ == "__main__":
    main()
