"""Ferramenta de apoio: procura nos slides os números produzidos por um exemplo.

Para cada chave de ``resultados()`` do capítulo, tenta formatar o valor com 6 a 0
casas decimais (vírgula decimal) e informa em que formato ele aparece no ``.tex``
da aula. Serve para montar ``tests/reprodutibilidade/valores_slides.json``; a
verificação em si é feita pelo pytest.

Uso:
    python scripts/sugerir_valores.py 03          # mostra as correspondências
    python scripts/sugerir_valores.py --gravar    # regrava o JSON para os 22 capítulos

Com ``--gravar``, só entram números com pelo menos dois algarismos significativos,
para evitar correspondências casuais (como "0,5"). Revise o arquivo gerado.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "python"))


def carregar_exemplo(cap: str):
    caminho = RAIZ / "python" / "capitulos" / f"cap{cap}" / "exemplo.py"
    spec = importlib.util.spec_from_file_location(f"exemplo_cap{cap}", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def texto_slides(cap: str) -> str:
    """Texto do .tex da aula com o separador decimal normalizado."""
    tex = next(RAIZ.glob(f"aulas/*/*/slides/cap{cap}_aula.tex")).read_text(encoding="utf-8")
    tex = tex.replace("{,}", ",").replace("\\,", " ").replace("$", " ")
    return re.sub(r"\\mathbf\{([^{}]*)\}", r"\1", tex)


def aparece(valor: str, tex: str) -> bool:
    """O número aparece isolado (sem dígitos colados antes ou depois)."""
    alvo = re.escape(valor.lstrip("-"))
    return re.search(rf"(?<![\d,]){alvo}(?![\d])", tex) is not None


def formatar(v: float, casas: int) -> str:
    """Número com vírgula decimal e, a partir de 1.000, ponto como separador de milhar."""
    s = f"{v:,.{casas}f}" if abs(v) >= 1000 else f"{v:.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def sugerir(cap: str) -> list[dict]:
    r = carregar_exemplo(cap).resultados()
    tex = texto_slides(cap)
    saida = []
    for chave, v in r.items():
        if not isinstance(v, (int, float)):
            continue
        achou = None
        for casas in range(7, -1, -1):
            s = formatar(v, casas)
            if s.lstrip("-") in {"0", "1", "2", "3", "4", "5", "0,0", "1,0"}:
                continue
            if aparece(s, tex):
                achou = {"chave": chave, "slide": s, "casas": casas}
                break
        saida.append(achou or {"chave": chave, "slide": None, "valor": v})
    return saida


def significativos(s: str) -> int:
    return len(s.replace("-", "").replace(".", "").replace(",", "").lstrip("0"))


def gravar() -> None:
    saida = {}
    for n in range(1, 23):
        cap = f"{n:02d}"
        itens = [i for i in sugerir(cap) if i.get("slide") and significativos(i["slide"]) >= 2]
        saida[cap] = [
            {"chave": i["chave"], "slide": i["slide"], "casas": i["casas"]} for i in itens
        ]
    destino = RAIZ / "tests" / "reprodutibilidade" / "valores_slides.json"
    destino.write_text(json.dumps(saida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{sum(map(len, saida.values()))} valores gravados em {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--gravar"]:
        gravar()
    else:
        for item in sugerir(sys.argv[1]):
            print(json.dumps(item, ensure_ascii=False))
