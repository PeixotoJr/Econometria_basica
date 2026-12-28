"""Formatação de resultados no padrão brasileiro, usada pelos exemplos."""

from __future__ import annotations

import math
from decimal import ROUND_HALF_UP, Decimal


def num(x: float, casas: int = 4) -> str:
    """Formata ``x`` com ``casas`` decimais e vírgula decimal.

    Exemplos
    --------
    >>> num(0.72409, 4)
    '0,7241'
    >>> num(-1234.5, 1)
    '-1234,5'
    >>> num(7.674999999999997, 2)  # 7,675 com ruído de ponto flutuante
    '7,68'

    Arredonda "metade para cima" depois de descartar o ruído de ponto flutuante
    (12 algarismos significativos). Assim o resultado não depende do processador
    nem da biblioteca de álgebra linear, e segue a convenção usada nos slides.
    """
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "nan"
    if isinstance(x, float) and math.isinf(x):
        return "inf" if x > 0 else "-inf"
    limpo = Decimal(f"{float(x):.12g}")
    texto = f"{limpo.quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP):f}"
    if texto.startswith("-") and set(texto[1:]) <= set("0.") and float(texto) == 0:
        texto = texto[1:]  # evita "-0,00"
    return texto.replace(".", ",")


def titulo(texto: str) -> None:
    """Imprime um título de seção do relatório."""
    print(f"\n== {texto} ==")


def linha(rotulo: str, valor: float, casas: int = 4) -> None:
    """Imprime ``rotulo: valor`` com formatação brasileira."""
    print(f"{rotulo}: {num(valor, casas)}")
