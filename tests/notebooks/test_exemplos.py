"""Scripts e notebooks dos exemplos executam sem erro e estão sincronizados."""

import os
import subprocess
import sys
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[2]
SCRIPTS = sorted((RAIZ / "python" / "capitulos").glob("cap*/exemplo.py"))
IDS = [p.parent.name for p in SCRIPTS]


def test_ha_22_exemplos():
    assert len(SCRIPTS) == 22


@pytest.mark.parametrize("script", SCRIPTS, ids=IDS)
def test_script_executa(script):
    env = {**os.environ, "MPLBACKEND": "Agg"}
    r = subprocess.run(
        [sys.executable, str(script)],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        env=env,
        timeout=600,
    )
    assert r.returncode == 0, r.stderr
    assert "Interpretação" in r.stdout


def test_notebooks_e_readmes_sincronizados():
    r = subprocess.run(
        [sys.executable, str(RAIZ / "scripts" / "gerar_exemplos.py"), "--check"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        timeout=1200,
    )
    assert r.returncode == 0, r.stdout + r.stderr


@pytest.mark.lento
@pytest.mark.parametrize("script", SCRIPTS, ids=IDS)
def test_notebook_executa(script):
    nb = nbformat.read(script.with_suffix(".ipynb"), as_version=4)
    NotebookClient(
        nb,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(script.parent)}},
    ).execute()
    saidas = "".join(
        o.get("text", "") for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", [])
    )
    assert "Interpretação" in saidas
