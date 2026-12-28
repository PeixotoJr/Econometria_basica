# %% [markdown]
# # ECO-CH08 — Inferência na regressão múltipla
#
# **Problema econômico.** Escolaridade e experiência explicam o salário em conjunto?
# Um ano de estudo vale mais que um de experiência? A produção tem retornos constantes
# de escala? A relação mudou entre dois períodos?
#
# **Modelo.** Testes $t$ individuais; $F$ global; $t$ para $\beta_2=\beta_3$; $F$
# incremental; mínimos quadrados restritos ($\beta_2+\beta_3=1$), razão de
# verossimilhança e Wald; teste de Chow; teste MWD (linear × log-linear)
# (Gujarati, Seções 8.3 a 8.10).
#
# **Hipóteses.** MCRLN com $k$ regressores.
#
# **Dados.** Didáticos: `salario_educ_exper`, `cobb_douglas` (semente 7) e
# `poupanca_renda` (teste de Chow).
#
# **Limitações.** O teste de Chow indica se houve mudança, não qual coeficiente
# mudou; com $n$ pequeno, o poder dos testes é baixo.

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
import statsmodels.formula.api as smf
from scipy import stats

from econometria import dados
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Testes t, F, restrições lineares, Chow e MWD."""
    w = dados.carregar("salario_educ_exper")
    m = smf.ols("salario ~ educ + exper", w).fit()
    s = smf.ols("salario ~ educ", w).fit()
    cov = m.cov_params()
    igual = m.t_test("educ - exper = 0")
    F_inc = ((s.ssr - m.ssr) / 1) / (m.ssr / 9)
    prev = m.get_prediction(pd.DataFrame({"educ": [16], "exper": [10]})).summary_frame(0.05)
    r = {
        "t_educ": m.tvalues["educ"],
        "t_exper": m.tvalues["exper"],
        "F": m.fvalue,
        "t_crit": stats.t.ppf(0.975, 9),
        "F_crit": stats.f.ppf(0.95, 2, 9),
        "var_educ": cov.loc["educ", "educ"],
        "var_exper": cov.loc["exper", "exper"],
        "cov_educ_exper": cov.loc["educ", "exper"],
        "ep_dif": float(igual.sd[0, 0]),
        "t_igualdade": float(igual.tvalue[0, 0]),
        "t_educ_1_5": (m.params.educ - 1.5) / m.bse.educ,
        "F_incremental": F_inc,
        "t_exper_2": m.tvalues.exper**2,
        "prev": prev["mean"].iloc[0],
        "prev_media_inf": prev.iloc[0, 2],
        "prev_media_sup": prev.iloc[0, 3],
        "ic_educ_inf": m.conf_int().loc["educ", 0],
        "ic_educ_sup": m.conf_int().loc["educ", 1],
    }
    cd = dados.carregar("cobb_douglas")
    u = smf.ols("np.log(Y) ~ np.log(L) + np.log(K)", cd).fit()
    rr = smf.ols("np.log(Y/L) ~ np.log(K/L)", cd).fit()
    F = ((rr.ssr - u.ssr) / 1) / (u.ssr / 7)
    lr = 2 * (u.llf - rr.llf)
    r.update(
        cd_sqr_nr=u.ssr,
        cd_sqr_r=rr.ssr,
        cd_F=F,
        cd_p=stats.f.sf(F, 1, 7),
        cd_F_crit=stats.f.ppf(0.95, 1, 7),
        cd_lr=lr,
        cd_p_lr=stats.chi2.sf(lr, 1),
        cd_restrito_b2=rr.params.iloc[1],
    )

    q = dados.carregar("poupanca_renda")
    a = smf.ols("poupanca ~ renda", q).fit()
    b1 = smf.ols("poupanca ~ renda", q[q.periodo2 == 0]).fit()
    b2 = smf.ols("poupanca ~ renda", q[q.periodo2 == 1]).fit()
    sqr_nr = b1.ssr + b2.ssr
    Fch = ((a.ssr - sqr_nr) / 2) / (sqr_nr / 16)
    r.update(
        chow_sqr_r=a.ssr,
        chow_sqr1=b1.ssr,
        chow_sqr2=b2.ssr,
        chow_F=Fch,
        chow_p=stats.f.sf(Fch, 2, 16),
        chow_F_crit=stats.f.ppf(0.95, 2, 16),
        chow_b1_conj=a.params["Intercept"],
        chow_inc_conj=a.params["renda"],
        chow_b1_1=b1.params["Intercept"],
        chow_inc1=b1.params["renda"],
        chow_b1_2=b2.params["Intercept"],
        chow_inc2=b2.params["renda"],
        chow_sqr_nr=sqr_nr,
    )

    lin = smf.ols("Y ~ L + K", cd).fit()
    lg = smf.ols("np.log(Y) ~ np.log(L) + np.log(K)", cd).fit()
    cd = cd.assign(
        Z1=np.log(lin.fittedvalues) - lg.fittedvalues,
        Z2=np.exp(lg.fittedvalues) - lin.fittedvalues,
    )
    m1 = smf.ols("Y ~ L + K + Z1", cd).fit()
    m2 = smf.ols("np.log(Y) ~ np.log(L) + np.log(K) + Z2", cd).fit()
    r.update(
        mwd_t_z1=m1.tvalues.Z1,
        mwd_p_z1=m1.pvalues.Z1,
        mwd_t_z2=m2.tvalues.Z2,
        mwd_p_z2=m2.pvalues.Z2,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Modelo salarial (gl = 9)")
    print(
        f"t(educ) = {num(r['t_educ'], 1)}; t(exper) = {num(r['t_exper'], 1)}; "
        f"F = {num(r['F'], 1)} (crítico {num(r['F_crit'], 2)})"
    )
    print(
        f"H0: beta_educ = beta_exper -> ep = {num(r['ep_dif'], 4)}, t = {num(r['t_igualdade'], 1)}"
    )
    print(
        f"F incremental da experiência = {num(r['F_incremental'], 1)} = t² "
        f"({num(r['t_exper_2'], 1)})"
    )
    titulo("Cobb-Douglas: retornos constantes")
    print(
        f"SQR NR = {num(r['cd_sqr_nr'], 7)}; SQR R = {num(r['cd_sqr_r'], 7)}; "
        f"F = {num(r['cd_F'], 2)}, p = {num(r['cd_p'], 2)}"
    )
    titulo("Teste de Chow")
    print(
        f"SQR R = {num(r['chow_sqr_r'], 3)}; SQR1 = {num(r['chow_sqr1'], 3)}; "
        f"SQR2 = {num(r['chow_sqr2'], 3)}"
    )
    print(
        f"F = {num(r['chow_F'], 2)} (crítico {num(r['chow_F_crit'], 2)}); "
        f"PMgS {num(r['chow_inc1'], 3)} e {num(r['chow_inc2'], 3)}"
    )
    titulo("Teste MWD")
    print(f"Z1: t = {num(r['mwd_t_z1'], 2)}; Z2: t = {num(r['mwd_t_z2'], 2)}")
    titulo("Interpretação")
    print("Os dois regressores são significantes, individual e conjuntamente.")
    print("Um ano de estudo vale significativamente mais que um ano de experiência.")
    print(f"Não se rejeitam retornos constantes de escala (p = {num(r['cd_p'], 2)}).")
    print("O teste de Chow rejeita a estabilidade: a propensão a poupar mudou entre os períodos.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
