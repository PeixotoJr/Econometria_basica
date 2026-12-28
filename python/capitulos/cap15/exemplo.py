# %% [markdown]
# # ECO-CH15 — Resposta qualitativa: MPL, logit, probit e Poisson
#
# **Problema econômico.** Como a nota de um candidato afeta a probabilidade de
# aprovação em um processo seletivo?
#
# **Modelo.** MPL $P_i=\beta_1+\beta_2X_i$; logit $P_i=1/(1+e^{-Z_i})$; probit
# $P_i=\Phi(Z_i)$, com $Z_i=\beta_1+\beta_2X_i$, estimados por máxima verossimilhança;
# razão de chances $e^{\beta_2}$; efeitos marginais; logit agrupado por MQP; modelo de
# Poisson para contagens (Gujarati, Seções 15.1 a 15.12).
#
# **Hipóteses.** Observações independentes; forma funcional logística (ou normal) para
# a probabilidade.
#
# **Dados.** `dados/didaticos/aprovacao_selecao.csv` (simulada, semente 15, $n=300$).
# A contagem para o Poisson é simulada a seguir na mesma sequência de sorteios.
#
# **Limitações.** O MPL pode prever probabilidades fora de $[0,1]$; coeficientes de
# logit e probit não são efeitos marginais; pseudo-$R^2$ não se compara ao $R^2$ do MQO.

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


def contagens_poisson():
    """Refaz os sorteios da semente 15 e gera a contagem do exemplo de Poisson."""
    rng = np.random.default_rng(15)
    nota = rng.uniform(4, 10, 300)
    rng.binomial(1, 1 / (1 + np.exp(-(-6 + 0.9 * np.round(nota, 1)))))
    rng.uniform(0, 10, 200)  # sorteio sem uso, mantido para reproduzir os slides
    x = np.round(rng.uniform(0, 10, 200), 0)
    return x, rng.poisson(np.exp(0.2 + 0.15 * x))


# %%
def resultados() -> dict:
    """Estima MPL, logit e probit; efeitos marginais, previsões e Poisson."""
    c = dados.carregar("aprovacao_selecao")
    lg = smf.logit("aprov ~ nota", c).fit(disp=0)
    pb = smf.probit("aprov ~ nota", c).fit(disp=0)
    mpl = smf.ols("aprov ~ nota", c).fit()
    mplr = smf.ols("aprov ~ nota", c).fit(cov_type="HC1")
    acertos = ((lg.predict() > 0.5).astype(int) == c.aprov).mean()
    r = {
        "lg_b1": lg.params.iloc[0],
        "lg_b2": lg.params.iloc[1],
        "lg_ep1": lg.bse.iloc[0],
        "lg_ep2": lg.bse.iloc[1],
        "lg_z": lg.tvalues.iloc[1],
        "pseudo_R2": lg.prsquared,
        "llf": lg.llf,
        "llnull": lg.llnull,
        "lr": lg.llr,
        "pb_b1": pb.params.iloc[0],
        "pb_b2": pb.params.iloc[1],
        "pb_ep2": pb.bse.iloc[1],
        "pb_pseudo_R2": pb.prsquared,
        "razao_logit_probit": lg.params.iloc[1] / pb.params.iloc[1],
        "mpl_b1": mpl.params.iloc[0],
        "mpl_b2": mpl.params.iloc[1],
        "mpl_ep2": mpl.bse.iloc[1],
        "mpl_ep2_robusto": mplr.bse.iloc[1],
        "mpl_R2": mpl.rsquared,
        "mpl_min": mpl.fittedvalues.min(),
        "mpl_max": mpl.fittedvalues.max(),
        "mpl_acima_1": int((mpl.fittedvalues > 1).sum()),
        "razao_chances": np.exp(lg.params.iloc[1]),
        "em_media_logit": lg.get_margeff(at="mean").margeff[0],
        "em_media_probit": pb.get_margeff(at="mean").margeff[0],
        "em_medio_logit": lg.get_margeff().margeff[0],
        "media_nota": c.nota.mean(),
        "taxa_aprov": c.aprov.mean(),
        "acertos": 100 * acertos,
    }
    for x in (6, 7, 8, 9):
        novo = pd.DataFrame({"nota": [x]})
        r[f"p_logit_{x}"] = float(lg.predict(novo).iloc[0])
        r[f"p_probit_{x}"] = float(pb.predict(novo).iloc[0])
        r[f"p_mpl_{x}"] = float(mpl.params @ [1, x])
    xp, yp = contagens_poisson()
    po = sm.GLM(yp, sm.add_constant(xp), family=sm.families.Poisson()).fit()
    r.update(
        poisson_b1=po.params[0],
        poisson_b2=po.params[1],
        poisson_ep2=po.bse[1],
        poisson_irr=np.exp(po.params[1]),
        poisson_media=yp.mean(),
        poisson_var=yp.var(),
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Logit (n = 300)")
    print(
        f"L = {num(r['lg_b1'], 3)} + {num(r['lg_b2'], 3)} Nota; ep ({num(r['lg_ep1'], 3)}) "
        f"({num(r['lg_ep2'], 3)}); z = {num(r['lg_z'], 2)}"
    )
    print(f"pseudo-R² = {num(r['pseudo_R2'], 2)}; acertos = {num(r['acertos'], 0)}%")
    print(
        f"razão de chances = {num(r['razao_chances'], 2)}; efeito marginal na média = "
        f"{num(r['em_media_logit'], 3)}"
    )
    titulo("Probit e MPL")
    print(
        f"probit: b2 = {num(r['pb_b2'], 3)}; razão logit/probit = "
        f"{num(r['razao_logit_probit'], 2)}"
    )
    print(f"MPL: P prevista entre {num(r['mpl_min'], 2)} e {num(r['mpl_max'], 2)}")
    titulo("Probabilidades previstas")
    for x in (6, 7, 8, 9):
        print(
            f"nota {x}: logit {num(r[f'p_logit_{x}'], 3)}, probit {num(r[f'p_probit_{x}'], 3)}"
            f", MPL {num(r[f'p_mpl_{x}'], 3)}"
        )
    titulo("Poisson")
    print(f"b2 = {num(r['poisson_b2'], 4)}; razão de taxas = {num(r['poisson_irr'], 3)}")
    titulo("Interpretação")
    print(
        f"Um ponto a mais na nota multiplica as chances de aprovação por "
        f"{num(r['razao_chances'], 2)};"
    )
    print(
        f"na nota média, eleva a probabilidade em cerca de "
        f"{num(100 * r['em_media_logit'], 1)} p.p."
    )


# %%
if __name__ == "__main__":
    relatorio(resultados())
