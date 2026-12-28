import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan, het_white
from statsmodels.stats.stattools import jarque_bera as sm_jb

from econometria import diagnostico as dg


@pytest.fixture
def heterocedastico():
    rng = np.random.default_rng(11)
    n = 200
    X = rng.uniform(1, 10, n)
    Y = 2 + 0.5 * X + rng.normal(0, 0.3 * X)  # dp proporcional a X
    return sm.OLS(Y, sm.add_constant(X)).fit()


@pytest.fixture
def homocedastico():
    rng = np.random.default_rng(12)
    n = 200
    X = rng.uniform(1, 10, n)
    Y = 2 + 0.5 * X + rng.normal(0, 1, n)
    return sm.OLS(Y, sm.add_constant(X)).fit()


def test_breusch_pagan_igual_statsmodels(heterocedastico):
    t = dg.breusch_pagan(heterocedastico)
    lm, p, _, _ = het_breuschpagan(heterocedastico.resid, heterocedastico.model.exog)
    assert (t.estatistica, t.valor_p) == pytest.approx((lm, p))
    assert t.gl == 1
    assert t.rejeita(0.01)


def test_white_igual_statsmodels(heterocedastico):
    t = dg.white(heterocedastico)
    lm, p, _, _ = het_white(heterocedastico.resid, heterocedastico.model.exog)
    assert (t.estatistica, t.valor_p) == pytest.approx((lm, p))
    assert t.gl == 2  # X e X^2


def test_nao_rejeita_sob_homocedasticidade(homocedastico):
    assert not dg.breusch_pagan(homocedastico).rejeita(0.01)


def test_jarque_bera_igual_statsmodels(homocedastico):
    t = dg.jarque_bera(homocedastico)
    jb, p, _, _ = sm_jb(homocedastico.resid)
    assert (t.estatistica, t.valor_p) == pytest.approx((jb, p))


def test_durbin_watson_ar1():
    rng = np.random.default_rng(3)
    n, rho = 500, 0.8
    e = rng.normal(size=n)
    u = np.zeros(n)
    for t in range(1, n):
        u[t] = rho * u[t - 1] + e[t]
    X = np.arange(n, dtype=float)
    res = sm.OLS(1 + 0.1 * X + u, sm.add_constant(X)).fit()
    d = dg.durbin_watson(res)
    assert d == pytest.approx(2 * (1 - rho), abs=0.15)


def test_fiv_cresce_com_correlacao():
    rng = np.random.default_rng(5)
    n = 300
    x2 = rng.normal(size=n)
    baixa = pd.DataFrame({"x2": x2, "x3": rng.normal(size=n)})
    alta = pd.DataFrame({"x2": x2, "x3": 0.95 * x2 + 0.1 * rng.normal(size=n)})
    fiv_baixa = dg.fiv(sm.add_constant(baixa))
    fiv_alta = dg.fiv(sm.add_constant(alta))
    assert list(fiv_baixa.index) == ["x2", "x3"]
    assert fiv_baixa.max() < 1.2
    assert fiv_alta.min() > 10


def test_fiv_formula_dois_regressores():
    # Com dois regressores, FIV = 1 / (1 - r23^2) (Gujarati, Seção 10.5).
    rng = np.random.default_rng(8)
    x2 = rng.normal(size=100)
    x3 = 0.6 * x2 + rng.normal(size=100)
    r23 = np.corrcoef(x2, x3)[0, 1]
    f = dg.fiv(sm.add_constant(pd.DataFrame({"x2": x2, "x3": x3})))
    assert f["x2"] == pytest.approx(1 / (1 - r23**2))


def test_colinearidade_perfeita():
    x2 = np.arange(10.0)
    X = sm.add_constant(pd.DataFrame({"x2": x2, "x3": 2 * x2 + 1}))
    with pytest.raises(ValueError, match="colinearidade perfeita"):
        dg.fiv(X)


def test_amostra_menor_que_parametros():
    X = np.ones((3, 4))
    with pytest.raises(ValueError, match="n=3, k=4"):
        dg.checar_posto(X)


def test_fiv_exige_constante():
    rng = np.random.default_rng(1)
    with pytest.raises(ValueError, match="constante"):
        dg.fiv(pd.DataFrame(rng.normal(size=(20, 2)), columns=["a", "b"]))


def test_bp_exige_intercepto():
    rng = np.random.default_rng(2)
    X = rng.uniform(1, 5, 50)
    res = sm.OLS(2 * X + rng.normal(size=50), X).fit()
    with pytest.raises(ValueError, match="intercepto"):
        dg.breusch_pagan(res)


def test_resumo(heterocedastico):
    tab = dg.resumo(heterocedastico)
    assert list(tab["teste"]) == ["Breusch-Pagan", "White", "Jarque-Bera", "Durbin-Watson (d)"]
