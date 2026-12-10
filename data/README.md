# Data

Committed (small, they define the study):
- `wave_energy_family_ids.csv`: the 9,170 DOCDB family IDs of the final sector list (one column, `docdb_family_id`).
- `PATSTAT_500_label_datav4.csv`: gold standard for applicant-name harmonisation in Step 2 (3,192 names in 481 company groups; columns `comp`, `Group`).

Not committed (bulk, see `.gitignore`):
- `wave_energy_families_final.csv`: the 9,170 families with titles, abstracts and classification columns (about 33 MB). Put it in this folder before running Step 2. The notebooks read the columns `docdb_family_id`, `family_year`, `appln_auth` and `in_wave_energy`. It is the output of Step 1; every family in it is also in `wave_energy_family_ids.csv`.

PATSTAT itself is read through the EPO TIP client, so no PATSTAT extract is stored here: the queries are in the notebooks.
