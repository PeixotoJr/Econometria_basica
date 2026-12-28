# %% [markdown]
# # ECO-CH13 — Especificação e diagnóstico
#
# **Problema econômico.** A função custo é linear ou cúbica? O consumo responde à renda
# corrente ou ao consumo passado? Erros de medida na renda distorcem a estimativa?
#
# **Modelo.** Teste RESET de Ramsey; multiplicador de Lagrange ($nR^2$); critérios
# $\ln\text{CIA}=2k/n+\ln(\text{SQR}/n)$ e $\ln\text{CIS}=(k/n)\ln n+\ln(\text{SQR}/n)$;
# viés de atenuação por erro de medida em $X$; teste $J$ de Davidson-MacKinnon para
# modelos não aninhados; alavancagem e distância de Cook (Gujarati, Seções 13.1 a 13.10).
#
# **Hipóteses.** As do MCRL, agora sob suspeita de má especificação.
#
# **Dados.** Didáticos: `custo_producao`, `salario_educ_exper`, `consumo_renda_serie`
# (semente 7); Tabela 3.2 do livro com um ponto atípico acrescentado; Monte Carlo de
# erro de medida com semente 13.
#
# **Limitações.** Um teste que não rejeita não prova que a especificação está correta;
# critérios de informação só desempatam modelos plausíveis pela teoria.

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
from statsmodels.stats.diagnostic import linear_reset

from econometria import dados
from econometria.relatorio import num, titulo

REPLICACOES = 3000


def criterios(mod, k: int, n: int) -> tuple[float, float]:
    """Ln CIA e ln CIS na forma do livro (13.9)."""
    s = mod.ssr
    return 2 * k / n + np.log(s / n), k / n * np.log(n) + np.log(s / n)


