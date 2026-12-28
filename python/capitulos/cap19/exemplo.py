# %% [markdown]
# # ECO-CH19 — Identificação e teste de simultaneidade de Hausman
#
# **Problema econômico.** Com dados de preço e quantidade de equilíbrio, é possível
# estimar a curva de oferta? E como saber se o preço é de fato endógeno?
#
# **Modelo.** Demanda $Q=\alpha_0+\alpha_1P+\alpha_2R+u_1$ e oferta
# $Q=\beta_0+\beta_1P+\beta_2C+u_2$; cada equação exclui uma predeterminada
# (identificação exata pela condição de ordem). Teste de Hausman: regredir $P$ em $R$ e
# $C$, obter $\hat v$ e testar seu coeficiente na equação de oferta (Gujarati,
# Seções 19.1 a 19.5).
#
# **Hipóteses.** $R$ e $C$ exógenos; $\alpha_2\ne0$ e $\beta_2\ne0$ (condição de posto).
#
# **Dados.** `dados/didaticos/oferta_demanda.csv` (semente 19, $n=100$; verdadeiros
# $\alpha=(100,-2,1)$ e $\beta=(10,3,-4)$).
#
# **Limitações.** O teste depende da validade dos instrumentos; com instrumentos
# fracos, ele perde poder.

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
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Forma reduzida do preço, teste de Hausman e MQO na oferta."""
    d = dados.carregar("oferta_demanda")
    est1 = sm.OLS(d.P, sm.add_constant(d[["R", "C"]])).fit()
    v = est1.resid
    haus = sm.OLS(d.Q, sm.add_constant(np.column_stack([d.P, d.C, v]))).fit()
    mqo = sm.OLS(d.Q, sm.add_constant(d[["P", "C"]])).fit()
    return {
        "fr_p_b0": est1.params.iloc[0],
        "fr_p_R": est1.params.iloc[1],
        "fr_p_C": est1.params.iloc[2],
        "haus_gamma": haus.params.iloc[3],
        "haus_t": haus.tvalues.iloc[3],
        "haus_p": haus.pvalues.iloc[3],
        "haus_beta1": haus.params.iloc[1],
        "mqo_beta1": mqo.params["P"],
        "mqo_ep_beta1": mqo.bse["P"],
    }


# %%
def relatorio(r: dict) -> None:
    titulo("Passo 1: forma reduzida do preço")
    print(f"P = {num(r['fr_p_b0'], 2)} + {num(r['fr_p_R'], 4)} R + {num(r['fr_p_C'], 4)} C")
    titulo("Passo 2: teste de Hausman na oferta")
    print(f"coeficiente de v = {num(r['haus_gamma'], 2)}; t = {num(r['haus_t'], 1)}")
    print(
        f"MQO na oferta: beta1 = {num(r['mqo_beta1'], 2)} (ep {num(r['mqo_ep_beta1'], 2)}); "
        f"com v (equivale a VI): {num(r['haus_beta1'], 2)}"
    )
    titulo("Interpretação")
    print("O t de v rejeita a ausência de simultaneidade: o preço é endógeno e o MQO, viesado")
    print("(verdadeiro beta1 = 3).")


# %%
if __name__ == "__main__":
    relatorio(resultados())
