"""Organiza os exercícios de cada capítulo a partir dos slides e do roteiro de estudo.

Gera:

- ``aulas/<parte>/<capítulo>/exercicios/README.md``: exercícios e exemplos resolvidos
  nos slides (com a página do enunciado e da resolução no PDF), exercícios do livro
  recomendados e a atividade com dados;
- ``exercicios/nivel-03-aplicacao-com-dados/README.md``: as atividades com dados dos
  22 capítulos;
- ``exercicios/gabaritos/README.md``: onde está a resolução de cada exercício resolvido.

As páginas são lidas do PDF compilado (``pdftotext``). Uso:
    python scripts/gerar_exercicios.py [--check]
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
META = json.loads((RAIZ / "aulas" / "capitulos.json").read_text(encoding="utf-8"))
AVISO = "*Gerado por `scripts/gerar_exercicios.py`. Não edite à mão.*"


def limpar(titulo: str) -> str:
    def matematica(m):
        dentro = re.sub(r"\\(times|cdot)", " × ", m.group(1))
        dentro = re.sub(r"\\[a-zA-Z]+", "", dentro)
        return re.sub(r"[{}^_]", "", dentro)

    t = re.sub(r"\$([^$]*)\$", matematica, titulo)
    t = re.sub(r"\\[a-zA-Z]+\{([^{}]*)\}", r"\1", t)
    return re.sub(r"\s+", " ", t.replace("\\", "")).strip()


def paginas_pdf(pdf: Path) -> list[str]:
    if not shutil.which("pdftotext"):
        sys.exit("ERRO: pdftotext não encontrado (Ubuntu/Debian: apt install poppler-utils).")
    txt = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True
    ).stdout
    return [re.sub(r"\s+", " ", p) for p in txt.split("\f")]


def resolvidos(cap: str) -> list[dict]:
    """Exercícios/exemplos resolvidos, com páginas do enunciado e da resolução."""
    pasta = next(RAIZ.glob(f"aulas/*/*/slides/cap{cap}_aula.tex")).parent
    tex = (pasta / f"cap{cap}_aula.tex").read_text(encoding="utf-8")
    paginas = paginas_pdf(pasta / f"cap{cap}_aula.pdf")
    titulos = re.findall(r"\\begin\{frame\}(?:\[[^\]]*\])?\{([^}]*resolvid[^}]*)\}", tex)
    vistos: dict[str, int] = {}
    for t in titulos:
        vistos[t] = vistos.get(t, 0) + 1
    itens = []
    for t, quantos in vistos.items():
        chave = limpar(t)
        m = re.match(r"(.*?resolvid[oa] \d+)", chave)
        achadas = [i + 1 for i, p in enumerate(paginas) if chave in p]
        if not achadas:
            busca = m.group(1) if m else " ".join(chave.split()[:4])
            achadas = [i + 1 for i, p in enumerate(paginas) if busca in p]
        if not quantos > 1:
            achadas = achadas[:1]
        itens.append(
            {
                "titulo": chave,
                "enunciado": achadas[0] if achadas else None,
                "resolucao": achadas[-1] if achadas else None,
                "separado": quantos > 1,
            }
        )
    return itens


def bloco(cap: str, nome: str) -> list[str]:
    for titulo, itens in META["capitulos"][cap]["estudo"]:
        if titulo.lower().startswith(nome):
            return itens
    return []


def readme_capitulo(cap: str, itens: list[dict]) -> str:
    c = META["capitulos"][cap]
    L = [
        f"# Exercícios — {c['id']}: {c['titulo']}",
        "",
        f"Slides: [`cap{cap}_aula.pdf`](../slides/cap{cap}_aula.pdf). Nos exercícios com "
        "enunciado separado, a primeira página traz só o enunciado (tente antes de avançar) "
        "e a seguinte, o enunciado com a resolução.",
        "",
        "## Resolvidos nos slides",
        "",
        "| Exercício | Enunciado (pág.) | Resolução (pág.) |",
        "|---|---|---|",
    ]
    for i in itens:
        resol = i["resolucao"] if i["separado"] else f"{i['resolucao']} (mesma página)"
        L.append(f"| {i['titulo']} | {i['enunciado']} | {resol} |")
    livro = bloco(cap, "exercícios") or bloco(cap, "exercicios")
    L += [
        "",
        "## Exercícios recomendados do livro",
        "",
        "Enunciados no livro (GUJARATI e PORTER, 2011); não são reproduzidos aqui.",
        "",
    ]
    L += [f"- {x}" for x in livro] or ["- Ver o roteiro de estudo do capítulo."]
    dados = bloco(cap, "atividade com dados")
    if dados:
        L += ["", "## Atividade com dados", "", *[f"- {x}" for x in dados]]
    L += [
        "",
        "Código de apoio: [`python/capitulos/cap" + cap + "/`](../../../../python/capitulos/"
        f"cap{cap}/README.md).",
        "",
        "---",
        "",
        AVISO,
        "",
    ]
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    alvos: dict[Path, str] = {}
    gab = [
        "# Gabaritos",
        "",
        "As resoluções dos exercícios resolvidos estão nos próprios slides, logo após o "
        "enunciado. Os números de cada resolução são conferidos contra o código em "
        "`tests/reprodutibilidade/`.",
        "",
        "Gabaritos de avaliações em andamento não são publicados.",
        "",
        "| Capítulo | Exercícios resolvidos | Páginas das resoluções |",
        "|---|---|---|",
    ]
    ativ = [
        "# Nível 3 — Aplicação com dados",
        "",
        "Atividades propostas no roteiro de estudo de cada aula. Use o notebook do "
        "capítulo como ponto de partida e documente a fonte e a data de coleta dos dados.",
        "",
    ]
    for k, c in META["capitulos"].items():
        itens = resolvidos(k)
        base = RAIZ / "aulas" / META["partes"][str(c["parte"])]["slug"] / c["slug"]
        alvos[base / "exercicios" / "README.md"] = readme_capitulo(k, itens)
        rel = f"../../aulas/{META['partes'][str(c['parte'])]['slug']}/{c['slug']}"
        pags = ", ".join(str(i["resolucao"]) for i in itens)
        gab.append(f"| [{c['id']}]({rel}/exercicios/README.md) | {len(itens)} | {pags} |")
        for x in bloco(k, "atividade com dados"):
            ativ += [
                f"## {c['id']} — {c['curto']}",
                "",
                x,
                "",
                f"Ponto de partida: [`python/capitulos/cap{k}/`](../../python/capitulos/"
                f"cap{k}/README.md).",
                "",
            ]
    alvos[RAIZ / "exercicios" / "gabaritos" / "README.md"] = "\n".join(gab + ["", AVISO, ""])
    alvos[RAIZ / "exercicios" / "nivel-03-aplicacao-com-dados" / "README.md"] = "\n".join(
        ativ + ["---", "", AVISO, ""]
    )
    difs = [p for p, s in alvos.items() if not p.exists() or p.read_text("utf-8") != s]
    for p in difs:
        if args.check:
            print(f"desatualizado: {p.relative_to(RAIZ)}")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(alvos[p], encoding="utf-8")
            (p.parent / ".gitkeep").unlink(missing_ok=True)
    if not args.check:
        print(f"{len(difs)} arquivo(s) atualizado(s).")
    return 1 if (args.check and difs) else 0


if __name__ == "__main__":
    sys.exit(main())
