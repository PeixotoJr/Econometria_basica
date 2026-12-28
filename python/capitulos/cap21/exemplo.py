# %% [markdown]
# # ECO-CH21 — Raiz unitária, regressão espúria e cointegração
#
# **Problema econômico.** Duas séries macroeconômicas que crescem no tempo parecem
# fortemente relacionadas. A relação é real ou espúria?
#
# **Modelo.** Passeio aleatório $Y_t=Y_{t-1}+u_t$; Dickey-Fuller aumentado
# $\Delta Y_t=\beta_1+\delta Y_{t-1}+\sum\alpha_i\Delta Y_{t-i}+\varepsilon_t$; correlograma
# e Ljung-Box; regressão espúria ($R^2>d$); cointegração de Engle-Granger; modelo de
# correção de erro $\Delta Y_t=\alpha_0+\alpha_1\Delta X_t+\alpha_2\hat u_{t-1}+\varepsilon_t$
# (Gujarati, Seções 21.1 a 21.11).
#
# **Hipóteses.** Séries geradas por processos conhecidos (simulação).
#
# **Dados.** `dados/didaticos/series_raiz_unitaria.csv` (semente 21, $T=150$); o
# Monte Carlo de regressões espúrias usa a mesma semente, continuando a sequência.
#
# **Limitações.** Os testes de raiz unitária têm baixo poder perto de $\rho=1$; o
# resultado depende da inclusão de constante e tendência.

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
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import acf, adfuller, coint

from econometria import dados
from econometria.relatorio import num, titulo

REPLICACOES = 1000


def rng_apos_series():
    """Gerador da semente 21 depois dos sorteios que criaram as séries da base."""
    rng = np.random.default_rng(21)
    for _ in range(5):
        rng.normal(size=150)
    return rng


# %%
def resultados() -> dict:
    """DFA, espúria, cointegração, correlogramas, TE × DE, DF manual, MCE e Monte Carlo."""
    s = dados.carregar("series_raiz_unitaria")
    pa1, pa2, y = s.pa1.to_numpy(), s.pa2.to_numpy(), s.y.to_numpy()
    r = {}
    for nome, serie in (("nivel", pa1), ("dif", np.diff(pa1))):
        t, p, *_ = adfuller(serie, regression="c", autolag="AIC")
        r[f"adf_{nome}_tau"], r[f"adf_{nome}_p"] = float(t), float(p)
    esp = sm.OLS(pa2, sm.add_constant(pa1)).fit()
    r.update(
        esp_b=esp.params[1],
        esp_t=esp.tvalues[1],
        esp_R2=esp.rsquared,
        esp_d=sm.stats.durbin_watson(esp.resid),
    )
    cy, cz = coint(y, pa1), coint(pa2, pa1)
    r.update(coint_y_tau=cy[0], coint_y_p=cy[1], coint_pa2_tau=cz[0], coint_pa2_p=cz[1])
    a, ad = acf(pa1, nlags=10), acf(np.diff(pa1), nlags=10)
    r.update(
        acf_nivel_1=a[1],
        acf_nivel_10=a[10],
        acf_dif_1=ad[1],
        lb_nivel=float(acorr_ljungbox(pa1, lags=[10]).iloc[0, 0]),
        lb_dif=float(acorr_ljungbox(np.diff(pa1), lags=[10]).iloc[0, 0]),
    )
    for nome in ("te", "de"):
        t, p, _, _, crit, _ = adfuller(s[nome], regression="ct", autolag="AIC")
        r[f"{nome}_tau"], r[f"{nome}_p"] = float(t), float(p)
    r["crit_ct_5"] = float(crit["5%"])
    df = sm.OLS(np.diff(pa1), sm.add_constant(pa1[:-1])).fit()
    r.update(df_delta=df.params[1], df_tau=df.tvalues[1])
    e = sm.OLS(y, sm.add_constant(pa1)).fit()
    u = e.resid
    ecm = sm.OLS(np.diff(y), sm.add_constant(np.column_stack([np.diff(pa1), u[:-1]]))).fit()
    r.update(
        coint_b1=e.params[0],
        coint_b2=e.params[1],
        ecm_a1=ecm.params[1],
        ecm_a2=ecm.params[2],
        ecm_t_a2=ecm.tvalues[2],
    )
    rng = rng_apos_series()
    rej = 0
    for _ in range(REPLICACOES):
        x1, x2 = np.cumsum(rng.normal(size=100)), np.cumsum(rng.normal(size=100))
        rej += abs(sm.OLS(x2, sm.add_constant(x1)).fit().tvalues[1]) > 1.98
    r["taxa_espuria"] = 100 * rej / REPLICACOES
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Dickey-Fuller aumentado (com constante)")
    print(f"passeio em nível: tau = {num(r['adf_nivel_tau'], 2)}, p = {num(r['adf_nivel_p'], 2)}")
    print(f"primeira diferença: tau = {num(r['adf_dif_tau'], 2)}")
    titulo("Regressão espúria (pa2 sobre pa1, independentes)")
    print(
        f"b = {num(r['esp_b'], 2)}; t = {num(r['esp_t'], 2)}; R² = {num(r['esp_R2'], 2)}; "
        f"d = {num(r['esp_d'], 2)}"
    )
    titulo("Cointegração (Engle-Granger)")
    print(
        f"y e pa1: tau = {num(r['coint_y_tau'], 2)}; pa2 e pa1: tau = "
        f"{num(r['coint_pa2_tau'], 2)} (p = {num(r['coint_pa2_p'], 2)})"
    )
    print(f"MCE: alfa2 = {num(r['ecm_a2'], 3)} (t = {num(r['ecm_t_a2'], 2)})")
    titulo(f"Monte Carlo ({REPLICACOES} pares de passeios independentes, n = 100)")
    print(f"|t| > 1,98 em {num(r['taxa_espuria'], 1)}% das regressões")
    titulo("Interpretação")
    print("O passeio é I(1); pa2 e pa1 não têm relação, mas o t é enorme: regressão espúria.")
    print("y e pa1 são cointegradas: a regressão em nível tem sentido, e o MCE corrige desvios.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
