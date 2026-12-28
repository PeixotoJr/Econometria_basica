/* Laboratório: viés de simultaneidade, MQO × MQ2E (Caps. 18-20). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "Preço P", rotuloY: "Quantidade Q", altura: 300 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "Inclinação estimada da oferta", rotuloY: "Densidade", altura: 240 })
    .limites(0, 5, 0, 4);

  function amostra(rng, p) {
    const R = Array.from({ length: p.n }, () => rng.normal(50, p.dpR));
    const C = Array.from({ length: p.n }, () => rng.normal(20, 5));
    const u1 = rng.vetorNormal(p.n, 0, 4);
    const u2 = rng.vetorNormal(p.n, 0, 4);
    const P = R.map((r, i) => (90 + r + 4 * C[i] + u1[i] - u2[i]) / 5);
    const Q = P.map((pp, i) => 100 - 2 * pp + R[i] + u1[i]);
    return { R, C, P, Q };
  }

  const lab = Lab.criar({
    parametros: [
      { id: "dpR", rotulo: "Desvio padrão da renda R (força do instrumento)", min: 0.5, max: 20, passo: 0.5, valor: 10, casas: 1 },
      { id: "n", rotulo: "n", min: 20, max: 500, passo: 10, valor: 100, casas: 0 },
      { id: "lote", rotulo: "Amostras por passo", min: 1, max: 50, passo: 1, valor: 10, casas: 0 },
    ],
    velocidade: 8,
    reiniciar: () => ({ mqo: [], mq2e: [], ultima: null, rng: E.criarRng(19) }),
    passo(est, p) {
      for (let k = 0; k < p.lote; k++) {
        const a = amostra(est.rng, p);
        const X = a.P.map((pp, i) => [1, pp, a.C[i]]);
        const Z = a.R.map((r, i) => [1, r, a.C[i]]);
        const m = E.mqo(X, a.Q);
        const iv = E.mq2e(a.Q, X, Z);
        est.mqo.push(m.beta[1]);
        est.mq2e.push(iv.beta[1]);
        est.ultima = { ...a, m, iv, fr: E.mqo(Z, a.P) };
      }
      return est.mqo.length < 10000;
    },
    desenhar(est) {
      const u = est.ultima;
      if (u) {
        g1.limites(Math.min(...u.P) - 1, Math.max(...u.P) + 1, Math.min(...u.Q) - 5, Math.max(...u.Q) + 5);
      } else g1.limites(20, 50, 0, 80);
      g1.limpar().eixos();
      if (u) {
        g1.pontos(u.P, u.Q, CORES.azul, 3);
        const Cm = E.media(u.C);
        g1.funcao((pp) => 10 + 3 * pp - 4 * Cm, CORES.verde, 2.5);
        g1.funcao((pp) => u.m.beta[0] + u.m.beta[1] * pp + u.m.beta[2] * Cm, CORES.vermelho, 2, true);
        g1.legenda([[CORES.verde, "Oferta verdadeira (C médio)"], [CORES.vermelho, "Oferta estimada por MQO"]]);
      }
      g2.limpar().eixos();
      if (est.mqo.length) {
        g2.histograma(est.mq2e, 50, 0, 5, "rgba(19,33,144,0.5)");
        g2.histograma(est.mqo, 50, 0, 5, "rgba(215,0,0,0.5)");
      }
      g2.segmento(3, 0, 3, 4, CORES.verde, 2, true);
    },
    resultados(est) {
      if (!est.mqo.length) return "<p>Execute para sortear amostras de equilíbrios.</p>";
      const u = est.ultima;
      const med = (v) => [...v].sort((a, b) => a - b)[Math.floor(v.length / 2)];
      const F1 = (u.fr.t[1]) ** 2;
      return `<p>Última amostra: MQO β̂₁ = ${f(u.m.beta[1], 3)}; MQ2E β̂₁ = ${f(u.iv.beta[1], 3)} `
        + `(ep ${f(u.iv.ep[1], 3)}); F do 1º estágio para R ≈ t² = ${f(F1, 1)}.</p>`
        + Lab.tabela(["Inclinação da oferta (verdadeiro = 3)", "MQO", "MQ2E"], [
          ["Mediana", f(med(est.mqo), 3), f(med(est.mq2e), 3)],
          ["Média", f(E.media(est.mqo), 3), f(E.media(est.mq2e), 3)],
          ["Desvio padrão", f(Math.sqrt(E.variancia(est.mqo)), 3), f(Math.sqrt(E.variancia(est.mq2e)), 3)],
        ]) + `<p>Amostras: ${est.mqo.length}. Com instrumento fraco (F do 1º estágio < 10), o MQ2E `
        + "fica disperso e pode ter caudas longas: prefira a mediana.</p>";
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
