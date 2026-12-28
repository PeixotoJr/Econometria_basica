/* Laboratório: viés de variável omitida (Cap. 13). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g = new Grafico(document.getElementById("g1"), { rotuloX: "Estimativa do coeficiente de X₂", rotuloY: "Densidade", altura: 340 });

  const lab = Lab.criar({
    parametros: [
      { id: "beta3", rotulo: "β₃ (efeito da variável omitida)", min: -2, max: 2, passo: 0.1, valor: 1, casas: 1 },
      { id: "r23", rotulo: "Correlação entre X₂ e X₃", min: -0.9, max: 0.9, passo: 0.05, valor: 0.6 },
      { id: "n", rotulo: "n", min: 20, max: 500, passo: 10, valor: 100, casas: 0 },
      { id: "lote", rotulo: "Amostras por passo", min: 1, max: 100, passo: 1, valor: 20, casas: 0 },
    ],
    velocidade: 10,
    reiniciar: () => ({ completo: [], curto: [], rng: E.criarRng(13) }),
    passo(est, p) {
      const { rng } = est;
      for (let k = 0; k < p.lote; k++) {
        const x2 = rng.vetorNormal(p.n);
        const x3 = x2.map((v) => p.r23 * v + Math.sqrt(1 - p.r23 ** 2) * rng.normal());
        const y = x2.map((v, i) => 1 + 0.5 * v + p.beta3 * x3[i] + rng.normal());
        est.completo.push(E.mqo(E.comConstante([x2, x3]), y).beta[1]);
        est.curto.push(E.mqoSimples(x2, y).b2);
      }
      return est.curto.length < 20000;
    },
    desenhar(est, p) {
      const vies = p.beta3 * p.r23;
      const lo = Math.min(0.5, 0.5 + vies) - 0.6;
      const hi = Math.max(0.5, 0.5 + vies) + 0.6;
      g.limites(lo, hi, 0, 6 * Math.sqrt(p.n / 100) + 1).limpar().eixos();
      if (est.curto.length) {
        g.histograma(est.completo, 50, lo, hi, "rgba(19,33,144,0.5)");
        g.histograma(est.curto, 50, lo, hi, "rgba(215,0,0,0.45)");
      }
      g.segmento(0.5, 0, 0.5, 100, CORES.azul, 2, true);
      g.segmento(0.5 + vies, 0, 0.5 + vies, 100, CORES.vermelho, 2, true);
      g.legenda([[CORES.azul, "Modelo completo (β̂₂)"], [CORES.vermelho, "Modelo curto (α̂₂)"]]);
    },
    resultados(est, p) {
      const b32 = p.r23; // X₂ e X₃ padronizados: b₃₂ = r₂₃
      const t = `<p>Viés teórico: β₃·b₃₂ = ${f(p.beta3, 1)} × ${f(b32, 2)} = <strong>${f(p.beta3 * b32, 3)}</strong>; `
        + `E(α̂₂) = 0,5 + viés = ${f(0.5 + p.beta3 * b32, 3)}.</p>`;
      if (!est.curto.length) return t;
      return t + Lab.tabela(["", "Completo (β̂₂)", "Curto (α̂₂)"], [
        ["Média", f(E.media(est.completo), 4), f(E.media(est.curto), 4)],
        ["Desvio padrão", f(Math.sqrt(E.variancia(est.completo)), 4), f(Math.sqrt(E.variancia(est.curto)), 4)],
      ]) + `<p>Amostras: ${est.curto.length}. Verdadeiro β₂ = 0,5.</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
