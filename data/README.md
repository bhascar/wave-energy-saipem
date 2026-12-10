# Data

All files here are small and committed; together they let the notebooks run from a clone.

- `wave_energy_families_final.csv`: the final sector list, **9,170 DOCDB families**, with the four columns the notebooks read: `docdb_family_id`, `family_year`, `appln_auth`, `in_wave_energy`. This is a slim copy of the Step 1 output; the full file (titles, abstracts, classification columns, about 33 MB) is not committed. If you keep a copy here, name it `*_full.csv` so git ignores it.
- `wave_energy_family_ids.csv`: the same family IDs on their own (one column).
- `PATSTAT_500_label_datav4.csv`: gold standard for applicant-name harmonisation in Step 2 (3,192 names in 481 company groups; columns `comp`, `Group`).

PATSTAT itself is read through the EPO TIP client, so no PATSTAT extract is stored here: the queries are in the notebooks.
