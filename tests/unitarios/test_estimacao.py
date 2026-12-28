import numpy as np
import pytest
import statsmodels.api as sm

from econometria.estimacao import mqo_simples


@pytest.fixture
def amostra():
    rng = np.random.default_rng(2026)
    X = rng.uniform(6, 18, size=40)
    Y = 1.5 + 0.7 * X + rng.normal(0, 1.2, size=40)
    return X, Y


def test_coincide_com_statsmodels(amostra):
    X, Y = amostra
    r = mqo_simples(X, Y)
    sm_res = sm.OLS(Y, sm.add_constant(X)).fit()
    np.testing.assert_allclose([r.beta1_hat, r.beta2_hat], sm_res.params, rtol=1e-10)
    np.testing.assert_allclose([r.ep_beta1, r.ep_beta2], sm_res.bse, rtol=1e-10)
    assert r.r2 == pytest.approx(sm_res.rsquared, rel=1e-10)
    assert r.sigma2_hat == pytest.approx(sm_res.scale, rel=1e-10)
    assert r.sqr == pytest.approx(sm_res.ssr, rel=1e-10)
    assert r.sqe == pytest.approx(sm_res.ess, rel=1e-10)
    assert r.sqt == pytest.approx(sm_res.centered_tss, rel=1e-10)
    assert r.gl == sm_res.df_resid


def test_identidade_sqt(amostra):
    r = mqo_simples(*amostra)
    assert r.sqt == pytest.approx(r.sqe + r.sqr)


def test_exemplo_da_docstring():
    r = mqo_simples([1, 2, 3, 4], [2, 4, 5, 8])
    assert r.beta2_hat == pytest.approx(1.9)
    assert r.beta1_hat == pytest.approx(0.0)


def test_variancia_nula_de_x():
    with pytest.raises(ValueError, match="variância nula de X"):
        mqo_simples([5, 5, 5, 5], [1, 2, 3, 4])


def test_amostra_pequena():
    with pytest.raises(ValueError, match="ao menos 3"):
        mqo_simples([1, 2], [3, 4])


def test_valores_ausentes():
    with pytest.raises(ValueError, match="ausentes"):
        mqo_simples([1, 2, np.nan, 4], [1, 2, 3, 4])


def test_tamanhos_diferentes():
    with pytest.raises(ValueError, match="tamanhos diferentes"):
        mqo_simples([1, 2, 3], [1, 2, 3, 4])
