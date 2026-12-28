"""Gera os READMEs dos 22 capítulos e a tabela de navegação do README principal.

Os links são criados somente para arquivos que existem no repositório. O que
ainda não existe aparece como "em desenvolvimento", sem link.

Uso:
    python scripts/gerar_readmes.py           # gera/atualiza os arquivos
    python scripts/gerar_readmes.py --check   # falha se algo estiver desatualizado
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
META = json.loads((RAIZ / "aulas" / "capitulos.json").read_text(encoding="utf-8"))
CONFIG = json.loads((RAIZ / "scripts" / "config.json").read_text(encoding="utf-8"))

# Laboratório interativo associado a cada capítulo (Seção 7 do plano).
LABS = {
    2: "mqo-ajuste",
    3: "mqo-ajuste",
    4: "distribuicao-amostral",
    5: "intervalos-testes",
    6: "formas-funcionais",
    7: "regressao-multipla",
    8: "regressao-multipla",
    9: "variaveis-binarias",
    10: "multicolinearidade",
    11: "heterocedasticidade",
    12: "autocorrelacao",
    13: "vies-omissao",
    14: "mq-nao-lineares",
    15: "logit-probit",
    16: "dados-painel",
    17: "defasagens-koyck",
    18: "simultaneidade",
    19: "simultaneidade",
    20: "simultaneidade",
    21: "raiz-unitaria-espuria",
    22: "arima-previsao",
}
EM_DESENV = "em desenvolvimento"
INI, FIM = "<!-- TABELA-CAPITULOS:INICIO -->", "<!-- TABELA-CAPITULOS:FIM -->"
SELOS_INI, SELOS_FIM = "<!-- SELOS:INICIO -->", "<!-- SELOS:FIM -->"
WORKFLOWS = [
    ("test-python.yml", "Validação Python"),
    ("build-beamer.yml", "Compilação Beamer"),
    ("test-laboratorios.yml", "Validação dos laboratórios"),
    ("deploy-pages.yml", "Publicação do portal"),
]


def dir_capitulo(n: int) -> Path:
    """Diretório do capítulo n dentro de aulas/."""
    c = META["capitulos"][f"{n:02d}"]
    return RAIZ / "aulas" / META["partes"][str(c["parte"])]["slug"] / c["slug"]


def artefatos(n: int) -> dict[str, Path | None]:
    """Localiza os artefatos do capítulo; devolve None para os inexistentes."""
    cands = {
        "slides": dir_capitulo(n) / "slides" / f"cap{n:02d}_aula.pdf",
        "slides_tex": dir_capitulo(n) / "slides" / f"cap{n:02d}_aula.tex",
        "notas": dir_capitulo(n) / "notas-de-aula" / "README.md",
        "exercicios": dir_capitulo(n) / "exercicios" / "README.md",
        "script": RAIZ / "python" / "capitulos" / f"cap{n:02d}" / "exemplo.py",
        "notebook": RAIZ / "python" / "capitulos" / f"cap{n:02d}" / "exemplo.ipynb",
        "lab": (RAIZ / "laboratorios" / "modulos" / LABS[n] / "index.html") if n in LABS else None,
    }
    return {k: (p if p is not None and p.exists() else None) for k, p in cands.items()}


def rel(p: Path, base: Path) -> str:
    """Caminho relativo POSIX de p a partir do diretório base."""
    import os

    return Path(os.path.relpath(p, base)).as_posix()


def link(rotulo: str, p: Path | None, base: Path) -> str:
    return f"[{rotulo}]({rel(p, base)})" if p else EM_DESENV


def colab(nb: Path | None) -> str:
    """Link do Colab apenas se o repositório público estiver configurado."""
    repo = CONFIG.get("repositorio_github", "")
    if not (nb and repo):
        return ""
    caminho = rel(nb, RAIZ)
    return (
        f" · [Abrir no Colab](https://colab.research.google.com/github/{repo}/blob/"
        f"{CONFIG.get('branch', 'main')}/{caminho})"
    )


def readme_capitulo(n: int) -> str:
    c = META["capitulos"][f"{n:02d}"]
    base = dir_capitulo(n)
    a = artefatos(n)
    parte = META["partes"][str(c["parte"])]["titulo"]
    L = [
        f"# {c['id']} — Capítulo {n}: {c['titulo']}",
        "",
        f"**{parte}** · Seções do livro: {c['secoes']} · Duração prevista: 2 horas",
        "",
        "> **Pergunta-guia.** " + c["pergunta"],
        "",
        "## Ementa",
        "",
        "; ".join(s.rstrip(".") for s in c["roteiro"]) + "." if c["roteiro"] else "",
        "",
        "## Objetivos de aprendizagem",
        "",
        "Ao final da aula, o estudante deverá ser capaz de:",
        "",
        *[f"{i}. {o}" for i, o in enumerate(c["objetivos"], 1)],
        "",
        "## Pré-requisitos",
        "",
        c["prereq"],
        "",
        "## Hipóteses do modelo",
        "",
        *[f"- {h}" for h in c["hipoteses"]],
        "",
        "## Conceitos e equações principais",
        "",
    ]
    for titulo, itens in c["sintese"]:
        L += [f"**{titulo}**", ""]
        for item in itens:
            if "$$" in item:  # equações em destaque: um bloco $$ por linha
                for eq in [e.strip() for e in item.split("$$")[1::2]]:
                    L += ["$$", eq, "$$", ""]
            else:
                L.append(f"- {item}")
        L.append("")
    L += [
        "## Estrutura da aula (slides)",
        "",
        *[f"{i}. {s}" for i, s in enumerate(c["secoes_aula"], 1)],
        "",
    ]
    L += [
        "## Materiais",
        "",
        "| Material | Acesso |",
        "|---|---|",
        f"| Slides (PDF) | {link(f'cap{n:02d}_aula.pdf', a['slides'], base)} |",
        f"| Fonte LaTeX | {link(f'cap{n:02d}_aula.tex', a['slides_tex'], base)} |",
        f"| Notas de aula | {link('notas-de-aula', a['notas'], base)} |",
        f"| Script Python | {link('exemplo.py', a['script'], base)} |",
        f"| Notebook | {link('exemplo.ipynb', a['notebook'], base)}{colab(a['notebook'])} |",
        f"| Exercícios | {link('exercicios', a['exercicios'], base)} |",
        "| Laboratório interativo | "
        + (link(LABS[n], a["lab"], base) if n in LABS else "não previsto")
        + " |",
        "",
        "## Roteiro de estudo",
        "",
    ]
    for titulo, itens in c["estudo"]:
        L += [f"**{titulo}**", "", *[f"- {i}" for i in itens], ""]
    L += [
        "## Bibliografia",
        "",
        "- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: "
        f"AMGH, 2011. Capítulo {n}.",
        "- Bibliografia complementar: ver [docs/referencias.md]("
        + rel(RAIZ / "docs" / "referencias.md", base)
        + ").",
        "",
        "---",
        "",
        "*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. "
        "Não edite à mão.*",
        "",
    ]
    # "\$" (moeda) vira entidade HTML para não abrir modo matemático no GitHub.
    return "\n".join(L).replace("\\$", "&#36;")


def tabela_principal() -> str:
    L = ["| Cap. | Conteúdo | Slides | Python | Laboratório |", "|---|---|---|---|---|"]
    for k, c in META["capitulos"].items():
        n = int(k)
        a = artefatos(n)
        cap = f"[{k}]({rel(dir_capitulo(n) / 'README.md', RAIZ)})"
        lab = link("Interativo", a["lab"], RAIZ) if n in LABS else "—"
        L.append(
            f"| {cap} | {c['curto']} | {link('PDF', a['slides'], RAIZ)} | "
            f"{link('Notebook', a['notebook'], RAIZ)} | {lab} |"
        )
    return "\n".join(L)


def indice_exemplos() -> str:
    """python/capitulos/README.md: um exemplo por capítulo, com as bases usadas."""
    base = RAIZ / "python" / "capitulos"
    L = [
        "# Exemplos por capítulo",
        "",
        "Cada pasta `capNN/` tem `exemplo.py` (fonte única), `exemplo.ipynb` e `README.md`, "
        "os dois últimos gerados por `scripts/gerar_exemplos.py`. Executar:",
        "",
        "```bash",
        "python python/capitulos/cap03/exemplo.py",
        "```",
        "",
        "| Cap. | Exemplo | Bases de dados |",
        "|---|---|---|",
    ]
    for k in META["capitulos"]:
        script = base / f"cap{k}" / "exemplo.py"
        if not script.exists():
            L.append(f"| {k} | {EM_DESENV} | — |")
            continue
        fonte = script.read_text(encoding="utf-8")
        titulo = fonte.splitlines()[1].lstrip("# ").split("—", 1)[-1].strip()
        bases = sorted(set(re.findall(r'carregar\("([\w]+)"', fonte)))
        L.append(
            f"| {k} | [{titulo}](cap{k}/README.md) · [notebook](cap{k}/exemplo.ipynb) | "
            + (", ".join(f"`{b}`" for b in bases) or "simulação no próprio script")
            + " |"
        )
    L += ["", "O pacote auxiliar está em [`../econometria/`](../econometria/__init__.py).", ""]
    return "\n".join(L)


def selos() -> str:
    """Selos dos workflows e do portal, só depois que o repositório for configurado."""
    repo = CONFIG.get("repositorio_github", "")
    if not repo:
        return ""
    base = f"https://github.com/{repo}/actions/workflows"
    linhas = [f"[![{nome}]({base}/{arq}/badge.svg)]({base}/{arq})" for arq, nome in WORKFLOWS]
    url = CONFIG.get("url_portal", "")
    if url:
        linhas.append(
            f"[![Portal](https://img.shields.io/badge/portal-GitHub%20Pages-132190)]({url})"
        )
    return "\n".join(linhas) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="apenas verifica")
    args = ap.parse_args()
    alvos: dict[Path, str] = {}
    for k in META["capitulos"]:
        n = int(k)
        d = dir_capitulo(n)
        alvos[d / "README.md"] = readme_capitulo(n)
    alvos[RAIZ / "python" / "capitulos" / "README.md"] = indice_exemplos()
    leia = RAIZ / "README.md"
    txt = leia.read_text(encoding="utf-8")
    i, f = txt.index(INI) + len(INI), txt.index(FIM)
    txt = txt[:i] + "\n" + tabela_principal() + "\n" + txt[f:]
    i, f = txt.index(SELOS_INI) + len(SELOS_INI), txt.index(SELOS_FIM)
    alvos[leia] = txt[:i] + "\n" + selos() + txt[f:]

    desatualizados = [
        p for p, s in alvos.items() if not p.exists() or p.read_text(encoding="utf-8") != s
    ]
    if args.check:
        for p in desatualizados:
            print(f"desatualizado: {rel(p, RAIZ)}")
        return 1 if desatualizados else 0
    for p in desatualizados:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(alvos[p], encoding="utf-8")
    print(f"{len(desatualizados)} arquivo(s) atualizado(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
