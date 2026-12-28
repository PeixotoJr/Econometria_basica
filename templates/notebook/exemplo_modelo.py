# %% [markdown]
# # ECO-CHNN — «Título do exemplo»
#
# **Problema econômico.** «Pergunta concreta que o exemplo responde.»
#
# **Modelo.** «Equação na notação do Gujarati, com a seção do livro.»
#
# **Hipóteses.** «Hipóteses do modelo e o que acontece se falharem.»
#
# **Dados.** «`dados/<coleção>/<base>.csv`: origem, semente (se simulada) e n.»
#
# **Limitações.** «Correlação ≠ causalidade; significância ≠ relevância; outras.»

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
import statsmodels.formula.api as smf

from econometria import dados
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Calcula e devolve os números que aparecerão nos slides."""
    d = dados.carregar("horas_nota")
    m = smf.ols("nota ~ horas", d).fit()
    return {"beta2": m.params["horas"], "ep_beta2": m.bse["horas"], "r2": m.rsquared}


# %%
def relatorio(r: dict) -> None:
    titulo("Resultados")
    print(f"beta2 = {num(r['beta2'], 3)} (ep {num(r['ep_beta2'], 3)}); r² = {num(r['r2'], 3)}")
    titulo("Interpretação")
    print("«Interpretação estatística e econômica, usando os números calculados.»")


# %%
if __name__ == "__main__":
    relatorio(resultados())
