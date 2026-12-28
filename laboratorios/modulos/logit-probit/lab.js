/* Laboratório: logit/probit por máxima verossimilhança × MPL (Cap. 15). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const d = globalThis.DADOS.aprovacao_selecao;
  const X = E.comConstante([d.nota]);
  const mpl = E.mqoSimples(d.nota, d.aprov);
  const ruido = E.criarRng(15);
  const jit = d.aprov.map((a) => a + (a ? -1 : 1) * ruido.uniforme(0, 0.06));
  const g = new Grafico(document.getElementById("g1"), {
    rotuloX: "Nota", rotuloY: "Probabilidade de aprovação", altura: 360,
  }).limites(3.8, 10.2, -0.15, 1.2);

  const lab = Lab.criar({
    parametros: [
      { id: "ligacao", rotulo: "Modelo", valor: "logit", opcoes: [["logit", "Logit"], ["probit", "Probit"]] },
      { id: "nota0", rotulo: "Nota para o efeito marginal", min: 4, max: 10, passo: 0.1, valor: 7.2, casas: 1 },
    ],
    velocidade: 1,
    reiniciar: (p) => ({ final: E.binario(X, d.aprov, p.ligacao), it: 0 }),
    passo(est) {
      est.it += 1;
      return est.it < est.final.historico.length;
    },
    desenhar(est, p) {
      const b = est.it ? est.final.historico[est.it - 1].b : [0, 0];
      g.limpar().eixos();
      g.segmento(3.8, 0, 10.2, 0, CORES.cinza, 1, true);
      g.segmento(3.8, 1, 10.2, 1, CORES.cinza, 1, true);
      g.pontos(d.nota, jit, "rgba(19,33,144,0.35)", 3);
      g.funcao((v) => mpl.b1 + mpl.b2 * v, CORES.laranja, 2, true);
      g.funcao((v) => est.final.F(b[0] + b[1] * v), CORES.vermelho, 2.5);
      g.segmento(p.nota0, -0.15, p.nota0, 1.2, CORES.verde, 1.5, true);
      g.legenda([[CORES.vermelho, `${p.ligacao} (iteração ${est.it})`], [CORES.laranja, "MPL (MQO)"]]);
    },
    resultados(est, p) {
      const hist = est.final.historico;
      const linhas = [["0", "0,0000", "0,0000", "—"]].concat(
        hist.slice(0, est.it).map((h, i) => [String(i + 1), f(h.b[0], 4), f(h.b[1], 4), f(h.ll, 3)]));
      const b = est.final.beta;
      const z = b[0] + b[1] * p.nota0;
      const pr = est.final.F(z);
      const em = b[1] * est.final.f(z);
      const fora = mpl.ajustados.filter((v) => v > 1 || v < 0).length;
      let t = Lab.tabela(["Iteração", "β̂₁", "β̂₂", "ln L"], linhas);
      if (est.it >= hist.length) {
        t += `<p>Convergiu: β̂₂ = ${f(b[1], 4)} (ep ${f(est.final.ep[1], 4)}); pseudo-R² = ${f(est.final.pseudoR2, 3)}.</p>`;
      } else t += "<p>Use <strong>Passo</strong> para cada iteração de Newton.</p>";
      if (p.ligacao === "logit") t += `<p>Razão de chances: e^β̂₂ = <strong>${f(Math.exp(b[1]), 3)}</strong>.</p>`;
      return t + `<p>Na nota ${f(p.nota0, 1)}: P̂ = ${f(pr, 3)}; efeito marginal = ${f(em, 3)} `
        + `(${f(100 * em, 1)} p.p. por ponto). MPL: inclinação ${f(mpl.b2, 4)}, constante; `
        + `${fora} previsões fora de [0, 1].</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
