# Wave energy for Saipem: patent landscape, firm scores, Magic Quadrant and recommendation

Innovation Management for Data Science · Politecnico di Torino · A.Y. 2026/27 · **Team 21** · sector: **wave energy** · client: **Saipem**

> Team: Ghiabi Sina (339390), Daher Sarah (366292), Signorini Enrico (362974, spokesperson), Pathi Bhaskar (362227), Vadalà Chiara (361604; _confirm_)
> Submission: tag `v1.0-submission`, commit `_add hash after tagging_`

## What this repository contains

The pipeline of the Project Work, as notebooks to run in order inside EPO TIP (PATSTAT). Each step reads the files of the one before.

| Step | Notebook | Question | Writes |
|---|---|---|---|
| 1 | (sector definition: `data/`, write-ups in `docs/step1_*.md`, figures in `outputs/step1/`) | What is the sector and how big is it? | `data/wave_energy_families_final.csv` (9,170 families) |
| 2 | `notebooks/step2_competitive_landscape.ipynb` | Who files in the sector? Names harmonised against a gold standard; entity types, concentration, entry and exit, subfields | `outputs/step2/applicant_links.csv`, `players_to_score.csv` |
| 3 | `notebooks/step3_present_score.ipynb` | How strong is each firm today? Volume, influence, success, globalization; robustness | `outputs/step3/present_scores.csv` |
| 4 | `notebooks/step4_future_score.ipynb` | How strong will it be tomorrow? Family-level model, SHAP, firm aggregation, rule-based score, backtest | `outputs/step4/future_scores.csv`, `future_robustness.csv` |
| 5 | `notebooks/step5_magic_quadrant.ipynb` | Leader, Challenger, Visionary or Niche player, reliability checks, size rule, shortlist | `outputs/step5/quadrant.csv`, `shortlist.csv` |
| 6 | `notebooks/step6_recommendation.ipynb` | Which firm fits Saipem's gap, why it holds an advantage (VRIO), which move and which risks | `outputs/step6/shortlist_comparison.csv`, `vrio_evidence.csv`, `risks_and_mitigations.csv`, `deal_modes_matrix.csv` |

`docs/` holds the technical write-ups of Steps 1 to 6 and the recommendation brief (`step6_recommendation_brief.md`, v3).

**Status of the outputs.** `outputs/step2` to `outputs/step6` are the certified runs on PATSTAT, on the final 9,170-family list (see `outputs/README.md`). The Step 4-6 notebooks are the team's runs; our earlier rebuild of Steps 4-6 (tutorial design, inventor experience, risk table) is kept in `notebooks/archive_ours/` and was not run on PATSTAT.

## How to run

1. Open the repository in TIP. The sector list `data/wave_energy_families_final.csv` and the gold standard are already in `data/`; see `data/README.md`.
2. Run the notebooks in the order 2, 3, 4, 5, 6. Each one prints a summary at the end. Paths are relative to the repository root (the first cell of each notebook switches to it); `outputs/stepN/` is created if missing.
3. Re-run everything from Step 2 if the family list or the name harmonisation changes: the later steps depend on `applicant_links.csv`.
4. Step 5 reads only the score files and runs anywhere. Steps 4 and 6 need PATSTAT.

Local checks (no PATSTAT needed): `pip install -r requirements.txt && pytest`.

## Method in one paragraph

The unit is the DOCDB family; only patents of invention count (`ipr_type = 'PI'`, dummy records excluded). Applicant names are consolidated against the hand-built gold standard (`cleanco` plus a curated alias list) and entity types are fixed per applicant, so Steps 3 to 6 score the same entities as the landscape. The **present score** (ability to execute, y axis) combines volume, influence (5-year forward citations against field and cohort), success (office-adjusted grant rate) and globalization (offices per family, EP-validated states), aggregated by reciprocal-rank fusion and tested against other weights. The **future score** (completeness of vision, x axis) reads the newest families (priority 2020-2022) with two independent algorithms, a rule-based recipe and a model trained on older families to predict 3-year forward citations from ingredients known at publication (team and inventor experience, family size, backward citations, originality, new CPC pairs, text novelty); firms are read through their best families (top 3); both are tested with a backtest frozen at 2015. It is a ranking, not a probability. The **quadrant** splits the firms at the median of both scores, flags unreliable positions (thin evidence, imputed present score, bulk filing, disagreeing algorithms) and applies a size rule: a large Visionary is a partner, not a target. **Step 6** starts from the client's gap (AS-IS to TO-BE), measures value, rarity and imitability from patents, adds scope, size, experience, ambidexterity and strategic stance, the acquirer-target overlap, and the risks (patent life, key inventors, integration, price).

## Sources behind the design

Course tutorials 4 and 5 (present and future score); Han, Zhang, Yuan & Wang (2022), *PLOS ONE* 17(12): e0278523; Xu, Mariani, Lu, Napolitano, Pugliese & Zaccaria (2024), *Technological Forecasting & Social Change* 201: 123208; Liu, Shapira, Yue & Guan (2021), *PLOS ONE* 16(12): e0262050; Liston-Heyes & Pilkington (2004), *Science and Public Policy* 31(1): 15-25 (concentration measures); Ragot (2024), *World Patent Information* 79: 102321 (claim scope; not applicable without claim text); Clarivate, *Global Innovators Report* (2017) for the quadrilateral measure.

## Layout

```
config/pipeline.yaml     inputs, outputs and the settings that matter, per step
data/                    Step 1 sector list (9,170 families), ID list and gold standard
notebooks/               one notebook per step; the PATSTAT queries are in their marked cells
outputs/                 tables and figures written by the notebooks
docs/                    technical write-ups (Steps 1-3) and the Step 6 brief
tests/                   checks that run without PATSTAT
```

There is no `src/` yet: the logic lives in the notebooks, which keeps each step readable and runnable on TIP. Shared code will move to `src/` if the notebooks start to repeat it.

## Statements

The contribution statement and the generative-AI statement are submitted separately with the deck.
