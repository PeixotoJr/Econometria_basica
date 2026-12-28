/* Laboratório: dummies de intercepto e de inclinação (Cap. 9). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const d = globalThis.DADOS.salario_genero;
  const g = new Grafico(document.getElementById("g1"), {
    rotuloX: "Escolaridade (anos)", rotuloY: "ln(salário-hora)", altura: 360,
  }).limites(7, 17, 1.4, 2.6);
  const MODELOS = [
    { nome: "Só escolaridade", cols: [d.educ], rot: ["Constante", "educ"] },
    { nome: "+ dummy de intercepto (fem)", cols: [d.educ, d.fem], rot: ["Constante", "educ", "fem"] },
    { nome: "+ interação (educ·fem)", cols: [d.educ, d.fem, d.educ.map((x, i) => x * d.fem[i])],
      rot: ["Constante", "educ", "fem", "educ·fem"] },
  ];

  const lab = Lab.criar({
    parametros: [
      { id: "inicio", rotulo: "Modelo inicial", valor: "0",
        opcoes: MODELOS.map((m, i) => [String(i), m.nome]) },
    ],
    velocidade: 1,
    reiniciar: (p) => ({ k: Number(p.inicio) }),
    passo(est) {
      est.k = (est.k + 1) % MODELOS.length;
      return true;
    },
    desenhar(est) {
      const M = MODELOS[est.k];
      const m = E.mqo(E.comConstante(M.cols), d.lnw);
      const b = m.beta;
      const homem = (x) => b[0] + b[1] * x;
      const mulher = (x) => b[0] + (b[2] || 0) + (b[1] + (b[3] || 0)) * x;
      g.limpar().eixos();
      const h = d.fem.map((v, i) => (v ? null : i)).filter((i) => i !== null);
      const w = d.fem.map((v, i) => (v ? i : null)).filter((i) => i !== null);
      g.pontos(h.map((i) => d.educ[i]), h.map((i) => d.lnw[i]), CORES.azul, 5);
      g.pontos(w.map((i) => d.educ[i]), w.map((i) => d.lnw[i]), CORES.verde, 5, "triangulo");
      g.funcao(homem, CORES.azul, 2.5);
      if (est.k > 0) g.funcao(mulher, CORES.verde, 2.5, true);
      g.legenda([[CORES.azul, "Homens"], [CORES.verde, "Mulheres"]]);
    },
    resultados(est) {
      const M = MODELOS[est.k];
      const m = E.mqo(E.comConstante(M.cols), d.lnw);
      let txt = `<p><strong>${M.nome}</strong></p>`
        + Lab.tabela(["Regressor", "β̂", "ep", "t", "valor p"],
          M.rot.map((r, i) => [r, f(m.beta[i], 4), f(m.ep[i], 4), f(m.t[i], 2), f(m.pt[i], 4)]))
        + `<p>R² = ${f(m.r2, 4)}; n = ${m.n}.</p>`;
      if (est.k >= 1) {
        txt += `<p>Diferença percentual de salário das mulheres, mesma escolaridade: `
          + `100(e^β̂ − 1) = <strong>${f(100 * (Math.exp(m.beta[2]) - 1), 1)}%</strong> `
          + `(e não ${f(100 * m.beta[2], 1)}%).</p>`;
      }
      if (est.k === 2) {
        txt += `<p>Retorno de um ano de estudo: ${f(100 * m.beta[1], 1)}% (homens) e `
          + `${f(100 * (m.beta[1] + m.beta[3]), 1)}% (mulheres).</p>`;
      }
      return txt;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
