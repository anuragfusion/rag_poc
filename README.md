# Insurance LLM: RAG pipeline + fine-tuning dataset

Built from 19 FBSPL insurance training documents (374 chunks, ~674K
characters) covering 13 lines of business.

Two deliverables:

- **A working hybrid RAG pipeline** over the corpus — retrieval, grounded
  prompt assembly with citations, and a recall harness.
- **1,082 QA pairs** for supervised fine-tuning, every one grounded in a
  named source chunk and machine-verified against it.

## Layout

```
data/
  chunks_clean.jsonl       374 chunks, LOB labels fixed, dupes dropped
  waves/wave_*.jsonl       raw generation output, by batch
  train.jsonl              2,414 examples, messages-only, ready for training
  val.jsonl                295 examples, watched during training
  test.jsonl               298 examples, scored once at the end
  waves_grounded/          context-grounded (RAG-format) examples
  *_with_meta.jsonl        same + chunk provenance, LOB, question type, format
  all_with_meta.jsonl      all 1,082, deduped
index/
  bm25.pkl                 persisted lexical index
  dense.npy                dense embeddings (written only if the model loaded)
src/
  normalize.py             fix LOB labels, dedupe, clean extraction artifacts
  retriever.py             hybrid BM25 + dense retriever, RRF fusion
  build_index.py           build and persist the index
  ask.py                   grounded QA: retrieval + cited prompt assembly
  eval_retrieval.py        recall@k harness
  show_chunks.py           print chunk text by id or range
  qa_lib.py                QA schema, validation, provenance
  verify.py                check every figure in an answer against its source
  build_dataset.py         merge, dedupe, leakage-free split
  gen_wave*.py             the plain QA generators
  gen_grounded.py          builds the context-grounded + refusal examples
train/
  qwen3_8b_qlora.yaml      LLaMA-Factory config, sized from the real data
  dataset_info.json        registers train / val / test
  *.jsonl                  copies, so the folder is self-contained
notebook/
  insurance_llm_colab_kaggle.ipynb   end-to-end on Colab or Kaggle
  make_notebook.py                   regenerates it
local/
  README_LOCAL.md          running it on a Mac -- start here
  check_env.sh             what your machine can do, and which path to take
  setup.sh                 venv + dependencies
  merge_adapter.py         fold the LoRA into the base weights
  make_gguf.sh             convert + quantize for llama.cpp/Ollama
  install_ollama_model.sh  Modelfile matching the training template
  merge_on_kaggle.py       low-memory fallback: merge off-device
  app.py                   Streamlit RAG UI (OpenAI-compatible endpoint)
AGENT_BRIEF.md             the authoring standard the dataset was built to
```

## Quick start

```bash
python src/normalize.py          # 375 -> 374 clean chunks
python src/build_index.py        # build the index
python src/eval_retrieval.py     # sanity-check retrieval
python src/ask.py "what does coverage symbol 7 mean"

python src/gen_grounded.py       # build the context-grounded examples
python src/build_dataset.py      # merge, dedupe, three-way split
python src/verify.py data/test_with_meta.jsonl
```

To train: copy `train/` into your LLaMA-Factory directory and run
`llamafactory-cli train train/qwen3_8b_qlora.yaml`.

### Running on Colab or Kaggle

`notebook/insurance_llm_colab_kaggle.ipynb` runs the whole thing — RAG,
training, evaluation — on a free GPU. Upload the notebook, then upload this
tarball when section 3 asks for it.

It detects the platform and GPU and adapts: **T4 and P100 have no bfloat16**,
so it falls back to fp16 with a lower learning rate (fp16 loss scaling can
diverge on a set this small). Batch size scales with VRAM while holding the
effective batch at 16.

Three things in there are worth knowing about even if you train elsewhere:

- **Qwen3's chat template can inject `<think>` blocks.** Your data has no
  reasoning traces, so that would teach the model to emit empty thinking
  tags. The notebook checks for it.
- **Loss masking is verified, not assumed.** `completion_only_loss=True` is
  a flag, and a flag silently ignored after a library upgrade trains on your
  questions with no error and no symptom. The notebook decodes a real batch
  and prints which tokens carry gradient.
- **A 5-step smoke test runs before the full job**, so an OOM or an API
  break costs seconds rather than an hour.

**Low-VRAM handling.** The grounded examples are long. On a 16GB card at
`MAX_LEN=2048` roughly 37% of the training set would exceed the limit, and
the notebook drops rather than truncates over-length examples — truncation
cuts the tail of the sequence, which is the answer. So section 7b detects a
small GPU and regenerates the grounded set with 2–3 chunk contexts instead,
keeping ~93% of the data at the same sequence budget. You trade some
long-context robustness for most of your examples. On an L4 or A100 the cell
does nothing.

