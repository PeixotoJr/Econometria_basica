r"""Compila as aulas e os decks Beamer e acusa conteúdo que excede o slide.

O template UNIFOR referencia seus arquivos como ``libs/...`` relativo ao ``.tex``.
Para não alterar o template, cada documento é compilado numa pasta temporária
``build/beamer/<nome>/`` que contém um link ``libs -> slides/libs``.

Sequência: pdflatex -> biber -> pdflatex -> pdflatex.

Uso:
    python scripts/compilar_beamer.py              # tudo
    python scripts/compilar_beamer.py cap03 deck   # filtra pelo nome
    python scripts/compilar_beamer.py --sem-copiar # não copia o PDF de volta

Sai com código 1 se houver erro de compilação ou ``Overfull \vbox`` acima da
tolerância (conteúdo cortado no slide).
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
LIBS = RAIZ / "slides" / "libs"
BUILD = RAIZ / "build" / "beamer"
TOL_VBOX_PT = 1.0  # tolerância para Overfull \vbox (pt)
# O fundo do template gera um Overfull \hbox fixo de 134,657 pt em todo slide.
HBOX_TEMPLATE = "134.65"


def documentos() -> list[Path]:
    """Lista os .tex compiláveis: aulas por capítulo e decks."""
    aulas = sorted(RAIZ.glob("aulas/*/*/slides/cap*_aula.tex"))
    decks = sorted(RAIZ.glob("slides/deck-*/*.tex"))
    return aulas + decks


def executar(cmd: list[str], pasta: Path) -> int:
    r = subprocess.run(cmd, cwd=pasta, capture_output=True, text=True, errors="ignore")
    return r.returncode


def compilar(tex: Path, copiar: bool = True) -> dict:
    """Compila um documento e devolve um relatório."""
    pasta = BUILD / tex.stem
    if pasta.exists():
        shutil.rmtree(pasta)
    pasta.mkdir(parents=True)
    (pasta / "libs").symlink_to(LIBS, target_is_directory=True)
    shutil.copy(tex, pasta / tex.name)
    shutil.copy(LIBS / "referencias_econometria.bib", pasta)
    (pasta / "lib.bib").write_text("", encoding="utf-8")  # \bibliography{lib} do template

    latex = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name]
    codigos = [executar(latex, pasta), executar(["biber", tex.stem], pasta)]
    codigos += [executar(latex, pasta), executar(latex, pasta)]

    log = (pasta / f"{tex.stem}.log").read_text(encoding="utf-8", errors="ignore")
    erros = re.findall(r"^! .*", log, re.M)
    vbox = [float(v) for v in re.findall(r"Overfull \\vbox \(([\d.]+)pt too high\)", log)]
    hbox = [
        v
        for v in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)
        if not v.startswith(HBOX_TEMPLATE)
    ]
    pdf = pasta / f"{tex.stem}.pdf"
    paginas = 0
    if pdf.exists():
        m = re.search(r"Output written on .*?\((\d+) pages?", log)
        paginas = int(m.group(1)) if m else 0
        if copiar:
            shutil.copy(pdf, tex.with_suffix(".pdf"))
    ok = pdf.exists() and not erros and codigos[0] == 0 and codigos[2] == 0
    return {
        "doc": tex.relative_to(RAIZ).as_posix(),
        "ok": ok and all(v <= TOL_VBOX_PT for v in vbox),
        "paginas": paginas,
        "erros": erros,
        "vbox": vbox,
        "hbox": [float(v) for v in hbox],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("filtros", nargs="*", help="trechos do nome do arquivo")
    ap.add_argument("--sem-copiar", action="store_true")
    args = ap.parse_args()
    if not shutil.which("pdflatex") or not shutil.which("biber"):
        print("ERRO: pdflatex e biber são necessários.")
        return 1
    docs = [
        d for d in documentos() if not args.filtros or any(f in d.as_posix() for f in args.filtros)
    ]
    falhas = 0
    for d in docs:
        r = compilar(d, copiar=not args.sem_copiar)
        status = "OK  " if r["ok"] else "FALHA"
        extra = ""
        if r["vbox"]:
            extra += f" vbox(max {max(r['vbox']):.2f}pt)"
        if r["hbox"]:
            extra += f" hbox(max {max(r['hbox']):.2f}pt)"
        print(f"{status} {r['doc']}: {r['paginas']} páginas{extra}")
        for e in r["erros"][:3]:
            print(f"      {e}")
        falhas += not r["ok"]
    print(f"{len(docs) - falhas}/{len(docs)} documentos compilados sem problemas.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
