# %% [markdown]
# # ECO-CH02 — Função de regressão populacional e amostral
#
# **Problema econômico.** Como o consumo semanal médio das famílias varia com a renda?
#
# **Modelo.** Na população hipotética da Tabela 2.1, a FRP é
# $E(Y\mid X_i)=\beta_1+\beta_2X_i$. Com uma amostra (Tabela 2.4), estima-se a FRA
# $\hat Y_i=\hat\beta_1+\hat\beta_2X_i$ (Gujarati, Seções 2.1 a 2.6).
#
# **Hipóteses.** A FRP é linear nos parâmetros; o erro $u_i=Y_i-E(Y\mid X_i)$ tem
# média condicional zero.
#
# **Dados.** `dados/livro/tabela_2_1_renda_consumo.csv` (60 famílias) e
# `dados/livro/tabela_2_4_amostra.csv` (uma família por nível de renda), do livro.
#
# **Limitações.** Cada amostra gera uma FRA diferente; a simulação mostra quanto a
# inclinação estimada varia de amostra para amostra.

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
from econometria.relatorio import linha, num, titulo

SEMENTE = 2
REPLICACOES = 5000


# %%
def resultados() -> dict:
    """Médias condicionais, FRP, FRA da amostra e distribuição amostral de b2."""
    pop = dados.carregar("tabela_2_1_renda_consumo", colecao="livro")
    medias = pop.groupby("renda")["consumo"].mean()
    frp = sm.OLS(medias.to_numpy(), sm.add_constant(medias.index.to_numpy(float))).fit()
    amostra = dados.carregar("tabela_2_4_amostra", colecao="livro")
    fra = sm.OLS(amostra["consumo"], sm.add_constant(amostra["renda"])).fit()

    # Monte Carlo: sorteia uma família por nível de renda e reestima b2.
    rng = np.random.default_rng(SEMENTE)
    grupos = [g.to_numpy(float) for _, g in pop.groupby("renda")["consumo"]]
    X = medias.index.to_numpy(float)
    x = X - X.mean()
    b2 = np.empty(REPLICACOES)
    for k in range(REPLICACOES):
        Y = np.array([rng.choice(g) for g in grupos])
        b2[k] = (x * (Y - Y.mean())).sum() / (x * x).sum()
    p025, p975 = np.percentile(b2, [2.5, 97.5])
    n_por_renda = pop.groupby("renda").size()
    return {
        "n_familias": len(pop),
        "media_geral": pop["consumo"].mean(),
        "media_x140": medias.loc[140],
        "media_x260": medias.loc[260],
        "beta1_frp": frp.params[0],
        "beta2_frp": frp.params[1],
        "media_iterada": float((n_por_renda * medias).sum() / n_por_renda.sum()),
        "beta1_fra": fra.params.iloc[0],
        "beta2_fra": fra.params.iloc[1],
        "r2_fra": fra.rsquared,
        "mc_media_b2": b2.mean(),
        "mc_dp_b2": b2.std(),
        "mc_p025": p025,
        "mc_p975": p975,
    }


# %%
def relatorio(r: dict) -> None:
    titulo("População (Tabela 2.1)")
    print(f"famílias: {r['n_familias']}")
    linha("consumo médio geral", r["media_geral"], 2)
    linha("E(Y | X=140)", r["media_x140"], 0)
    linha("E(Y | X=260)", r["media_x260"], 0)
    print(f"FRP: E(Y|X) = {num(r['beta1_frp'], 0)} + {num(r['beta2_frp'], 1)} X")
    titulo("Amostra (Tabela 2.4)")
    print(
        f"FRA: Ŷ = {num(r['beta1_fra'], 4)} + {num(r['beta2_fra'], 4)} X;"
        f" r² = {num(r['r2_fra'], 4)}"
    )
    titulo(f"Distribuição amostral de b2 ({REPLICACOES} amostras, semente {SEMENTE})")
    linha("média", r["mc_media_b2"], 4)
    linha("desvio padrão", r["mc_dp_b2"], 4)
    print(f"95% central: [{num(r['mc_p025'], 3)}; {num(r['mc_p975'], 3)}]")
    titulo("Interpretação")
    print(f"Na população, R$ 1 a mais de renda eleva o consumo médio em {num(r['beta2_frp'], 1)}.")
    print(f"A amostra estima {num(r['beta2_fra'], 4)}; outras amostras dariam outros valores,")
    print(f"centrados em {num(r['mc_media_b2'], 2)} (o estimador é não viesado).")


# %%
if __name__ == "__main__":
    relatorio(resultados())