# %%
def resultados() -> dict:
    """RESET, ML, CIA/CIS, viés de omissão, atenuação, teste J e influência."""
    r = {}
    c = dados.carregar("custo_producao").rename(columns={"quantidade": "Q", "custo": "C"})
    lin = smf.ols("C ~ Q", c).fit()
    c["yh"] = lin.fittedvalues
    reset = smf.ols("C ~ Q + I(yh**2) + I(yh**3)", c).fit()
    F = ((reset.rsquared - lin.rsquared) / 2) / ((1 - reset.rsquared) / (10 - 4))
    q = c["Q"].to_numpy(float)
    aux = sm.OLS(lin.resid, sm.add_constant(np.column_stack([q, q**2, q**3]))).fit()
    cub = smf.ols("C ~ Q + I(Q**2) + I(Q**3)", c).fit()
    (aic_l, sic_l), (aic_c, sic_c) = criterios(lin, 2, 10), criterios(cub, 4, 10)
    r.update(
        lin_b1=lin.params.iloc[0],
        lin_b2=lin.params.iloc[1],
        lin_R2=lin.rsquared,
        lin_d=sm.stats.durbin_watson(lin.resid),
        reset_R2=reset.rsquared,
        reset_F=F,
        reset_p=stats.f.sf(F, 2, 6),
        reset_F_crit=stats.f.ppf(0.95, 2, 6),
        reset_sm_F=float(linear_reset(lin, power=3, use_f=True).fvalue),
        lm=10 * aux.rsquared,
        lm_p=stats.chi2.sf(10 * aux.rsquared, 2),
        sqr_lin=lin.ssr,
        sqr_cub=cub.ssr,
        lncia_lin=aic_l,
        lncis_lin=sic_l,
        lncia_cub=aic_c,
        lncis_cub=sic_c,
    )

    w = dados.carregar("salario_educ_exper")
    m = smf.ols("salario ~ educ + exper", w).fit()
    s = smf.ols("salario ~ educ", w).fit()
    b32 = smf.ols("exper ~ educ", w).fit().params["educ"]
    (aic3, sic3), (aic2, sic2) = criterios(m, 3, 12), criterios(s, 2, 12)
    r.update(
        omit_previsto=m.params.educ + m.params.exper * b32,
        omit_estimado=s.params.educ,
        omit_b32=b32,
        omit_vies_pct=100 * (s.params.educ / m.params.educ - 1),
        sal_sqr3=m.ssr,
        sal_sqr2=s.ssr,
        sal_cia3=aic3,
        sal_cis3=sic3,
        sal_cia2=aic2,
        sal_cis2=sic2,
    )
    w["yh"] = m.fittedvalues
    rs = smf.ols("salario ~ educ + exper + I(yh**2) + I(yh**3)", w).fit()
    Fs = ((m.ssr - rs.ssr) / 2) / (rs.ssr / rs.df_resid)
    r.update(sal_reset_F=Fs, sal_reset_p=stats.f.sf(Fs, 2, rs.df_resid))

    rng = np.random.default_rng(13)
    b = np.empty(REPLICACOES)
    b_y = np.empty(REPLICACOES)
    for k in range(REPLICACOES):
        xs = rng.normal(10, 2, 100)
        y = 1 + 0.8 * xs + rng.normal(0, 1, 100)
        b[k] = np.polyfit(xs + rng.normal(0, 2, 100), y, 1)[0]
        b_y[k] = np.polyfit(xs, y + rng.normal(0, 2, 100), 1)[0]
    r.update(atenuacao_mc=b.mean(), atenuacao_teorica=0.8 * 4 / (4 + 4), erro_em_y=b_y.mean())

    j = dados.carregar("consumo_renda_serie")
    j["C1"] = j.consumo.shift()
    j = j.dropna()
    A, B = smf.ols("consumo ~ renda", j).fit(), smf.ols("consumo ~ C1", j).fit()
    j["fB"], j["fA"] = B.fittedvalues, A.fittedvalues
    JA, JB = smf.ols("consumo ~ renda + fB", j).fit(), smf.ols("consumo ~ C1 + fA", j).fit()
    r.update(j_t_fB=JA.tvalues.fB, j_t_fA=JB.tvalues.fA, j_R2_A=A.rsquared, j_R2_B=B.rsquared)

    t32 = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    Xo, Yo = np.r_[t32.educ, 30], np.r_[t32.salario, 8.0]
    mo = sm.OLS(Yo, sm.add_constant(Xo)).fit()
    infl = mo.get_influence()
    r.update(
        outlier_b2=mo.params[1],
        outlier_R2=mo.rsquared,
        outlier_alavanca=infl.hat_matrix_diag[-1],
        outlier_cook=infl.cooks_distance[0][-1],
        outlier_stud=infl.resid_studentized_external[-1],
        alavanca_limite=2 * 2 / 14,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Função custo: linear × cúbica")
    print(f"linear: C = {num(r['lin_b1'], 2)} + {num(r['lin_b2'], 2)} Q; d = {num(r['lin_d'], 3)}")
    print(
        f"RESET: F = {num(r['reset_F'], 2)} (crítico {num(r['reset_F_crit'], 2)}); "
        f"ML: nR² = {num(r['lm'], 2)}"
    )
    print(f"ln CIA: linear {num(r['lncia_lin'], 3)}, cúbica {num(r['lncia_cub'], 3)}")
    titulo("Viés de variável omitida (Cap. 7)")
    print(f"previsto {num(r['omit_previsto'], 3)} = estimado {num(r['omit_estimado'], 3)}")
    titulo(f"Erro de medida ({REPLICACOES} amostras)")
    print(
        f"erro em X: média de b = {num(r['atenuacao_mc'], 3)} (teórico "
        f"{num(r['atenuacao_teorica'], 2)}); erro em Y: {num(r['erro_em_y'], 3)}"
    )
    titulo("Teste J e observação influente")
    print(f"t(fB) no modelo A = {num(r['j_t_fB'], 2)}; t(fA) no modelo B = {num(r['j_t_fA'], 2)}")
    print(
        f"ponto atípico: alavancagem {num(r['outlier_alavanca'], 3)}, Cook "
        f"{num(r['outlier_cook'], 2)}"
    )
    titulo("Interpretação")
    print("O RESET rejeita a função linear: a forma funcional cúbica é necessária.")
    print("Erro de medida em X atenua o coeficiente em direção a zero; em Y, não.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
