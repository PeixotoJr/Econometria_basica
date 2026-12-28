r"""Estimadores de MQO da regressão de duas variáveis (Gujarati, Cap. 3).

As fórmulas seguem a notação do livro, com desvios em minúsculas
(:math:`x_i = X_i - \bar X`):

.. math::

    \hat\beta_2 = \frac{\sum x_i y_i}{\sum x_i^2}, \qquad
    \hat\beta_1 = \bar Y - \hat\beta_2 \bar X, \qquad
    \hat\sigma^2 = \frac{\sum \hat u_i^2}{n-2}.

O objetivo é didático: conferir à mão o que ``statsmodels`` calcula.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike


@dataclass(frozen=True)
class ResultadoMQO:
    """Resultado da regressão simples por MQO."""

    beta1_hat: float
    beta2_hat: float
    ep_beta1: float
    ep_beta2: float
    sigma2_hat: float
    r2: float
    sqt: float
    sqe: float
    sqr: float
    n: int

    @property
    def gl(self) -> int:
        """Graus de liberdade dos resíduos, :math:`n-2`."""
        return self.n - 2


def _validar(X: ArrayLike, Y: ArrayLike) -> tuple[np.ndarray, np.ndarray]:
    X = np.asarray(X, dtype=float)
    Y = np.asarray(Y, dtype=float)
    if X.ndim != 1 or Y.ndim != 1:
        raise ValueError("X e Y devem ser vetores unidimensionais")
    if X.shape != Y.shape:
        raise ValueError(f"X e Y com tamanhos diferentes: {X.size} e {Y.size}")
    if np.isnan(X).any() or np.isnan(Y).any():
        raise ValueError("há valores ausentes (NaN) em X ou Y; trate-os antes de estimar")
    if X.size < 3:
        raise ValueError(
            f"amostra com n={X.size}: são necessárias ao menos 3 observações "
            "(2 parâmetros e 1 grau de liberdade para estimar sigma^2)"
        )
    if np.ptp(X) == 0:
        raise ValueError(
            "variância nula de X: todos os valores de X são iguais e beta2 não é "
            "identificado (hipótese de variabilidade em X, Gujarati, Seção 3.2)"
        )
    return X, Y


def mqo_simples(X: ArrayLike, Y: ArrayLike) -> ResultadoMQO:
    r"""Estima :math:`Y_i=\beta_1+\beta_2X_i+u_i` por MQO com as fórmulas do livro.

    Parâmetros
    ----------
    X, Y : array_like
        Regressor e regressando, com o mesmo tamanho ``n >= 3``.

    Retorna
    -------
    ResultadoMQO

    Exceções
    --------
    ValueError
        Tamanhos diferentes, valores ausentes, ``n < 3`` ou variância nula de X.

    Exemplos
    --------
    >>> r = mqo_simples([1, 2, 3, 4], [2, 4, 5, 8])
    >>> round(r.beta2_hat, 4)
    1.9
    """
    X, Y = _validar(X, Y)
    n = X.size
    x, y = X - X.mean(), Y - Y.mean()
    soma_x2 = float(np.sum(x**2))
    beta2 = float(np.sum(x * y) / soma_x2)
    beta1 = float(Y.mean() - beta2 * X.mean())
    residuos = Y - (beta1 + beta2 * X)
    sqr = float(np.sum(residuos**2))
    sqt = float(np.sum(y**2))
    sqe = sqt - sqr
    sigma2 = sqr / (n - 2)
    ep2 = float(np.sqrt(sigma2 / soma_x2))
    ep1 = float(np.sqrt(sigma2 * np.sum(X**2) / (n * soma_x2)))
    r2 = sqe / sqt if sqt > 0 else float("nan")
    return ResultadoMQO(beta1, beta2, ep1, ep2, sigma2, r2, sqt, sqe, sqr, n)
