"""Gera o portal da disciplina (GitHub Pages) em ``_site/``.

Fontes: ``aulas/capitulos.json``, os Markdown de ``docs/``, ``dados/``, ``exercicios/`` e
``python/capitulos/``, o registro dos laboratórios e os estilos de ``site/`` e
``laboratorios/css/``. O resultado é estático e não depende de serviços externos
(KaTeX é servido localmente).

Áreas: início, plano de ensino, conteúdo programático, aulas (22 páginas de capítulo),
códigos em Python, bases de dados, laboratórios, exercícios, projetos, avaliações e
referências.

Uso:
    python scripts/gerar_site.py            # gera _site/
    python scripts/gerar_site.py --saida X  # outro diretório
    python scripts/gerar_site.py --repositorio PeixotoJr/Econometria_basica
        # links para Colab e Binder (o workflow de publicação usa o repositório real)
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from labs_registro import LABS  # noqa: E402

META = json.loads((RAIZ / "aulas" / "capitulos.json").read_text(encoding="utf-8"))
CONFIG = json.loads((RAIZ / "scripts" / "config.json").read_text(encoding="utf-8"))
CAPS = META["capitulos"]

AREAS = [
    ("index.html", "Início", "🏠", "Apresentação da disciplina."),
    ("plano.html", "Plano de ensino", "📋", "Ementa, cronograma das 22 aulas e avaliação."),
    (
        "conteudo.html",
        "Conteúdo programático",
        "🧭",
        "Os 22 capítulos nas quatro partes do livro.",
    ),
    ("aulas.html", "Aulas", "🎓", "Slides em PDF e página de cada capítulo."),
    ("python.html", "Códigos em Python", "🐍", "22 exemplos com script e notebook."),
    ("dados.html", "Bases de dados", "📊", "Bases didáticas e tabelas do livro, com dicionário."),
    (
        "laboratorios/index.html",
        "Laboratórios interativos",
        "🧪",
        "17 simulações com cálculos reais no navegador.",
    ),
    ("exercicios.html", "Exercícios", "✏️", "Resolvidos nos slides, do livro e com dados."),
    ("projetos.html", "Projetos", "🛠️", "Estudos empíricos com dados."),
    ("avaliacoes.html", "Avaliações", "📝", "Listas, quizzes, provas-modelo e rubricas."),
    ("referencias.html", "Referências", "📚", "Bibliografia básica, complementar e de software."),
]
NAV = [
    ("plano.html", "Plano"),
    ("conteudo.html", "Conteúdo"),
    ("aulas.html", "Aulas"),
    ("python.html", "Python"),
    ("dados.html", "Dados"),
    ("laboratorios/index.html", "Laboratórios"),
    ("exercicios.html", "Exercícios"),
    ("referencias.html", "Referências"),
]
LAB_DO_CAP = {c: lab for lab in LABS for c in lab["capitulos"]}


def dir_cap(k: str) -> str:
    c = CAPS[k]
    return f"aulas/{META['partes'][str(c['parte'])]['slug']}/{c['slug']}"


# ------------------------------------------------------------------- links do Markdown
def destino_md(origem: Path, alvo: str) -> str | None:
    """Converte um link relativo de um Markdown do repositório para o portal (ou None)."""
    if re.match(r"^(https?:|mailto:|#)", alvo):
        return alvo
    caminho, _, frag = alvo.partition("#")
    abs_ = (origem.parent / caminho).resolve()
    try:
        rel = abs_.relative_to(RAIZ).as_posix()
    except ValueError:
        return None
    mapa = {
        "docs/plano-de-ensino.md": "plano.html",
        "docs/referencias.md": "referencias.html",
        "docs/objetivos-aprendizagem.md": "plano.html",
        "dados/README.md": "dados.html",
        "README.md": "index.html",
        "exercicios/README.md": "exercicios.html",
        "python/capitulos/README.md": "python.html",
    }
    for k in CAPS:
        mapa[f"{dir_cap(k)}/README.md"] = f"capitulos/cap{k}.html"
        mapa[f"{dir_cap(k)}/exercicios/README.md"] = f"capitulos/cap{k}.html#exercicios"
        mapa[f"python/capitulos/cap{k}/README.md"] = f"capitulos/cap{k}.html#python"
    if rel in mapa:
        return mapa[rel] + (f"#{frag}" if frag and "#" not in mapa[rel] else "")
    if (
        abs_.suffix in {".pdf", ".ipynb", ".csv", ".py"} or rel.startswith("laboratorios/")
    ) and abs_.exists():
        return rel
    repo = CONFIG.get("repositorio_github")
    if repo and abs_.exists():
        return f"https://github.com/{repo}/blob/{CONFIG.get('branch', 'main')}/{rel}"
    return None


def md_para_html(texto: str, origem: Path, prefixo: str) -> str:
    """Renderiza Markdown preservando $...$ e ajustando links para o portal."""
    guardados: list[str] = []
    texto = texto.replace("\\$", "@@DOLAR@@").replace("&#36;", "@@DOLAR@@")

    def guardar(m):
        guardados.append(m.group(0))
        return f"@@MATH{len(guardados) - 1}@@"

    texto = re.sub(r"\$\$.*?\$\$|\$[^$\n]+\$", guardar, texto, flags=re.S)
    corpo = markdown.markdown(texto, extensions=["tables", "fenced_code", "sane_lists"])

    def link(m):
        alvo = html.unescape(m.group(2))
        novo = destino_md(origem, alvo)
        if novo is None:
            return f"<span>{m.group(3)}</span>"
        if not re.match(r"^(https?:|mailto:|#)", novo):
            novo = prefixo + novo
        return f'<a{m.group(1)}href="{html.escape(novo)}">{m.group(3)}</a>'

    corpo = re.sub(r'<a([^>]*?)href="([^"]+)"[^>]*>(.*?)</a>', link, corpo, flags=re.S)
    for i, g in enumerate(guardados):
        corpo = corpo.replace(f"@@MATH{i}@@", html.escape(g, quote=False))
    # cifrão de moeda: fora do alcance do KaTeX (classe ignorada no auto-render)
    return corpo.replace("@@DOLAR@@", '<span class="sem-math">$</span>')


# ------------------------------------------------------------------------- moldura
def pagina(
    titulo: str, corpo: str, prefixo: str = "", ativo: str = "", descricao: str = ""
) -> str:
    atual = ' aria-current="page"'
    nav = "\n".join(
        f'    <li><a href="{prefixo}{h}"{atual if h == ativo else ""}>{t}</a></li>' for h, t in NAV
    )
    k = f"{prefixo}laboratorios/assets/katex"
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(titulo)} — Econometria (UNIFOR)</title>
  <meta name="description" content="{html.escape(descricao or titulo)}">
  <link rel="icon" href="{prefixo}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefixo}laboratorios/css/lab.css">
  <link rel="stylesheet" href="{prefixo}css/portal.css">
  <link rel="stylesheet" href="{k}/katex.min.css">
  <script defer src="{k}/katex.min.js"></script>
  <script defer src="{k}/contrib/auto-render.min.js"></script>
  <script defer src="{prefixo}js/portal.js"></script>
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <a class="marca" href="{prefixo}index.html">ECONOMETRIA</a>
  <nav aria-label="Navegação principal"><ul>
{nav}
  </ul></nav>
</header>
{corpo}
<footer class="rodape">
  Econometria — Universidade de Fortaleza (UNIFOR) · Prof. Me. Júlio Peixoto ·
  baseada em Gujarati e Porter, <em>Econometria Básica</em> (5ª ed.)<br>
  Material didático sob CC BY-NC-SA 4.0 · código sob licença MIT ·
  tabelas do livro e marca UNIFOR pertencem aos seus titulares.
</footer>
</body>
</html>
"""


