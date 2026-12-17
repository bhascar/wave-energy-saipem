# Outputs

Each notebook writes its tables and figures into its own folder. They are re-created by running the notebooks; commit the final run only.

| Folder | Files | Written by | Status |
|---|---|---|---|
| `step1/` | `q1_*.png`, `q2_*.png`, `q4_*.png` (sector size, technologies, countries) | Step 1 | final |
| `step2/` | `applicant_links.csv` (one row per family and applicant: harmonised name, type, country, year, start-up and international flags), `players_to_score.csv`, concentration and entry/exit tables, figures, `step2_summary_for_report.json` | Step 2 | final |
| `step3/` | `present_scores.csv`, `excluded_firms_diagnostic.csv`, robustness tables, `present_score_breakdown.png` | Step 3 | final |
| `step4/` | `future_scores.csv`, `top_newest_families.csv`, `model_comparison.csv`, `backtest.csv`, SHAP and evaluation figures | Step 4 | run the notebook |
| `step5/` | `quadrant.csv`, `shortlist.csv`, `quadrant_sensitivity.csv`, `quadrant.png` | Step 5 | run the notebook |
| `step6/` | `candidate_profiles.csv`, `vrio_evidence.csv`, `risks.csv`, `segments.csv`, `saipem_domains.csv`, figures | Step 6 | run the notebook |
