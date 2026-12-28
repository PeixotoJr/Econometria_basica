# %% [markdown]
# # ECO-CH22 — Previsão: Box-Jenkins, VAR e ARCH
#
# **Problema econômico.** Como prever uma série usando apenas o seu passado (e o de
# séries relacionadas)? E como modelar períodos de volatilidade alta?
#
# **Modelo.** Identificação de AR/MA pela FAC e FACP; estimação de ARIMA por máxima
# verossimilhança; diagnóstico de Ljung-Box; previsões com intervalos; VAR com escolha
# de defasagens pelo CIA, causalidade de Granger e resposta a impulso; teste ARCH-LM
# (Gujarati, Seções 22.1 a 22.11).
#
# **Hipóteses.** Séries estacionárias (ou diferenciadas); resíduos ruído branco.
#
# **Dados.** `dados/didaticos/serie_ar2.csv` (semente 13), `var_bivariado.csv`
# (semente 22) e `retornos_arch.csv` (semente 23). A série MA(1) da identificação é
# simulada com a semente 13, continuando a sequência da AR(2).
#
# **Limitações.** Previsões de modelos estacionários convergem para a média; os
# intervalos crescem com o horizonte. O VAR tem muitos parâmetros e pouca teoria.

# %%
import sys
from pathlib import Path

_base = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
RAIZ = next((p for p in [_base, *_base.parents] if (p / "pyproject.toml").exists()), None)
if RAIZ is None:  # Google Colab (ou outro ambiente sem o repositório): baixa uma cópia
    import subprocess

    RAIZ = Path.cwd() / "Econometria_basica"
    if not RAIZ.exists():
        _url = "https://github.com/PeixotoJr/Econometria_basica"
        subprocess.run(["git", "clone", "-q", "--depth", "1", _url, str(RAIZ)], check=True)
sys.path.insert(0, str(RAIZ / "python"))
# %%
import warnings

import numpy as np
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_ljungbox, het_arch
from statsmodels.tsa.api import VAR
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import acf, pacf

from econometria import dados
from econometria.relatorio import num, titulo


def serie_ma1():
    """MA(1) com theta = 0,6: sorteios da semente 13 após os da série AR(2)."""
    rng = np.random.default_rng(13)
    rng.normal(0, 1, 150)
    u = rng.normal(size=500)
    return u[1:] + 0.6 * u[:-1]


# %%
def resultados() -> dict:
    """FAC/FACP, escolha do ARIMA, previsão, VAR e ARCH."""
    warnings.filterwarnings("ignore", module="statsmodels")
    y = dados.carregar("serie_ar2").y.to_numpy()
    r = {}
    fac, facp = acf(y, nlags=3), pacf(y, nlags=3)
    for k in (1, 2, 3):
        r[f"fac_{k}"], r[f"facp_{k}"] = fac[k], facp[k]
    for nome, ordem in (
        ("ar1", (1, 0, 0)),
        ("ar2", (2, 0, 0)),
        ("arma11", (1, 0, 1)),
        ("ma2", (0, 0, 2)),
    ):
        r[f"aic_{nome}"] = ARIMA(y, order=ordem).fit().aic
    m = ARIMA(y, order=(2, 0, 0)).fit()
    lb = acorr_ljungbox(m.resid, lags=[10])
    fc = m.get_forecast(3)
    ic = fc.conf_int(alpha=0.05)
    r.update(
        mu=m.params[0],
        a1=m.params[1],
        a2=m.params[2],
        ep_a1=m.bse[1],
        ep_a2=m.bse[2],
        lb_q=float(lb.iloc[0, 0]),
        lb_p=float(lb.iloc[0, 1]),
        y_T1=y[-2],
        y_T=y[-1],
    )
    for h in range(3):
        r[f"prev_{h + 1}"] = fc.predicted_mean[h]
        r[f"prev_{h + 1}_inf"], r[f"prev_{h + 1}_sup"] = ic[h, 0], ic[h, 1]
    ma = serie_ma1()
    fac_ma, facp_ma = acf(ma, nlags=3), pacf(ma, nlags=3)
    r.update(ma_fac_1=fac_ma[1], ma_fac_2=fac_ma[2], ma_facp_1=facp_ma[1], ma_facp_2=facp_ma[2])

    Y = dados.carregar("var_bivariado")[["y1", "y2"]].to_numpy()
    v = VAR(Y).fit(maxlags=4, ic="aic")
    g = v.test_causality(0, [1], kind="f")
    irf = v.irf(4).irfs
    r.update(
        var_p=v.k_ar,
        var_a11=v.params[1, 0],
        var_a12=v.params[2, 0],
        var_a21=v.params[1, 1],
        var_a22=v.params[2, 1],
        var_granger_F=g.test_statistic,
        var_granger_p=g.pvalue,
        irf_1=irf[1, 0, 1],
        irf_2=irf[2, 0, 1],
    )

    ret = dados.carregar("retornos_arch").r.to_numpy()
    lm, p_lm, _, _ = het_arch(ret, nlags=1)
    a = sm.OLS(ret[1:] ** 2, sm.add_constant(ret[:-1] ** 2)).fit()
    r.update(
        arch_lm=lm, arch_p=p_lm, arch_a0=a.params[0], arch_a1=a.params[1], arch_t=a.tvalues[1]
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Identificação (AR(2) simulado)")
    print(
        "FAC: "
        + "; ".join(num(r[f"fac_{k}"], 2) for k in (1, 2, 3))
        + "   FACP: "
        + "; ".join(num(r[f"facp_{k}"], 2) for k in (1, 2, 3))
    )
    print(
        f"CIA: AR(1) {num(r['aic_ar1'], 1)}; AR(2) {num(r['aic_ar2'], 1)}; ARMA(1,1) "
        f"{num(r['aic_arma11'], 1)}"
    )
    titulo("Estimação, diagnóstico e previsão")
    print(
        f"mu = {num(r['mu'], 2)}; a1 = {num(r['a1'], 3)} ({num(r['ep_a1'], 3)}); "
        f"a2 = {num(r['a2'], 3)} ({num(r['ep_a2'], 3)}); Q(10) = {num(r['lb_q'], 2)}"
    )
    for h in (1, 2, 3):
        print(
            f"h = {h}: {num(r[f'prev_{h}'], 2)} [{num(r[f'prev_{h}_inf'], 2)}; "
            f"{num(r[f'prev_{h}_sup'], 2)}]"
        )
    titulo("VAR e ARCH")
    print(f"VAR({r['var_p']}): Granger y2 -> y1: F = {num(r['var_granger_F'], 2)}")
    print(f"ARCH-LM = {num(r['arch_lm'], 2)} (p = {num(r['arch_p'], 4)})")
    titulo("Interpretação")
    print("FAC decai e FACP corta após 2: AR(2), confirmado pelo CIA. As previsões voltam à")
    print("média e os intervalos alargam com o horizonte.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
