"""Insurance assistant — local RAG UI.

Talks to any OpenAI-compatible endpoint. Ollama serves one at
http://localhost:11434/v1 on this Mac; a vLLM server on a Linux/NVIDIA box
serves the same interface, so moving to it later is a URL change and nothing
else.

Run:  streamlit run local/app.py
"""

from __future__ import annotations

import pathlib
import sys
import re
import time

import streamlit as st

THINK = re.compile(r"<think>.*?</think>\s*", re.S)
def clean(t: str) -> str:
    return THINK.sub('', t).lstrip()

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

st.set_page_config(page_title="Insurance Assistant", page_icon="📄",
                   layout="wide")


@st.cache_resource(show_spinner="Loading retrieval index…")
def get_retriever():
    from retriever import Retriever
    return Retriever.load()


@st.cache_resource
def get_client(base_url: str, api_key: str):
    from openai import OpenAI
    return OpenAI(base_url=base_url, api_key=api_key or "not-needed")


# ----------------------------------------------------------------- sidebar

st.sidebar.title("Settings")

base_url = st.sidebar.text_input(
    "Endpoint", "http://localhost:11434/v1",
    help="Ollama serves OpenAI-compatible at /v1. Point this at a vLLM "
         "server to use that instead — nothing else changes.")
model = st.sidebar.text_input("Model", "insurance-qwen3")

st.sidebar.divider()

use_rag = st.sidebar.toggle(
    "Use retrieval", value=True,
    help="Off = the fine-tuned model answering from memory alone. "
         "Turn it off to see what the training taught it without sources.")

k = st.sidebar.slider("Sources retrieved", 1, 8, 4, disabled=not use_rag)

retr = get_retriever()
lobs = sorted({c["lob"] for c in retr.chunks})
lob = st.sidebar.selectbox("Restrict to line of business", ["(all)"] + lobs,
                           disabled=not use_rag)
lob = None if lob == "(all)" else lob

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.1, 0.05,
                                help="Low is right here. Sampling creativity "
                                     "shows up as wrong limits.")

st.sidebar.divider()
st.sidebar.caption(
    f"{len(retr.chunks)} chunks indexed  \n"
    f"dense retrieval: {'on' if retr.has_dense else 'off (BM25 only)'}")
if not retr.has_dense:
    st.sidebar.caption(
        "Dense is off — run `python src/build_index.py` with internet access "
        "to download the embedding model.")

# -------------------------------------------------------------------- main

st.title("Insurance Assistant")
st.caption("Qwen3-8B fine-tuned on FBSPL training material, with retrieval "
           "over 374 source chunks.")

EXAMPLES = [
    "What does coverage Symbol 7 mean?",
    "My employee crashed his own car running a work errand — are we covered?",
    "What paperwork does the carrier want at a workers comp audit?",
    "How much does an ERISA bond need to be for a $4M plan?",
    "What's the difference between CMR and CMIS?",
    "Which ACORD form goes to a mortgagee?",
]

if "question" not in st.session_state:
    st.session_state.question = ""

cols = st.columns(3)
for i, ex in enumerate(EXAMPLES):
    if cols[i % 3].button(ex, use_container_width=True, key=f"ex{i}"):
        st.session_state.question = ex

question = st.text_area("Question", value=st.session_state.question,
                        height=80, placeholder="Ask about any line of business…")

go = st.button("Ask", type="primary")

if go and question.strip():
    from ask import SYSTEM as RAG_SYSTEM, build_prompt

    PLAIN_SYSTEM = ("You are an expert insurance training assistant. Answer "
                    "accurately and concisely based on standard US commercial "
                    "and personal insurance practices.")

    hits = []
    if use_rag:
        t0 = time.time()
        hits = retr.search(question, k=k, lob=lob)
        retrieval_ms = (time.time() - t0) * 1000
        if not hits:
            st.warning("Nothing retrieved. Try removing the line-of-business "
                       "filter.")
            st.stop()
        system, user = build_prompt(question, hits)
    else:
        retrieval_ms = 0.0
        system, user = PLAIN_SYSTEM, question

    left, right = st.columns([3, 2] if use_rag else [1, 0.001])

    with left:
        st.subheader("Answer")
        box = st.empty()
        client = get_client(base_url, "ollama")
        text = ""
        t0 = time.time()
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=[{"role": "system", "content": system},
                          {"role": "user", "content": user}],
                temperature=temperature,
                max_tokens=700,
                stream=True,
            )
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                text += delta
                box.markdown(clean(text) + "▌")
            box.markdown(clean(text))
        except Exception as exc:
            st.error(f"Could not reach the model at {base_url}\n\n{exc}")
            st.info("Is Ollama running? Try `ollama serve`, then "
                    "`ollama list` to confirm the model name.")
            st.stop()

        gen_s = time.time() - t0
        st.caption(f"retrieval {retrieval_ms:.0f} ms · generation {gen_s:.1f} s"
                   f"{' · no sources used' if not use_rag else ''}")

        if use_rag and "[" not in clean(text):
            st.warning("The answer cites no sources. It may be answering from "
                       "memory rather than the retrieved material.")

    if use_rag:
        with right:
            st.subheader("Sources")
            st.caption("Numbered as the model sees them. Check any figure in "
                       "the answer against these.")
            for i, h in enumerate(hits, 1):
                cited = f"[{i}]" in clean(text)
                with st.expander(
                        f"{'✅' if cited else '⬜️'} [{i}] {h['lob']} · "
                        f"{h['chunk_id']}", expanded=False):
                    st.caption(f"{h['source']}  ·  score {h['score']:.4f}")
                    st.text(h["text"])
