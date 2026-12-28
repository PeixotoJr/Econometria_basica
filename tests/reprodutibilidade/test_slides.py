"""Os números exibidos nos slides coincidem com a saída do código.

Para cada capítulo, ``valores_slides.json`` lista as chaves de ``resultados()`` e o
texto exato que aparece no ``.tex`` da aula. O teste verifica duas coisas:

1. o valor calculado, arredondado às casas exibidas, é o número do slide
   (tolerância: meia unidade da última casa);
2. o número está de fato no ``.tex`` (o slide não foi editado sem o JSON).
"""

import importlib.util
import json
import re
from functools import cache
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
VALORES = json.loads((Path(__file__).parent / "valores_slides.json").read_text("utf-8"))
CASOS = [(cap, item) for cap, itens in VALORES.items() for item in itens]

pytestmark = pytest.mark.reprodutibilidade


@cache
def resultados(cap: str) -> dict:
    caminho = RAIZ / "python" / "capitulos" / f"cap{cap}" / "exemplo.py"
    spec = importlib.util.spec_from_file_location(f"exemplo_cap{cap}", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.resultados()


@cache
def texto(cap: str) -> str:
    tex = next(RAIZ.glob(f"aulas/*/*/slides/cap{cap}_aula.tex")).read_text("utf-8")
    tex = tex.replace("{,}", ",").replace("\\,", " ").replace("$", " ")
    return re.sub(r"\\mathbf\{([^{}]*)\}", r"\1", tex)


def para_float(s: str) -> float:
    return float(s.replace(".", "").replace(",", "."))


def test_todos_os_capitulos_tem_valores():
    assert sorted(VALORES) == [f"{n:02d}" for n in range(1, 23)]
    assert all(len(v) >= 5 for v in VALORES.values())


@pytest.mark.parametrize("cap,item", CASOS, ids=[f"cap{c}-{i['chave']}" for c, i in CASOS])
def test_numero_do_slide(cap, item):
    valor = float(resultados(cap)[item["chave"]])
    esperado = para_float(item["slide"])
    tolerancia = 0.5 * 10 ** (-item["casas"]) + 1e-12
    assert abs(valor - esperado) <= tolerancia, (
        f"cap{cap}/{item['chave']}: código = {valor!r}, slide = {item['slide']}"
    )
    alvo = re.escape(item["slide"].lstrip("-"))
    assert re.search(rf"(?<![\d,]){alvo}(?![\d])", texto(cap)), (
        f"'{item['slide']}' não aparece mais no .tex do capítulo {cap}"
    )
