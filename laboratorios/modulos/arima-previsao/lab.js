/* Laboratório: identificação ARIMA pela FAC/FACP e previsão (Cap. 22). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const H = 12;
  const DEF = 12;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "t", rotuloY: "Yₜ", altura: 280 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "Defasagem k", rotuloY: "Correlação", altura: 240 })
    .limites(0, DEF + 1, -1, 1);
  const PROC = {
    ar1: { nome: "AR(1): φ₁ = 0,7", phi: [0.7], theta: 0 },
    ar2: { nome: "AR(2): φ₁ = 0,5, φ₂ = 0,3", phi: [0.5, 0.3], theta: 0 },
    ma1: { nome: "MA(1): θ = 0,6", phi: [], theta: 0.6 },
    arma: { nome: "ARMA(1,1): φ₁ = 0,6, θ = 0,4", phi: [0.6], theta: 0.4 },
  };

  function gerar(proc, T, semente) {
    const rng = E.criarRng(semente);
    const e = rng.vetorNormal(T + 100);
    const y = Array(T + 100).fill(0);
    for (let t = 2; t < T + 100; t++) {
      y[t] = proc.phi.reduce((s, ph, j) => s + ph * y[t - j - 1], 0) + e[t] + proc.theta * e[t - 1];
    }
    return y.slice(100).map((v) => 100 + v);
  }

  const lab = Lab.criar({
    parametros: [
      { id: "proc", rotulo: "Processo gerador", valor: "ar2", opcoes: Object.entries(PROC).map(([k, v]) => [k, v.nome]) },
      { id: "p", rotulo: "Ordem p do AR ajustado", min: 1, max: 4, passo: 1, valor: 2, casas: 0 },
      { id: "semente", rotulo: "Semente", min: 1, max: 99, passo: 1, valor: 13, casas: 0 },
    ],
    velocidade: 10,
    reiniciar: (p) => ({ y: gerar(PROC[p.proc], 400, Math.round(p.semente)), T: 40 }),
    passo(est) {
      est.T += 5;
      return est.T < est.y.length;
    },
    desenhar(est, p) {
      const y = est.y.slice(0, est.T);
      const m = E.ajustarAR(y, Math.round(p.p));
      const prev = E.preverAR(y, m, H);
      const ini = Math.max(0, est.T - 120);
      const vis = y.slice(ini);
      const todos = vis.concat(prev.map((q) => q.inf), prev.map((q) => q.sup));
      g1.limites(ini, est.T + H, Math.min(...todos) - 0.5, Math.max(...todos) + 0.5).limpar().eixos();
      g1.linha(vis.map((_, i) => ini + i), vis, CORES.azul, 1.5);
      const tp = prev.map((_, h) => est.T + h);
      g1.faixa([est.T - 1, ...tp], [y[est.T - 1], ...prev.map((q) => q.inf)], [y[est.T - 1], ...prev.map((q) => q.sup)],
        "rgba(215,0,0,0.15)");
      g1.linha([est.T - 1, ...tp], [y[est.T - 1], ...prev.map((q) => q.previsao)], CORES.vermelho, 2);
      g1.segmento(ini, E.media(y), est.T + H, E.media(y), CORES.cinza, 1, true);
      const ac = E.fac(y, DEF);
      const pac = E.facp(y, DEF);
      const ks = Array.from({ length: DEF }, (_, k) => k + 1);
      const banda = 1.96 / Math.sqrt(y.length);
      g2.limpar().eixos();
      g2.barras(ks.map((k) => k - 0.17), ks.map((k) => ac[k]), CORES.azul, 0.3);
      g2.barras(ks.map((k) => k + 0.17), ks.map((k) => pac[k]), CORES.verde, 0.3);
      g2.segmento(0, banda, DEF + 1, banda, CORES.vermelho, 1, true);
      g2.segmento(0, -banda, DEF + 1, -banda, CORES.vermelho, 1, true);
      g2.legenda([[CORES.azul, "FAC"], [CORES.verde, "FACP"]]);
    },
    resultados(est, p) {
      const y = est.y.slice(0, est.T);
      const m = E.ajustarAR(y, Math.round(p.p));
      const lb = E.ljungBox(m.resid, 10);
      const prev = E.preverAR(y, m, 3);
      return `<p>T = ${est.T}. AR(${Math.round(p.p)}) por MQO condicional: δ̂ = ${f(m.c, 3)}; `
        + m.phi.map((ph, i) => `α̂${i + 1} = ${f(ph, 3)} (ep ${f(m.ep[i + 1], 3)})`).join("; ")
        + `; σ̂² = ${f(m.sigma2MV, 3)}.</p>`
        + `<p>Ljung-Box dos resíduos, 10 defasagens: Q = ${f(lb.q, 2)} (p = ${f(lb.p, 3)}) — `
        + (lb.p < 0.05 ? '<span class="destaque">resíduos não são ruído branco: aumente p</span>'
          : '<span class="ok">resíduos compatíveis com ruído branco</span>') + ".</p>"
        + Lab.tabela(["h", "Previsão", "IC 95%"], prev.map((q, h) => [String(h + 1), f(q.previsao, 2),
          `[${f(q.inf, 2)}; ${f(q.sup, 2)}]`]));
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
