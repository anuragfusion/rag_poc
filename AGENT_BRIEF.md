# Brief: authoring grounded insurance QA pairs

You are writing supervised fine-tuning data for an insurance-domain LLM, from
a corpus of real agency training decks. Your output becomes model weights, so
a wrong figure here is permanent and invisible later. Accuracy beats volume.

## Your job

You are assigned a range of chunk ids. For each chunk, write **2 to 4** QA
pairs grounded strictly in that chunk's text. A 25-chunk batch should yield
roughly **60–80 pairs**. Do not pad to hit a number: a thin chunk (a section
header, a slide of bullet fragments) may deserve only one pair or none.

## Reading your chunks

```bash
cd /home/claude/work/src
python show_chunks.py <START_ID> <END_ID>
```

## The rules that matter

**1. Ground every claim.** Every fact in an answer must be present in the
chunk you cite. Do not add industry knowledge from your own training, even if
you are confident it is correct and even if it would improve the answer. If
the chunk says a policy "can be" written a certain way, do not upgrade that
to "is always".

**2. Exclude volatile figures.** Do NOT write pairs whose answer depends on a
figure that changes by state or by year. Specifically skip:

- state payroll minimums/maximums for included owners (e.g. the Illinois 2022
  $67,170 / $270,000 figures)
- dated statutory penalties (e.g. "$10,000 per day")
- any rate, premium or dollar threshold tied to a named year
- uncited statistical claims ("studies have shown that ... 30% or more")

These are served from retrieval instead, where they can be corrected by
swapping a document. If a chunk is *mostly* such figures, write fewer pairs
covering its stable structural content and skip the rest.

**KEEP** figures that are structural and stable: the ERISA 10% rule, 80%/90%
co-insurance thresholds, coverage symbol numbers, NCCI class code numbers,
the four monopolistic states, bond percentages of contract value, split-limit
notation, typical limit structures, time-based BI deductibles (24/48/72 hr).
Worked examples with invented dollar amounts ("a building valued at
$1,000,000...") are fine — they teach the mechanic, not a current rate.

**3. Vary the question shape.** Across your batch, aim for a spread of these
`qtype` values (use the exact strings):

| qtype | asks |
|---|---|
| `definition` | what is X |
| `compare` | X vs Y, when to use which |
| `numeric` | a limit, percentage, code, threshold or deadline |
| `scenario` | a described situation → which coverage responds, and why |
| `workflow` | how an agent actually performs the task, in order |
| `endorsement` | what a named endorsement does |
| `exclusion` | what is specifically not covered |
| `form` | ACORD forms, declarations pages, required documents |

Write questions the way an agency employee would actually type them. Mix
precise terminology ("what triggers coverage under a CMIS form") with the
plain-language version ("my employee crashed his own car on a work errand,
are we covered"). Both must be answerable from the chunk.

**4. Answer style.** Lead with the direct answer, then the detail that
matters. 2–6 sentences, prose, no bullet lists, no preamble like "Great
question". Define an acronym on first use. Where the chunk gives a worked
example, carry it through — the worked examples are the most valuable
training signal in this corpus.

**5. No near-duplicates.** Two pairs from the same chunk must ask genuinely
different things, not the same thing reworded. If you cannot think of a
second distinct question, write one pair and move on.

## Output

Write a Python file at `/home/claude/work/src/gen_wave<NN>.py` following
exactly this shape, then run it:

```python
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "<NN>"
R = []
add = R.append

add(make(
    "What does an 80% co-insurance clause next to Building coverage require?",
    "It requires the client to carry a building limit equal to at least 80% of "
    "the building's replacement cost value at the time of loss. For a building "
    "valued at $1,000,000 in full replacement cost, 80% is $800,000, so the "
    "insured must carry at least an $800,000 building limit to be properly "
    "insured.",
    ["c0229"], "Commercial Property", "numeric"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")
```

`make(question, answer, chunk_ids, lob, qtype)`. Use the exact `lob` string
shown in the chunk header. `chunk_ids` is a list — usually one id, but use
two when an answer genuinely draws on a pair of adjacent chunks.

Run it with `python gen_wave<NN>.py` from `/home/claude/work/src`. It
validates each record and prints anything it skipped. **Fix whatever it
skips, then re-run** — note that re-running appends, so delete the output
file before a re-run:
`rm -f /home/claude/work/data/waves/wave_<NN>.jsonl`

## Before you finish

Run the figure verifier on your output:

```bash
cd /home/claude/work/src
python verify.py ../data/waves/wave_<NN>.jsonl
```

It checks every number in your answers against the chunks you cited. Aim for
**100% clean**. If something is flagged, either fix the answer or confirm the
figure really is in the source (the checker is strict about formatting, so a
derived value like a computed multiplier may flag legitimately — if so, say
so in your report).

## Report back

One short paragraph: how many pairs you wrote, how many chunks you skipped
and why, your verifier result, and anything you noticed in the source
material that looks wrong, internally contradictory, or stale.
