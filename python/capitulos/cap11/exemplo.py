# %% [markdown]
# # ECO-CH11 — Heterocedasticidade: P&D e vendas
#
# **Problema econômico.** Empresas grandes variam mais seus gastos com P&D do que as
# pequenas. Isso compromete a regressão? Como detectar e corrigir?
#
# **Modelo.** $\text{PD}_i=\beta_1+\beta_2\text{Vendas}_i+u_i$ com
# $\operatorname{var}(u_i)=\sigma_i^2$. Testes de Park, Glejser, Spearman,
# Goldfeld-Quandt, Breusch-Pagan-Godfrey e White; correções: ep robustos de White,
# MQP com $w_i=1/X_i^2$ e transformação $Y/X$ (Gujarati, Seções 11.1 a 11.8).
#
# **Hipóteses.** MCRL exceto homocedasticidade; na simulação, $\sigma_i=0{,}012X_i$.
#
# **Dados.** `dados/didaticos/pd_vendas.csv` (simulada, semente 2024, $n=50$); a
# simulação de cobertura usa a semente 1.
#
# **Limitações.** Os testes de Park e Glejser supõem uma forma para $\sigma_i$; o
# ep de White vale em amostras grandes. Heterocedasticidade aparente pode ser erro de
# especificação (forma funcional).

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
from scipy import stats

from econometria import dados
from econometria.relatorio import num, titulo

SEMENTE_MC = 1
REPLICACOES = 3000


# %%
def resultados() -> dict:
    """Testes de heterocedasticidade, correções e cobertura dos IC."""
    h = dados.carregar("pd_vendas")
    m = smf.ols("pd ~ vendas", h).fit()
    ex = m.model.exog
    bp = sm.stats.het_breuschpagan(m.resid, ex)
    wh = sm.stats.het_white(m.resid, ex)
    u2 = m.resid**2
    bpg = sm.OLS(u2 / u2.mean(), ex).fit().ess / 2
    park = sm.OLS(np.log(u2), sm.add_constant(np.log(h.vendas))).fit()
    glej = sm.OLS(np.abs(m.resid), sm.add_constant(h.vendas)).fit()
    rs = stats.spearmanr(np.abs(m.resid), h.vendas)[0]
    hs = h.sort_values("vendas").reset_index(drop=True)
    a = smf.ols("pd ~ vendas", hs.iloc[:20]).fit()
    b = smf.ols("pd ~ vendas", hs.iloc[30:]).fit()
    lam = (b.ssr / 18) / (a.ssr / 18)
    rob = smf.ols("pd ~ vendas", h).fit(cov_type="HC1")
    mqp = smf.wls("pd ~ vendas", h, weights=1 / h.vendas**2).fit()
    tr = sm.OLS(h.pd / h.vendas, sm.add_constant(1 / h.vendas)).fit()

    rng = np.random.default_rng(SEMENTE_MC)
    cobre = np.zeros(2)
    for _ in range(REPLICACOES):
        x = rng.uniform(5, 50, 50)
        y = 0.2 + 0.05 * x + rng.normal(0, 0.012 * x)
        X = sm.add_constant(x)
        for j, mod in enumerate((sm.OLS(y, X).fit(), sm.OLS(y, X).fit(cov_type="HC1"))):
            lo, hi = mod.conf_int()[1]
            cobre[j] += lo <= 0.05 <= hi
    return {
        "b1": m.params.iloc[0],
        "b2": m.params.iloc[1],
        "ep1": m.bse.iloc[0],
        "ep2": m.bse.iloc[1],
        "R2": m.rsquared,
        "bp_lm": bp[0],
        "bp_p": bp[1],
        "white_lm": wh[0],
        "white_p": wh[1],
        "bpg": bpg,
        "park_b": park.params.iloc[1],
        "park_t": park.tvalues.iloc[1],
        "glejser_t": glej.tvalues.iloc[1],
        "spearman": rs,
        "spearman_t": rs * np.sqrt(48) / np.sqrt(1 - rs**2),
        "gq_sqr1": a.ssr,
        "gq_sqr2": b.ssr,
        "gq_lambda": lam,
        "gq_crit": stats.f.ppf(0.95, 18, 18),
        "hc1_ep1": rob.bse.iloc[0],
        "hc1_ep2": rob.bse.iloc[1],
        "mqp_b1": mqp.params.iloc[0],
        "mqp_b2": mqp.params.iloc[1],
        "mqp_ep1": mqp.bse.iloc[0],
        "mqp_ep2": mqp.bse.iloc[1],
        "transf_b2": tr.params.iloc[0],
        "transf_b1": tr.params.iloc[1],
        "razao_ep": rob.bse.iloc[1] / m.bse.iloc[1],
        "cobertura_usual": 100 * cobre[0] / REPLICACOES,
        "cobertura_robusta": 100 * cobre[1] / REPLICACOES,
    }


# %%
def relatorio(r: dict) -> None:
    titulo("MQO (n = 50)")
    print(
        f"PD = {num(r['b1'], 4)} + {num(r['b2'], 4)} Vendas; ep ({num(r['ep1'], 4)}) "
        f"({num(r['ep2'], 4)})"
    )
    titulo("Testes")
    print(
        f"Breusch-Pagan LM = {num(r['bp_lm'], 2)} (p = {num(r['bp_p'], 3)}); "
        f"White LM = {num(r['white_lm'], 2)} (p = {num(r['white_p'], 3)})"
    )
    print(
        f"Park: b = {num(r['park_b'], 3)} (t = {num(r['park_t'], 2)}); "
        f"Goldfeld-Quandt lambda = {num(r['gq_lambda'], 2)} (crítico {num(r['gq_crit'], 2)})"
    )
    titulo("Correções")
    print(f"ep robusto HC1 de beta2 = {num(r['hc1_ep2'], 4)} (usual {num(r['ep2'], 4)})")
    print(f"MQP: beta2 = {num(r['mqp_b2'], 4)} (ep {num(r['mqp_ep2'], 4)})")
    titulo(f"Cobertura dos IC de 95% ({REPLICACOES} amostras)")
    print(
        f"ep usual: {num(r['cobertura_usual'], 1)}%; ep robusto: {num(r['cobertura_robusta'], 1)}%"
    )
    titulo("Interpretação")
    print("Os testes rejeitam a homocedasticidade; a estimativa pontual do MQO quase não muda,")
    print("mas o ep usual subestima a incerteza. O MQP, que usa a forma de sigma_i, é o mais")
    print("eficiente.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