def main_html(conteudo: str, titulo: str, trilha: str = "", prefixo: str = "") -> str:
    t = (
        f'<p class="trilha"><a href="{prefixo}index.html">Início</a> › {trilha}</p>\n'
        if trilha
        else ""
    )
    return f'<main id="conteudo">\n{t}<h1>{html.escape(titulo)}</h1>\n{conteudo}\n</main>'


def ler_md(rel: str) -> str:
    texto = (RAIZ / rel).read_text(encoding="utf-8")
    return re.sub(r"\A# .*\n", "", texto)  # o título vira o <h1> da página


def secao_md(rel: str, prefixo: str = "") -> str:
    return f'<div class="markdown">{md_para_html(ler_md(rel), RAIZ / rel, prefixo)}</div>'


# -------------------------------------------------------------------------- páginas
def pg_inicio() -> str:
    cartoes = "\n".join(
        f'  <article class="cartao"><span class="area-icone" aria-hidden="true">{ic}</span>'
        f'<h3><a href="{h}">{t}</a></h3><p>{d}</p></article>'
        for h, t, ic, d in AREAS[1:]
    )
    corpo = f"""<div class="heroi"><div class="conteudo">
  <h1>ECONOMETRIA</h1>
  <p>Da teoria aos dados: aprendendo a formular, estimar e interpretar modelos econométricos.</p>
  <p><a class="etiqueta" href="aulas.html">22 aulas</a> <a class="etiqueta" href="python.html">22
  notebooks</a> <a class="etiqueta" href="laboratorios/index.html">17 laboratórios</a>
  <a class="etiqueta" href="dados.html">33 bases de dados</a></p>
</div></div>
<main id="conteudo">
<h2>Áreas do portal</h2>
<div class="cartoes">
{cartoes}
</div>
<section class="cartao" aria-labelledby="t-como">
<h2 id="t-como">Como estudar cada capítulo</h2>
<p>Problema econômico → intuição → conceito econométrico → modelo matemático → estimação →
interpretação → aplicação. Em cada <a href="aulas.html">página de capítulo</a> você encontra os
slides, o notebook com o código que gera os números dos slides, o laboratório interativo e os
exercícios.</p>
<p>Disciplina <strong>Econometria</strong> — Universidade de Fortaleza (UNIFOR), CCG — Centro de
Gestão e Comunicação. Livro-texto: GUJARATI, D. N.; PORTER, D. C. <em>Econometria básica</em>.
5. ed. AMGH, 2011.</p>
</section>
</main>"""
    return pagina(
        "Início",
        corpo,
        "",
        "index.html",
        "Portal da disciplina Econometria (UNIFOR): aulas, Python, dados e laboratórios.",
    )


