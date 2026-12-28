# %% [markdown]
# # ECO-CH16 — Dados em painel: empilhado, efeitos fixos e efeitos aleatórios
#
# **Problema econômico.** Firmas que investem mais lucram mais? Comparar firmas
# diferentes mistura o efeito do investimento com características não observadas.
#
# **Modelo.** MQO empilhado $Y_{it}=\beta_1+\beta_2X_{it}+u_{it}$; efeitos fixos por
# MQVD ($N-1$ dummies) ou estimador dentro do grupo; efeitos aleatórios por MQG;
# teste de Hausman e alternativa de Mundlak (Gujarati, Seções 16.1 a 16.9).
#
# **Hipóteses.** EF: $\alpha_i$ pode correlacionar-se com $X_{it}$. EA: exige
# $\operatorname{cov}(\varepsilon_i,X_{it})=0$.
#
# **Dados.** `dados/didaticos/painel_firmas.csv` (3 firmas × 4 anos) e
# `dados/didaticos/painel_simulado.csv` (50 × 8, semente 16, com $\alpha_i$
# correlacionado com $X$). O teste de Hausman usa a mesma estimativa de $\sigma_u^2$
# (a do EF) nas duas variâncias, o que garante $H\ge0$.
#
# **Limitações.** EF não estima efeitos de variáveis fixas no tempo; o Hausman supõe
# que EA é eficiente sob $H_0$.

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
try:  # no Colab, o linearmodels não vem instalado
    import linearmodels  # noqa: F401
except ImportError:
    import subprocess

    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "linearmodels"], check=True)

# %%
import numpy as np
import statsmodels.formula.api as smf
from linearmodels.panel import PanelOLS, PooledOLS, RandomEffects
from scipy import stats

from econometria import dados
from econometria.relatorio import num, titulo


# %%
def resultados() -> dict:
    """Painel didático (empilhado × MQVD × dentro do grupo) e Hausman no simulado."""
    p = dados.carregar("painel_firmas")
    emp = smf.ols("lucro ~ invest", p).fit()
    mqvd = smf.ols("lucro ~ invest + C(firma) - 1", p).fit()
    mqvd_c = smf.ols("lucro ~ invest + C(firma)", p).fit()
    F = ((emp.ssr - mqvd.ssr) / 2) / (mqvd.ssr / mqvd.df_resid)
    g = p.groupby("firma")
    p = p.assign(xd=p.invest - g.invest.transform("mean"), yd=p.lucro - g.lucro.transform("mean"))
    dg = smf.ols("yd ~ xd - 1", p).fit()
    r = {
        "emp_b1": emp.params["Intercept"],
        "emp_b2": emp.params["invest"],
        "emp_ep2": emp.bse["invest"],
        "emp_R2": emp.rsquared,
        "mqvd_b2": mqvd.params["invest"],
        "mqvd_ep2": mqvd.bse["invest"],
        "mqvd_R2": mqvd_c.rsquared,
        "alfa_A": mqvd.params["C(firma)[A]"],
        "alfa_B": mqvd.params["C(firma)[B]"],
        "alfa_C": mqvd.params["C(firma)[C]"],
        "dg_b2": dg.params["xd"],
        "F_interceptos": F,
        "F_crit": stats.f.ppf(0.95, 2, mqvd.df_resid),
    }
    s = dados.carregar("painel_simulado").set_index(["unidade", "periodo"])
    s["const"] = 1.0
    po = PooledOLS(s.y, s[["const", "x"]]).fit()
    fe = PanelOLS(s.y, s[["const", "x"]], entity_effects=True).fit()
    re = RandomEffects(s.y, s[["const", "x"]]).fit()
    vd = re.variance_decomposition
    # Hausman com a mesma estimativa de sigma²_u (a do EF) nas duas variâncias,
    # o que garante var(EF) - var(EA) >= 0 em amostras finitas.
    theta = float(np.asarray(re.theta).ravel()[0])
    s2u = fe.resid_ss / fe.df_resid
    x_med = s.groupby(level=0).x.transform("mean")
    X_ea = np.column_stack([np.full(len(s), 1 - theta), s.x - theta * x_med])
    var_ea = s2u * np.linalg.inv(X_ea.T @ X_ea)[1, 1]
    var_ef = s2u / ((s.x - x_med) ** 2).sum()
    dif = fe.params.x - re.params.x
    dvar = var_ef - var_ea
    H = dif**2 / dvar
    s["x_media"] = s.groupby(level=0).x.transform("mean")
    mund = RandomEffects(s.y, s[["const", "x", "x_media"]]).fit()
    r.update(
        po_b2=po.params.x,
        po_ep2=po.std_errors.x,
        fe_b2=fe.params.x,
        fe_ep2=fe.std_errors.x,
        re_b2=re.params.x,
        re_ep2=re.std_errors.x,
        sigma2_e=vd["Effects"],
        sigma2_u=vd["Residual"],
        rho=vd["Percent due to Effects"],
        theta=theta,
        dif_fe_re=dif,
        dif_var=dvar,
        hausman=H,
        hausman_p=stats.chi2.sf(H, 1),
        mundlak_t=mund.tstats.x_media,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Painel didático (3 firmas × 4 anos)")
    print(
        f"empilhado: b2 = {num(r['emp_b2'], 3)} (ep {num(r['emp_ep2'], 3)}); "
        f"R² = {num(r['emp_R2'], 2)}"
    )
    print(
        f"MQVD: b2 = {num(r['mqvd_b2'], 3)} (ep {num(r['mqvd_ep2'], 3)}); interceptos "
        f"{num(r['alfa_A'], 2)}, {num(r['alfa_B'], 2)}, {num(r['alfa_C'], 2)}"
    )
    print(
        f"dentro do grupo: {num(r['dg_b2'], 3)}; F interceptos iguais = "
        f"{num(r['F_interceptos'], 0)}"
    )
    titulo("Painel simulado (50 × 8; beta2 verdadeiro = 0,5)")
    print(
        f"empilhado {num(r['po_b2'], 3)} ({num(r['po_ep2'], 3)}); EF {num(r['fe_b2'], 3)} "
        f"({num(r['fe_ep2'], 3)}); EA {num(r['re_b2'], 3)} ({num(r['re_ep2'], 3)})"
    )
    print(
        f"sigma²_e = {num(r['sigma2_e'], 3)}; sigma²_u = {num(r['sigma2_u'], 3)}; "
        f"rho = {num(r['rho'], 2)}; theta = {num(r['theta'], 2)}"
    )
    print(
        f"Hausman H = {num(r['hausman'], 1)} (p = {num(r['hausman_p'], 4)}); "
        f"Mundlak t = {num(r['mundlak_t'], 2)}"
    )
    titulo("Interpretação")
    print("A heterogeneidade das firmas, correlacionada com o investimento, inverte o sinal do")
    print("MQO empilhado. O Hausman rejeita H0: usar efeitos fixos.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
