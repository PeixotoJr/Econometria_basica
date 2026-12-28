# %% [markdown]
# # ECO-CH05 — Intervalos de confiança, testes, ANOVA e previsão
#
# **Problema econômico.** O retorno estimado da educação (US\$ 0,72/hora) é
# estatisticamente diferente de zero? E de 0,50? Quão precisa é a previsão do salário
# médio para quem tem 18 anos de estudo?
#
# **Modelo.** $\hat\beta_2\pm t_{\alpha/2}\operatorname{ep}(\hat\beta_2)$;
# $t=(\hat\beta_2-\beta_2^*)/\operatorname{ep}(\hat\beta_2)\sim t_{n-2}$; IC para
# $\sigma^2$ com $\chi^2_{n-2}$; $F=\text{SQE}/[\text{SQR}/(n-2)]=t^2$; previsões média
# e individual; teste de Jarque-Bera (Gujarati, Seções 5.2 a 5.12).
#
# **Hipóteses.** MCRLN (Cap. 4).
#
# **Dados.** Tabela 3.2 do livro (`dados/livro/tabela_3_2_salario_educacao.csv`).
#
# **Limitações.** "Não rejeitar" não é "aceitar"; significância estatística não
# implica relevância econômica; previsões fora da faixa observada de $X$ não são
# confiáveis.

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
from scipy import stats
from statsmodels.stats.stattools import jarque_bera

from econometria import dados
from econometria.relatorio import linha, num, titulo


# %%
def resultados() -> dict:
    """IC, testes t e qui-quadrado, ANOVA, previsões e Jarque-Bera."""
    d = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    X, Y = d["educ"].to_numpy(float), d["salario"].to_numpy(float)
    m = sm.OLS(Y, sm.add_constant(X)).fit()
    gl = int(m.df_resid)
    ic95, ic99 = m.conf_int(0.05), m.conf_int(0.01)
    chi_sup, chi_inf = stats.chi2.ppf([0.975, 0.025], gl)
    r = {
        "t_crit": stats.t.ppf(0.975, gl),
        "t_crit_unilateral": stats.t.ppf(0.95, gl),
        "t_crit_99": stats.t.ppf(0.995, gl),
        "beta1": m.params[0],
        "beta2": m.params[1],
        "ep_beta2": m.bse[1],
        "ic95_inf": ic95[1, 0],
        "ic95_sup": ic95[1, 1],
        "ic99_inf": ic99[1, 0],
        "ic99_sup": ic99[1, 1],
        "t_beta2": m.tvalues[1],
        "t_beta1": m.tvalues[0],
        "chi2_sup": chi_sup,
        "chi2_inf": chi_inf,
        "ic_sigma2_inf": gl * m.scale / chi_sup,
        "ic_sigma2_sup": gl * m.scale / chi_inf,
        "F": m.fvalue,
        "F_crit": stats.f.ppf(0.95, 1, gl),
        "sqe": m.ess,
        "sqr": m.ssr,
    }
    for h in (0.5, 0.6):
        t = (m.params[1] - h) / m.bse[1]
        r[f"t_h{h}"] = t
        r[f"p_h{h}"] = 2 * (1 - stats.t.cdf(abs(t), gl))
    for x0 in (12, 18, 20):
        p = m.get_prediction(np.array([[1, x0]])).summary_frame(alpha=0.05)
        r[f"prev_{x0}"] = p["mean"].iloc[0]
        r[f"prev_{x0}_media_inf"], r[f"prev_{x0}_media_sup"] = p.iloc[0, 2], p.iloc[0, 3]
        r[f"prev_{x0}_ind_inf"], r[f"prev_{x0}_ind_sup"] = p.iloc[0, 4], p.iloc[0, 5]
    jb, p_jb, _, _ = jarque_bera(m.resid)
    r.update(jb=jb, p_jb=p_jb, jb_crit=stats.chi2.ppf(0.95, 2))
    chi = gl * m.scale / 0.5
    r.update(chi_h05=chi, p_chi_h05=1 - stats.chi2.cdf(chi, gl))
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Intervalos de confiança para beta2")
    linha("t crítico (11 gl, 5%)", r["t_crit"], 3)
    print(f"IC 95%: [{num(r['ic95_inf'], 3)}; {num(r['ic95_sup'], 3)}]")
    print(f"IC 99%: [{num(r['ic99_inf'], 3)}; {num(r['ic99_sup'], 3)}]")
    titulo("Testes t")
    print(f"H0: beta2 = 0   -> t = {num(r['t_beta2'], 2)}")
    print(f"H0: beta2 = 0,5 -> t = {num(r['t_h0.5'], 2)}, p = {num(r['p_h0.5'], 3)}")
    titulo("sigma² e ANOVA")
    print(f"IC 95% para sigma²: [{num(r['ic_sigma2_inf'], 3)}; {num(r['ic_sigma2_sup'], 3)}]")
    print(f"F = {num(r['F'], 1)} = t² ; F crítico = {num(r['F_crit'], 2)}")
    titulo("Previsão (IC 95%)")
    for x0 in (12, 18):
        print(
            f"X0 = {x0}: Ŷ0 = {num(r[f'prev_{x0}'], 2)}; média "
            f"[{num(r[f'prev_{x0}_media_inf'], 2)}; {num(r[f'prev_{x0}_media_sup'], 2)}]; "
            f"individual [{num(r[f'prev_{x0}_ind_inf'], 2)}; "
            f"{num(r[f'prev_{x0}_ind_sup'], 2)}]"
        )
    titulo("Normalidade")
    print(f"Jarque-Bera = {num(r['jb'], 2)}, p = {num(r['p_jb'], 2)}")
    titulo("Interpretação")
    print(
        f"Com 95% de confiança, o retorno de um ano de estudo está entre US$ "
        f"{num(r['ic95_inf'], 2)} e {num(r['ic95_sup'], 2)} por hora."
    )
    print("0,5 está fora do IC: rejeita-se H0: beta2 = 0,5 a 5%.")
    print("Os intervalos de previsão alargam-se longe da média de X (12 anos).")


# %%
if __name__ == "__main__":
    relatorio(resultados())
