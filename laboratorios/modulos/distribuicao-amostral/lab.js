/* Laboratório: distribuição amostral de beta2 por Monte Carlo (Caps. 4-5). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g = new Grafico(document.getElementById("g1"), {
    rotuloX: "β̂₂", rotuloY: "Densidade", altura: 360,
  });

  const lab = Lab.criar({
    parametros: [
      { id: "beta2", rotulo: "β₂ verdadeiro", min: 0, max: 2, passo: 0.05, valor: 0.72 },
      { id: "sigma", rotulo: "σ (dp do erro)", min: 0.2, max: 3, passo: 0.1, valor: 1, casas: 1 },
      { id: "n", rotulo: "Tamanho da amostra n", min: 5, max: 200, passo: 1, valor: 13, casas: 0 },
      { id: "dist", rotulo: "Distribuição do erro", valor: "normal",
        opcoes: [["normal", "Normal"], ["exp", "Exponencial centrada (assimétrica)"],
          ["unif", "Uniforme"]] },
      { id: "lote", rotulo: "Amostras por passo", min: 1, max: 200, passo: 1, valor: 20, casas: 0 },
    ],
    velocidade: 10,
    reiniciar: (p) => {
      const X = Array.from({ length: p.n }, (_, i) => 6 + (12 * i) / Math.max(1, p.n - 1));
      return { X, sxx: E.soma(E.desvios(X).map((d) => d * d)), estimativas: [],
        rng: E.criarRng(2026) };
    },
    passo(est, p) {
      const { X, rng } = est;
      const erro = () => (p.dist === "normal" ? rng.normal(0, p.sigma)
        : p.dist === "exp" ? p.sigma * (rng.exponencial(1) - 1)
          : p.sigma * Math.sqrt(12) * (rng.uniforme() - 0.5));
      for (let k = 0; k < p.lote; k++) {
        const Y = X.map((x) => 1 + p.beta2 * x + erro());
        est.estimativas.push(E.mqoSimples(X, Y).b2);
      }
      return est.estimativas.length < 20000;
    },
    desenhar(est, p) {
      const dp = p.sigma / Math.sqrt(est.sxx);
      const lo = p.beta2 - 4.5 * dp;
      const hi = p.beta2 + 4.5 * dp;
      const pico = 1 / (dp * Math.sqrt(2 * Math.PI));
      g.limites(lo, hi, 0, pico * 1.35).limpar().eixos();
      if (est.estimativas.length) g.histograma(est.estimativas, 40, lo, hi);
      g.funcao((b) => E.normalPdf((b - p.beta2) / dp) / dp, CORES.vermelho, 2.5);
      g.segmento(p.beta2, 0, p.beta2, pico * 1.3, CORES.verde, 2, true);
      g.legenda([[CORES.azul, "Estimativas simuladas"], [CORES.vermelho, "Normal teórica"],
        [CORES.verde, "β₂ verdadeiro"]]);
    },
    resultados(est, p) {
      const v = est.estimativas;
      const teor = p.sigma / Math.sqrt(est.sxx);
      if (!v.length) return "<p>Clique em <strong>Executar</strong> ou <strong>Passo</strong> para sortear amostras.</p>";
      const m = E.media(v);
      const dp = Math.sqrt(E.variancia(v));
      const assim = E.media(v.map((b) => ((b - m) / dp) ** 3));
      return Lab.tabela(["", "Simulado", "Teórico (MCRLN)"], [
        ["Média de β̂₂", f(m, 4), f(p.beta2, 4)],
        ["Desvio padrão", f(dp, 4), f(teor, 4)],
        ["Assimetria", f(assim, 3), "0"],
      ]) + `<p>Amostras: ${v.length}. Σx² = ${f(est.sxx, 1)}.</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