On a T4, expect roughly 2–4 hours for 3 epochs on the full 3,000-example set
— substantially longer than the plain-only set, because the grounded
examples are an order of magnitude longer. On Kaggle you must enable both
the GPU *and* internet in the Settings panel — without internet the model
download and the dense encoder both fail.

Unlike the rest of this kit, the notebook could not be executed before
delivery: there is no GPU or model-hub access in the environment it was
written in. Library versions are pinned and the risky steps are
self-checking, but treat the first run as a shakedown.

## The dataset

**3,007 examples** in a three-way split, across three formats.

### The split

| Split | Count | Share | Job |
|---|---|---|---|
| `train` | 2,414 | 80.3% | Fits the adapter |
| `val` | 295 | 9.8% | Watched during training; pick a checkpoint by it |
| `test` | 298 | 9.9% | Scored once, at the end |

Three rather than two on purpose. Collapsing val and test is the usual
shortcut and it inflates the number you report: a checkpoint chosen on a set
has been fitted to it, however indirectly, so scoring on that same set stops
being an estimate of unseen performance. `test` is not touched anywhere in
the notebook until the final evaluation.

Groups move whole, so exact fractions are not achievable. The allocator
places the largest group first and sends each to whichever split is furthest
below its target share — filling quotas in turn instead would overshoot
badly whenever a late group is large.

### The formats

| Format | Count | What it teaches |
|---|---|---|
| `plain` | 1,082 | Answer from domain knowledge, no sources in the prompt |
| `grounded` | 1,247 | Use the retrieved sources, cite them, refuse when absent |
| `grounded_variant` | 678 | Same question, different context size and gold position |

### Why the grounded format exists

The plain pairs train the model to answer from memory. In production it is
served with retrieved chunks in the prompt. That mismatch is the quiet kind
— the model is fluent either way, but it was never taught to prefer the
sources in front of it over what it half-remembers, and never taught to say
"the sources do not cover this".

Grounded examples use the **exact prompt format `ask.build_prompt` produces
at inference**, so training and serving agree token for token. Three details
that matter:

- **Gold position is randomised.** If the answer always sat in source `[1]`
  the model would learn position rather than content. Distribution across
  positions 1–5: 585 / 633 / 413 / 243 / 39.
- **Distractors are real retrieval results**, not random chunks — what BM25
  actually returns for that question, so they are topically adjacent and
  genuinely confusable.
- **165 refusal examples** where the answer is verifiably absent. These are
  harder to build correctly than they look: simply dropping the gold chunk
  does *not* work, because the neighbours of a commercial-auto chunk are
  other commercial-auto chunks that usually answer the question fine.
  Training on those teaches refusal when the answer is in plain sight. So
  refusals come from 55 out-of-scope questions (ocean marine, aviation, crop,
  captives — each verified to occur zero times in the corpus) and 110
  cross-line mismatches, every one passed through a lexical-overlap guard
  that drops it if the context might answer after all.

`grounded_variant` is **augmentation, not new knowledge** — the same question
rendered with a different context. It is included because position
robustness is a real RAG failure mode ("lost in the middle"), but it does
re-weight the questions it covers. Build without it via
`GROUNDED_VARIANTS=0 python src/gen_grounded.py`.

### Verification

| Check | Result |
|---|---|
| Figures traceable to source chunk | 1,081/1,082 plain, 1,767/1,768 grounded |
| Answerable records missing a citation | 0 |
| Citations pointing past the last source | 0 |
| Refusals that wrongly cite a source | 0 |
| Source chunks shared between any two splits | 0 |
| Questions shared between any two splits | 0 |

The figure flags are all the same `$9.500` typo in the Property deck; the
test split is 100% clean.

Chunk-level and question-level leakage are both checked, because they fail
differently: a shared chunk means the model saw the same source material, a
shared question means it saw the same item. `build_dataset.py` prints the
chunk check every run.

### Variants

- Plain QA only (1,082 examples): `python src/build_dataset.py --no-grounded`
- Without position augmentation: `GROUNDED_VARIANTS=0 python src/gen_grounded.py`
- Shorter contexts for a 16GB GPU: `GROUNDED_K=2,2,3 python src/gen_grounded.py`
- Different split sizes: `--val-frac 0.15 --test-frac 0.1`

### Distribution

