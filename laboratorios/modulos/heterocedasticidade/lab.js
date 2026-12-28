/* Laboratório: heterocedasticidade, testes e erros padrão robustos (Cap. 11). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "X", rotuloY: "Y", altura: 300 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "X", rotuloY: "û²", altura: 220 });

  const lab = Lab.criar({
    parametros: [
      { id: "gama", rotulo: "Intensidade γ (σᵢ = 0,3·(Xᵢ/25)^γ)", min: 0, max: 2, passo: 0.1, valor: 1, casas: 1 },
      { id: "n", rotulo: "n", min: 20, max: 500, passo: 10, valor: 50, casas: 0 },
      { id: "lote", rotulo: "Amostras por passo", min: 1, max: 50, passo: 1, valor: 10, casas: 0 },
    ],
    velocidade: 8,
    reiniciar: () => ({ total: 0, cobreUsual: 0, cobreRob: 0, rejBP: 0, ultima: null, rng: E.criarRng(11) }),
    passo(est, p) {
      const { rng } = est;
      for (let k = 0; k < p.lote; k++) {
        const x = Array.from({ length: p.n }, () => rng.uniforme(5, 50));
        // Com γ = 1, σᵢ = 0,012·Xᵢ, como na simulação do Cap. 11.
        const y = x.map((v) => 0.2 + 0.05 * v + rng.normal(0, 0.3 * (v / 25) ** p.gama));
        const X = E.comConstante([x]);
        const m = E.mqo(X, y);
        const r = E.mqo(X, y, { robusto: true });
        const tc = E.tPpf(0.975, m.gl);
        est.total += 1;
        est.cobreUsual += Math.abs(m.beta[1] - 0.05) <= tc * m.ep[1];
        est.cobreRob += Math.abs(m.beta[1] - 0.05) <= tc * r.ep[1];
        const bp = E.breuschPagan(X, m.resid);
        est.rejBP += bp.p < 0.05;
        if (k === p.lote - 1) est.ultima = { x, y, m, r, bp, wh: E.white(X, m.resid) };
      }
      return est.total < 10000;
    },
    desenhar(est) {
      const u = est.ultima;
      g1.limites(0, 55, 0, 4).limpar().eixos();
      g2.limites(0, 55, 0, 1).limpar().eixos();
      if (!u) return;
      const ymax = Math.max(...u.y) * 1.1;
      g1.limites(0, 55, Math.min(0, Math.min(...u.y)), ymax).limpar().eixos();
      g1.pontos(u.x, u.y, CORES.azul, 3);
      g1.funcao((v) => u.m.beta[0] + u.m.beta[1] * v, CORES.vermelho, 2);
      const r2 = u.m.resid.map((e) => e * e);
      g2.limites(0, 55, 0, Math.max(...r2) * 1.1).limpar().eixos();
      g2.pontos(u.x, r2, CORES.laranja, 3);
    },
    resultados(est) {
      if (!est.total) return "<p>Execute para sortear amostras.</p>";
      const u = est.ultima;
      return `<p>Última amostra: β̂₂ = ${f(u.m.beta[1], 4)}; ep usual = ${f(u.m.ep[1], 4)}; `
        + `ep robusto (HC1) = ${f(u.r.ep[1], 4)}.</p>`
        + `<p>Breusch-Pagan: LM = ${f(u.bp.lm, 2)} (p = ${f(u.bp.p, 4)}); White: LM = `
        + `${f(u.wh.lm, 2)} (p = ${f(u.wh.p, 4)}).</p>`
        + Lab.tabela(["Em " + est.total + " amostras", "Valor"], [
          ["Cobertura do IC 95% com ep usual", `${f((100 * est.cobreUsual) / est.total, 1)}%`],
          ["Cobertura do IC 95% com ep robusto (HC1)", `${f((100 * est.cobreRob) / est.total, 1)}%`],
          ["Rejeição da homocedasticidade (BP, 5%)", `${f((100 * est.rejBP) / est.total, 1)}%`],
        ]);
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
