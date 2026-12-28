/* Laboratório: multicolinearidade e FIV por Monte Carlo (Cap. 10). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "β̂₂", rotuloY: "Densidade", altura: 300 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "r₂₃", rotuloY: "FIV", altura: 220 })
    .limites(0, 1, 0, 60);

  const lab = Lab.criar({
    parametros: [
      { id: "r23", rotulo: "Correlação entre X₂ e X₃ (r₂₃)", min: 0, max: 0.99, passo: 0.01, valor: 0.9 },
      { id: "n", rotulo: "n", min: 10, max: 200, passo: 1, valor: 30, casas: 0 },
      { id: "lote", rotulo: "Amostras por passo", min: 1, max: 100, passo: 1, valor: 20, casas: 0 },
    ],
    velocidade: 10,
    reiniciar: () => ({ b2: [], fivs: [], rng: E.criarRng(10) }),
    passo(est, p) {
      const { rng } = est;
      for (let k = 0; k < p.lote; k++) {
        const x2 = rng.vetorNormal(p.n);
        const x3 = x2.map((v) => p.r23 * v + Math.sqrt(1 - p.r23 ** 2) * rng.normal());
        const y = x2.map((v, i) => 1 + 1 * v + 1 * x3[i] + rng.normal());
        const m = E.mqo(E.comConstante([x2, x3]), y);
        est.b2.push(m.beta[1]);
        if (k === 0) est.fivs.push(E.fiv([x2, x3])[0]);
      }
      return est.b2.length < 20000;
    },
    desenhar(est, p) {
      const dp = Math.sqrt(1 / ((p.n - 3) * (1 - p.r23 ** 2)));
      const lo = 1 - 4.5 * Math.max(dp, 0.05);
      const hi = 1 + 4.5 * Math.max(dp, 0.05);
      g1.limites(lo, hi, 0, 1.4 / (dp * Math.sqrt(2 * Math.PI))).limpar().eixos();
      if (est.b2.length) g1.histograma(est.b2, 40, lo, hi);
      g1.funcao((b) => E.normalPdf((b - 1) / dp) / dp, CORES.vermelho, 2);
      g1.legenda([[CORES.vermelho, "Aproximação teórica"]]);
      g2.limpar().eixos();
      g2.funcao((r) => 1 / (1 - r * r), CORES.azul, 2);
      g2.pontos([p.r23], [Math.min(59, 1 / (1 - p.r23 ** 2))], CORES.vermelho, 6);
      g2.segmento(0, 10, 1, 10, CORES.cinza, 1, true);
      g2.texto(0.02, 11.5, "regra prática: FIV > 10", CORES.cinza);
    },
    resultados(est, p) {
      const fivT = 1 / (1 - p.r23 ** 2);
      let t = `<p>FIV teórico = 1/(1 − r₂₃²) = <strong>${f(fivT, 2)}</strong>; o erro padrão de `
        + `β̂₂ é √FIV = ${f(Math.sqrt(fivT), 2)} vezes o que seria com r₂₃ = 0.</p>`;
      if (est.b2.length) {
        t += Lab.tabela(["", "Valor"], [
          ["Amostras", String(est.b2.length)],
          ["Média de β̂₂ (verdadeiro = 1)", f(E.media(est.b2), 4)],
          ["Desvio padrão de β̂₂", f(Math.sqrt(E.variancia(est.b2)), 4)],
          ["FIV amostral médio", f(E.media(est.fivs), 2)],
        ]);
      }
      return t;
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
