"""Gera ``referencias.json``: entradas e resultados do statsmodels/SciPy para validar
os cálculos em JavaScript dos laboratórios (``laboratorios/js/econ.js``).

Uso:
    python tests/laboratorios/gerar_referencias.py [--check]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import statsmodels.api as sm
from linearmodels.iv import IV2SLS
from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox, het_breuschpagan, het_white
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson
from statsmodels.tsa.ar_model import AutoReg
from statsmodels.tsa.stattools import acf, adfuller, pacf

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "python"))
from econometria import dados  # noqa: E402

DESTINO = Path(__file__).with_name("referencias.json")


def lista(v) -> list[float]:
    return [float(x) for x in np.asarray(v, dtype=float).ravel()]


def gerar() -> dict:
    ref: dict = {}
    s = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
    m = sm.OLS(s.salario, sm.add_constant(s.educ)).fit()
    ref["mqo_simples"] = {
        "x": lista(s.educ),
        "y": lista(s.salario),
        "beta": lista(m.params),
        "ep": lista(m.bse),
        "r2": m.rsquared,
        "sqr": m.ssr,
    }

    w = dados.carregar("salario_educ_exper")
    X = sm.add_constant(w[["educ", "exper"]])
    m = sm.OLS(w.salario, X).fit()
    rob = sm.OLS(w.salario, X).fit(cov_type="HC1")
    ref["mqo_multiplo"] = {
        "X": X.values.tolist(),
        "y": lista(w.salario),
        "beta": lista(m.params),
        "ep": lista(m.bse),
        "ep_hc1": lista(rob.bse),
        "r2": m.rsquared,
        "r2aj": m.rsquared_adj,
        "F": m.fvalue,
        "pF": m.f_pvalue,
        "pt": lista(m.pvalues),
    }

    h = dados.carregar("pd_vendas")
    Xh = sm.add_constant(h.vendas)
    mh = sm.OLS(h.pd, Xh).fit()
    bp = het_breuschpagan(mh.resid, Xh)
    wh = het_white(mh.resid, Xh)
    ref["heterocedasticidade"] = {
        "X": Xh.values.tolist(),
        "y": lista(h.pd),
        "bp_lm": bp[0],
        "bp_p": bp[1],
        "white_lm": wh[0],
        "white_p": wh[1],
    }

    c = dados.carregar("tabela_10_5_consumo_renda_riqueza", colecao="livro")
    Xc = sm.add_constant(c[["renda", "riqueza"]]).values
    ref["fiv"] = {
        "colunas": [lista(c.renda), lista(c.riqueza)],
        "fiv": [variance_inflation_factor(Xc, j) for j in (1, 2)],
    }

    a = dados.carregar("serie_ar1")
    ma = sm.OLS(a.y, sm.add_constant(a.x)).fit()
    ref["durbin_watson"] = {"resid": lista(ma.resid), "d": durbin_watson(ma.resid)}

    y = dados.carregar("serie_ar2").y.to_numpy()
    ar = AutoReg(y, lags=2, trend="c").fit()
    lb = acorr_ljungbox(y, lags=[10])
    ref["series"] = {
        "y": lista(y),
        "fac": lista(acf(y, nlags=5, fft=False)),
        "facp": lista(pacf(y, nlags=5, method="ldb")),
        "ar_params": lista(ar.params),
        "ar_sigma2": float(ar.sigma2),
        "ar_prev": lista(ar.predict(start=len(y), end=len(y) + 2)),
        "lb_q": float(lb.iloc[0, 0]),
        "lb_p": float(lb.iloc[0, 1]),
    }
    pa = dados.carregar("series_raiz_unitaria").pa1.to_numpy()
    df = adfuller(pa, maxlag=0, regression="c", autolag=None)
    dft = adfuller(pa, maxlag=0, regression="ct", autolag=None)
    ref["dickey_fuller"] = {"y": lista(pa), "tau": df[0], "tau_ct": dft[0]}

    ap = dados.carregar("aprovacao_selecao")
    Xa = sm.add_constant(ap.nota)
    lg = sm.Logit(ap.aprov, Xa).fit(disp=0)
    pb = sm.Probit(ap.aprov, Xa).fit(disp=0)
    ref["binario"] = {
        "X": Xa.values.tolist(),
        "y": lista(ap.aprov),
        "logit": lista(lg.params),
        "logit_ep": lista(lg.bse),
        "logit_ll": lg.llf,
        "logit_pseudo": lg.prsquared,
        "probit": lista(pb.params),
        "probit_ep": lista(pb.bse),
    }

    p = dados.carregar("painel_firmas")
    ref["painel"] = {
        "grupo": p.firma.tolist(),
        "x": lista(p.invest),
        "y": lista(p.lucro),
        "b2": 1.9666666666666666,
    }
    import statsmodels.formula.api as smf

    fe = smf.ols("lucro ~ invest + C(firma)", p).fit()
    ref["painel"].update(b2=fe.params["invest"], ep2=fe.bse["invest"])

    od = dados.carregar("oferta_demanda").assign(c=1.0)
    iv = IV2SLS(od.Q, od[["c", "C"]], od.P, od.R).fit(cov_type="unadjusted")
    ref["mq2e"] = {
        "y": lista(od.Q),
        "X": od[["c", "P", "C"]].values.tolist(),
        "Z": od[["c", "R", "C"]].values.tolist(),
        "beta": [iv.params["c"], iv.params["P"], iv.params["C"]],
        "ep": [iv.std_errors["c"], iv.std_errors["P"], iv.std_errors["C"]],
    }

    g = dados.carregar("crescimento_app")
    x, yy = g.mes.to_numpy(float), g.usuarios.to_numpy(float)
    b = np.array([2.0, 0.35])
    J = np.column_stack([np.exp(b[1] * x), b[0] * x * np.exp(b[1] * x)])
    b1 = b + np.linalg.lstsq(J, yy - b[0] * np.exp(b[1] * x), rcond=None)[0]
    ref["gauss_newton"] = {"x": lista(x), "y": lista(yy), "b0": lista(b), "b1": lista(b1)}

    pts = [-2.5, -1.0, 0.3, 1.96]
    ref["distribuicoes"] = {
        "normal_cdf": [[z, stats.norm.cdf(z)] for z in pts],
        "normal_ppf": [[q, stats.norm.ppf(q)] for q in (0.025, 0.5, 0.975)],
        "t_cdf": [[t, v, stats.t.cdf(t, v)] for t in (-2.0, 0.5, 3.1) for v in (3, 11, 40)],
        "t_ppf": [[q, v, stats.t.ppf(q, v)] for q in (0.95, 0.975) for v in (4, 11, 30)],
        "chi2_cdf": [
            [x_, k, stats.chi2.cdf(x_, k)] for x_ in (0.5, 3.8, 21.9) for k in (1, 2, 11)
        ],
        "chi2_ppf": [[q, k, stats.chi2.ppf(q, k)] for q in (0.025, 0.975) for k in (2, 11)],
        "f_cdf": [
            [x_, a_, b_, stats.f.cdf(x_, a_, b_)]
            for x_ in (0.6, 4.26)
            for a_, b_ in ((1, 11), (2, 9), (3, 11))
        ],
        "f_ppf": [[0.95, a_, b_, stats.f.ppf(0.95, a_, b_)] for a_, b_ in ((1, 11), (2, 9))],
    }
    return ref


TOL_REL = 1e-8  # BLAS/LAPACK de máquinas diferentes mudam só os últimos dígitos


def diferencas(a, b, caminho: str = "") -> list[str]:
    """Compara duas estruturas JSON com tolerância relativa nos números."""
    if isinstance(a, dict) and isinstance(b, dict):
        if a.keys() != b.keys():
            return [f"{caminho}: chaves diferentes"]
        return [d for k in a for d in diferencas(a[k], b[k], f"{caminho}/{k}")]
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{caminho}: tamanhos {len(a)} e {len(b)}"]
        pares = enumerate(zip(a, b, strict=True))
        return [d for i, (x, y) in pares for d in diferencas(x, y, f"{caminho}[{i}]")]
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        ok = abs(a - b) <= TOL_REL * max(1.0, abs(a), abs(b))
        return [] if ok else [f"{caminho}: {a!r} != {b!r}"]
    return [] if a == b else [f"{caminho}: {a!r} != {b!r}"]


def main() -> int:
    atual = gerar()
    texto = json.dumps(atual, indent=1) + "\n"
    if "--check" in sys.argv:
        if not DESTINO.exists():
            print("desatualizado: tests/laboratorios/referencias.json (ausente)")
            return 1
        difs = diferencas(json.loads(texto), json.loads(DESTINO.read_text()))
        for d in difs[:20]:
            print(f"  {d}")
        print("atualizado" if not difs else "desatualizado: tests/laboratorios/referencias.json")
        return 1 if difs else 0
    DESTINO.write_text(texto)
    print(f"gravado {DESTINO.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
