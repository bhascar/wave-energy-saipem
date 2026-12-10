# Data

All files here are committed; together they let the notebooks run from a clone.

- `wave_energy_families_final.csv`: the final sector list, the output of Step 1: **9,170 DOCDB families** (about 33 MB) with titles, abstracts, classification columns and similarity scores. The notebooks read only `docdb_family_id`, `family_year`, `appln_auth` and `in_wave_energy`.
- `wave_energy_family_ids.csv`: the same family IDs on their own (one column).
- `PATSTAT_500_label_datav4.csv`: gold standard for applicant-name harmonisation in Step 2 (3,192 names in 481 company groups; columns `comp`, `Group`).

PATSTAT itself is read through the EPO TIP client, so no PATSTAT extract is stored here: the queries are in the notebooks.
