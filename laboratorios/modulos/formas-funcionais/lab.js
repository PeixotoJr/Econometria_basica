/* Laboratório: formas funcionais (Cap. 6). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const D = globalThis.DADOS;
  const g = new Grafico(document.getElementById("g1"), { altura: 360 });
  const BASES = {
    demanda: { x: D.demanda_preco.preco, y: D.demanda_preco.quantidade, rx: "Preço (R$)", ry: "Quantidade" },
    receita: { x: D.receita_empresa.t, y: D.receita_empresa.receita, rx: "Período t", ry: "Receita (R$ mil)" },
    engel: { x: D.engel_alimentacao.gasto_total, y: D.engel_alimentacao.alimentacao,
      rx: "Gasto total (R$ mil)", ry: "Alimentação (R$ mil)" },
    phillips: { x: D.phillips.desemprego, y: D.phillips.infl_salarial, rx: "Desemprego (%)",
      ry: "Inflação salarial (%)" },
  };
  const FORMAS = {
    linear: { nome: "Linear", tx: (x) => x, ty: (y) => y, inv: (v) => v },
    loglog: { nome: "Log-log", tx: Math.log, ty: Math.log, inv: Math.exp },
    loglin: { nome: "Log-lin", tx: (x) => x, ty: Math.log, inv: Math.exp },
    linlog: { nome: "Lin-log", tx: Math.log, ty: (y) => y, inv: (v) => v },
    reciproco: { nome: "Recíproco", tx: (x) => 1 / x, ty: (y) => y, inv: (v) => v },
  };
  const ordem = Object.keys(FORMAS);

  function estimar(b, forma) {
    const F = FORMAS[forma];
    const m = E.mqoSimples(b.x.map(F.tx), b.y.map(F.ty));
    const prever = (x) => F.inv(m.b1 + m.b2 * F.tx(x));
    const xm = E.media(b.x);
    const ym = prever(xm);
    const h = 1e-5 * xm;
    const elast = ((prever(xm + h) - prever(xm - h)) / (2 * h)) * (xm / ym);
    return { m, prever, elast };
  }

  const lab = Lab.criar({
    parametros: [
      { id: "base", rotulo: "Base de dados", valor: "demanda", opcoes: [["demanda", "Demanda (preço × quantidade)"],
        ["receita", "Receita de uma empresa (crescimento)"], ["engel", "Curva de Engel"],
        ["phillips", "Curva de Phillips"]] },
      { id: "forma", rotulo: "Forma funcional inicial", valor: "loglog",
        opcoes: ordem.map((k) => [k, FORMAS[k].nome]) },
    ],
    velocidade: 1,
    reiniciar: (p) => ({ forma: p.forma }),
    passo(est) {
      est.forma = ordem[(ordem.indexOf(est.forma) + 1) % ordem.length];
      return true;
    },
    desenhar(est, p) {
      const b = BASES[p.base];
      const r = estimar(b, est.forma);
      const xmin = Math.min(...b.x);
      const xmax = Math.max(...b.x);
      const ymax = Math.max(...b.y);
      g.op.rotuloX = b.rx;
      g.op.rotuloY = b.ry;
      g.limites(xmin - 0.05 * (xmax - xmin), xmax + 0.05 * (xmax - xmin), 0, ymax * 1.2)
        .limpar().eixos();
      g.funcao(r.prever, CORES.vermelho, 2.5);
      g.pontos(b.x, b.y, CORES.azul, 5);
      g.legenda([[CORES.vermelho, `Ajuste ${FORMAS[est.forma].nome}`]]);
    },
    resultados(est, p) {
      const linhas = ordem.map((k) => {
        const r = estimar(BASES[p.base], k);
        const atual = k === est.forma ? "<strong>" : "";
        const fim = k === est.forma ? "</strong>" : "";
        return [`${atual}${FORMAS[k].nome}${fim}`, f(r.m.b1, 4), f(r.m.b2, 4), f(r.m.ep2, 4),
          f(r.m.r2, 4), f(r.elast, 3)];
      });
      const r = estimar(BASES[p.base], est.forma);
      let extra = "";
      if (est.forma === "loglin") extra = `<p>Crescimento composto: e^β₂ − 1 = ${f(100 * (Math.exp(r.m.b2) - 1), 2)}% por período.</p>`;
      if (est.forma === "loglog") extra = `<p>Elasticidade constante: ${f(r.m.b2, 3)}.</p>`;
      if (est.forma === "reciproco") extra = `<p>Assíntota: Y → β₁ = ${f(r.m.b1, 3)}.</p>`;
      return Lab.tabela(["Forma", "β̂₁", "β̂₂", "ep(β̂₂)", "r²*", "Elasticidade na média"], linhas)
        + extra + '<p class="nota">* r² na escala da variável dependente de cada modelo: não compare '
        + "o r² de modelos com Y e com ln Y.</p>";
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
