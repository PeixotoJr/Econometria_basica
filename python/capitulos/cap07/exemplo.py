# %% [markdown]
# # ECO-CH07 — Regressão múltipla: salário, escolaridade e experiência
#
# **Problema econômico.** Qual o efeito de um ano a mais de estudo sobre o salário,
# **mantida a experiência constante**? E por que esse efeito difere da regressão simples?
#
# **Modelo.** $Y_i=\beta_1+\beta_2X_{2i}+\beta_3X_{3i}+u_i$. Coeficientes parciais;
# $R^2$ e $\bar R^2$; teorema de Frisch-Waugh; correlações parciais; Cobb-Douglas
# $\ln Y=\beta_1+\beta_2\ln L+\beta_3\ln K$; custo cúbico (Gujarati, Seções 7.1 a 7.11).
#
# **Hipóteses.** MCRL com ausência de colinearidade exata entre os regressores.
#
# **Dados.** Didáticos: `salario_educ_exper` (12 trabalhadores), `cobb_douglas` e
# `custo_producao` (simulados, semente 7).
#
# **Limitações.** "Mantido constante" é estatístico, não experimental; variáveis
# omitidas continuam podendo viesar os coeficientes (Cap. 13).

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
import statsmodels.formula.api as smf

from econometria import dados
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Regressões múltipla e simples, FWL, correlações parciais, Cobb-Douglas e custo."""
    w = dados.carregar("salario_educ_exper")
    m = smf.ols("salario ~ educ + exper", w).fit()
    s = smf.ols("salario ~ educ", w).fit()
    aux = smf.ols("exper ~ educ", w).fit()
    e_ed = smf.ols("educ ~ exper", w).fit().resid
    e_sa = smf.ols("salario ~ exper", w).fit().resid
    r12, r13, r23 = w.salario.corr(w.educ), w.salario.corr(w.exper), w.educ.corr(w.exper)
    x2, x3, y = (w[c] - w[c].mean() for c in ("educ", "exper", "salario"))
    z = (w - w.mean()) / w.std()
    padr = smf.ols("salario ~ educ + exper - 1", z).fit()
    r = {
        "b1": m.params["Intercept"],
        "b2": m.params["educ"],
        "b3": m.params["exper"],
        "ep1": m.bse["Intercept"],
        "ep2": m.bse["educ"],
        "ep3": m.bse["exper"],
        "R2": m.rsquared,
        "R2_aj": m.rsquared_adj,
        "sqr": m.ssr,
        "sigma2": m.ssr / 9,
        "simples_b2": s.params["educ"],
        "simples_ep2": s.bse["educ"],
        "simples_R2": s.rsquared,
        "simples_R2_aj": s.rsquared_adj,
        "r23": r23,
        "r12": r12,
        "r13": r13,
        "b32": aux.params["educ"],
        "media_sal": w.salario.mean(),
        "media_educ": w.educ.mean(),
        "media_exper": w.exper.mean(),
        "Sx2y": (x2 * y).sum(),
        "Sx3y": (x3 * y).sum(),
        "Sx2x2": (x2 * x2).sum(),
        "Sx3x3": (x3 * x3).sum(),
        "Sx2x3": (x2 * x3).sum(),
        "fwl": (e_ed * e_sa).sum() / (e_ed**2).sum(),
        "r12_3": (r12 - r13 * r23) / np.sqrt((1 - r13**2) * (1 - r23**2)),
        "r13_2": (r13 - r12 * r23) / np.sqrt((1 - r12**2) * (1 - r23**2)),
        "fator_fiv": 1 / (1 - r23**2),
        "previsao": m.params @ [1, 16, 10],
        "padr_educ": padr.params["educ"],
        "padr_exper": padr.params["exper"],
    }
    cd = dados.carregar("cobb_douglas")
    mc = smf.ols("np.log(Y) ~ np.log(L) + np.log(K)", cd).fit()
    r.update(
        cd_b1=mc.params.iloc[0],
        cd_b2=mc.params.iloc[1],
        cd_b3=mc.params.iloc[2],
        cd_ep2=mc.bse.iloc[1],
        cd_ep3=mc.bse.iloc[2],
        cd_R2=mc.rsquared,
        cd_escala=mc.params.iloc[1] + mc.params.iloc[2],
    )
    c = dados.carregar("custo_producao")
    q = c["quantidade"].to_numpy(float)
    mp = sm.OLS(c["custo"].to_numpy(), np.column_stack([np.ones(10), q, q**2, q**3])).fit()
    b = mp.params
    q_min = -b[2] / (3 * b[3])
    r.update(
        custo_b0=b[0],
        custo_b1=b[1],
        custo_b2=b[2],
        custo_b3=b[3],
        custo_R2=mp.rsquared,
        custo_q_min=q_min,
        custo_cmg_min=b[1] + 2 * b[2] * q_min + 3 * b[3] * q_min**2,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Regressão múltipla (n = 12)")
    print(f"Sal = {num(r['b1'], 2)} + {num(r['b2'], 3)} Educ + {num(r['b3'], 3)} Exper")
    print(f"ep:  ({num(r['ep1'], 3)})   ({num(r['ep2'], 3)})        ({num(r['ep3'], 3)})")
    print(f"R² = {num(r['R2'], 4)}; R² ajustado = {num(r['R2_aj'], 4)}")
    titulo("Regressão simples e Frisch-Waugh")
    print(
        f"só educação: {num(r['simples_b2'], 3)} (ep {num(r['simples_ep2'], 3)}); "
        f"R² ajustado = {num(r['simples_R2_aj'], 3)}"
    )
    print(f"r23 = {num(r['r23'], 2)}; b32 = {num(r['b32'], 3)}; FWL = {num(r['fwl'], 4)}")
    titulo("Cobb-Douglas e custo cúbico")
    print(
        f"ln Y = {num(r['cd_b1'], 3)} + {num(r['cd_b2'], 3)} ln L + {num(r['cd_b3'], 3)} ln K;"
        f" soma = {num(r['cd_escala'], 3)}"
    )
    print(
        f"custo: {num(r['custo_b0'], 2)} + {num(r['custo_b1'], 2)}Q {num(r['custo_b2'], 3)}Q²"
        f" + {num(r['custo_b3'], 4)}Q³; custo marginal mínimo em Q = "
        f"{num(r['custo_q_min'], 2)}"
    )
    titulo("Interpretação")
    print(
        f"Com a experiência fixa, um ano de estudo vale R$ {num(r['b2'], 2)}/h a mais, em média."
    )
    print(
        f"Na regressão simples o efeito cai para {num(r['simples_b2'], 2)}: quem estuda mais "
        "tem menos experiência (r23 < 0)."
    )
    print(f"A soma das elasticidades ({num(r['cd_escala'], 3)}) indica retornos ~constantes.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
