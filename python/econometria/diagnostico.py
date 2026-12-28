"""Diagnóstico de regressões (Gujarati, Caps. 10 a 13).

Funções finas sobre ``statsmodels`` com nomes e saídas em português.
Todas recebem um resultado ajustado de ``statsmodels`` (``RegressionResults``)
ou a matriz de regressores, conforme o caso.
"""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan, het_white
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson as _dw


class Teste(NamedTuple):
    """Resultado de um teste de hipótese."""

    nome: str
    estatistica: float
    valor_p: float
    gl: float | tuple[float, float] | None = None

    def rejeita(self, alfa: float = 0.05) -> bool:
        """Indica se :math:`H_0` é rejeitada ao nível ``alfa``."""
        return self.valor_p < alfa


def _exog(resultado) -> np.ndarray:
    return np.asarray(resultado.model.exog, dtype=float)


def _tem_constante(exog: np.ndarray) -> bool:
    return bool(np.any(np.ptp(exog, axis=0) == 0))


def checar_posto(X: pd.DataFrame | np.ndarray) -> None:
    """Verifica colinearidade perfeita e ``n > k`` na matriz de regressores.

    Exceções
    --------
    ValueError
        Se ``n <= k`` ou se o posto de X for menor que o número de colunas
        (colinearidade perfeita; Gujarati, Seção 10.2).
    """
    M = np.asarray(X, dtype=float)
    if M.ndim != 2:
        raise ValueError("X deve ser uma matriz (n x k)")
    n, k = M.shape
    if n <= k:
        raise ValueError(f"amostra menor ou igual ao número de parâmetros: n={n}, k={k}")
    posto = np.linalg.matrix_rank(M)
    if posto < k:
        raise ValueError(
            f"colinearidade perfeita: posto(X)={posto} < k={k}; algum regressor é "
            "combinação linear exata dos demais"
        )


def fiv(X: pd.DataFrame) -> pd.Series:
    r"""Fator de inflação da variância (FIV, *VIF*) de cada regressor.

    :math:`\text{FIV}_j = 1/(1-R_j^2)`, em que :math:`R_j^2` vem da regressão
    auxiliar de :math:`X_j` nos demais regressores (Gujarati, Seção 10.7).

    Parâmetros
    ----------
    X : pandas.DataFrame
        Regressores **com** a coluna de constante (por exemplo, de
        ``statsmodels.api.add_constant``). A constante não entra no resultado.

    Retorna
    -------
    pandas.Series
        FIV por regressor, indexado pelo nome da coluna.
    """
    if not isinstance(X, pd.DataFrame):
        X = pd.DataFrame(X)
    checar_posto(X)
    M = X.to_numpy(dtype=float)
    constantes = np.ptp(M, axis=0) == 0
    if not constantes.any():
        raise ValueError("inclua a constante em X (statsmodels.api.add_constant)")
    cols = [j for j in range(M.shape[1]) if not constantes[j]]
    valores = [variance_inflation_factor(M, j) for j in cols]
    return pd.Series(valores, index=X.columns[cols], name="FIV")


def durbin_watson(resultado) -> float:
    r"""Estatística :math:`d` de Durbin-Watson (Gujarati, Seção 12.6).

    :math:`d=\sum_{t=2}^n(\hat u_t-\hat u_{t-1})^2/\sum\hat u_t^2\approx 2(1-\hat\rho)`.
    """
    return float(_dw(np.asarray(resultado.resid)))


def breusch_pagan(resultado) -> Teste:
    r"""Teste de Breusch-Pagan(-Godfrey) para heterocedasticidade (Seção 11.5).

    Usa a versão :math:`nR^2` da regressão auxiliar de :math:`\hat u_i^2` nos
    regressores do modelo, com distribuição :math:`\chi^2_{k-1}` sob :math:`H_0`.
    """
    exog = _exog(resultado)
    if not _tem_constante(exog):
        raise ValueError("o modelo precisa ter intercepto para o teste de Breusch-Pagan")
    lm, p, _, _ = het_breuschpagan(resultado.resid, exog)
    return Teste("Breusch-Pagan", float(lm), float(p), exog.shape[1] - 1)


def white(resultado) -> Teste:
    r"""Teste geral de heterocedasticidade de White (Seção 11.5).

    Regressão auxiliar de :math:`\hat u_i^2` nos regressores, seus quadrados e
    produtos cruzados; estatística :math:`nR^2\sim\chi^2`.
    """
    exog = _exog(resultado)
    if not _tem_constante(exog):
        raise ValueError("o modelo precisa ter intercepto para o teste de White")
    lm, p, _, _ = het_white(resultado.resid, exog)
    i, j = np.triu_indices(exog.shape[1])
    auxiliar = exog[:, i] * exog[:, j]  # regressores, quadrados e produtos cruzados
    gl = int(np.linalg.matrix_rank(auxiliar)) - 1
    return Teste("White", float(lm), float(p), gl)


def jarque_bera(resultado) -> Teste:
    r"""Teste de normalidade de Jarque-Bera dos resíduos (Seção 5.12).

    :math:`JB = n\left[\frac{S^2}{6}+\frac{(K-3)^2}{24}\right]\sim\chi^2_2`.
    """
    u = np.asarray(resultado.resid, dtype=float)
    n = u.size
    s = stats.skew(u)
    k = stats.kurtosis(u, fisher=False)
    jb = n * (s**2 / 6 + (k - 3) ** 2 / 24)
    return Teste("Jarque-Bera", float(jb), float(stats.chi2.sf(jb, 2)), 2)


def resumo(resultado) -> pd.DataFrame:
    """Tabela com os principais diagnósticos de resíduos de um modelo MQO."""
    linhas = [breusch_pagan(resultado), white(resultado), jarque_bera(resultado)]
    df = pd.DataFrame(
        [(t.nome, t.estatistica, t.valor_p, t.gl) for t in linhas],
        columns=["teste", "estatistica", "valor_p", "gl"],
    )
    dw = pd.DataFrame(
        [("Durbin-Watson (d)", durbin_watson(resultado), np.nan, None)], columns=df.columns
    )
    return pd.concat([df, dw], ignore_index=True)
