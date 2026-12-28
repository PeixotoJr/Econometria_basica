// Valida laboratorios/js/econ.js contra o statsmodels/SciPy (referencias.json).
// Executar: node --test tests/laboratorios/
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const E = require(path.join(__dirname, "../../laboratorios/js/econ.js"));
const R = require("./referencias.json");

function perto(obtido, esperado, tol = 1e-6, rotulo = "") {
  const ok = Math.abs(obtido - esperado) <= tol * Math.max(1, Math.abs(esperado));
  assert.ok(ok, `${rotulo}: obtido ${obtido}, esperado ${esperado}`);
}
const vetor = (a, b, tol, r) => a.forEach((v, i) => perto(v, b[i], tol, `${r}[${i}]`));

test("MQO simples = statsmodels (Tabela 3.2)", () => {
  const { x, y, beta, ep, r2, sqr } = R.mqo_simples;
  const m = E.mqoSimples(x, y);
  vetor(m.beta, beta, 1e-9, "beta");
  vetor(m.ep, ep, 1e-9, "ep");
  perto(m.r2, r2, 1e-9, "r2");
  perto(m.sqr, sqr, 1e-9, "sqr");
});

test("MQO múltiplo, HC1, F e valores-p", () => {
  const r = R.mqo_multiplo;
  const m = E.mqo(r.X, r.y);
  vetor(m.beta, r.beta, 1e-9, "beta");
  vetor(m.ep, r.ep, 1e-9, "ep");
  perto(m.r2aj, r.r2aj, 1e-9, "r2aj");
  perto(m.F, r.F, 1e-8, "F");
  vetor(m.pt, r.pt, 1e-6, "p");
  vetor(E.mqo(r.X, r.y, { robusto: true }).ep, r.ep_hc1, 1e-9, "HC1");
});

test("Breusch-Pagan e White", () => {
  const r = R.heterocedasticidade;
  const m = E.mqo(r.X, r.y);
  const bp = E.breuschPagan(r.X, m.resid);
  const w = E.white(r.X, m.resid);
  perto(bp.lm, r.bp_lm, 1e-8, "BP");
  perto(bp.p, r.bp_p, 1e-6, "BP p");
  perto(w.lm, r.white_lm, 1e-8, "White");
  perto(w.p, r.white_p, 1e-6, "White p");
});

test("FIV e Durbin-Watson", () => {
  vetor(E.fiv(R.fiv.colunas), R.fiv.fiv, 1e-8, "FIV");
  perto(E.durbinWatson(R.durbin_watson.resid), R.durbin_watson.d, 1e-12, "d");
});

test("FAC, FACP, Ljung-Box, AR(2) e previsão", () => {
  const s = R.series;
  vetor(E.fac(s.y, 5), s.fac, 1e-10, "FAC");
  vetor(E.facp(s.y, 5), s.facp, 1e-8, "FACP");
  const lb = E.ljungBox(s.y, 10);
  perto(lb.q, s.lb_q, 1e-8, "Q");
  const ar = E.ajustarAR(s.y, 2);
  vetor(ar.beta, s.ar_params, 1e-9, "AR");
  perto(ar.sigma2MV, s.ar_sigma2, 1e-9, "sigma2");
  vetor(E.preverAR(s.y, ar, 3).map((p) => p.previsao), s.ar_prev, 1e-9, "previsão");
});

test("Dickey-Fuller (sem defasagens)", () => {
  const d = R.dickey_fuller;
  perto(E.dickeyFuller(d.y).tau, d.tau, 1e-8, "tau c");
  perto(E.dickeyFuller(d.y, true).tau, d.tau_ct, 1e-8, "tau ct");
});

test("Logit e probit por máxima verossimilhança", () => {
  const b = R.binario;
  const lg = E.binario(b.X, b.y, "logit");
  vetor(lg.beta, b.logit, 1e-6, "logit");
  vetor(lg.ep, b.logit_ep, 1e-5, "ep logit");
  perto(lg.ll, b.logit_ll, 1e-8, "ll");
  perto(lg.pseudoR2, b.logit_pseudo, 1e-8, "pseudo R2");
  const pb = E.binario(b.X, b.y, "probit");
  vetor(pb.beta, b.probit, 1e-6, "probit");
  // statsmodels usa a hessiana observada; o escore de Fisher usa a informação esperada:
  // os erros padrão do probit diferem na terceira casa.
  vetor(pb.ep, b.probit_ep, 1e-2, "ep probit");
});

test("Efeitos fixos (dentro do grupo)", () => {
  const p = R.painel;
  const fe = E.efeitosFixos(p.grupo, p.x, p.y);
  perto(fe.b2, p.b2, 1e-10, "b2");
  perto(fe.ep2, p.ep2, 1e-9, "ep2");
});

test("MQ2E = linearmodels IV2SLS (unadjusted)", () => {
  const r = R.mq2e;
  const m = E.mq2e(r.y, r.X, r.Z);
  vetor(m.beta, r.beta, 1e-8, "beta");
  vetor(m.ep, r.ep, 1e-6, "ep");
});

test("Um passo de Gauss-Newton", () => {
  const g = R.gauss_newton;
  vetor(E.passoGaussNewton(g.x, g.y, g.b0).b, g.b1, 1e-9, "b");
});

test("Distribuições = SciPy", () => {
  const d = R.distribuicoes;
  d.normal_cdf.forEach(([z, p]) => perto(E.normalCdf(z), p, 1e-10, `Φ(${z})`));
  d.normal_ppf.forEach(([q, z]) => perto(E.normalPpf(q), z, 1e-8, `Φ⁻¹(${q})`));
  d.t_cdf.forEach(([t, v, p]) => perto(E.tCdf(t, v), p, 1e-10, `t(${t},${v})`));
  d.t_ppf.forEach(([q, v, t]) => perto(E.tPpf(q, v), t, 1e-8, `t⁻¹(${q},${v})`));
  d.chi2_cdf.forEach(([x, k, p]) => perto(E.chi2Cdf(x, k), p, 1e-10, `χ²(${x},${k})`));
  d.chi2_ppf.forEach(([q, k, x]) => perto(E.chi2Ppf(q, k), x, 1e-8, `χ²⁻¹(${q},${k})`));
  d.f_cdf.forEach(([x, a, b, p]) => perto(E.fCdf(x, a, b), p, 1e-10, `F(${x},${a},${b})`));
  d.f_ppf.forEach(([q, a, b, x]) => perto(E.fPpf(q, a, b), x, 1e-8, `F⁻¹(${a},${b})`));
});

test("Gerador com semente é reprodutível e tem momentos corretos", () => {
  const a = E.criarRng(42).vetorNormal(5);
  const b = E.criarRng(42).vetorNormal(5);
  assert.deepEqual(a, b);
  const z = E.criarRng(7).vetorNormal(200000);
  perto(E.media(z), 0, 0.01, "média");
  perto(E.variancia(z), 1, 0.01, "variância");
});

test("Casos extremos: colinearidade perfeita e n <= k", () => {
  const x = [1, 2, 3, 4, 5];
  const X = x.map((v) => [1, v, 2 * v]);
  assert.throws(() => E.mqo(X, [1, 2, 3, 4, 6]), /singular/);
  assert.throws(() => E.mqo([[1, 1], [1, 2]], [1, 2]), /amostra pequena/);
});
