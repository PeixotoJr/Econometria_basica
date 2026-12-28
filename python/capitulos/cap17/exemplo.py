# %% [markdown]
# # ECO-CH17 — Modelos dinâmicos: Koyck, variáveis instrumentais e Granger
#
# **Problema econômico.** O efeito da propaganda sobre as vendas se distribui no
# tempo. Qual o efeito de longo prazo e quanto tempo leva para metade dele ocorrer?
#
# **Modelo.** Koyck: $V_t=\alpha(1-\lambda)+\beta_0A_t+\lambda V_{t-1}+v_t$, com
# $v_t=u_t-\lambda u_{t-1}$. Longo prazo $\beta_0/(1-\lambda)$; defasagem média
# $\lambda/(1-\lambda)$; mediana $-\ln2/\ln\lambda$. Como $V_{t-1}$ se correlaciona com
# $v_t$, usa-se $A_{t-1}$ como instrumento; $h$ de Durbin; causalidade de Granger
# (Gujarati, Seções 17.1 a 17.14).
#
# **Hipóteses.** Pesos geometricamente decrescentes; instrumento correlacionado com
# $V_{t-1}$ e não com $v_t$.
#
# **Dados.** `dados/didaticos/vendas_propaganda.csv` (semente 17, verdadeiros
# $\beta_0=0{,}4$ e $\lambda=0{,}6$) e `granger_xy.csv` (semente 171).
#
# **Limitações.** Causalidade de Granger indica precedência temporal, não causalidade
# no sentido econômico.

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
import statsmodels.api as sm
import statsmodels.formula.api as smf
from linearmodels.iv import IV2SLS
from scipy import stats

from econometria import dados
from econometria.relatorio import num, titulo


def granger(y: np.ndarray, x: np.ndarray, p: int = 2) -> tuple[float, float]:
    """Teste F de que x não Granger-causa y, com p defasagens (Seção 17.14)."""
    T = len(y)
    Y = y[p:]
    def_y = np.column_stack([y[p - j : T - j] for j in range(1, p + 1)])
    def_x = np.column_stack([x[p - j : T - j] for j in range(1, p + 1)])
    restrito = sm.OLS(Y, sm.add_constant(def_y)).fit()
    irrestrito = sm.OLS(Y, sm.add_constant(np.column_stack([def_y, def_x]))).fit()
    F = ((restrito.ssr - irrestrito.ssr) / p) / (irrestrito.ssr / irrestrito.df_resid)
    return F, stats.f.sf(F, p, irrestrito.df_resid)


# %%
def resultados() -> dict:
    """Koyck por MQO e por VI, h de Durbin e testes de Granger."""
    d = dados.carregar("vendas_propaganda").rename(columns={"vendas": "V", "propaganda": "A"})
    d["V1"], d["A1"] = d.V.shift(), d.A.shift()
    d = d.dropna().iloc[1:]
    k = smf.ols("V ~ A + V1", d).fit()
    lam = k.params.V1
    dw = sm.stats.durbin_watson(k.resid)
    n = len(d)
    h = (1 - dw / 2) * np.sqrt(n / (1 - n * k.bse.V1**2))
    d["c"] = 1.0
    iv = IV2SLS(d.V, d[["c", "A"]], d.V1, d.A1).fit(cov_type="unadjusted")
    li = iv.params.V1
    g = dados.carregar("granger_xy")
    fxy = granger(g.y.to_numpy(), g.x.to_numpy())
    fyx = granger(g.x.to_numpy(), g.y.to_numpy())
    return {
        "mqo_b0": k.params.A,
        "mqo_lambda": lam,
        "mqo_ep_b0": k.bse.A,
        "mqo_ep_lambda": k.bse.V1,
        "mqo_longo": k.params.A / (1 - lam),
        "mqo_media": lam / (1 - lam),
        "mqo_mediana": -np.log(2) / np.log(lam),
        "dw": dw,
        "h": h,
        "n": n,
        "vi_b0": iv.params.A,
        "vi_lambda": li,
        "vi_ep_b0": iv.std_errors.A,
        "vi_ep_lambda": iv.std_errors.V1,
        "vi_longo": iv.params.A / (1 - li),
        "vi_media": li / (1 - li),
        "granger_xy_F": fxy[0],
        "granger_xy_p": fxy[1],
        "granger_yx_F": fyx[0],
        "granger_yx_p": fyx[1],
    }


# %%
def relatorio(r: dict) -> None:
    titulo("Koyck por MQO (inconsistente)")
    print(
        f"b0 = {num(r['mqo_b0'], 4)}; lambda = {num(r['mqo_lambda'], 4)}; longo prazo "
        f"{num(r['mqo_longo'], 3)}; defasagem média {num(r['mqo_media'], 2)}"
    )
    print(f"d = {num(r['dw'], 3)}; h de Durbin = {num(r['h'], 2)}")
    titulo("Koyck por variáveis instrumentais (A_(t-1) como instrumento)")
    print(
        f"b0 = {num(r['vi_b0'], 4)}; lambda = {num(r['vi_lambda'], 4)}; longo prazo "
        f"{num(r['vi_longo'], 3)}"
    )
    titulo("Granger (2 defasagens)")
    print(f"x -> y: F = {num(r['granger_xy_F'], 2)} (p = {num(r['granger_xy_p'], 4)})")
    print(f"y -> x: F = {num(r['granger_yx_F'], 2)} (p = {num(r['granger_yx_p'], 4)})")
    titulo("Interpretação")
    print(f"O MQO estima lambda = {num(r['mqo_lambda'], 2)}, longe do verdadeiro 0,6, porque")
    print("V_(t-1) se correlaciona com o erro MA(1); a VI fica mais próxima de 0,4 e 0,6.")
    print("x precede y (Granger), mas y não precede x.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
