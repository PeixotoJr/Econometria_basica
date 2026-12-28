# %% [markdown]
# # ECO-CH06 — Regressão pela origem, escalas e formas funcionais
#
# **Problema econômico.** Como medir o risco sistemático de um ativo (CAPM), uma
# elasticidade-preço, uma taxa de crescimento, uma curva de Engel e a curva de Phillips?
#
# **Modelos.** Pela origem $Y_i=\beta_2X_i+u_i$; mudança de escala; variáveis
# padronizadas; log-log $\ln Q=\beta_1+\beta_2\ln P$; log-lin $\ln Y_t=\beta_1+\beta_2t$;
# lin-log $Y=\beta_1+\beta_2\ln X$; recíproco $Y=\beta_1+\beta_2(1/X)$ (Gujarati,
# Seções 6.1 a 6.8).
#
# **Hipóteses.** MCRL no modelo transformado (linear nos parâmetros).
#
# **Dados.** Didáticos: `capm_retornos`, `demanda_preco`, `receita_empresa`,
# `engel_alimentacao`, `phillips`; e a Tabela 3.2 do livro para a mudança de escala.
#
# **Limitações.** Não compare $r^2$ de modelos com $Y$ e com $\ln Y$; a regressão
# pela origem só se justifica com forte razão teórica.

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


def mqo(y, x, constante=True):
    """MQO de y em x, com ou sem intercepto."""
    X = sm.add_constant(x) if constante else x
    return sm.OLS(np.asarray(y, float), np.asarray(X, float)).fit()


# %%
def resultados() -> dict:
    """Estima os modelos do capítulo e devolve os números exibidos nos slides."""
    r = {}
    c = dados.carregar("capm_retornos")
    rm, ri = c["r_mercado"].to_numpy(), c["r_ativo"].to_numpy()
    m0, m1 = mqo(ri, rm, False), mqo(ri, rm)
    r.update(
        origem_beta=m0.params[0],
        origem_ep=m0.bse[0],
        origem_r2_bruto=m0.rsquared,
        capm_alfa=m1.params[0],
        capm_beta=m1.params[1],
        capm_p_alfa=m1.pvalues[0],
    )

    s = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    X, Y = s["educ"].to_numpy(float), s["salario"].to_numpy(float)
    base, cent = mqo(Y, X), mqo(100 * Y, X)
    z = lambda v: (v - v.mean()) / v.std(ddof=1)  # noqa: E731
    padr = mqo(z(Y), z(X), False)
    r.update(
        escala_beta2=cent.params[1],
        escala_beta1=cent.params[0],
        escala_t=cent.tvalues[1],
        t_original=base.tvalues[1],
        padronizado=padr.params[0],
    )

    d = dados.carregar("demanda_preco")
    P, Q = d["preco"].to_numpy(float), d["quantidade"].to_numpy(float)
    ll, lin = mqo(np.log(Q), np.log(P)), mqo(Q, P)
    r.update(
        loglog_b1=ll.params[0],
        loglog_b2=ll.params[1],
        loglog_ep=ll.bse[1],
        loglog_r2=ll.rsquared,
        lin_b1=lin.params[0],
        lin_b2=lin.params[1],
        lin_r2=lin.rsquared,
        elast_media=lin.params[1] * P.mean() / Q.mean(),
    )

    g = dados.carregar("receita_empresa")
    mg = mqo(np.log(g["receita"]), g["t"])
    r.update(
        cresc_b1=mg.params[0],
        cresc_b2=mg.params[1],
        cresc_ep=mg.bse[1],
        cresc_composto=np.exp(mg.params[1]) - 1,
    )

    e = dados.carregar("engel_alimentacao")
    me = mqo(e["alimentacao"], np.log(e["gasto_total"]))
    r.update(engel_b1=me.params[0], engel_b2=me.params[1], engel_r2=me.rsquared)

    f = dados.carregar("phillips")
    mr = mqo(f["infl_salarial"], 1 / f["desemprego"])
    ml = mqo(f["infl_salarial"], f["desemprego"])
    r.update(
        recip_b1=mr.params[0],
        recip_b2=mr.params[1],
        recip_r2=mr.rsquared,
        phillips_lin_r2=ml.rsquared,
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("CAPM pela origem")
    print(
        f"beta = {num(r['origem_beta'], 4)} (ep {num(r['origem_ep'], 4)}); "
        f"r² bruto = {num(r['origem_r2_bruto'], 4)}"
    )
    print(f"com intercepto: alfa = {num(r['capm_alfa'], 4)} (p = {num(r['capm_p_alfa'], 3)})")
    titulo("Escalas (salário em centavos)")
    print(
        f"beta2* = {num(r['escala_beta2'], 2)}; beta1* = {num(r['escala_beta1'], 2)}; "
        f"t = {num(r['escala_t'], 2)} (igual ao original {num(r['t_original'], 2)})"
    )
    print(f"coeficiente padronizado = {num(r['padronizado'], 4)}")
    titulo("Formas funcionais")
    print(
        f"log-log: ln Q = {num(r['loglog_b1'], 3)} {num(r['loglog_b2'], 3)} ln P "
        f"(ep {num(r['loglog_ep'], 3)}); r² = {num(r['loglog_r2'], 3)}"
    )
    print(
        f"linear: Q = {num(r['lin_b1'], 1)} {num(r['lin_b2'], 2)} P; "
        f"elasticidade na média = {num(r['elast_media'], 2)}"
    )
    print(
        f"log-lin: crescimento instantâneo {num(100 * r['cresc_b2'], 2)}%, composto "
        f"{num(100 * r['cresc_composto'], 2)}%"
    )
    print(f"lin-log (Engel): F = {num(r['engel_b1'], 4)} + {num(r['engel_b2'], 4)} ln E")
    print(
        f"recíproco (Phillips): W = {num(r['recip_b1'], 4)} + {num(r['recip_b2'], 4)} (1/U); "
        f"r² = {num(r['recip_r2'], 4)}"
    )
    titulo("Interpretação")
    print(
        f"Alta de 1% no preço reduz a quantidade em {num(-r['loglog_b2'], 2)}%: "
        "demanda inelástica."
    )
    print("Mudar a escala de Y multiplica os coeficientes, mas não altera t nem r².")


# %%
if __name__ == "__main__":
    relatorio(resultados())