def tabela_capitulos(prefixo: str = "") -> str:
    blocos = []
    for p, info in META["partes"].items():
        linhas = []
        for k, c in CAPS.items():
            if str(c["parte"]) != p:
                continue
            lab = LAB_DO_CAP.get(int(k))
            lab_l = (
                f'<a href="{prefixo}laboratorios/modulos/{lab["slug"]}/index.html">'
                f"{html.escape(lab['titulo'])}</a>"
                if lab
                else "—"
            )
            linhas.append(
                f'<tr><td>{c["id"]}</td><td><a href="{prefixo}capitulos/cap{k}.html">'
                f"{html.escape(c['titulo'])}</a></td><td>{c['secoes']}</td>"
                f'<td><a href="{prefixo}{dir_cap(k)}/slides/cap{k}_aula.pdf">PDF</a></td>'
                f"<td>{lab_l}</td></tr>"
            )
        blocos.append(
            f'<h3>{html.escape(info["titulo"])}</h3>\n<table class="tabela-capitulos">'
            '<thead><tr><th scope="col">Código</th><th scope="col">Capítulo</th>'
            '<th scope="col">Seções</th><th scope="col">Slides</th>'
            '<th scope="col">Laboratório</th></tr></thead><tbody>'
            + "".join(linhas)
            + "</tbody></table>"
        )
    return '<div class="indice-partes">' + "\n".join(blocos) + "</div>"


def pg_conteudo() -> str:
    corpo = (
        "<p>Os 22 capítulos de Gujarati e Porter (2011), um por aula de 2 horas.</p>"
        + tabela_capitulos()
    )
    return pagina(
        "Conteúdo programático",
        main_html(corpo, "Conteúdo programático", "Conteúdo"),
        "",
        "conteudo.html",
    )


