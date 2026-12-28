# %% [markdown]
# # ECO-CH20 — Métodos de equações simultâneas: MQI e MQ2E
#
# **Problema econômico.** Como estimar a curva de oferta de um mercado quando preço e
# quantidade são determinados juntos?
#
# **Modelo.** Forma reduzida $P=\Pi_0+\Pi_1R+\Pi_2C$, $Q=\Pi_3+\Pi_4R+\Pi_5C$.
# MQI (identificação exata): $\hat\beta_1=\hat\Pi_4/\hat\Pi_1$, etc. MQ2E: 1º estágio
# $P$ em todas as predeterminadas, 2º estágio com $\hat P$; ep corretos pelo
# `linearmodels`; teste de Sargan na equação superidentificada (Gujarati, Seções 20.1 a
# 20.6).
#
# **Hipóteses.** Instrumentos exógenos e relevantes.
#
# **Dados.** `dados/didaticos/oferta_demanda.csv` (semente 19) e
# `oferta_demanda_riqueza.csv` (semente 20, demanda também depende da riqueza $W$).
#
# **Limitações.** MQI e MQ2E são consistentes, mas viesados em amostras pequenas; o
# ep do 2º estágio feito "à mão" está errado; instrumentos fracos geram estimativas
# pouco confiáveis.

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
import statsmodels.api as sm
from linearmodels.iv import IV2SLS

from econometria import dados
from econometria.relatorio import num, titulo


def mqo(y, X):
    """MQO com intercepto."""
    return sm.OLS(y, sm.add_constant(X)).fit()


# %%
def resultados() -> dict:
    """MQI, MQO e MQ2E (exatamente identificado) e MQ2E superidentificado com Sargan."""
    d = dados.carregar("oferta_demanda").assign(c=1.0)
    fp, fq = mqo(d.P, d[["R", "C"]]).params, mqo(d.Q, d[["R", "C"]]).params
    b1 = fq["R"] / fp["R"]
    a1 = fq["C"] / fp["C"]
    of_mqo = mqo(d.Q, d[["P", "C"]])
    de_mqo = mqo(d.Q, d[["P", "R"]])
    p_hat = mqo(d.P, d[["R", "C"]]).fittedvalues
    mao = sm.OLS(d.Q, sm.add_constant(d[["C"]]).assign(P_hat=p_hat)).fit()
    of_2e = IV2SLS(d.Q, d[["c", "C"]], d.P, d.R).fit(cov_type="unadjusted")
    de_2e = IV2SLS(d.Q, d[["c", "R"]], d.P, d.C).fit(cov_type="unadjusted")
    r = {
        "fr_p_b0": fp["const"],
        "fr_p_R": fp["R"],
        "fr_p_C": fp["C"],
        "fr_q_b0": fq["const"],
        "fr_q_R": fq["R"],
        "fr_q_C": fq["C"],
        "mqi_b1": b1,
        "mqi_b2": fq["C"] - b1 * fp["C"],
        "mqi_b0": fq["const"] - b1 * fp["const"],
        "mqi_a1": a1,
        "mqi_a2": fq["R"] - a1 * fp["R"],
        "mqi_a0": fq["const"] - a1 * fp["const"],
        "mqo_b1": of_mqo.params["P"],
        "mqo_ep_b1": of_mqo.bse["P"],
        "mqo_b2": of_mqo.params["C"],
        "mqo_a1": de_mqo.params["P"],
        "mao_b1": mao.params["P_hat"],
        "mao_ep_b1": mao.bse["P_hat"],
        "mq2e_b1": of_2e.params["P"],
        "mq2e_ep_b1": of_2e.std_errors["P"],
        "mq2e_a1": de_2e.params["P"],
        "subestimacao_ep": 100 * (1 - mao.bse["P_hat"] / of_2e.std_errors["P"]),
    }
    w = dados.carregar("oferta_demanda_riqueza").assign(c=1.0)
    X = w[["R", "W", "C"]]
    gp, gq = mqo(w.P, X).params, mqo(w.Q, X).params
    sup = IV2SLS(w.Q, w[["c", "C"]], w.P, w[["R", "W"]]).fit(cov_type="unadjusted")
    r.update(
        sup_via_R=gq["R"] / gp["R"],
        sup_via_W=gq["W"] / gp["W"],
        sup_b0=sup.params["c"],
        sup_b1=sup.params["P"],
        sup_ep_b1=sup.std_errors["P"],
        sup_b2=sup.params["C"],
        sup_ep_b2=sup.std_errors["C"],
        sargan=sup.sargan.stat,
        sargan_p=sup.sargan.pval,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Forma reduzida")
    print(f"P = {num(r['fr_p_b0'], 2)} + {num(r['fr_p_R'], 4)} R + {num(r['fr_p_C'], 4)} C")
    print(f"Q = {num(r['fr_q_b0'], 2)} + {num(r['fr_q_R'], 4)} R {num(r['fr_q_C'], 4)} C")
    titulo("Oferta (verdadeiro: 10 + 3P - 4C)")
    print(f"MQI: {num(r['mqi_b0'], 2)} + {num(r['mqi_b1'], 2)} P {num(r['mqi_b2'], 2)} C")
    print(f"MQO: beta1 = {num(r['mqo_b1'], 3)} (ep {num(r['mqo_ep_b1'], 3)})")
    print(
        f"2º estágio à mão: {num(r['mao_b1'], 3)} (ep {num(r['mao_ep_b1'], 3)}); MQ2E: "
        f"{num(r['mq2e_b1'], 3)} (ep {num(r['mq2e_ep_b1'], 3)})"
    )
    titulo("Demanda (verdadeiro: 100 - 2P + R)")
    print(f"MQI: {num(r['mqi_a0'], 1)} {num(r['mqi_a1'], 2)} P + {num(r['mqi_a2'], 2)} R")
    titulo("Oferta superidentificada")
    print(f"MQI via R: {num(r['sup_via_R'], 3)}; via W: {num(r['sup_via_W'], 3)}")
    print(
        f"MQ2E: Q = {num(r['sup_b0'], 2)} + {num(r['sup_b1'], 3)} P {num(r['sup_b2'], 3)} C; "
        f"Sargan = {num(r['sargan'], 3)} (p = {num(r['sargan_p'], 2)})"
    )
    titulo("Interpretação")
    print("O MQO subestima a inclinação da oferta; MQI e MQ2E coincidem na identificação exata.")
    print(
        f"O ep do 2º estágio feito à mão subestima a incerteza em {num(r['subestimacao_ep'], 0)}%."
    )


# %%
if __name__ == "__main__":
    relatorio(resultados())
