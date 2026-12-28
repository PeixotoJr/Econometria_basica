# %% [markdown]
# # ECO-CH03 — MQO: salário e escolaridade
#
# **Problema econômico.** Quanto vale, em salário-hora, um ano a mais de estudo?
#
# **Modelo.** $Y_i=\beta_1+\beta_2X_i+u_i$, com $Y$ = salário-hora médio (US\$) e
# $X$ = anos de estudo. Estimadores de MQO: $\hat\beta_2=\sum x_iy_i/\sum x_i^2$,
# $\hat\beta_1=\bar Y-\hat\beta_2\bar X$; $\hat\sigma^2=\sum\hat u_i^2/(n-2)$
# (Gujarati, Seções 3.1 a 3.6).
#
# **Hipóteses.** As sete hipóteses do MCRL (Seção 3.2); sob elas, MQO é MELNT
# (teorema de Gauss-Markov). A simulação de Monte Carlo compara MQO com um
# estimador linear não viesado alternativo (inclinação entre os extremos).
#
# **Dados.** `dados/livro/tabela_3_2_salario_educacao.csv` (Tabela 3.2 do livro, $n=13$).
#
# **Limitações.** Dados agregados (médias por escolaridade): o $r^2$ alto não se
# repete em microdados. Experiência, sexo e região ficaram de fora (Caps. 7 e 13);
# o coeficiente mede associação, não efeito causal.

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

from econometria import dados
from econometria.estimacao import mqo_simples
from econometria.relatorio import linha, num, titulo

SEMENTE = 3
REPLICACOES = 10_000


# %%
def resultados() -> dict:
    """MQO pelas fórmulas e pelo statsmodels; Monte Carlo de Gauss-Markov."""
    d = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    X, Y = d["educ"].to_numpy(float), d["salario"].to_numpy(float)
    x, y = X - X.mean(), Y - Y.mean()
    manual = mqo_simples(X, Y)
    m = sm.OLS(Y, sm.add_constant(X)).fit()

    rng = np.random.default_rng(SEMENTE)
    b2_mqo, b2_ext = np.empty(REPLICACOES), np.empty(REPLICACOES)
    for k in range(REPLICACOES):
        Yr = 1 + 0.72 * X + rng.normal(0, np.sqrt(0.9), X.size)  # FRP conhecida
        b2_mqo[k] = (x * (Yr - Yr.mean())).sum() / (x**2).sum()
        b2_ext[k] = (Yr[-1] - Yr[0]) / (X[-1] - X[0])
    return {
        "media_y": Y.mean(),
        "soma_xy": float((x * y).sum()),
        "soma_x2": float((x * x).sum()),
        "beta1": m.params[0],
        "beta2": m.params[1],
        "ep_beta1": m.bse[0],
        "ep_beta2": m.bse[1],
        "r2": m.rsquared,
        "r": np.sqrt(m.rsquared),
        "sqr": m.ssr,
        "sqt": m.centered_tss,
        "sqe": m.ess,
        "sigma2": m.scale,
        "sigma": np.sqrt(m.scale),
        "soma_resid": float(m.resid.sum()),
        "dif_manual": abs(manual.beta2_hat - m.params[1]),
        "mc_media_mqo": b2_mqo.mean(),
        "mc_dp_mqo": b2_mqo.std(),
        "mc_media_ext": b2_ext.mean(),
        "mc_dp_ext": b2_ext.std(),
        "dp_teorico_mqo": np.sqrt(0.9 / 182),
        "dp_teorico_ext": np.sqrt(2 * 0.9 / 144),
    }


# %%
def relatorio(r: dict) -> None:
    titulo("Somas")
    linha("média de Y", r["media_y"], 4)
    linha("soma x*y", r["soma_xy"], 4)
    linha("soma x²", r["soma_x2"], 0)
    titulo("Regressão por MQO")
    print(f"Ŷ = {num(r['beta1'], 4)} + {num(r['beta2'], 4)} X")
    print(f"ep: ({num(r['ep_beta1'], 4)}) ({num(r['ep_beta2'], 4)})")
    linha("r²", r["r2"], 4)
    linha("SQR", r["sqr"], 4)
    linha("SQT", r["sqt"], 4)
    linha("sigma² estimado", r["sigma2"], 4)
    # a diferença é da ordem do epsilon da máquina e varia com o processador
    acordo = "coincidem" if r["dif_manual"] < 1e-10 else f"diferem em {r['dif_manual']:.1e}"
    print(f"Fórmulas do livro e statsmodels {acordo} (tolerância 1e-10).")
    titulo(f"Monte Carlo ({REPLICACOES} amostras, semente {SEMENTE})")
    print(
        f"MQO: média {num(r['mc_media_mqo'], 4)}, dp {num(r['mc_dp_mqo'], 4)} "
        f"(teórico {num(r['dp_teorico_mqo'], 4)})"
    )
    print(
        f"Extremos: média {num(r['mc_media_ext'], 4)}, dp {num(r['mc_dp_ext'], 4)} "
        f"(teórico {num(r['dp_teorico_ext'], 4)})"
    )
    titulo("Interpretação")
    print(
        f"Um ano a mais de estudo está associado a US$ {num(r['beta2'], 2)} a mais no "
        "salário-hora médio."
    )
    print(f"{num(100 * r['r2'], 0)}% da variação do salário médio é explicada pela escolaridade.")
    print("Os dois estimadores são não viesados, mas o de MQO tem menor variância (Gauss-Markov).")


# %%
if __name__ == "__main__":
    relatorio(resultados())