| Line of business | train / val / test | | Question type | total |
|---|---|---|---|---|
| Workers Compensation | 583 / 74 / 72 | | workflow | 659 |
| General Liability | 348 / 44 / 46 | | definition | 532 |
| Commercial Auto | 254 / 31 / 31 | | scenario | 471 |
| Professional Liability | 182 / 22 / 23 | | compare | 336 |
| Commercial Property | 151 / 17 / 17 | | numeric | 336 |
| Umbrella & Excess | 122 / 14 / 19 | | form | 252 |
| EPLI | 119 / 13 / 16 | | refusal | 165 |
| Surety Bonds | 112 / 14 / 14 | | endorsement | 152 |
| Homeowners | 112 / 15 / 13 | | exclusion | 98 |
| Cyber | 114 / 14 / 10 | | | |
| D&O | 110 / 11 / 14 | | | |
| Personal Auto | 86 / 12 / 11 | | | |
| Crime | 77 / 8 / 7 | | | |
| Out of scope | 44 / 6 / 5 | | | |

Every split carries all three formats in roughly the same proportion, so the
val and test numbers are not dominated by one kind of example.

Plain examples run ~170 tokens; grounded ones ~2,150 median and ~3,050 at
the longest. That mixed length is deliberate, and it is what makes sequence
length rather than batch size the binding constraint when training.

### Why the split is grouped rather than random

A random 90/10 split would leak. Several pairs derive from the same source
chunk, so a paraphrase of an eval question can sit in train, and the eval
score measures memorisation of the test set rather than generalisation. The
split groups by connected components of co-cited chunks and stratifies by
line of business, so **0 chunks appear on both sides**. `build_dataset.py`
prints that number every run — if it is ever non-zero, the eval is invalid.

### What was deliberately excluded

Per your instruction, pairs that turn on volatile figures were not written.
The decks are full of state- and year-specific numbers that a model would
otherwise assert flatly and confidently long after they expire:

- state payroll minimums/maximums for included owners (Illinois 2022
  $67,170 / $270,000)
- dated statutory penalties ($10,000 per day)
- 2022 cyber breach-cost statistics ($4.35M average, the Equifax $700M
  settlement, "$10.5 trillion by 2025")
- the uncited "studies have shown late reporting increases payouts by 30%"
- state-variable notice periods from the NAIC consumer guides

These are served from retrieval instead, where correcting them means
swapping a document rather than retraining. Structural figures that do not
drift were kept: the ERISA 10% rule, 80%/90% co-insurance, coverage symbol
numbers, NCCI class codes, the four monopolistic states, bond percentages of
contract value, and the time-based BI deductibles.

## Retrieval

Hybrid: BM25 fused with an optional dense encoder via Reciprocal Rank Fusion.

