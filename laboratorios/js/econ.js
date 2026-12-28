/*
 * econ.js — cálculos econométricos dos laboratórios (Gujarati e Porter, 2011).
 *
 * Script clássico (sem módulos) para funcionar também ao abrir o HTML direto do disco.
 * No navegador expõe o objeto global `Econ`; no Node, é exportado com `module.exports`.
 * Os resultados são conferidos contra o statsmodels em tests/laboratorios/.
 */
(function (raiz) {
  "use strict";

  // ------------------------------------------------------------ números aleatórios
  /** Gerador pseudoaleatório com semente (mulberry32) e sorteios usuais. */
  function criarRng(semente) {
    let a = semente >>> 0;
    let reserva = null;
    const unif = () => {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    const normal = (media = 0, dp = 1) => {
      if (reserva !== null) {
        const z = reserva;
        reserva = null;
        return media + dp * z;
      }
      let u = 0;
      while (u === 0) u = unif();
      const v = unif();
      const r = Math.sqrt(-2 * Math.log(u));
      reserva = r * Math.sin(2 * Math.PI * v);
      return media + dp * r * Math.cos(2 * Math.PI * v);
    };
    return {
      uniforme: (lo = 0, hi = 1) => lo + (hi - lo) * unif(),
      normal,
      exponencial: (taxa = 1) => -Math.log(1 - unif()) / taxa,
      bernoulli: (p) => (unif() < p ? 1 : 0),
      vetorNormal: (n, media = 0, dp = 1) => Array.from({ length: n }, () => normal(media, dp)),
    };
  }

  // ---------------------------------------------------------------- estatística básica
  const soma = (v) => v.reduce((s, x) => s + x, 0);
  const media = (v) => soma(v) / v.length;
  const desvios = (v) => {
    const m = media(v);
    return v.map((x) => x - m);
  };
  const variancia = (v, gl = 1) => {
    const d = desvios(v);
    return soma(d.map((x) => x * x)) / (v.length - gl);
  };
  const correlacao = (x, y) => {
    const dx = desvios(x);
    const dy = desvios(y);
    const sxy = soma(dx.map((d, i) => d * dy[i]));
    return sxy / Math.sqrt(soma(dx.map((d) => d * d)) * soma(dy.map((d) => d * d)));
  };

  // ------------------------------------------------------------------------ matrizes
  const transposta = (A) => A[0].map((_, j) => A.map((l) => l[j]));
  const produto = (A, B) =>
    A.map((l) => B[0].map((_, j) => l.reduce((s, a, k) => s + a * B[k][j], 0)));
  const produtoVetor = (A, v) => A.map((l) => l.reduce((s, a, k) => s + a * v[k], 0));

  /** Inversa por Gauss-Jordan com pivoteamento parcial. */
  function inversa(M) {
    const n = M.length;
    const A = M.map((l, i) => [...l, ...Array.from({ length: n }, (_, j) => (i === j ? 1 : 0))]);
    for (let c = 0; c < n; c++) {
      let p = c;
      for (let i = c + 1; i < n; i++) if (Math.abs(A[i][c]) > Math.abs(A[p][c])) p = i;
      if (Math.abs(A[p][c]) < 1e-12) throw new Error("matriz singular (colinearidade perfeita)");
      [A[c], A[p]] = [A[p], A[c]];
      const piv = A[c][c];
      for (let j = 0; j < 2 * n; j++) A[c][j] /= piv;
      for (let i = 0; i < n; i++) {
        if (i === c) continue;
        const f = A[i][c];
        if (f !== 0) for (let j = 0; j < 2 * n; j++) A[i][j] -= f * A[c][j];
      }
    }
    return A.map((l) => l.slice(n));
  }

  /** Acrescenta a coluna de 1s (intercepto) a uma lista de colunas. */
  const comConstante = (colunas) => {
    const n = colunas[0].length;
    return Array.from({ length: n }, (_, i) => [1, ...colunas.map((c) => c[i])]);
  };

  // ------------------------------------------------------------------------ MQO
  /**
   * MQO matricial. X: matriz n × k (inclua a constante); y: vetor.
   * Devolve coeficientes, erros padrão, t, R², R² ajustado, F, SQR, resíduos etc.
   */
  function mqo(X, y, opcoes = {}) {
    const n = X.length;
    const k = X[0].length;
    if (n <= k) throw new Error(`amostra pequena: n=${n}, k=${k}`);
    const Xt = transposta(X);
    const XtXi = inversa(produto(Xt, X));
    const beta = produtoVetor(XtXi, produtoVetor(Xt, y));
    const ajustados = produtoVetor(X, beta);
    const resid = y.map((v, i) => v - ajustados[i]);
    const sqr = soma(resid.map((e) => e * e));
    const sqt = soma(desvios(y).map((d) => d * d));
    const temConst = X.every((l) => l[0] === 1);
    const sqtUsada = temConst ? sqt : soma(y.map((v) => v * v));
    const sigma2 = sqr / (n - k);
    let cov = XtXi.map((l) => l.map((v) => v * sigma2));
    if (opcoes.robusto) {
      // HC1 de White: (X'X)^-1 X' diag(u²) X (X'X)^-1 · n/(n-k)
      const meio = Xt.map((li) => Xt.map((lj) => soma(li.map((a, t) => a * lj[t] * resid[t] ** 2))));
      cov = produto(produto(XtXi, meio), XtXi).map((l) => l.map((v) => (v * n) / (n - k)));
    }
    const ep = cov.map((l, i) => Math.sqrt(l[i]));
    const r2 = 1 - sqr / sqtUsada;
    const F = temConst && k > 1 ? (r2 / (k - 1)) / ((1 - r2) / (n - k)) : NaN;
    return {
      beta, ep, t: beta.map((b, i) => b / ep[i]), cov, ajustados, resid, sqr, sqt, sqe: sqt - sqr,
      sigma2, r2, r2aj: 1 - (1 - r2) * (n - 1) / (n - k), F, n, k, gl: n - k,
      pF: temConst && k > 1 ? 1 - fCdf(F, k - 1, n - k) : NaN,
      pt: beta.map((b, i) => 2 * (1 - tCdf(Math.abs(b / ep[i]), n - k))),
    };
  }

  /** Regressão simples pelas fórmulas do livro (Seção 3.1). */
  function mqoSimples(x, y) {
    const r = mqo(comConstante([x]), y);
    return { ...r, b1: r.beta[0], b2: r.beta[1], ep1: r.ep[0], ep2: r.ep[1] };
  }

  // ------------------------------------------------------------- funções especiais
  function lgama(x) {
    const g = 7;
    const c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313,
      -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6,
      1.5056327351493116e-7];
    if (x < 0.5) return Math.log(Math.PI / Math.abs(Math.sin(Math.PI * x))) - lgama(1 - x);
    x -= 1;
    let a = c[0];
    const t = x + g + 0.5;
    for (let i = 1; i < 9; i++) a += c[i] / (x + i);
    return 0.5 * Math.log(2 * Math.PI) + (x + 0.5) * Math.log(t) - t + Math.log(a);
  }

  /** Gama incompleta regularizada inferior P(a, x). */
  function gamaInc(a, x) {
    if (x <= 0) return 0;
    if (x < a + 1) {
      let ap = a;
      let s = 1 / a;
      let d = s;
      for (let i = 0; i < 1000; i++) {
        ap += 1;
        d *= x / ap;
        s += d;
        if (Math.abs(d) < Math.abs(s) * 1e-16) break;
      }
      return s * Math.exp(-x + a * Math.log(x) - lgama(a));
    }
    let b = x + 1 - a;
    let c = 1e300;
    let d = 1 / b;
    let h = d;
    for (let i = 1; i < 1000; i++) {
      const an = -i * (i - a);
      b += 2;
      d = an * d + b;
      if (Math.abs(d) < 1e-300) d = 1e-300;
      c = b + an / c;
      if (Math.abs(c) < 1e-300) c = 1e-300;
      d = 1 / d;
      const del = d * c;
      h *= del;
      if (Math.abs(del - 1) < 1e-16) break;
    }
    return 1 - Math.exp(-x + a * Math.log(x) - lgama(a)) * h;
  }

  /** Beta incompleta regularizada I_x(a, b) (fração continuada). */
  function betaInc(x, a, b) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    const lbt = lgama(a + b) - lgama(a) - lgama(b) + a * Math.log(x) + b * Math.log(1 - x);
    const fc = (x, a, b) => {
      let c = 1;
      let d = 1 - ((a + b) * x) / (a + 1);
      if (Math.abs(d) < 1e-300) d = 1e-300;
      d = 1 / d;
      let h = d;
      for (let m = 1; m < 1000; m++) {
        const m2 = 2 * m;
        let aa = (m * (b - m) * x) / ((a + m2 - 1) * (a + m2));
        d = 1 + aa * d;
        if (Math.abs(d) < 1e-300) d = 1e-300;
        c = 1 + aa / c;
        if (Math.abs(c) < 1e-300) c = 1e-300;
        d = 1 / d;
        h *= d * c;
        aa = (-(a + m) * (a + b + m) * x) / ((a + m2) * (a + m2 + 1));
        d = 1 + aa * d;
        if (Math.abs(d) < 1e-300) d = 1e-300;
        c = 1 + aa / c;
        if (Math.abs(c) < 1e-300) c = 1e-300;
        d = 1 / d;
        const del = d * c;
        h *= del;
        if (Math.abs(del - 1) < 1e-16) break;
      }
      return h;
    };
    return x < (a + 1) / (a + b + 2)
      ? (Math.exp(lbt) * fc(x, a, b)) / a
      : 1 - (Math.exp(lbt) * fc(1 - x, b, a)) / b;
  }

  // --------------------------------------------------------------- distribuições
  const normalPdf = (z) => Math.exp(-0.5 * z * z) / Math.sqrt(2 * Math.PI);
  const normalCdf = (z) => (z >= 0 ? 0.5 + 0.5 * gamaInc(0.5, (z * z) / 2)
    : 0.5 - 0.5 * gamaInc(0.5, (z * z) / 2));
  const tPdf = (t, v) =>
    Math.exp(lgama((v + 1) / 2) - lgama(v / 2) - 0.5 * Math.log(v * Math.PI)
      - ((v + 1) / 2) * Math.log(1 + (t * t) / v));
  function tCdf(t, v) {
    const p = 0.5 * betaInc(v / (v + t * t), v / 2, 0.5);
    return t >= 0 ? 1 - p : p;
  }
  const chi2Cdf = (x, k) => gamaInc(k / 2, x / 2);
  const chi2Pdf = (x, k) => (x <= 0 ? 0
    : Math.exp((k / 2 - 1) * Math.log(x) - x / 2 - (k / 2) * Math.log(2) - lgama(k / 2)));
  const fCdf = (x, d1, d2) => (x <= 0 ? 0 : betaInc((d1 * x) / (d1 * x + d2), d1 / 2, d2 / 2));

  /** Inversa numérica de uma cdf crescente, por bisseção. */
  function inverter(cdf, p, lo, hi) {
    while (cdf(lo) > p) lo = lo * 2 - 1;
    while (cdf(hi) < p) hi = hi * 2 + 1;
    for (let i = 0; i < 200; i++) {
      const m = (lo + hi) / 2;
      if (cdf(m) < p) lo = m;
      else hi = m;
      if (hi - lo < 1e-12 * Math.max(1, Math.abs(m))) break;
    }
    return (lo + hi) / 2;
  }
  const normalPpf = (p) => inverter(normalCdf, p, -10, 10);
  const tPpf = (p, v) => inverter((x) => tCdf(x, v), p, -50, 50);
  const chi2Ppf = (p, k) => inverter((x) => chi2Cdf(x, k), p, 0, 10 * k + 50);
  const fPpf = (p, d1, d2) => inverter((x) => fCdf(x, d1, d2), p, 0, 100);

  // -------------------------------------------------------------------- diagnóstico
  /** Estatística d de Durbin-Watson (Seção 12.6). */
  const durbinWatson = (e) => {
    let num = 0;
    for (let t = 1; t < e.length; t++) num += (e[t] - e[t - 1]) ** 2;
    return num / soma(e.map((v) => v * v));
  };

  /** Breusch-Pagan na versão nR² (Koenker), como statsmodels.het_breuschpagan. */
  function breuschPagan(X, resid) {
    const aux = mqo(X, resid.map((e) => e * e));
    const lm = X.length * aux.r2;
    const gl = X[0].length - 1;
    return { lm, gl, p: 1 - chi2Cdf(lm, gl) };
  }

  /** Teste geral de White: regressores, quadrados e produtos cruzados (Seção 11.5). */
  function white(X, resid) {
    const k = X[0].length;
    const Z = X.map((l) => {
      const termos = [];
      for (let i = 0; i < k; i++) for (let j = i; j < k; j++) termos.push(l[i] * l[j]);
      return termos;
    });
    const aux = mqo(Z, resid.map((e) => e * e));
    const lm = X.length * aux.r2;
    const gl = Z[0].length - 1;
    return { lm, gl, p: 1 - chi2Cdf(lm, gl) };
  }

  /** FIV de cada coluna de regressores (sem a constante). */
  function fiv(colunas) {
    return colunas.map((c, j) => {
      const outras = colunas.filter((_, i) => i !== j);
      const aux = mqo(comConstante(outras), c);
      return 1 / (1 - aux.r2);
    });
  }

  // ---------------------------------------------------------------- séries temporais
  /** FAC amostral (mesma fórmula do statsmodels.acf). */
  function fac(y, defasagens) {
    const d = desvios(y);
    const g0 = soma(d.map((v) => v * v));
    const r = [1];
    for (let k = 1; k <= defasagens; k++) {
      let s = 0;
      for (let t = k; t < d.length; t++) s += d[t] * d[t - k];
      r.push(s / g0);
    }
    return r;
  }

  /** FACP por Durbin-Levinson sobre a FAC (statsmodels.pacf, method="ldb"). */
  function facp(y, defasagens) {
    const r = fac(y, defasagens);
    const res = [1];
    let phi = [];
    for (let k = 1; k <= defasagens; k++) {
      let num = r[k];
      let den = 1;
      for (let j = 1; j < k; j++) {
        num -= phi[j - 1] * r[k - j];
        den -= phi[j - 1] * r[j];
      }
      const pkk = num / den;
      const novo = phi.map((p, j) => p - pkk * phi[k - 2 - j]);
      novo.push(pkk);
      phi = novo;
      res.push(pkk);
    }
    return res;
  }

  /** Q de Ljung-Box com h defasagens. */
  function ljungBox(y, h) {
    const n = y.length;
    const r = fac(y, h);
    let q = 0;
    for (let k = 1; k <= h; k++) q += (r[k] * r[k]) / (n - k);
    q *= n * (n + 2);
    return { q, p: 1 - chi2Cdf(q, h) };
  }

  /** Ajusta AR(p) com constante por MQO condicional (statsmodels AutoReg). */
  function ajustarAR(y, p) {
    const linhas = [];
    const alvo = [];
    for (let t = p; t < y.length; t++) {
      linhas.push([1, ...Array.from({ length: p }, (_, j) => y[t - j - 1])]);
      alvo.push(y[t]);
    }
    const m = mqo(linhas, alvo);
    const sigma2 = m.sqr / alvo.length; // estimador de MV condicional, como o AutoReg
    return { ...m, phi: m.beta.slice(1), c: m.beta[0], sigma2MV: sigma2 };
  }

  /** Previsões de um AR(p) com intervalos de 95% (pesos psi). */
  function preverAR(y, modelo, h, nivel = 0.95) {
    const { c, phi, sigma2MV } = modelo;
    const p = phi.length;
    const hist = y.slice();
    const psi = [1];
    const saida = [];
    const z = normalPpf(0.5 + nivel / 2);
    for (let j = 1; j < h; j++) {
      let s = 0;
      for (let i = 1; i <= Math.min(j, p); i++) s += phi[i - 1] * psi[j - i];
      psi.push(s);
    }
    for (let k = 0; k < h; k++) {
      let f = c;
      for (let i = 0; i < p; i++) f += phi[i] * hist[hist.length - 1 - i];
      hist.push(f);
      const v = sigma2MV * soma(psi.slice(0, k + 1).map((q) => q * q));
      saida.push({ previsao: f, inf: f - z * Math.sqrt(v), sup: f + z * Math.sqrt(v) });
    }
    return saida;
  }

  /** Dickey-Fuller sem defasagens: ΔY_t = b1 + δ Y_(t-1) [+ b2 t] + u_t. */
  function dickeyFuller(y, tendencia = false) {
    const X = [];
    const dy = [];
    for (let t = 1; t < y.length; t++) {
      X.push(tendencia ? [1, y[t - 1], t] : [1, y[t - 1]]);
      dy.push(y[t] - y[t - 1]);
    }
    const m = mqo(X, dy);
    return { delta: m.beta[1], tau: m.t[1], critico5: tendencia ? -3.44 : -2.88 };
  }

  // ------------------------------------------------------------- resposta binária
  /** Logit ou probit por máxima verossimilhança (Newton / escore de Fisher). */
  function binario(X, y, ligacao = "logit", iteracoes = 50) {
    const k = X[0].length;
    let b = Array(k).fill(0);
    const historico = [];
    const F = ligacao === "logit" ? (z) => 1 / (1 + Math.exp(-z)) : normalCdf;
    const f = ligacao === "logit" ? (z) => { const p = F(z); return p * (1 - p); } : normalPdf;
    for (let it = 0; it < iteracoes; it++) {
      const z = produtoVetor(X, b);
      const p = z.map((v) => Math.min(Math.max(F(v), 1e-12), 1 - 1e-12));
      const dens = z.map(f);
      const w = p.map((pi, i) => (dens[i] * dens[i]) / (pi * (1 - pi)));
      const u = y.map((yi, i) => ((yi - p[i]) * dens[i]) / (p[i] * (1 - p[i])));
      const XtWX = Array.from({ length: k }, (_, a) =>
        Array.from({ length: k }, (_, c) => soma(X.map((l, i) => l[a] * l[c] * w[i]))));
      const grad = Array.from({ length: k }, (_, a) => soma(X.map((l, i) => l[a] * u[i])));
      const inv = inversa(XtWX);
      const passo = produtoVetor(inv, grad);
      b = b.map((v, i) => v + passo[i]);
      const ll = soma(y.map((yi, i) => yi * Math.log(p[i]) + (1 - yi) * Math.log(1 - p[i])));
      historico.push({ b: b.slice(), ll });
      if (Math.max(...passo.map(Math.abs)) < 1e-10) break;
    }
    const z = produtoVetor(X, b);
    const p = z.map(F);
    const dens = z.map(f);
    const w = p.map((pi, i) => (dens[i] * dens[i]) / (pi * (1 - pi)));
    const cov = inversa(Array.from({ length: k }, (_, a) =>
      Array.from({ length: k }, (_, c) => soma(X.map((l, i) => l[a] * l[c] * w[i])))));
    const ll = soma(y.map((yi, i) => yi * Math.log(p[i]) + (1 - yi) * Math.log(1 - p[i])));
    const pm = media(y);
    const ll0 = y.length * (pm * Math.log(pm) + (1 - pm) * Math.log(1 - pm));
    return {
      beta: b, ep: cov.map((l, i) => Math.sqrt(l[i])), prob: p, ll, ll0,
      pseudoR2: 1 - ll / ll0, historico, F, f,
    };
  }

  // ------------------------------------------------------------------------ painel
  /** Estimador dentro do grupo (efeitos fixos) para um regressor. */
  function efeitosFixos(grupo, x, y) {
    const ids = [...new Set(grupo)];
    const mx = {};
    const my = {};
    ids.forEach((g) => {
      const idx = grupo.map((v, i) => (v === g ? i : -1)).filter((i) => i >= 0);
      mx[g] = media(idx.map((i) => x[i]));
      my[g] = media(idx.map((i) => y[i]));
    });
    const xd = x.map((v, i) => v - mx[grupo[i]]);
    const yd = y.map((v, i) => v - my[grupo[i]]);
    const b2 = soma(xd.map((v, i) => v * yd[i])) / soma(xd.map((v) => v * v));
    const n = x.length;
    const res = yd.map((v, i) => v - b2 * xd[i]);
    const sigma2 = soma(res.map((e) => e * e)) / (n - ids.length - 1);
    const interceptos = Object.fromEntries(ids.map((g) => [g, my[g] - b2 * mx[g]]));
    return { b2, ep2: Math.sqrt(sigma2 / soma(xd.map((v) => v * v))), interceptos, xd, yd, mx, my };
  }

  // ------------------------------------------------------- variáveis instrumentais
  /** MQ2E: y em X (com endógenas), instrumentos Z (incluem as exógenas de X). */
  function mq2e(y, X, Z) {
    const Zt = transposta(Z);
    const Pz = produto(produto(Z, inversa(produto(Zt, Z))), Zt);
    const Xh = produto(Pz, X);
    const Xht = transposta(Xh);
    const inv = inversa(produto(Xht, X));
    const beta = produtoVetor(inv, produtoVetor(Xht, y));
    const res = y.map((v, i) => v - soma(X[i].map((a, j) => a * beta[j])));
    const sigma2 = soma(res.map((e) => e * e)) / y.length; // "unadjusted" do linearmodels
    const cov = inversa(produto(Xht, Xh)).map((l) => l.map((v) => v * sigma2));
    return { beta, ep: cov.map((l, i) => Math.sqrt(l[i])), resid: res };
  }

  // ------------------------------------------------------------- não linear (Cap. 14)
  /** Um passo de Gauss-Newton para Y = b1·exp(b2·X) + u. */
  function passoGaussNewton(x, y, b) {
    const f = x.map((xi) => b[0] * Math.exp(b[1] * xi));
    const r = y.map((yi, i) => yi - f[i]);
    const J = x.map((xi) => [Math.exp(b[1] * xi), b[0] * xi * Math.exp(b[1] * xi)]);
    const Jt = transposta(J);
    const delta = produtoVetor(inversa(produto(Jt, J)), produtoVetor(Jt, r));
    const novo = [b[0] + delta[0], b[1] + delta[1]];
    const sqr = (bb) => soma(x.map((xi, i) => (y[i] - bb[0] * Math.exp(bb[1] * xi)) ** 2));
    return { b: novo, sqrAntes: sqr(b), sqrDepois: sqr(novo) };
  }

  const Econ = {
    criarRng, soma, media, desvios, variancia, correlacao,
    transposta, produto, produtoVetor, inversa, comConstante,
    mqo, mqoSimples, lgama, gamaInc, betaInc,
    normalPdf, normalCdf, normalPpf, tPdf, tCdf, tPpf, chi2Pdf, chi2Cdf, chi2Ppf, fCdf, fPpf,
    durbinWatson, breuschPagan, white, fiv,
    fac, facp, ljungBox, ajustarAR, preverAR, dickeyFuller,
    binario, efeitosFixos, mq2e, passoGaussNewton,
  };
  if (typeof module !== "undefined" && module.exports) module.exports = Econ;
  else raiz.Econ = Econ;
})(typeof globalThis !== "undefined" ? globalThis : this);
