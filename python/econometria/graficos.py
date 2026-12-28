"""Gráficos padronizados para as aulas, em Matplotlib.

Todas as funções recebem um ``matplotlib.axes.Axes`` opcional e o devolvem,
para que possam ser combinadas em figuras com vários painéis.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from numpy.typing import ArrayLike

# Cores do template Beamer UNIFOR (slides/libs/unifor_format.cls).
CORES = {
    "azul": "#132190",  # blue_theme  RGB(19, 33, 144)
    "verde": "#00923E",  # green_ufc  RGB(0, 146, 62)
    "vermelho": "#D70000",  # red     RGB(215, 0, 0)
    "cinza": "#6E6E6E",
}


def _eixo(ax: Axes | None) -> Axes:
    return ax if ax is not None else plt.subplots(figsize=(6, 4))[1]


def dispersao_com_reta(
    X: ArrayLike,
    Y: ArrayLike,
    ax: Axes | None = None,
    rotulo_x: str = "X",
    rotulo_y: str = "Y",
) -> Axes:
    r"""Diagrama de dispersão com a reta de MQO :math:`\hat Y_i=\hat\beta_1+\hat\beta_2X_i`."""
    from econometria.estimacao import mqo_simples

    X, Y = np.asarray(X, float), np.asarray(Y, float)
    r = mqo_simples(X, Y)
    ax = _eixo(ax)
    ax.scatter(X, Y, color=CORES["azul"], alpha=0.75, label="observações")
    grade = np.linspace(X.min(), X.max(), 100)
    sinal = "+" if r.beta2_hat >= 0 else "−"
    ax.plot(
        grade,
        r.beta1_hat + r.beta2_hat * grade,
        color=CORES["vermelho"],
        label=f"FRA: {r.beta1_hat:.3f} {sinal} {abs(r.beta2_hat):.3f}X  (r² = {r.r2:.3f})",
    )
    ax.set_xlabel(rotulo_x)
    ax.set_ylabel(rotulo_y)
    ax.legend(frameon=False)
    return ax


def residuos_vs_ajustados(resultado, ax: Axes | None = None) -> Axes:
    r"""Resíduos :math:`\hat u_i` contra valores ajustados :math:`\hat Y_i` (Seção 11.5)."""
    ax = _eixo(ax)
    ax.scatter(resultado.fittedvalues, resultado.resid, color=CORES["azul"], alpha=0.75)
    ax.axhline(0, color=CORES["cinza"], lw=1)
    ax.set_xlabel(r"$\hat{Y}_i$")
    ax.set_ylabel(r"$\hat{u}_i$")
    return ax


def correlograma(serie: ArrayLike, defasagens: int = 20, ax: Axes | None = None) -> Axes:
    r"""FAC amostral com bandas de :math:`\pm 1{,}96/\sqrt{n}` (Gujarati, Seção 21.8)."""
    z = np.asarray(serie, float)
    z = z[~np.isnan(z)]
    n = z.size
    if defasagens >= n:
        raise ValueError(f"defasagens ({defasagens}) deve ser menor que n ({n})")
    d = z - z.mean()
    gama0 = np.sum(d**2)
    rho = np.array([np.sum(d[k:] * d[: n - k]) / gama0 for k in range(1, defasagens + 1)])
    ax = _eixo(ax)
    ax.bar(range(1, defasagens + 1), rho, color=CORES["azul"], width=0.4)
    banda = 1.96 / np.sqrt(n)
    for b in (banda, -banda):
        ax.axhline(b, color=CORES["vermelho"], ls="--", lw=1)
    ax.axhline(0, color=CORES["cinza"], lw=1)
    ax.set_xlabel("defasagem $k$")
    ax.set_ylabel(r"$\hat{\rho}_k$")
    return ax
