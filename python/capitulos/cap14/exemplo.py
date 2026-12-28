# %% [markdown]
# # ECO-CH14 — Mínimos quadrados não lineares: crescimento exponencial
#
# **Problema econômico.** O número de usuários de um aplicativo cresce a que taxa
# mensal? Quantos usuários haverá no mês 8?
#
# **Modelo.** $Y_i=\beta_1e^{\beta_2X_i}+u_i$, com erro **aditivo**: intrinsecamente
# não linear. Estimação por MQNL com o algoritmo de Gauss-Newton (linearização
# iterativa), conferida com `scipy.optimize.curve_fit`; busca em grade; comparação com
# o log-lin, que supõe erro multiplicativo (Gujarati, Seções 14.1 a 14.4).
#
# **Hipóteses.** Erros independentes com variância constante; inferência válida em
# grandes amostras (ep assintóticos).
#
# **Dados.** `dados/didaticos/crescimento_app.csv` (didática, 7 meses).
#
# **Limitações.** Com $n=7$ os ep assintóticos são apenas indicativos; valores iniciais
# ruins podem levar a mínimos locais.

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
from scipy.optimize import curve_fit

from econometria import dados
from econometria.relatorio import num, titulo


def f(x, b1, b2):
    """Função de regressão exponencial."""
    return b1 * np.exp(b2 * x)


# %%
def resultados() -> dict:
    """Iterações de Gauss-Newton, curve_fit, grade e log-lin."""
    d = dados.carregar("crescimento_app")
    X, Y = d["mes"].to_numpy(float), d["usuarios"].to_numpy(float)
    b = np.array([2.0, 0.35])
    r = {}
    for it in range(4):
        res = Y - f(X, *b)
        r[f"it{it}_b1"], r[f"it{it}_b2"], r[f"it{it}_sqr"] = b[0], b[1], float((res**2).sum())
        J = np.column_stack([np.exp(b[1] * X), b[0] * X * np.exp(b[1] * X)])
        b = b + np.linalg.lstsq(J, res, rcond=None)[0]
    p, cov = curve_fit(f, X, Y, p0=[2, 0.35])
    ep = np.sqrt(np.diag(cov))
    sqr = float(((Y - f(X, *p)) ** 2).sum())
    ll = sm.OLS(np.log(Y), sm.add_constant(X)).fit()
    grade = {}
    for b2 in (0.25, 0.28, 0.30, 0.32, 0.35):
        z = np.exp(b2 * X)
        b1 = (z * Y).sum() / (z * z).sum()
        grade[b2] = float(((Y - b1 * z) ** 2).sum())
    r.update(
        b1=p[0],
        b2=p[1],
        ep_b1=ep[0],
        ep_b2=ep[1],
        t_b2=p[1] / ep[1],
        sqr=sqr,
        sigma2=sqr / 5,
        R2=1 - sqr / ((Y - Y.mean()) ** 2).sum(),
        previsao_8=f(8, *p),
        cresc_composto=100 * (np.exp(p[1]) - 1),
        cresc_instantaneo=100 * p[1],
        loglin_b2=ll.params[1],
        loglin_b1=np.exp(ll.params[0]),
        grade_030=grade[0.30],
        grade_028=grade[0.28],
    )
    return r


# %%
def relatorio(r: dict) -> None:
    titulo("Gauss-Newton")
    for it in range(4):
        print(
            f"iteração {it}: b1 = {num(r[f'it{it}_b1'], 4)}, b2 = {num(r[f'it{it}_b2'], 4)}, "
            f"SQR = {num(r[f'it{it}_sqr'], 4)}"
        )
    titulo("Resultado (curve_fit)")
    print(
        f"Ŷ = {num(r['b1'], 3)} exp({num(r['b2'], 4)} X); ep {num(r['ep_b1'], 3)} e "
        f"{num(r['ep_b2'], 4)}"
    )
    print(f"previsão para o mês 8: {num(r['previsao_8'], 1)} mil")
    print(f"log-lin: b2 = {num(r['loglin_b2'], 4)}, b1 = {num(r['loglin_b1'], 3)}")
    titulo("Interpretação")
    print(
        f"Crescimento instantâneo de {num(r['cresc_instantaneo'], 1)}% ao mês; composto de "
        f"{num(r['cresc_composto'], 1)}%."
    )
    print("O algoritmo converge em 3 iterações a partir de valores iniciais razoáveis.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
