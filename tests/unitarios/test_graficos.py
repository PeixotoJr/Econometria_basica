import matplotlib

matplotlib.use("Agg")

import numpy as np  # noqa: E402
import pytest  # noqa: E402
import statsmodels.api as sm  # noqa: E402

from econometria import graficos  # noqa: E402


def test_dispersao_com_reta():
    rng = np.random.default_rng(4)
    X = rng.uniform(0, 10, 30)
    ax = graficos.dispersao_com_reta(X, 1 + 2 * X + rng.normal(size=30))
    assert len(ax.lines) == 1
    assert "FRA" in ax.get_legend().get_texts()[1].get_text()


def test_residuos_vs_ajustados():
    rng = np.random.default_rng(6)
    X = rng.uniform(0, 10, 30)
    res = sm.OLS(1 + X + rng.normal(size=30), sm.add_constant(X)).fit()
    ax = graficos.residuos_vs_ajustados(res)
    assert len(ax.collections) == 1


def test_correlograma_igual_statsmodels():
    from statsmodels.tsa.stattools import acf

    rng = np.random.default_rng(9)
    z = np.cumsum(rng.normal(size=120))
    ax = graficos.correlograma(z, defasagens=10)
    alturas = [p.get_height() for p in ax.patches]
    np.testing.assert_allclose(alturas, acf(z, nlags=10, fft=False)[1:], rtol=1e-10)


def test_correlograma_defasagens_demais():
    with pytest.raises(ValueError, match="menor que n"):
        graficos.correlograma(np.arange(5.0), defasagens=5)
