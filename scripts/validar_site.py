"""Valida o portal gerado em ``_site/``: links, âncoras e requisitos básicos de acessibilidade.

Verifica, em cada página HTML:
- links e recursos relativos (href/src) apontam para arquivos existentes;
- âncoras (#id) existem na página de destino;
- ``<html lang>``, ``<title>`` e exatamente um ``<h1>``;
- ``<img>`` com ``alt`` e ``<canvas>`` com ``aria-label``;
- presença do link "Pular para o conteúdo" e de ``<main id="conteudo">``.

Uso:
    python scripts/validar_site.py [_site]
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

RAIZ = Path(__file__).resolve().parents[1]


class Coletor(HTMLParser):
    """Coleta links, ids e marcadores de acessibilidade de uma página."""

    def __init__(self):
        super().__init__()
        self.links: list[str] = []
        self.ids: set[str] = set()
        self.h1 = 0
        self.titulo = False
        self.lang = None
        self.problemas: list[str] = []
        self.main = False
        self.pular = False

    def handle_starttag(self, tag, attrs):
        """Registra atributos relevantes de cada tag de abertura."""
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for chave in ("href", "src"):
            if a.get(chave):
                self.links.append(a[chave])
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "title":
            self.titulo = True
        elif tag == "img" and not a.get("alt"):
            self.problemas.append("<img> sem alt")
        elif tag == "canvas" and not a.get("aria-label"):
            self.problemas.append("<canvas> sem aria-label")
        elif tag == "main" and a.get("id") == "conteudo":
            self.main = True
        elif tag == "a" and a.get("href") == "#conteudo":
            self.pular = True


def analisar(arquivo: Path) -> Coletor:
    c = Coletor()
    c.feed(arquivo.read_text(encoding="utf-8"))
    return c


def validar(site: Path) -> list[str]:
    paginas = sorted(site.rglob("*.html"))
    dados = {p: analisar(p) for p in paginas}
    erros = []
    for p, c in dados.items():
        rel = p.relative_to(site)
        if c.lang != "pt-BR":
            erros.append(f"{rel}: <html lang> deve ser pt-BR")
        if not c.titulo:
            erros.append(f"{rel}: sem <title>")
        if c.h1 != 1:
            erros.append(f"{rel}: {c.h1} elementos <h1>")
        if not (c.main and c.pular):
            erros.append(f"{rel}: falta <main id=conteudo> ou link para pular")
        erros += [f"{rel}: {x}" for x in c.problemas]
        for link in c.links:
            u = urlparse(link)
            if u.scheme in {"http", "https", "mailto", "data"}:
                continue
            alvo = (p.parent / unquote(u.path)).resolve() if u.path else p
            if alvo.is_dir():
                alvo = alvo / "index.html"
            if not alvo.exists():
                erros.append(f"{rel}: link quebrado -> {link}")
            elif u.fragment and alvo.suffix == ".html":
                ids = dados[alvo].ids if alvo in dados else analisar(alvo).ids
                if u.fragment not in ids:
                    erros.append(f"{rel}: âncora inexistente -> {link}")
    return erros


def main() -> int:
    site = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "_site"
    if not site.is_dir():
        print(f"ERRO: {site} não existe; rode scripts/gerar_site.py")
        return 1
    erros = validar(site)
    for e in erros:
        print(f"ERRO: {e}")
    n = len(list(site.rglob("*.html")))
    print(f"{n} páginas verificadas; {len(erros)} problema(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
