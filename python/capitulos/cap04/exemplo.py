# %% [markdown]
# # ECO-CH04 — Normalidade, máxima verossimilhança e distribuição amostral
#
# **Problema econômico.** Para testar se o retorno da educação é, por exemplo, maior
# que 0,60, precisamos conhecer a distribuição de $\hat\beta_2$. O que garante isso?
#
# **Modelo.** MCRLN: $u_i\sim N(0,\sigma^2)$ independentes. Então
# $\hat\beta_2\sim N(\beta_2,\sigma^2/\sum x_i^2)$ e $(n-2)\hat\sigma^2/\sigma^2\sim\chi^2_{n-2}$.
# Por MV, $\tilde\beta=\hat\beta_{MQO}$ e $\tilde\sigma^2=\sum\hat u_i^2/n$ (Gujarati,
# Seções 4.1 a 4.4 e Apêndice 4A).
#
# **Hipóteses.** As do MCRL mais a normalidade dos erros.
#
# **Dados.** Tabela 3.2 do livro (`dados/livro/tabela_3_2_salario_educacao.csv`) e
# simulações com semente 4: teorema central do limite (soma de 12 uniformes) e
# distribuição de $\hat\beta_2$ com erros normais e assimétricos.
#
# **Limitações.** A normalidade é necessária para a inferência exata em amostras
# pequenas, não para estimar; com erros assimétricos e $n=13$ a aproximação ainda é
# razoável, mas não exata.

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
from scipy import stats
from statsmodels.stats.stattools import jarque_bera

from econometria import dados
from econometria.relatorio import linha, num, titulo

SEMENTE = 4


# %%
def resultados() -> dict:
    """sigma² por MQO e MV, ln L, probabilidade com Z, qui-quadrado e simulações."""
    d = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    X, Y = d["educ"].to_numpy(float), d["salario"].to_numpy(float)
    n = X.size
    m = sm.OLS(Y, sm.add_constant(X)).fit()
    sig2_mv = m.ssr / n
    z = (m.params[1] - 0.6) / (1 / np.sqrt(182))
    jb, p_jb, _, _ = jarque_bera(m.resid)
    q025, q975 = stats.chi2.ppf([0.025, 0.975], n - 2)

    rng = np.random.default_rng(SEMENTE)
    u = rng.uniform(-0.5, 0.5, (100_000, 12)).sum(axis=1)  # TCL
    sim = {}
    x = X - X.mean()
    for dist in ("normal", "exp"):
        b = np.empty(20_000)
        for k in range(b.size):
            e = rng.normal(0, 1, n) if dist == "normal" else rng.exponential(1, n) - 1
            b[k] = (x * (1 + 0.72 * X + e)).sum() / (x * x).sum()
        zb = (b - 0.72) / np.sqrt(1 / 182)
        sim[dist] = (b.mean(), b.std(), stats.skew(b), (np.abs(zb) > 1.96).mean())
    return {
        "sqr": m.ssr,
        "sigma2_mqo": m.ssr / (n - 2),
        "sigma2_mv": sig2_mv,
        "razao_gl": (n - 2) / n,
        "llf": m.llf,
        "llf_formula": -n / 2 * (np.log(2 * np.pi * sig2_mv) + 1),
        "ep_conhecido": 1 / np.sqrt(182),
        "z": z,
        "p_z": 1 - stats.norm.cdf(z),
        "jb": jb,
        "p_jb": p_jb,
        "chi2_025": q025,
        "chi2_975": q975,
        "p_s2_maior_1_5": 1 - stats.chi2.cdf(11 * 1.5, 11),
        "tcl_var": u.var(),
        "tcl_curtose": stats.kurtosis(u, fisher=False),
        "tcl_frac_196": (np.abs(u) < 1.96).mean(),
        "normal_dp": sim["normal"][1],
        "normal_rejeicao": sim["normal"][3],
        "exp_dp": sim["exp"][1],
        "exp_assimetria": sim["exp"][2],
        "exp_rejeicao": sim["exp"][3],
    }


# %%
def relatorio(r: dict) -> None:
    titulo("sigma²: MQO × MV (n = 13)")
    linha("MQO, SQR/(n-2)", r["sigma2_mqo"], 4)
    linha("MV, SQR/n", r["sigma2_mv"], 4)
    linha("razão (n-2)/n", r["razao_gl"], 3)
    linha("ln L máximo (statsmodels)", r["llf"], 2)
    linha("ln L pela fórmula", r["llf_formula"], 2)
    titulo("Probabilidade com sigma conhecido (beta2 = 0,60, sigma = 1)")
    linha("ep de beta2", r["ep_conhecido"], 4)
    linha("Z", r["z"], 2)
    linha("P(Z >= z)", r["p_z"], 3)
    titulo("Qui-quadrado com 11 gl")
    print(f"quantis 2,5% e 97,5%: {num(r['chi2_025'], 3)} e {num(r['chi2_975'], 2)}")
    titulo(f"Simulações (semente {SEMENTE})")
    print(
        f"TCL: soma de 12 uniformes tem variância {num(r['tcl_var'], 3)} e curtose "
        f"{num(r['tcl_curtose'], 3)}; {num(100 * r['tcl_frac_196'], 1)}% em |u| < 1,96"
    )
    print(
        f"erros normais: dp(b2) = {num(r['normal_dp'], 4)}, rejeição a 5% = "
        f"{num(r['normal_rejeicao'], 4)}"
    )
    print(
        f"erros assimétricos: dp(b2) = {num(r['exp_dp'], 4)}, assimetria = "
        f"{num(r['exp_assimetria'], 3)}, rejeição = {num(r['exp_rejeicao'], 4)}"
    )
    titulo("Interpretação")
    print(
        f"Se beta2 fosse 0,60, uma estimativa >= 0,7241 ocorreria em {num(100 * r['p_z'], 1)}%"
        " das amostras."
    )
    print("O MV subestima sigma² em amostras pequenas; o viés some quando n cresce.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
