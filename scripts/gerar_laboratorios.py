"""Gera as páginas dos laboratórios a partir de ``scripts/labs_registro.py``.

Produz:
- ``laboratorios/modulos/<slug>/index.html`` (a lógica fica no ``lab.js`` do módulo);
- ``laboratorios/index.html`` (página inicial dos laboratórios);
- ``laboratorios/js/dados.js`` (bases de ``dados/`` usadas pelos laboratórios).

Uso:
    python scripts/gerar_laboratorios.py [--check]
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
from labs_registro import LABS  # noqa: E402

LAB = RAIZ / "laboratorios"
META = json.loads((RAIZ / "aulas" / "capitulos.json").read_text(encoding="utf-8"))


def cabeca(titulo: str, css: str, com_katex: bool = True) -> str:
    # KaTeX 0.16.11 (MIT) servido localmente: funciona sem internet e sem CDN.
    katex_dir = css.replace("css/lab.css", "assets/katex")
    katex = (
        f'  <link rel="stylesheet" href="{katex_dir}/katex.min.css">\n'
        f'  <script defer src="{katex_dir}/katex.min.js"></script>\n'
        f'  <script defer src="{katex_dir}/contrib/auto-render.min.js"\n'
        '    onload="Lab && Lab.renderizarMatematica(document.body)"></script>\n'
        if com_katex
        else ""
    )
    return (
        '<!doctype html>\n<html lang="pt-BR">\n<head>\n  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{html.escape(titulo)} — Econometria</title>\n"
        f'  <link rel="stylesheet" href="{css}">\n{katex}</head>\n'
    )


def topo(prefixo: str) -> str:
    return (
        '<body>\n<a class="pular" href="#conteudo">Pular para o conteúdo</a>\n'
        '<header class="topo">\n'
        f'  <a class="marca" href="{prefixo}../index.html">ECONOMETRIA</a>\n'
        '  <nav aria-label="Navegação principal"><ul>\n'
        f'    <li><a href="{prefixo}../aulas.html">Aulas</a></li>\n'
        f'    <li><a href="{prefixo}index.html">Laboratórios</a></li>\n'
        f'    <li><a href="{prefixo}../python.html">Python</a></li>\n'
        f'    <li><a href="{prefixo}../dados.html">Dados</a></li>\n'
        "  </ul></nav>\n</header>\n"
    )


def pagina_lab(lab: dict) -> str:
    caps = lab["capitulos"]
    cap0 = f"{caps[0]:02d}"
    rot_caps = "Cap. " + ", ".join(str(c) for c in caps) if len(caps) > 1 else f"Cap. {caps[0]}"
    figuras = "\n".join(
        f'      <figure>\n        <canvas id="{gid}" role="img" aria-label="{html.escape(leg)}">'
        f"</canvas>\n        <figcaption>{html.escape(leg)}</figcaption>\n      </figure>"
        for gid, leg in lab["graficos"]
    )
    eqs = "\n".join(f"      <p>$${e}$$</p>" for e in lab["equacoes"])
    scripts = ["../../js/econ.js", "../../js/grafico.js", "../../js/ui.js"]
    if lab["dados"]:
        scripts.append("../../js/dados.js")
    scripts.append("lab.js")
    tags = "\n".join(f'<script src="{s}"></script>' for s in scripts)
    capitulos = "\n".join(
        f'        <li><a href="../../../capitulos/cap{c:02d}.html">ECO-CH{c:02d} — '
        f"{html.escape(META['capitulos'][f'{c:02d}']['titulo'])}</a> · "
        f'<a href="../../../python/capitulos/cap{c:02d}/exemplo.ipynb">notebook</a></li>'
        for c in caps
    )
    return (
        cabeca(lab["titulo"], "../../css/lab.css")
        + topo("../../")
        + f'<main id="conteudo" class="lab">\n  <p class="trilha"><a href="../../index.html">'
        f"Laboratórios</a> › {html.escape(lab['titulo'])}</p>\n"
        f"  <h1>{html.escape(lab['titulo'])}</h1>\n"
        f'  <p class="meta">{rot_caps} · Gujarati e Porter (2011), Seções {lab["secoes"]}</p>\n'
        f'  <section class="cartao" aria-labelledby="t-conceito">\n'
        f'    <h2 id="t-conceito">Conceito</h2>\n    {lab["conceito"]}\n{eqs}\n  </section>\n'
        '  <div class="grade">\n'
        '    <section class="cartao" aria-labelledby="t-param">\n'
        '      <h2 id="t-param">Parâmetros</h2>\n      <div id="parametros"></div>\n'
        '      <h2>Execução</h2>\n      <div id="controles"></div>\n    </section>\n'
        '    <section class="cartao painel-grafico" aria-labelledby="t-graf">\n'
        f'      <h2 id="t-graf">Simulação</h2>\n{figuras}\n    </section>\n  </div>\n'
        '  <section class="cartao" aria-labelledby="t-res">\n'
        '    <h2 id="t-res">Resultados</h2>\n'
        '    <div id="resultados" aria-live="polite"></div>\n  </section>\n'
        '  <section class="cartao" aria-labelledby="t-obs">\n'
        f'    <h2 id="t-obs">O que observar</h2>\n    {lab["observar"]}\n  </section>\n'
        '  <section class="cartao" aria-labelledby="t-rel">\n'
        '    <h2 id="t-rel">Relação com a aula e o código</h2>\n    <ul>\n'
        f"{capitulos}\n    </ul>\n"
        '    <p class="nota">Os cálculos deste laboratório usam '
        "<code>laboratorios/js/econ.js</code>, validado contra o statsmodels em "
        "<code>tests/laboratorios/</code>.</p>\n"
        "  </section>\n</main>\n"
        f'<footer class="rodape">Econometria — UNIFOR · Material sob CC BY-NC-SA 4.0 · '
        f'código sob MIT · <a href="../../../python/capitulos/cap{cap0}/exemplo.ipynb">'
        "notebook do capítulo</a></footer>\n"
        f"{tags}\n</body>\n</html>\n"
    )


def indice() -> str:
    itens = "\n".join(
        f'    <article class="cartao">\n      <h3><a href="modulos/{lab["slug"]}/index.html">'
        f"{html.escape(lab['titulo'])}</a></h3>\n"
        f"      <p>{html.escape(lab['resumo'])}</p>\n      <p>"
        + "".join(f'<span class="etiqueta">Cap. {c}</span>' for c in lab["capitulos"])
        + "</p>\n    </article>"
        for lab in LABS
    )
    return (
        cabeca("Laboratórios interativos", "css/lab.css", com_katex=False)
        + topo("")
        + '<main id="conteudo">\n  <h1>Laboratórios interativos</h1>\n'
        "  <p>Simulações que executam os cálculos de verdade (MQO, testes, Monte Carlo) no "
        "navegador. Cada laboratório tem parâmetros, execução passo a passo, controle de "
        "velocidade e reinício, e indica o capítulo, as seções do livro e o notebook "
        "correspondentes.</p>\n"
        f'  <div class="cartoes">\n{itens}\n  </div>\n</main>\n'
        '<footer class="rodape">Econometria — UNIFOR</footer>\n</body>\n</html>\n'
    )


def dados_js() -> str:
    nomes = sorted({d for lab in LABS for d in lab["dados"]})
    bases = {}
    for n in nomes:
        colecao = "livro" if n.startswith("tabela_") else "didaticos"
        df = pd.read_csv(RAIZ / "dados" / colecao / f"{n}.csv")
        bases[n] = {c: df[c].tolist() for c in df.columns}
    corpo = json.dumps(bases, ensure_ascii=False, separators=(",", ":"))
    return (
        "/* Gerado por scripts/gerar_laboratorios.py a partir de dados/. Não edite à mão. */\n"
        f"globalThis.DADOS = {corpo};\n"
    )


def main() -> int:
    alvos = {LAB / "index.html": indice(), LAB / "js" / "dados.js": dados_js()}
    for lab in LABS:
        alvos[LAB / "modulos" / lab["slug"] / "index.html"] = pagina_lab(lab)
    difs = [p for p, s in alvos.items() if not p.exists() or p.read_text("utf-8") != s]
    if "--check" in sys.argv:
        faltam = [
            lab["slug"] for lab in LABS if not (LAB / "modulos" / lab["slug"] / "lab.js").exists()
        ]
        for p in difs:
            print(f"desatualizado: {p.relative_to(RAIZ)}")
        for s in faltam:
            print(f"falta lab.js: laboratorios/modulos/{s}")
        return 1 if difs or faltam else 0
    for p in difs:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(alvos[p], encoding="utf-8")
    print(f"{len(LABS)} laboratórios; {len(difs)} arquivo(s) atualizado(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
