"""Formatação de resultados no padrão brasileiro, usada pelos exemplos."""

from __future__ import annotations

import math


def num(x: float, casas: int = 4) -> str:
    """Formata ``x`` com ``casas`` decimais e vírgula decimal.

    Exemplos
    --------
    >>> num(0.72409, 4)
    '0,7241'
    >>> num(-1234.5, 1)
    '-1234,5'
    """
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "nan"
    return f"{x:.{casas}f}".replace(".", ",")


def titulo(texto: str) -> None:
    """Imprime um título de seção do relatório."""
    print(f"\n== {texto} ==")


def linha(rotulo: str, valor: float, casas: int = 4) -> None:
    """Imprime ``rotulo: valor`` com formatação brasileira."""
    print(f"{rotulo}: {num(valor, casas)}")
