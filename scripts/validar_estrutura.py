"""Valida a estrutura do repositório, os metadados e os links dos Markdown.

Verificações:

1. diretórios e arquivos obrigatórios;
2. ``aulas/capitulos.json``: 22 capítulos, identificadores ECO-CH01..22 e campos;
3. todo link relativo em arquivos ``.md`` aponta para arquivo ou diretório existente,
   e âncoras internas (``#secao``) correspondem a um título do arquivo de destino;
4. nenhum caminho absoluto de máquina local em código Python;
5. em ``dados/livro/`` só as tabelas listadas no README da pasta.

Uso:
    python scripts/validar_estrutura.py

Sai com código 1 se houver qualquer problema.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parents[1]

OBRIGATORIOS = [
    "README.md",
    "LICENSE",
    "LICENSE-CONTEUDO.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "CITATION.cff",
    ".gitignore",
    "pyproject.toml",
    "requirements.txt",
    "docs/index.md",
    "docs/plano-de-ensino.md",
    "docs/objetivos-aprendizagem.md",
    "docs/metodologia.md",
    "docs/notacao.md",
    "docs/referencias.md",
    "docs/faq.md",
    "aulas/capitulos.json",
    "dados/README.md",
    "dados/livro/README.md",
    "python/econometria/__init__.py",
    "python/econometria/dados.py",
    "python/econometria/diagnostico.py",
    "python/econometria/graficos.py",
    "slides/libs/unifor_format.cls",
    "slides/libs/preamble.tex",
    "slides/libs/code_style.tex",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "laboratorios/index.html",
    "laboratorios/js/econ.js",
    "laboratorios/js/grafico.js",
    "laboratorios/js/ui.js",
    "laboratorios/css/lab.css",
    "site/css/portal.css",
    "site/js/portal.js",
    "scripts/gerar_site.py",
    "scripts/validar_site.py",
    "package.json",
    "docs/automacao.md",
    ".github/workflows/test-python.yml",
    ".github/workflows/build-beamer.yml",
    ".github/workflows/test-laboratorios.yml",
    ".github/workflows/deploy-pages.yml",
    "slides/libs/referencias_econometria.bib",
    "slides/deck-completo/econometria_gujarati_caps01a22.tex",
    "slides/deck-sintese/econometria_gujarati_caps01a22_1slide.tex",
    "tests/reprodutibilidade/valores_slides.json",
    "templates/beamer/aula_modelo.tex",
]
DIRETORIOS = [
    "aulas",
    "slides/deck-completo",
    "slides/deck-sintese",
    "slides/libs",
    "python/econometria",
    "python/capitulos",
    "python/notebooks",
    "dados/didaticos",
    "dados/livro",
    "dados/publicos",
    "laboratorios/modulos",
    "exercicios/gabaritos",
    "projetos/projeto-integrador",
    "avaliacoes/rubricas",
    "templates",
    "tests/unitarios",
    "tests/reprodutibilidade",
    "tests/notebooks",
    "tests/validacao",
    "scripts",
    "site",
    ".github/workflows",
    ".github/ISSUE_TEMPLATE",
]
CAMPOS = ["id", "slug", "titulo", "parte", "secoes", "pergunta", "objetivos", "hipoteses"]
IGNORAR = {".git", ".venv", "venv", "node_modules", "_site", ".pytest_cache", ".ruff_cache"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CERCA = re.compile(r"```.*?```", re.S)


def ancora(titulo: str) -> str:
    """Âncora no estilo do GitHub para um título Markdown."""
    t = titulo.strip().lower()
    t = re.sub(r"[`*_]", "", t)
    t = "".join(c for c in t if c.isalnum() or c in " -" or unicodedata.category(c) == "Mn")
    return t.replace(" ", "-")


def ancoras_de(arquivo: Path) -> set[str]:
    texto = CERCA.sub("", arquivo.read_text(encoding="utf-8"))
    return {ancora(m) for m in re.findall(r"^#{1,6}\s+(.*)$", texto, re.M)}


def arquivos(padrao: str):
    for p in RAIZ.rglob(padrao):
        if not IGNORAR.intersection(p.relative_to(RAIZ).parts):
            yield p


def checar_links() -> list[str]:
    erros = []
    for md in arquivos("*.md"):
        texto = CERCA.sub("", md.read_text(encoding="utf-8"))
        texto = re.sub(r"`[^`]*`", "", texto)
        for alvo in LINK.findall(texto):
            if re.match(r"^(https?:|mailto:)", alvo):
                continue
            caminho, _, frag = alvo.partition("#")
            destino = (md.parent / unquote(caminho)).resolve() if caminho else md
            origem = md.relative_to(RAIZ)
            if not destino.exists():
                erros.append(f"{origem}: link quebrado -> {alvo}")
            elif frag and destino.suffix == ".md" and unquote(frag) not in ancoras_de(destino):
                erros.append(f"{origem}: âncora inexistente -> {alvo}")
    return erros


def checar_metadados() -> list[str]:
    erros = []
    meta = json.loads((RAIZ / "aulas/capitulos.json").read_text(encoding="utf-8"))
    caps = meta.get("capitulos", {})
    if sorted(caps) != [f"{n:02d}" for n in range(1, 23)]:
        erros.append("capitulos.json: devem existir exatamente os capítulos 01 a 22")
    for k, c in caps.items():
        for campo in CAMPOS:
            if not c.get(campo):
                erros.append(f"capitulos.json: capítulo {k} sem o campo '{campo}'")
        if c.get("id") != f"ECO-CH{k}":
            erros.append(f"capitulos.json: capítulo {k} com id {c.get('id')!r}")
        parte = meta["partes"].get(str(c.get("parte")))
        if parte:
            pasta = RAIZ / "aulas" / parte["slug"] / c["slug"]
            exigidos = [
                pasta / "README.md",
                pasta / "exercicios" / "README.md",
                pasta / "slides" / f"cap{k}_aula.tex",
                pasta / "slides" / f"cap{k}_aula.pdf",
            ]
            ex = RAIZ / "python" / "capitulos" / f"cap{k}"
            exigidos += [ex / "exemplo.py", ex / "exemplo.ipynb", ex / "README.md"]
            erros += [f"falta {a.relative_to(RAIZ)}" for a in exigidos if not a.exists()]
    return erros


def checar_codigo() -> list[str]:
    erros = []
    padrao = re.compile(r"""["'](/home/|/Users/|/mnt/|[A-Za-z]:\\\\)""")
    for py in arquivos("*.py"):
        if py.resolve() == Path(__file__).resolve():
            continue
        for i, linha in enumerate(py.read_text(encoding="utf-8").splitlines(), 1):
            if padrao.search(linha):
                erros.append(f"{py.relative_to(RAIZ)}:{i}: caminho absoluto")
    return erros


def checar_terceiros() -> list[str]:
    """Em dados/livro/ só podem estar as tabelas listadas no README da pasta."""
    pasta = RAIZ / "dados/livro"
    listadas = set(re.findall(r"`([\w.]+\.csv)`", (pasta / "README.md").read_text("utf-8")))
    erros = []
    for p in pasta.iterdir():
        if p.name in {"README.md", ".gitkeep"}:
            continue
        if p.suffix.lower() != ".csv" or p.name not in listadas:
            erros.append(f"material de terceiros não autorizado: {p.relative_to(RAIZ)}")
    return erros


def validar() -> list[str]:
    erros = [f"falta o arquivo {a}" for a in OBRIGATORIOS if not (RAIZ / a).is_file()]
    erros += [f"falta o diretório {d}" for d in DIRETORIOS if not (RAIZ / d).is_dir()]
    if not erros:
        erros += checar_metadados() + checar_links() + checar_codigo() + checar_terceiros()
    return erros


def main() -> int:
    erros = validar()
    for e in erros:
        print(f"ERRO: {e}")
    n_md = sum(1 for _ in arquivos("*.md"))
    print(f"{n_md} arquivos Markdown verificados; {len(erros)} problema(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
