# %% [markdown]
# # ECO-CH09 — Variáveis binárias: ANOVA, ANCOVA, interação, sazonalidade e segmentos
#
# **Problema econômico.** O salário médio difere entre regiões? Há diferença salarial
# entre homens e mulheres com a mesma escolaridade? As vendas têm sazonalidade? A
# comissão muda de inclinação acima de uma meta?
#
# **Modelo.** $Y_i=\beta_1+\beta_2D_{2i}+\beta_3D_{3i}+u_i$ (ANOVA);
# $\ln w_i=\beta_1+\beta_2D_i+\beta_3X_i+\beta_4D_iX_i+u_i$ (ANCOVA com interação);
# dummies trimestrais com tendência; regressão segmentada
# $Y=\beta_1+\beta_2X+\beta_3(X-X^*)D$ (Gujarati, Seções 9.1 a 9.10).
#
# **Hipóteses.** MCRL; $m-1$ dummies para $m$ categorias quando há intercepto.
#
# **Dados.** Didáticos: `salario_regiao`, `salario_genero` (semente 9),
# `vendas_trimestrais`, `comissao_vendas` (semente 9).
#
# **Limitações.** Diferença salarial "controlada" por escolaridade não prova
# discriminação: ocupação, experiência e outras variáveis estão omitidas.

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
import statsmodels.formula.api as smf
from scipy import stats

from econometria import dados
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """ANOVA por região, ANCOVA com interação, sazonalidade e regressão segmentada."""
    r = {}
    reg = dados.carregar("salario_regiao")
    m = smf.ols("salario ~ C(regiao, Treatment('NE'))", reg).fit()
    medias = reg.groupby("regiao").salario.mean()
    r.update(
        anova_b1=m.params.iloc[0],
        anova_S=m.params.iloc[1],
        anova_SE=m.params.iloc[2],
        anova_ep=m.bse.iloc[1],
        anova_R2=m.rsquared,
        anova_F=m.fvalue,
        anova_p=m.f_pvalue,
        media_NE=medias["NE"],
        media_SE=medias["SE"],
        media_S=medias["S"],
    )

    g = dados.carregar("salario_genero")
    a = smf.ols("lnw ~ educ + fem", g).fit()
    b = smf.ols("lnw ~ educ + fem + educ:fem", g).fit()
    r.update(
        ancova_b1=a.params["Intercept"],
        ancova_educ=a.params["educ"],
        ancova_fem=a.params["fem"],
        ancova_ep_fem=a.bse["fem"],
        ancova_t_fem=a.tvalues["fem"],
        ancova_R2=a.rsquared,
        pct_fem=100 * (np.exp(a.params["fem"]) - 1),
        retorno_homens=100 * b.params["educ"],
        retorno_mulheres=100 * (b.params["educ"] + b.params["educ:fem"]),
        inter_fem=b.params["fem"],
        inter_educ_fem=b.params["educ:fem"],
        inter_t=b.tvalues["educ:fem"],
        inter_p=b.pvalues["educ:fem"],
        inter_R2=b.rsquared,
    )

    v = dados.carregar("vendas_trimestrais")
    s = smf.ols("vendas ~ t + C(trim)", v).fit()
    rr = smf.ols("vendas ~ t", v).fit()
    F = ((rr.ssr - s.ssr) / 3) / (s.ssr / s.df_resid)
    p = s.params
    r.update(
        saz_b1=p.iloc[0],
        saz_D2=p.iloc[1],
        saz_D3=p.iloc[2],
        saz_D4=p.iloc[3],
        saz_t=p.iloc[4],
        saz_ep_b1=s.bse.iloc[0],
        saz_ep_D4=s.bse.iloc[3],
        saz_R2=s.rsquared,
        sem_dummies_R2=rr.rsquared,
        saz_F=F,
        saz_F_crit=stats.f.ppf(0.95, 3, 11),
        prev_t17=p @ [1, 0, 0, 0, 17],
        prev_t20=p @ [1, 0, 0, 1, 20],
    )

    c = dados.carregar("comissao_vendas").assign(Z=lambda d: np.maximum(d.vendas - 10, 0))
    mp = smf.ols("comissao ~ vendas + Z", c).fit()
    r.update(
        seg_b1=mp.params["Intercept"],
        seg_b2=mp.params["vendas"],
        seg_b3=mp.params["Z"],
        seg_t3=mp.tvalues["Z"],
        seg_inclinacao_acima=mp.params["vendas"] + mp.params["Z"],
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("ANOVA: salário por região (referência: NE)")
    print(
        f"NE = {num(r['anova_b1'], 3)}; S - NE = {num(r['anova_S'], 3)}; "
        f"SE - NE = {num(r['anova_SE'], 3)}; F = {num(r['anova_F'], 2)}"
    )
    titulo("ANCOVA com interação (ln salário)")
    print(
        f"educ = {num(r['ancova_educ'], 4)}; fem = {num(r['ancova_fem'], 4)} "
        f"(t = {num(r['ancova_t_fem'], 2)}); efeito % = {num(r['pct_fem'], 1)}%"
    )
    print(f"interação educ:fem = {num(r['inter_educ_fem'], 4)} (p = {num(r['inter_p'], 3)})")
    titulo("Sazonalidade trimestral")
    print(
        f"V = {num(r['saz_b1'], 2)} + {num(r['saz_t'], 2)} t + {num(r['saz_D2'], 2)} D2 + "
        f"{num(r['saz_D3'], 2)} D3 + {num(r['saz_D4'], 2)} D4; R² = {num(r['saz_R2'], 3)}"
    )
    print(
        f"F das dummies = {num(r['saz_F'], 1)} (crítico {num(r['saz_F_crit'], 2)}); "
        f"previsões t=17: {num(r['prev_t17'], 1)}, t=20: {num(r['prev_t20'], 1)}"
    )
    titulo("Regressão segmentada (meta = 10)")
    print(
        f"inclinação abaixo da meta {num(r['seg_b2'], 3)}; acima "
        f"{num(r['seg_inclinacao_acima'], 3)}"
    )
    titulo("Interpretação")
    print(
        f"Com a mesma escolaridade, mulheres ganham {num(-r['pct_fem'], 1)}% menos nesta "
        "amostra didática."
    )
    print("As dummies trimestrais são conjuntamente significantes: há sazonalidade.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
