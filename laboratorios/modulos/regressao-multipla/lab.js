/* Laboratório: regressão múltipla e teorema de Frisch-Waugh (Caps. 7-8). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const d = globalThis.DADOS.salario_educ_exper;
  const g = new Grafico(document.getElementById("g1"), { altura: 360 });
  const ETAPAS = [
    "1. Regressão simples: salário sobre escolaridade",
    "2. Escolaridade “limpa” da experiência: resíduos de educ sobre exper",
    "3. Salário “limpo” da experiência: resíduos de salário sobre exper",
    "4. Resíduos contra resíduos: a inclinação é o coeficiente parcial",
  ];
  const completo = E.mqo(E.comConstante([d.educ, d.exper]), d.salario);
  const simples = E.mqoSimples(d.educ, d.salario);
  const reEd = E.mqoSimples(d.exper, d.educ).resid;
  const reSa = E.mqoSimples(d.exper, d.salario).resid;
  const fwl = E.mqoSimples(reEd, reSa);

  const lab = Lab.criar({
    parametros: [
      { id: "educ", rotulo: "Incluir escolaridade (X₂)", tipo: "checkbox", valor: true },
      { id: "exper", rotulo: "Incluir experiência (X₃)", tipo: "checkbox", valor: true },
    ],
    velocidade: 1,
    reiniciar: () => ({ etapa: 0 }),
    passo(est) {
      est.etapa += 1;
      return est.etapa < ETAPAS.length - 1;
    },
    desenhar(est) {
      const e = est.etapa;
      const faixa = (v) => [Math.min(...v) - 1, Math.max(...v) + 1];
      if (e === 0) {
        g.op.rotuloX = "Escolaridade (anos)";
        g.op.rotuloY = "Salário (R$/h)";
        g.limites(6, 20, 8, 36).limpar().eixos().pontos(d.educ, d.salario, CORES.azul, 5);
        g.funcao((x) => simples.b1 + simples.b2 * x, CORES.vermelho, 2.5);
      } else if (e === 1) {
        g.op.rotuloX = "Experiência (anos)";
        g.op.rotuloY = "Escolaridade (anos)";
        const m = E.mqoSimples(d.exper, d.educ);
        g.limites(2, 17, 6, 20).limpar().eixos().pontos(d.exper, d.educ, CORES.verde, 5);
        g.funcao((x) => m.b1 + m.b2 * x, CORES.vermelho, 2);
        d.exper.forEach((x, i) => g.segmento(x, d.educ[i], x, m.ajustados[i], CORES.cinza));
      } else if (e === 2) {
        g.op.rotuloX = "Experiência (anos)";
        g.op.rotuloY = "Salário (R$/h)";
        const m = E.mqoSimples(d.exper, d.salario);
        g.limites(2, 17, 8, 36).limpar().eixos().pontos(d.exper, d.salario, CORES.laranja, 5);
        g.funcao((x) => m.b1 + m.b2 * x, CORES.vermelho, 2);
        d.exper.forEach((x, i) => g.segmento(x, d.salario[i], x, m.ajustados[i], CORES.cinza));
      } else {
        g.op.rotuloX = "Resíduo de escolaridade";
        g.op.rotuloY = "Resíduo de salário";
        const [x0, x1] = faixa(reEd);
        const [y0, y1] = faixa(reSa);
        g.limites(x0, x1, y0, y1).limpar().eixos().pontos(reEd, reSa, CORES.roxo, 5);
        g.funcao((x) => fwl.b2 * x, CORES.vermelho, 2.5);
      }
      g.legenda([[CORES.vermelho, `Reta de MQO (etapa ${e + 1})`]]);
    },
    resultados(est, p) {
      const cols = [];
      const nomes = ["Constante"];
      if (p.educ) { cols.push(d.educ); nomes.push("Escolaridade"); }
      if (p.exper) { cols.push(d.exper); nomes.push("Experiência"); }
      let tab = "<p>Selecione ao menos um regressor.</p>";
      if (cols.length) {
        const m = E.mqo(E.comConstante(cols), d.salario);
        tab = Lab.tabela(["Regressor", "β̂", "ep", "t", "valor p"],
          nomes.map((nm, i) => [nm, f(m.beta[i], 3), f(m.ep[i], 3), f(m.t[i], 2), f(m.pt[i], 4)]))
          + `<p>R² = ${f(m.r2, 4)}; R̄² = ${f(m.r2aj, 4)}; F = ${f(m.F, 2)} `
          + `(p = ${f(m.pF, 6)}); n = ${m.n}; gl = ${m.gl}.</p>`;
      }
      return `<p><strong>${ETAPAS[est.etapa]}</strong></p>` + tab
        + `<p>Frisch-Waugh: inclinação resíduo × resíduo = <strong>${f(fwl.b2, 4)}</strong> = `
        + `coeficiente da escolaridade na regressão múltipla (${f(completo.beta[1], 4)}); `
        + `na regressão simples, ${f(simples.b2, 4)}.</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