**BM25 is not the junior partner here.** Insurance queries are dense with
exact tokens — `Symbol 7`, `ACORD 27`, `class code 8810`, `CMIS`. Lexical
search handles those natively; embeddings blur them into neighbours. The
dense half earns its keep on paraphrases ("my employee crashed his own car on
a work errand" → Non-Owned Auto). RRF fuses by rank position rather than
score, so BM25's unbounded scores never need calibrating against cosine
similarity.

**The dense half is optional by design.** If `sentence-transformers` and the
weights are available it switches on automatically; if not, the system runs
BM25-only and says so. It was built in a sandbox with no model-hub access,
which is why that path is tested. On your machine `build_index.py` will pick
up `BAAI/bge-small-en-v1.5` with no change.

Baseline, BM25-only, on 20 probes spanning exact-token recall, paraphrase,
numeric rules and multi-step workflows:

| k | recall |
|---|--------|
| 1 | 90.0% |
| 3 | 100.0% |
| 5 | 100.0% |
| 10 | 100.0% |

Read this as "the index is not broken", not as a production benchmark. The
probes were authored alongside the retriever, which biases the result. A real
evaluation needs queries written by agents who have not seen the corpus —
that is the single highest-value thing you could add next.

## Defects found in the source material

These are in your training decks, not introduced by this pipeline. Every one
was found by reading the chunks to write QA from them. They are worth an SME
pass, because material that trains people is also training a model.

**Factual / substantive**

- **GL Part 1 deck repeatedly says "workers compensation" where it means
  General Liability** (c0130 and its Section 3 intro) — copy-paste from the
  WC deck.
- **Primary and Non-Contributory described as "an endorsement added to a
  General Liability policy"** inside the Commercial Auto endorsement section
  (c0020).
- **Split limits misdescribed** (c0003): the $300,000 per-accident figure is
  labelled as covering "damage to the other vehicle, property, or other
  costs", conflating the per-accident bodily injury limit with property
  damage.
- **Crime deck carries EPLI rationale** (c0050): says crime revenue is
  collected "to show the business has formal written employment policies in
  place" — that is an EPLI justification.
- **EPLI package limits stated as "$5,000 to $25,000"** (c0091), identical to
  the deductible range in the next paragraph. $5,000 is implausible as a
  liability limit; limits and retentions appear to have been confused.
- **ACORD 130 listed in a GL submission checklist** (c0112) — 130 is the
  workers compensation application. c0105 correctly names 126 for GL.
- **GL quiz slides have no answer key** (c0150–c0154), and Q17 offers NCCI as
  an option for who sets GL class code rates, which is the WC bureau.
- **Contradictory loss-run requirements**: 5 years for EPLI (c0101) vs 3–5
  years for GL (c0106, c0121).
- **Contradictory "most common" symbol**: c0016 calls Symbol 2 "a more common
  Symbol", c0017 calls Symbol 7 "the most common used Symbol".
- **Umbrella forms**: c0263/c0264 say umbrella/excess are "almost always"
  occurrence-based, then that a follow-form umbrella over a claims-made GL is
  itself claims-made.
- **"Injury Report Form 45"** (c0293) appears to be an agency-internal form
  with no issuer given — a model will over-generalise it as an industry form.

**Arithmetic / internal inconsistency**

- WC Final Audit worked example gives the additional premium as both $1,001
  and $1,011 (c0315–c0318).
- c0314: `$270,000 - $300,000 = ($30,000)` — written backwards from the rule
  stated one sentence earlier.
- c0365: "Total Estimated Premium = $20,800" then refers to quotes "higher
  than $20,880"; the step-3 formula is also garbled and yields a sign-
  inverted percent change.
- c0118: `$12,000,000 = $6,800,000 = $5,200,000` — equals signs for minus.
- c0338 vs c0346–c0348: the experience mod is called ERM in one place and EMR
  in another.
- c0319: numbered list skips from 3 to 5.
- c0338: "Steps for locating class codes" — step 3 repeats the resource list
  instead of giving a step.

**Typos affecting figures** (these matter, because they can train wrong
numbers): `$1,0000,000` (c0049, c0091), `$10,000,0000` (c0265), `$9.500`
(c0227).

**Staleness** — worked examples anchored to 2018–2023 dates throughout the PL,
GL and WC decks; the NAIC guides are branded 2022 but carry 1993/2006/2011
copyright lines; c0312/c0313 instruct staff to "google" state payroll
minimums, which is precisely the figure that goes stale annually.

**Structural** — c0041 is a verbatim duplicate slide; c0068/c0069 cut off
mid-sentence across a chunk boundary ("if you receive 3 declinations from
your standard/direct carriers…"); c0061 reuses a first-party heading over
third-party content; c0370 ends Part Two with Part One's "we look forward to
having you join in Part 2" wrap-up.

## Two corrections to the original plan

**Continued pretraining on ~150K tokens will not move the needle.** CPT
generally needs corpora orders of magnitude larger before it shifts
representations. Instruction tuning alone is the better use of this data.

**2,000–5,000 pairs from 374 chunks would have been 5–13 per chunk.** Past
roughly 3–4 you generate paraphrases of paraphrases, which teaches style
rather than facts and inflates eval scores through near-duplicate leakage.
1,082 well-deduped pairs is the more honest target, and the grouped split
makes the eval number mean something.

## Recommendation: RAG primary, fine-tune secondary

Fine-tuning teaches format, vocabulary and the shape of a good answer.
Retrieval supplies exact figures. This corpus is mostly reference material —
declarations walkthroughs, rate tables, step-by-step account-management
workflows — so retrieval should carry the accuracy load and the fine-tune
should carry tone and domain fluency.

The defect list above is the strongest argument for that split. Your decks
contain wrong form numbers, confused limits, and arithmetic errors. In a RAG
system, fixing one is editing a slide and re-running `build_index.py`. In a
fine-tuned model, it is a retraining run — and in the meantime the model
states the error confidently, with no citation a reviewer could check it
against.

## Suggested next steps

1. **SME pass on the defect list**, particularly the ACORD 130/126 conflict
   and the EPLI limits/deductibles confusion — those would teach an agent
   something wrong.
2. **An independent eval set**: 100–200 questions written by agency staff who
   have not seen the corpus. Everything here was authored from the chunks, so
   it cannot measure generalisation.
3. **Train, then compare three configurations** on that independent set: base
   Qwen3-8B + RAG, fine-tuned + RAG, and fine-tuned alone. The comparison
   that matters is exact-figure accuracy, not fluency.