def pg_aulas() -> str:
    decks = (
        '<section class="cartao"><h2>Decks de revisão</h2><ul>'
        '<li><a href="slides/deck-completo/econometria_gujarati_caps01a22.pdf">Deck completo'
        "</a> — 22 capítulos, 2 slides por capítulo</li>"
        '<li><a href="slides/deck-sintese/econometria_gujarati_caps01a22_1slide.pdf">Deck de '
        "síntese</a> — 1 slide por capítulo</li></ul></section>"
    )
    corpo = (
        "<p>Cada aula tem cerca de 30 slides: abertura, teoria por seção do livro, "
        "exercícios resolvidos (primeiro o enunciado, depois a resolução), Python e "
        "síntese.</p>" + tabela_capitulos() + decks
    )
    return pagina("Aulas", main_html(corpo, "Aulas", "Aulas"), "", "aulas.html")


def lista(itens: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def pg_capitulo(k: str) -> str:
    c = CAPS[k]
    pre = "../"
    lab = LAB_DO_CAP.get(int(k))
    repo = CONFIG.get("repositorio_github")
    nb = f"python/capitulos/cap{k}/exemplo.ipynb"
    ramo = CONFIG.get("branch", "main")
    colab = (
        f' · <a href="https://colab.research.google.com/github/{repo}/blob/{ramo}/{nb}">'
        f'Abrir no Colab</a> · <a href="https://mybinder.org/v2/gh/{repo}/{ramo}?labpath={nb}">'
        "Abrir no Binder</a>"
        if repo
        else ""
    )
    recursos = [
        f'<a href="{pre}{dir_cap(k)}/slides/cap{k}_aula.pdf">Slides da aula (PDF)</a>',
        f'<a href="{pre}{nb}">Notebook (.ipynb)</a>{colab}',
        f'<a href="{pre}python/capitulos/cap{k}/exemplo.py">Script Python (.py)</a>',
        (
            f'<a href="{pre}laboratorios/modulos/{lab["slug"]}/index.html">Laboratório: '
            f"{html.escape(lab['titulo'])}</a>"
            if lab
            else "Laboratório: não previsto"
        ),
        'Notas de aula: <span class="etiqueta pendente">em desenvolvimento</span>',
    ]
    sintese = "".join(
        f"<h3>{html.escape(t)}</h3>"
        + md_para_html("\n".join(f"- {i}" for i in itens), RAIZ / dir_cap(k) / "README.md", pre)
        for t, itens in c["sintese"]
    )
    leituras = next((itens for t, itens in c["estudo"] if t.startswith("Revisão")), [])
    ex_md = (RAIZ / dir_cap(k) / "exercicios" / "README.md").read_text(encoding="utf-8")
    ex_md = re.sub(r"\A# .*\n", "", ex_md).split("\n---\n")[0]
    py_md = (RAIZ / f"python/capitulos/cap{k}/README.md").read_text(encoding="utf-8")
    py_md = re.sub(r"\A# .*\n", "", py_md).split("\n---\n")[0]
    py_md = py_md.split("## Relação com a aula")[0]
    navega = []
    if int(k) > 1:
        navega.append(f'<a href="cap{int(k) - 1:02d}.html">← Cap. {int(k) - 1}</a>')
    if int(k) < 22:
        navega.append(f'<a href="cap{int(k) + 1:02d}.html">Cap. {int(k) + 1} →</a>')
    corpo = f"""<main id="conteudo">
<p class="trilha"><a href="../index.html">Início</a> › <a href="../aulas.html">Aulas</a> › {c["id"]}</p>
<h1>{c["id"]} — {html.escape(c["titulo"])}</h1>
<p class="meta">{html.escape(META["partes"][str(c["parte"])]["titulo"])} · Seções {c["secoes"]} · 2 horas</p>
<div class="grade-capitulo">
<section class="cartao" aria-labelledby="t-apres"><h2 id="t-apres">Apresentação</h2>
<p><strong>Pergunta-guia.</strong> {md_para_html(c["pergunta"], RAIZ, pre)[3:-4]}</p>
<p><strong>Ementa.</strong> {html.escape("; ".join(s.rstrip(".") for s in c["roteiro"]))}.</p>
<p><strong>Pré-requisitos.</strong> {md_para_html(c["prereq"], RAIZ, pre)[3:-4]}</p></section>
<section class="cartao" aria-labelledby="t-rec"><h2 id="t-rec">Materiais</h2>
<ul class="lista-recursos">{"".join(f"<li>{r}</li>" for r in recursos)}</ul></section>
</div>
<section class="cartao" aria-labelledby="t-obj"><h2 id="t-obj">Objetivos de aprendizagem</h2>
{md_para_html(chr(10).join(f"{i}. {o}" for i, o in enumerate(c["objetivos"], 1)), RAIZ, pre)}</section>
<section class="cartao" aria-labelledby="t-conc"><h2 id="t-conc">Conceitos e equações principais</h2>
<h3>Hipóteses do modelo</h3>{md_para_html(chr(10).join("- " + h for h in c["hipoteses"]), RAIZ, pre)}
{sintese}</section>
<section class="cartao" id="python" aria-labelledby="t-py"><h2 id="t-py">Código em Python</h2>
<div class="markdown">{md_para_html(py_md, RAIZ / f"python/capitulos/cap{k}/README.md", pre)}</div></section>
<section class="cartao" id="exercicios" aria-labelledby="t-ex"><h2 id="t-ex">Exercícios</h2>
<div class="markdown">{md_para_html(ex_md, RAIZ / dir_cap(k) / "exercicios" / "README.md", pre)}</div></section>
<section class="cartao" aria-labelledby="t-leit"><h2 id="t-leit">Leituras complementares</h2>
{md_para_html(chr(10).join("- " + i for i in leituras), RAIZ, pre)}
<p>Bibliografia complementar: <a href="../referencias.html">referências</a>.</p></section>
<nav aria-label="Capítulos vizinhos" class="botoes">{" ".join(navega)}</nav>
</main>"""
    return pagina(f"{c['id']} — {c['titulo']}", corpo, pre, descricao=c["pergunta"][:150])


def pg_md(arquivo: str, titulo: str, fonte: str, extra: str = "", intro: str = "") -> str:
    corpo = intro + secao_md(fonte) + extra
    return pagina(titulo, main_html(corpo, titulo, titulo), "", arquivo)


def pg_python() -> str:
    intro = (
        "<p>Instale o ambiente (<code>pip install -r requirements.txt</code> e "
        "<code>pip install -e .</code>) e execute "
        "<code>python python/capitulos/cap03/exemplo.py</code>. Cada exemplo tem a função "
        "<code>resultados()</code>, cujos números são conferidos contra os slides.</p>"
    )
    linhas = []
    for k in CAPS:
        fonte = (RAIZ / f"python/capitulos/cap{k}/exemplo.py").read_text(encoding="utf-8")
        titulo = fonte.splitlines()[1].lstrip("# ").split("—", 1)[-1].strip()
        linhas.append(
            f'<tr><td>{k}</td><td><a href="capitulos/cap{k}.html#python">{html.escape(titulo)}'
            f'</a></td><td><a href="python/capitulos/cap{k}/exemplo.ipynb">.ipynb</a> · '
            f'<a href="python/capitulos/cap{k}/exemplo.py">.py</a></td></tr>'
        )
    tab = (
        '<table class="tabela-capitulos"><thead><tr><th scope="col">Cap.</th>'
        '<th scope="col">Exemplo</th><th scope="col">Arquivos</th></tr></thead><tbody>'
        + "".join(linhas)
        + "</tbody></table>"
    )
    return pagina(
        "Códigos em Python",
        main_html(intro + tab, "Códigos em Python", "Python"),
        "",
        "python.html",
    )


def pg_dados() -> str:
    intro = (
        "<p>Arquivos CSV (UTF-8, ponto decimal). Clique no nome da coleção para baixar: "
        "<code>dados/didaticos/&lt;base&gt;.csv</code> ou "
        "<code>dados/livro/&lt;tabela&gt;.csv</code>.</p>"
    )
    texto = ler_md("dados/README.md")
    texto = re.sub(
        r"### (didaticos|livro)/(\w+)\.csv",
        lambda m: f"### [{m.group(1)}/{m.group(2)}.csv](../dados/{m.group(1)}/{m.group(2)}.csv)",
        texto,
    )
    corpo = (
        intro + f'<div class="markdown">{md_para_html(texto, RAIZ / "dados" / "x.md", "")}</div>'
    )
    return pagina("Bases de dados", main_html(corpo, "Bases de dados", "Dados"), "", "dados.html")


def pg_exercicios() -> str:
    partes = [
        secao_md("exercicios/README.md"),
        '<h2 id="nivel-3">Nível 3 — Aplicação com dados</h2>',
        secao_md("exercicios/nivel-03-aplicacao-com-dados/README.md"),
        '<h2 id="gabaritos">Gabaritos</h2>',
        secao_md("exercicios/gabaritos/README.md"),
    ]
    return pagina(
        "Exercícios",
        main_html("\n".join(partes), "Exercícios", "Exercícios"),
        "",
        "exercicios.html",
    )


def copiar(saida: Path) -> None:
    def cp(rel: str, padrao: str = "*") -> None:
        for p in RAIZ.glob(f"{rel}/{padrao}" if padrao else rel):
            if p.is_file():
                d = saida / p.relative_to(RAIZ)
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, d)

    shutil.copytree(
        RAIZ / "laboratorios",
        saida / "laboratorios",
        ignore=shutil.ignore_patterns("README.md", ".gitkeep"),
    )
    cp("aulas", "*/*/slides/*.pdf")
    cp("slides", "deck-*/*.pdf")
    cp("python/capitulos", "cap*/exemplo.*")
    cp("dados", "*/*.csv")
    shutil.copytree(RAIZ / "site" / "css", saida / "css")
    shutil.copytree(RAIZ / "site" / "js", saida / "js")
    shutil.copytree(RAIZ / "site" / "assets", saida / "assets")
    (saida / ".nojekyll").write_text("", encoding="utf-8")


