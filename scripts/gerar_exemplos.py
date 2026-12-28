"""Gera o notebook e o README de cada exemplo a partir de ``exemplo.py``.

O script de cada capítulo (``python/capitulos/capNN/exemplo.py``) é a fonte única:
ele usa células no formato *percent* (``# %%`` e ``# %% [markdown]``). Daqui saem:

- ``exemplo.ipynb``: as mesmas células, sem saídas (o CI executa o notebook);
- ``README.md``: a descrição do problema, como executar e a **saída esperada**,
  capturada executando o script.

Uso:
    python scripts/gerar_exemplos.py            # gera/atualiza
    python scripts/gerar_exemplos.py --check    # falha se algo estiver desatualizado
    python scripts/gerar_exemplos.py 03 05      # só alguns capítulos
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import subprocess
import sys
from pathlib import Path

import nbformat

RAIZ = Path(__file__).resolve().parents[1]
CAPS = RAIZ / "python" / "capitulos"
META = json.loads((RAIZ / "aulas" / "capitulos.json").read_text(encoding="utf-8"))


def celulas(fonte: str) -> list[tuple[str, str]]:
    """Divide o script em células ``(tipo, texto)``."""
    blocos: list[tuple[str, list[str]]] = []
    for linha in fonte.splitlines():
        if linha.startswith("# %%"):
            blocos.append(("markdown" if "[markdown]" in linha else "code", []))
        elif blocos:
            blocos[-1][1].append(linha)
    saida = []
    for tipo, linhas in blocos:
        if tipo == "markdown":
            linhas = [ln[2:] if ln.startswith("# ") else ln.lstrip("#") for ln in linhas]
        texto = "\n".join(linhas).strip("\n")
        if texto:
            saida.append((tipo, texto))
    return saida


def notebook(fonte: str) -> str:
    nb = nbformat.v4.new_notebook()
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    }
    for tipo, texto in celulas(fonte):
        nb.cells.append(
            nbformat.v4.new_markdown_cell(texto)
            if tipo == "markdown"
            else nbformat.v4.new_code_cell(texto)
        )
    for i, c in enumerate(nb.cells):  # ids estáveis para diffs limpos
        c["id"] = f"celula-{i:02d}"
    return nbformat.writes(nb) + "\n"


def executar(script: Path) -> str:
    env = {**os.environ, "PYTHONWARNINGS": "ignore", "MPLBACKEND": "Agg"}
    r = subprocess.run(
        [sys.executable, str(script)], cwd=RAIZ, capture_output=True, text=True, env=env
    )
    if r.returncode != 0:
        raise RuntimeError(f"{script.relative_to(RAIZ)} falhou:\n{r.stderr}")
    return r.stdout.strip("\n")


def readme(cap: str, fonte: str, saida: str) -> str:
    c = META["capitulos"][cap]
    parte = META["partes"][str(c["parte"])]["slug"]
    aula = f"../../../aulas/{parte}/{c['slug']}"
    md = celulas(fonte)[0][1]
    return "\n".join(
        [
            md,
            "",
            "## Como executar",
            "",
            "A partir da raiz do repositório, com o ambiente instalado (`pip install -r "
            "requirements.txt` e `pip install -e .`):",
            "",
            "```bash",
            f"python python/capitulos/cap{cap}/exemplo.py",
            "```",
            "",
            "O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função "
            "`resultados()` devolve os números usados nos slides; eles são conferidos por "
            "`tests/reprodutibilidade/`.",
            "",
            "## Saída esperada",
            "",
            "Obtida executando o script com as versões de `requirements.txt`:",
            "",
            "```text",
            saida,
            "```",
            "",
            "## Relação com a aula",
            "",
            f"- Capítulo: [{c['id']} — {c['titulo']}]({aula}/README.md)",
            f"- Slides: [cap{cap}_aula.pdf]({aula}/slides/cap{cap}_aula.pdf)",
            "- Livro: GUJARATI e PORTER (2011), Capítulo " + str(int(cap)) + ".",
            "",
            "---",
            "",
            "*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*",
            "",
        ]
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("caps", nargs="*")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    caps = args.caps or [f"{n:02d}" for n in range(1, 23)]
    difs = []
    for cap in caps:
        script = CAPS / f"cap{cap}" / "exemplo.py"
        fonte = script.read_text(encoding="utf-8")
        alvos = {
            script.with_suffix(".ipynb"): notebook(fonte),
            script.parent / "README.md": readme(cap, fonte, executar(script)),
        }
        for p, texto in alvos.items():
            atual = p.read_text(encoding="utf-8") if p.exists() else ""
            if atual != texto:
                difs.append(p)
                if args.check:  # mostra o que mudou (ajuda a diagnosticar no CI)
                    linhas = difflib.unified_diff(
                        atual.splitlines(), texto.splitlines(), str(p.name), "gerado", lineterm=""
                    )
                    print("\n".join(list(linhas)[:40]))
                if not args.check:
                    p.write_text(texto, encoding="utf-8")
    for p in difs:
        print(("desatualizado: " if args.check else "atualizado: ") + str(p.relative_to(RAIZ)))
    return 1 if (args.check and difs) else 0


if __name__ == "__main__":
    sys.exit(main())
