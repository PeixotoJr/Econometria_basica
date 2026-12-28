# %% [markdown]
# # ECO-CH10 — Multicolinearidade: consumo, renda e riqueza
#
# **Problema econômico.** O consumo depende da renda e da riqueza. Quando as duas
# andam juntas, é possível separar seus efeitos?
#
# **Modelo.** $Y_i=\beta_1+\beta_2X_{2i}+\beta_3X_{3i}+u_i$;
# $\operatorname{var}(\hat\beta_2)=\sigma^2/[\sum x_{2i}^2(1-r_{23}^2)]$;
# FIV $=1/(1-R_j^2)$; índice de condição; medidas corretivas (Gujarati, Seções 10.1
# a 10.9; Exemplo 10.1).
#
# **Hipóteses.** MCRL; colinearidade alta, mas não perfeita.
#
# **Dados.** `dados/livro/tabela_10_5_consumo_renda_riqueza.csv` (Tabela 10.5 do livro).
#
# **Limitações.** Multicolinearidade é um problema da amostra, não do estimador (MQO
# continua MELNT); excluir uma variável relevante troca imprecisão por viés.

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
from econometria.diagnostico import fiv
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Regressão, FIV, índice de condição, sensibilidade e medidas corretivas."""
    c = dados.carregar("tabela_10_5_consumo_renda_riqueza", colecao="livro")
    m = smf.ols("consumo ~ renda + riqueza", c).fit()
    X = sm.add_constant(c[["renda", "riqueza"]])
    f = fiv(X)
    Z = X.values / np.sqrt((X.values**2).sum(0))
    ev = np.linalg.eigvalsh(Z.T @ Z)
    aux = smf.ols("riqueza ~ renda", c).fit()
    s_renda = smf.ols("consumo ~ renda", c).fit()
    s_riq = smf.ols("consumo ~ riqueza", c).fit()
    d9 = smf.ols("consumo ~ renda + riqueza", c.drop(9)).fit()
    c2 = c.assign(Z=c.renda + 0.1 * c.riqueza)
    mr = smf.ols("consumo ~ Z", c2).fit()
    dif = c.diff().dropna()
    md = smf.ols("consumo ~ renda + riqueza", dif).fit()
    ic = m.conf_int()
    return {
        "b1": m.params.iloc[0],
        "b2": m.params.iloc[1],
        "b3": m.params.iloc[2],
        "ep1": m.bse.iloc[0],
        "ep2": m.bse.iloc[1],
        "ep3": m.bse.iloc[2],
        "t2": m.tvalues.iloc[1],
        "t3": m.tvalues.iloc[2],
        "R2": m.rsquared,
        "R2_aj": m.rsquared_adj,
        "F": m.fvalue,
        "ic2_inf": ic.iloc[1, 0],
        "ic2_sup": ic.iloc[1, 1],
        "r23": c.renda.corr(c.riqueza),
        "r23_2": c.renda.corr(c.riqueza) ** 2,
        "fiv": f["renda"],
        "raiz_fiv": np.sqrt(f["renda"]),
        "aux_R2": aux.rsquared,
        "k_condicao": ev.max() / ev.min(),
        "indice_condicao": np.sqrt(ev.max() / ev.min()),
        "simples_renda": s_renda.params["renda"],
        "simples_renda_t": s_renda.tvalues["renda"],
        "simples_riqueza": s_riq.params["riqueza"],
        "simples_riqueza_t": s_riq.tvalues["riqueza"],
        "sem_ult_b2": d9.params.iloc[1],
        "sem_ult_b3": d9.params.iloc[2],
        "restr_bZ": mr.params["Z"],
        "restr_ep": mr.bse["Z"],
        "restr_b3": 0.1 * mr.params["Z"],
        "dif_b2": md.params.iloc[1],
        "dif_b3": md.params.iloc[2],
    }


# %%
def relatorio(r: dict) -> None:
    titulo("Regressão (Exemplo 10.1)")
    print(f"Y = {num(r['b1'], 2)} + {num(r['b2'], 4)} X2 {num(r['b3'], 4)} X3")
    print(
        f"ep: ({num(r['ep1'], 2)}) ({num(r['ep2'], 3)}) ({num(r['ep3'], 3)}); "
        f"t: {num(r['t2'], 2)} e {num(r['t3'], 2)}"
    )
    print(f"R² = {num(r['R2'], 3)}; F = {num(r['F'], 1)}")
    titulo("Diagnóstico")
    print(
        f"r23 = {num(r['r23'], 3)}; FIV = {num(r['fiv'], 0)}; "
        f"índice de condição = {num(r['indice_condicao'], 1)}"
    )
    print(
        f"regressões simples: renda {num(r['simples_renda'], 3)} (t = "
        f"{num(r['simples_renda_t'], 1)}); riqueza {num(r['simples_riqueza'], 4)} "
        f"(t = {num(r['simples_riqueza_t'], 1)})"
    )
    titulo("Medidas corretivas")
    print(f"restrição beta3 = 0,1 beta2: coeficiente {num(r['restr_bZ'], 4)}")
    print(f"primeiras diferenças: renda {num(r['dif_b2'], 4)}; riqueza {num(r['dif_b3'], 4)}")
    titulo("Interpretação")
    print("F altíssimo e nenhum t significativo: sintoma clássico de multicolinearidade.")
    print("A riqueza aparece com sinal negativo: os dados não separam os dois efeitos.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