def gerar(saida: Path) -> int:
    if saida.exists():
        shutil.rmtree(saida)
    saida.mkdir(parents=True)
    copiar(saida)
    paginas = {
        "index.html": pg_inicio(),
        "plano.html": pg_md(
            "plano.html",
            "Plano de ensino",
            "docs/plano-de-ensino.md",
            extra="<h2>Objetivos de aprendizagem</h2>"
            + secao_md("docs/objetivos-aprendizagem.md")
            + "<h2>Metodologia</h2>"
            + secao_md("docs/metodologia.md"),
        ),
        "conteudo.html": pg_conteudo(),
        "aulas.html": pg_aulas(),
        "python.html": pg_python(),
        "dados.html": pg_dados(),
        "exercicios.html": pg_exercicios(),
        "projetos.html": pg_md("projetos.html", "Projetos", "projetos/README.md"),
        "avaliacoes.html": pg_md("avaliacoes.html", "Avaliações", "avaliacoes/README.md"),
        "referencias.html": pg_md(
            "referencias.html",
            "Referências",
            "docs/referencias.md",
            extra="<h2>Notação</h2>"
            + secao_md("docs/notacao.md")
            + "<h2>Perguntas frequentes</h2>"
            + secao_md("docs/faq.md"),
        ),
    }
    for k in CAPS:
        paginas[f"capitulos/cap{k}.html"] = pg_capitulo(k)
    for nome, conteudo in paginas.items():
        destino = saida / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(conteudo, encoding="utf-8")
    return len(paginas)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--saida", default=str(RAIZ / "_site"))
    ap.add_argument(
        "--repositorio",
        default="",
        help="usuario/repositorio no GitHub (habilita Colab e Binder); padrão: config.json",
    )
    ap.add_argument("--branch", default="", help="branch publicada; padrão: config.json")
    args = ap.parse_args()
    if args.repositorio:
        CONFIG["repositorio_github"] = args.repositorio
    if args.branch:
        CONFIG["branch"] = args.branch
    n = gerar(Path(args.saida))
    print(f"{n} páginas geradas em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
