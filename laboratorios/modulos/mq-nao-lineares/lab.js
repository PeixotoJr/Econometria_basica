/* Laboratório: Gauss-Newton passo a passo (Cap. 14). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const d = globalThis.DADOS.crescimento_app;
  const x = d.mes;
  const y = d.usuarios;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "Mês", rotuloY: "Usuários (mil)", altura: 300 })
    .limites(0, 8.5, 0, 30);
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "Iteração", rotuloY: "log₁₀ SQR", altura: 220 });
  const sqr = (b) => E.soma(x.map((xi, i) => (y[i] - b[0] * Math.exp(b[1] * xi)) ** 2));

  const lab = Lab.criar({
    parametros: [
      { id: "b1", rotulo: "Valor inicial β₁⁽⁰⁾", min: 0.5, max: 5, passo: 0.1, valor: 2, casas: 1 },
      { id: "b2", rotulo: "Valor inicial β₂⁽⁰⁾", min: 0.05, max: 0.6, passo: 0.01, valor: 0.35 },
    ],
    velocidade: 1,
    reiniciar: (p) => ({ hist: [{ b: [p.b1, p.b2], sqr: sqr([p.b1, p.b2]) }], erro: null }),
    passo(est) {
      const atual = est.hist[est.hist.length - 1];
      try {
        const r = E.passoGaussNewton(x, y, atual.b);
        if (!r.b.every(Number.isFinite)) throw new Error("divergiu");
        est.hist.push({ b: r.b, sqr: r.sqrDepois });
        return Math.abs(r.sqrDepois - r.sqrAntes) > 1e-10 && est.hist.length < 40;
      } catch (e) {
        est.erro = e.message;
        return false;
      }
    },
    desenhar(est) {
      const b = est.hist[est.hist.length - 1].b;
      g1.limpar().eixos();
      if (est.hist.length > 1) {
        const b0 = est.hist[est.hist.length - 2].b;
        g1.funcao((v) => b0[0] * Math.exp(b0[1] * v), CORES.cinza, 1.5, true);
      }
      g1.funcao((v) => b[0] * Math.exp(b[1] * v), CORES.vermelho, 2.5);
      g1.pontos(x, y, CORES.azul, 5);
      const ls = est.hist.map((h) => Math.log10(Math.max(h.sqr, 1e-12)));
      g2.limites(0, Math.max(4, est.hist.length), Math.min(...ls) - 0.5, Math.max(...ls) + 0.5).limpar().eixos();
      g2.linha(ls.map((_, i) => i), ls, CORES.azul, 2);
      g2.pontos(ls.map((_, i) => i), ls, CORES.azul, 4);
    },
    resultados(est) {
      const linhas = est.hist.map((h, i) => [String(i), f(h.b[0], 4), f(h.b[1], 4), f(h.sqr, 4)]);
      const b = est.hist[est.hist.length - 1].b;
      return Lab.tabela(["Iteração", "β₁", "β₂", "SQR"], linhas)
        + `<p>Crescimento instantâneo ${f(100 * b[1], 1)}% ao mês; composto ${f(100 * (Math.exp(b[1]) - 1), 1)}%; `
        + `previsão para o mês 8: ${f(b[0] * Math.exp(8 * b[1]), 1)} mil.</p>`
        + (est.erro ? `<p class="destaque">O algoritmo ${est.erro}: tente outros valores iniciais.</p>` : "")
        + '<p class="nota">Partindo de (2; 0,35), converge para β₁ = 2,272 e β₂ = 0,2962 (Cap. 14).</p>';
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
