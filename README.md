# Wave energy for Saipem: patent landscape, firm scores and Magic Quadrant

Innovation Management for Data Science · Politecnico di Torino · A.Y. 2026/27 · **Team 21** · sector: **wave energy** · client: **Saipem**

> Team members and student IDs: _add the names and IDs of all members here_ (Bhaskar Pathi, S362227, …)
> Submission: tag `v1.0-submission`, commit `_add hash after tagging_`

## What this repository contains

Steps 2 to 5 of the project, as notebooks to run in order inside EPO TIP (PATSTAT). Each step reads the files of the one before.

| Step | Notebook | Question | Writes |
|---|---|---|---|
| 2 | `notebooks/step2_competitive_landscape.ipynb` | Who files in the sector? Names harmonised against a gold standard; types, countries, entry and exit | `outputs/step2/applicant_links.csv` |
| 3 | `notebooks/step3_present_score.ipynb` | How strong is each top firm today? | `outputs/step3/present_scores.csv` |
| 4 | `notebooks/step4_future_score.ipynb` | How strong will it be tomorrow? Family-level model, firm aggregation, rule-based score, backtest | `outputs/step4/future_scores.csv` |
| 5 | `notebooks/step5_magic_quadrant.ipynb` | Leader, Challenger, Visionary or Niche player, with reliability checks and a shortlist | `outputs/step5/quadrant.csv`, `shortlist.csv` |

Step 1 (defining the sector) produced the list of **9,170 DOCDB families** in `data/`. Step 6 (client fit and recommendation) is added separately.

## How to run

1. Open the repository in TIP. The sector list `data/wave_energy_families_final.csv` and the gold standard are already in `data/`; see `data/README.md`.
2. Run the notebooks in the order 2, 3, 4, 5. Each one prints a summary at the end. Paths are relative to the repository root (the first cell of each notebook switches to it); `outputs/stepN/` is created if missing.
3. Re-run everything from Step 2 if the family list or the name harmonisation changes: the later steps depend on `applicant_links.csv`.

Local checks (no PATSTAT needed): `pip install -r requirements.txt && pytest`.

## Method in one paragraph

The unit is the DOCDB family; only patents of invention count. Applicant names are consolidated against the hand-built gold standard, so Steps 3 to 5 score the same entities as the landscape. The **present score** (ability to execute, y axis) combines four indicators measured in a scoring window: volume, influence (forward citations against the field and cohort), success (grant rate) and globalization (offices per family). The **future score** (completeness of vision, x axis) reads the newest families (priority 2020-2022) with two independent algorithms, a rule-based recipe and a model trained on older families to predict 3-year forward citations, and tests both with a backtest frozen at 2015. It is a ranking, not a probability. The **quadrant** splits the firms at the median of both scores and flags positions that are unreliable: thin evidence, a mostly imputed present score, a bulk-filing pattern, or disagreement between the two future algorithms.

## Layout

```
config/pipeline.yaml     inputs, outputs and the settings that matter, per step
data/                    sector list (slim, 9,170 families), ID list and gold standard; the full Step 1 file is not committed
notebooks/               one notebook per step; the PATSTAT queries are in their marked cells
outputs/                 tables and figures written by the notebooks
tests/                   checks that run without PATSTAT
```

There is no `src/` yet: the logic lives in the notebooks, which keeps each step readable and runnable on TIP. Shared code will move to `src/` if the notebooks start to repeat it.

## Statements

The contribution statement and the generative-AI statement are submitted separately with the deck.
