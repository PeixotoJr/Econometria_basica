# %% [markdown]
# # ECO-CH12 — Autocorrelação: erros AR(1)
#
# **Problema econômico.** Em séries temporais, choques persistem: um erro positivo
# hoje tende a ser seguido por outro amanhã. O que isso faz com MQO e como corrigir?
#
# **Modelo.** $Y_t=\beta_1+\beta_2X_t+u_t$ com $u_t=\rho u_{t-1}+\varepsilon_t$.
# Diagnóstico: estatística $d$ de Durbin-Watson, teste de Breusch-Godfrey e teste das
# carreiras (*runs*). Correção: ep de Newey-West, MQGF (Cochrane-Orcutt iterativo,
# `GLSAR`), primeiras diferenças e diferença generalizada (Gujarati, Seções 12.1 a 12.11).
#
# **Hipóteses.** MCRL exceto ausência de autocorrelação; na simulação, $\rho=0{,}7$.
#
# **Dados.** `dados/didaticos/serie_ar1.csv` (simulada, semente 12, $T=50$);
# especificação errada com semente 5 e Monte Carlo com semente 3.
#
# **Limitações.** "Autocorrelação" nos resíduos pode ser sintoma de variável omitida
# ou forma funcional errada (12.8): teste a especificação antes de corrigir.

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
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

from econometria import dados
from econometria.relatorio import num, titulo

REPLICACOES = 3000


# %%
def resultados() -> dict:
    """Diagnóstico e correção da autocorrelação; especificação errada; Monte Carlo."""
    s = dados.carregar("serie_ar1")
    T = len(s)
    m = smf.ols("y ~ x", s).fit()
    d = sm.stats.durbin_watson(m.resid)
    res = m.resid.to_numpy()
    bg1 = sm.stats.acorr_breusch_godfrey(m, nlags=1)
    sinais = (res > 0).astype(int)
    carreiras = 1 + np.sum(sinais[1:] != sinais[:-1])
    N1 = sinais.sum()
    N2 = T - N1
    Er = 2 * N1 * N2 / T + 1
    Vr = 2 * N1 * N2 * (2 * N1 * N2 - T) / (T**2 * (T - 1))
    nw = smf.ols("y ~ x", s).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    g = sm.GLSAR(s.y, sm.add_constant(s.x), rho=1)
    gr = g.iterative_fit(maxiter=20)
    fd = smf.ols("dy ~ dx - 1", pd.DataFrame({"dy": s.y.diff(), "dx": s.x.diff()}).dropna()).fit()
    rh = 1 - d / 2
    ys, xs = s.y.values[1:] - rh * s.y.values[:-1], s.x.values[1:] - rh * s.x.values[:-1]
    gd = sm.OLS(ys, sm.add_constant(xs)).fit()

    t = np.arange(1, 41.0)
    rng = np.random.default_rng(5)
    yq = 5 + 0.2 * t + 0.03 * t**2 + rng.normal(0, 1, 40)
    ml = sm.OLS(yq, sm.add_constant(t)).fit()
    mq = sm.OLS(yq, sm.add_constant(np.column_stack([t, t**2]))).fit()

    rng = np.random.default_rng(3)
    b, ep = np.empty(REPLICACOES), np.empty(REPLICACOES)
    for k in range(REPLICACOES):
        uu, ee = np.zeros(T), rng.normal(0, 1, T)
        xx, vv = np.zeros(T), rng.normal(0, 1, T)
        for tt in range(1, T):
            uu[tt] = 0.7 * uu[tt - 1] + ee[tt]
            xx[tt] = 0.7 * xx[tt - 1] + vv[tt]
        mm = sm.OLS(1 + 1.5 * xx + uu, sm.add_constant(xx)).fit()
        b[k], ep[k] = mm.params[1], mm.bse[1]
    return {
        "b1": m.params.iloc[0],
        "b2": m.params.iloc[1],
        "ep2": m.bse.iloc[1],
        "R2": m.rsquared,
        "d": d,
        "rho_d": rh,
        "rho_reg": np.sum(res[1:] * res[:-1]) / np.sum(res[:-1] ** 2),
        "bg1_lm": bg1[0],
        "bg1_p": bg1[1],
        "carreiras": carreiras,
        "N1": N1,
        "N2": N2,
        "E_carreiras": Er,
        "z_carreiras": (carreiras - Er) / np.sqrt(Vr),
        "nw_ep2": nw.bse.iloc[1],
        "glsar_b2": gr.params.iloc[1],
        "glsar_ep2": gr.bse.iloc[1],
        "glsar_rho": float(np.ravel(g.rho)[0]),
        "pd_b2": fd.params.iloc[0],
        "pd_ep2": fd.bse.iloc[0],
        "dg_b2": gd.params[1],
        "dg_ep2": gd.bse[1],
        "dg_b1": gd.params[0] / (1 - rh),
        "dg_d": sm.stats.durbin_watson(gd.resid),
        "linear_d": sm.stats.durbin_watson(ml.resid),
        "quad_d": sm.stats.durbin_watson(mq.resid),
        "mc_dp_b2": b.std(),
        "mc_media_ep": ep.mean(),
    }


# %%
def relatorio(r: dict) -> None:
    titulo("MQO e diagnóstico (T = 50)")
    print(f"y = {num(r['b1'], 3)} + {num(r['b2'], 3)} x (ep {num(r['ep2'], 3)})")
    print(
        f"d = {num(r['d'], 3)}; rho ≈ 1 - d/2 = {num(r['rho_d'], 2)}; "
        f"BG(1) LM = {num(r['bg1_lm'], 1)}"
    )
    print(
        f"carreiras: {r['carreiras']} (esperado {num(r['E_carreiras'], 1)}), "
        f"z = {num(r['z_carreiras'], 2)}"
    )
    titulo("Correções de beta2 (verdadeiro 1,5)")
    print(f"Newey-West: ep {num(r['nw_ep2'], 3)}")
    print(
        f"MQGF (GLSAR): {num(r['glsar_b2'], 3)} (ep {num(r['glsar_ep2'], 3)}), "
        f"rho = {num(r['glsar_rho'], 2)}"
    )
    print(
        f"primeiras diferenças: {num(r['pd_b2'], 3)}; diferença generalizada: {num(r['dg_b2'], 3)}"
    )
    titulo("Especificação errada")
    print(
        f"tendência linear em série quadrática: d = {num(r['linear_d'], 3)}; "
        f"modelo correto: d = {num(r['quad_d'], 3)}"
    )
    titulo(f"Monte Carlo ({REPLICACOES} amostras)")
    print(
        f"dp verdadeiro de b2 = {num(r['mc_dp_b2'], 3)}; ep usual médio = "
        f"{num(r['mc_media_ep'], 3)}"
    )
    titulo("Interpretação")
    print("Com rho > 0, o ep usual é otimista: os testes t ficam inflados.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
