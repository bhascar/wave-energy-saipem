"""Checks that run locally, without PATSTAT: the notebooks are valid, their code compiles,
the settings named in config/pipeline.yaml exist, and the data files are what the notebooks expect."""
import json
import re
from pathlib import Path

import nbformat
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
CONFIG = (ROOT / "config" / "pipeline.yaml").read_text()
NOTEBOOKS = sorted((ROOT / "notebooks").glob("step*.ipynb"))


def code_of(path):
    nb = json.loads(path.read_text())
    return [("".join(c["source"])) for c in nb["cells"] if c["cell_type"] == "code"]


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_is_valid_and_has_no_saved_outputs(path):
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    assert all(not c.outputs for c in nb.cells if c.cell_type == "code"), "clear outputs before committing"


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_code_compiles(path):
    for i, src in enumerate(code_of(path)):
        # drop IPython magics, which are not plain Python
        clean = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith(("%", "!")))
        compile(clean, f"{path.name}:cell{i}", "exec")


def test_config_names_exist_in_notebooks():
    step = None
    for line in CONFIG.splitlines():
        m = re.match(r"  (step\d):", line)
        if m:
            step = m.group(1)
        m = re.search(r"config_names: \[(.*)\]", line)
        if m:
            nb = next(p for p in NOTEBOOKS if p.name.startswith(step))
            text = "\n".join(code_of(nb))
            for name in [n.strip() for n in m.group(1).split(",")]:
                assert re.search(rf"^{name}\s*=", text, re.M), f"{name} not set in {nb.name}"


def test_sector_ids_and_gold_standard():
    ids = pd.read_csv(ROOT / "data" / "wave_energy_family_ids.csv")
    assert ids.docdb_family_id.is_unique and len(ids) == 9170
    gold = pd.read_csv(ROOT / "data" / "PATSTAT_500_label_datav4.csv")
    assert {"Group", "comp"} <= set(gold.columns) and gold.comp.notna().all()


def test_sector_file_matches_id_list():
    sector = pd.read_csv(ROOT / "data" / "wave_energy_families_final.csv")
    ids = pd.read_csv(ROOT / "data" / "wave_energy_family_ids.csv")
    assert {"docdb_family_id", "family_year", "appln_auth", "in_wave_energy"} <= set(sector.columns)
    assert set(sector.docdb_family_id) == set(ids.docdb_family_id) and sector.in_wave_energy.all()
    assert sector.family_year.between(2000, 2022).all()
