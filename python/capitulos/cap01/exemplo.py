# %% [markdown]
# # ECO-CH01 — Correlação × regressão: horas de estudo e nota
#
# **Problema econômico.** Quanto a nota de uma prova aumenta, em média, com mais
# horas de estudo? E a correlação entre as duas variáveis responde a essa pergunta?
#
# **Modelo.** Correlação amostral $r=\sum x_iy_i/\sqrt{\sum x_i^2\sum y_i^2}$ e as duas
# regressões simples: $Y$ sobre $X$ (inclinação $b_{YX}=\sum x_iy_i/\sum x_i^2$) e
# $X$ sobre $Y$ ($b_{XY}=\sum x_iy_i/\sum y_i^2$), com $b_{YX}\,b_{XY}=r^2$
# (Gujarati, Seções 1.4 e 1.5).
#
# **Hipóteses.** Apenas descritivo: não há inferência neste capítulo.
#
# **Dados.** `dados/didaticos/horas_nota.csv` (didática, 5 observações).
#
# **Limitações.** A correlação é simétrica e não indica direção causal; a regressão
# escolhe $Y$ por um argumento teórico. Associação forte não prova causalidade
# (motivação, por exemplo, afeta horas e nota ao mesmo tempo).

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
from econometria.relatorio import linha, num, titulo


# %%
def resultados() -> dict:
    """Calcula médias, somas de desvios, r e as duas inclinações."""
    d = dados.carregar("horas_nota")
    X, Y = d["horas"].to_numpy(float), d["nota"].to_numpy(float)
    x, y = X - X.mean(), Y - Y.mean()
    yx = sm.OLS(Y, sm.add_constant(X)).fit()
    xy = sm.OLS(X, sm.add_constant(Y)).fit()
    r = float(np.corrcoef(X, Y)[0, 1])
    return {
        "media_x": X.mean(),
        "media_y": Y.mean(),
        "soma_xy": float((x * y).sum()),
        "soma_x2": float((x * x).sum()),
        "soma_y2": float((y * y).sum()),
        "r": r,
        "r2": r**2,
        "b_yx": float(yx.params[1]),
        "b_xy": float(xy.params[1]),
        "produto": float(yx.params[1] * xy.params[1]),
    }


# %%
def relatorio(r: dict) -> None:
    titulo("Somas de desvios")
    linha("média de X (horas)", r["media_x"], 1)
    linha("média de Y (nota)", r["media_y"], 1)
    linha("soma x*y", r["soma_xy"], 1)
    linha("soma x²", r["soma_x2"], 1)
    linha("soma y²", r["soma_y2"], 1)
    titulo("Correlação e regressões")
    linha("r", r["r"], 3)
    linha("b_YX (nota sobre horas)", r["b_yx"], 2)
    linha("b_XY (horas sobre nota)", r["b_xy"], 2)
    linha("b_YX * b_XY = r²", r["produto"], 3)
    titulo("Interpretação")
    print(f"Cada hora de estudo a mais está associada a {num(r['b_yx'], 2)} ponto a mais na")
    print("nota, em média. O r é o mesmo nos dois sentidos, mas as inclinações não:")
    print(f"1/b_XY = {num(1 / r['b_xy'], 2)} ≠ b_YX = {num(r['b_yx'], 2)}.")


# %%
if __name__ == "__main__":
    relatorio(resultados())
