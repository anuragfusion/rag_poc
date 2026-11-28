# Running it locally on a Mac

Your trained adapter + retrieval, served on your own machine with a browser UI.

## First: about vLLM

vLLM has no Metal backend — it targets CUDA and ROCm, and its CPU build is
too slow for an 8B. It will not run usefully on Apple Silicon.

This costs you nothing in practice. Ollama exposes an **OpenAI-compatible
API** at `http://localhost:11434/v1`, which is the same interface vLLM
serves. `app.py` talks to that interface, so when you move to a Linux/NVIDIA
box you start vLLM, change the Endpoint field in the sidebar to
`http://your-box:8000/v1`, and nothing else changes.

## Step 0 — check what your Mac can do

```bash
bash local/check_env.sh
```

It prints your chip, memory and free disk, and tells you which path to take.
The deciding factor is **memory**: merging the LoRA into Qwen3-8B holds the
full fp16 model (~16.4 GB) in RAM. Inference afterwards needs only ~6 GB at
4-bit, so a Mac that can't merge can still serve.

| Memory | Path |
|---|---|
| 32 GB+ | Merge locally, steps 1–5 below |
| 16 GB | Try locally with everything else closed; fall back to Kaggle if it stalls |
| 8 GB | Merge on Kaggle, come back at step 4 |

You'll also want **~45 GB free disk** at peak for the local path (16 base +
16 merged + 16 f16 GGUF, before cleanup).

## Local path

```bash
bash local/setup.sh                                      # venv + deps
source .venv/bin/activate

python local/merge_adapter.py --adapter ~/Downloads/adapter-epoch2
bash local/make_gguf.sh                                  # f16 -> Q4_K_M
bash local/install_ollama_model.sh qwen3-8b-insurance-Q4_K_M.gguf
streamlit run local/app.py
```

Step 2 downloads Qwen3-8B (~16 GB) the first time. Step 3 takes several
minutes and deletes the 16 GB intermediate when it finishes — set
`KEEP_F16=1` to keep it.

## Low-memory path

Add your `adapter-epoch2.zip` as a Kaggle Dataset, then in a notebook:

```python
!python merge_on_kaggle.py --adapter /kaggle/input/<your-dataset>
```

Kaggle has 30 GB RAM, so the merge is comfortable. Download the ~4.9 GB
`.gguf` from the Output panel, then locally:

```bash
bash local/setup.sh && source .venv/bin/activate
bash local/install_ollama_model.sh ~/Downloads/qwen3-8b-insurance-Q4_K_M.gguf
streamlit run local/app.py
```

## What the UI gives you

- **Use retrieval** toggle — the comparison worth making. Off is the
  fine-tuned model answering from memory; on is the deployed configuration.
  Ask the same question both ways and watch what happens to the figures.
- **Sources panel** — every retrieved chunk, with ✅ on the ones the answer
  actually cited. Check any limit or form number against the text.
- **Line of business filter** — kills cross-line retrieval noise.
- A warning when a grounded answer cites nothing, which usually means it is
  answering from memory rather than reading its sources.

## Choices worth knowing about

**Q4_K_M quantization.** On an 8B it costs very little measurable quality
against f16 while cutting memory ~70%. If you have RAM spare and want more
headroom on exact figures, `QUANT=Q5_K_M bash local/make_gguf.sh` gives you
~5.7 GB instead.

**The Ollama template matches training.** The `Modelfile` reproduces ChatML
with Qwen3's empty `<think></think>` block pre-filled before the assistant
turn — exactly what `enable_thinking=False` produced during training. Change
it and the model starts leaking thinking tags into answers.

**`num_ctx 8192`.** Ollama defaults to 2048, which would silently truncate
your retrieved sources out of the window — grounded prompts run ~2,500
tokens. This is the setting most likely to cause confusing behaviour if you
rebuild the Modelfile by hand.

**Temperature 0.1.** This model reports figures from sources. Sampling
creativity shows up as wrong limits.

## Troubleshooting

**"Could not reach the model"** — `ollama serve` in another terminal, then
`ollama list` to check the model name matches the sidebar.

**Merge killed, or the machine freezes** — out of memory. Close everything,
or use the Kaggle path.

**Answers contain `<think>` tags** — the Modelfile template doesn't match
training. Re-run `install_ollama_model.sh` rather than hand-editing.

**Dense retrieval shows "off"** — the embedding model wasn't downloaded. Run
`python src/build_index.py` with internet access.

**Answers ignore the sources** — check the sources panel; if nothing shows
✅, raise `num_ctx`, since truncation drops the sources first.

## Tested and untested

The Streamlit app was tested end to end against a mock OpenAI endpoint:
retrieval, prompt assembly, streaming, citation detection and the
connection-error path all verified. The retrieval index and the three-way
data split were tested directly.

The merge, GGUF conversion and Ollama steps could **not** be run before
delivery — no Mac, no Apple Silicon, and no access to the Qwen weights in
the build environment. The scripts are syntax-checked and follow the
documented flows for each tool, but treat the first run as a shakedown.
`check_env.sh` is safe to run regardless; it only reads.
