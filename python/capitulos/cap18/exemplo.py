# %% [markdown]
# # ECO-CH18 — Viés de simultaneidade no modelo keynesiano
#
# **Problema econômico.** Ao regredir o consumo na renda, o MQO estima bem a
# propensão marginal a consumir se a renda depende do próprio consumo?
#
# **Modelo.** $C_t=\beta_0+\beta_1Y_t+u_t$ e $Y_t=C_t+I_t$, com $I_t$ exógeno. Forma
# reduzida $Y_t=\beta_0/(1-\beta_1)+I_t/(1-\beta_1)+u_t/(1-\beta_1)$, logo
# $\operatorname{cov}(Y_t,u_t)\ne0$ e
# $\operatorname{plim}\hat\beta_1=\beta_1+(1-\beta_1)\sigma_u^2/(\sigma_I^2+\sigma_u^2)$
# (Gujarati, Seções 18.1 a 18.3).
#
# **Hipóteses.** $\beta_0=10$, $\beta_1=0{,}75$, $\sigma_I^2=20$, $\sigma_u^2=5$ na simulação.
#
# **Dados.** Simulação de Monte Carlo com semente 18 (não há base em `dados/`).
#
# **Limitações.** O viés não desaparece com $n$ grande: o MQO é inconsistente. As
# soluções (MQI, MQ2E) estão nos Caps. 19 e 20.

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

from econometria.relatorio import num, titulo

SEMENTE = 18
B0, B1 = 10, 0.75


def simular(rng, n):
    """Uma amostra do modelo keynesiano: devolve I, u, Y, C."""
    I = rng.normal(20, np.sqrt(20), n)
    u = rng.normal(0, np.sqrt(5), n)
    Y = (B0 + I + u) / (1 - B1)
    return I, u, Y, B0 + B1 * Y + u


# %%
def resultados() -> dict:
    """Distribuição do MQO para n = 20, 200 e 5000; MQI numa amostra com n = 40."""
    rng = np.random.default_rng(SEMENTE)
    r = {}
    for n, reps in ((20, 2000), (200, 2000), (5000, 200)):
        est = np.array([np.polyfit(*simular(rng, n)[2:], 1)[0] for _ in range(reps)])
        r[f"mqo_media_n{n}"], r[f"mqo_dp_n{n}"] = est.mean(), est.std()
    r["plim"] = B1 + (1 - B1) * 5 / (20 + 5)
    I, u, Y, C = simular(rng, 40)
    o = sm.OLS(C, sm.add_constant(Y)).fit()
    fy = sm.OLS(Y, sm.add_constant(I)).fit()
    fc = sm.OLS(C, sm.add_constant(I)).fit()
    b1_mqi = fc.params[1] / fy.params[1]
    r.update(
        amostra_mqo_b1=o.params[1],
        amostra_mqo_ep=o.bse[1],
        fr_y_b0=fy.params[0],
        fr_y_b1=fy.params[1],
        fr_c_b0=fc.params[0],
        fr_c_b1=fc.params[1],
        mqi_b1=b1_mqi,
        mqi_b0=fc.params[0] - b1_mqi * fy.params[0],
        corr_y_u=np.corrcoef(Y, u)[0, 1],
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo(f"MQO da PMgC (verdadeira {B1}; plim {num(r['plim'], 2)})")
    for n in (20, 200, 5000):
        print(f"n = {n:>4}: média {num(r[f'mqo_media_n{n}'], 4)}, dp {num(r[f'mqo_dp_n{n}'], 4)}")
    titulo("Uma amostra (n = 40)")
    print(
        f"MQO: {num(r['amostra_mqo_b1'], 4)}; MQI: {num(r['mqi_b1'], 4)}; "
        f"corr(Y, u) = {num(r['corr_y_u'], 2)}"
    )
    titulo("Interpretação")
    print("O MQO converge para 0,80, não para 0,75: aumentar a amostra só reduz a dispersão")
    print("em torno do valor errado. O MQI, pela forma reduzida, recupera a PMgC.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
