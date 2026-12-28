/* Laboratório: ajuste por MQO arrastando pontos (Caps. 2-3). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const base = globalThis.DADOS.tabela_3_2_salario_educacao;
  const g = new Grafico(document.getElementById("g1"), {
    rotuloX: "Anos de estudo (X)", rotuloY: "Salário-hora (Y, US$)", altura: 380,
  }).limites(4, 20, 0, 16);

  const ajuste = (pts) => E.mqoSimples(pts.map((p) => p.x), pts.map((p) => p.y));

  const lab = Lab.criar({
    parametros: [
      { id: "b1m", rotulo: "Reta manual: intercepto", min: -6, max: 6, passo: 0.1, valor: 1, casas: 1 },
      { id: "b2m", rotulo: "Reta manual: inclinação", min: 0, max: 1.5, passo: 0.01, valor: 0.6 },
      { id: "residuos", rotulo: "Mostrar resíduos", tipo: "checkbox", valor: true },
    ],
    reiniciar: () => ({
      pontos: base.educ.slice(0, 3).map((x, i) => ({ x, y: base.salario[i] })),
      proximo: 3,
    }),
    passo(est) {
      if (est.proximo >= base.educ.length) return false;
      est.pontos.push({ x: base.educ[est.proximo], y: base.salario[est.proximo] });
      est.proximo += 1;
      return est.proximo < base.educ.length;
    },
    desenhar(est, p) {
      const m = ajuste(est.pontos);
      g.limpar().eixos();
      if (p.residuos) {
        est.pontos.forEach((pt, i) => g.segmento(pt.x, pt.y, pt.x, m.ajustados[i], CORES.cinza, 1));
      }
      g.funcao((x) => p.b1m + p.b2m * x, CORES.laranja, 2, true);
      g.funcao((x) => m.b1 + m.b2 * x, CORES.vermelho, 2.5);
      g.pontos(est.pontos.map((q) => q.x), est.pontos.map((q) => q.y), CORES.azul, 6);
      const mx = E.media(est.pontos.map((q) => q.x));
      const my = E.media(est.pontos.map((q) => q.y));
      g.pontos([mx], [my], CORES.verde, 6, "quadrado");
      g.legenda([[CORES.vermelho, "Reta de MQO"], [CORES.laranja, "Reta manual"],
        [CORES.verde, "(X̄, Ȳ)"]]);
    },
    resultados(est, p) {
      const m = ajuste(est.pontos);
      const sqrManual = E.soma(est.pontos.map((q) => (q.y - p.b1m - p.b2m * q.x) ** 2));
      const somaRes = E.soma(m.resid);
      return Lab.tabela(["", "MQO", "Reta manual"], [
        ["Intercepto β̂₁", f(m.b1, 4), f(p.b1m, 2)],
        ["Inclinação β̂₂", f(m.b2, 4), f(p.b2m, 2)],
        ["ep(β̂₂)", f(m.ep2, 4), "—"],
        ["SQR", f(m.sqr, 4), `<span class="${sqrManual > m.sqr ? "" : "destaque"}">${f(sqrManual, 4)}</span>`],
        ["r²", f(m.r2, 4), "—"],
      ]) + `<p>n = ${est.pontos.length}; Σû = ${f(somaRes, 10)} (sempre zero); `
        + `σ̂² = SQR/(n−2) = ${f(m.sigma2, 4)}.</p>`
        + `<p class="nota">Arraste um ponto para mudar os dados. Com os 13 pontos da Tabela 3.2, `
        + `β̂₂ = 0,7241 e r² = 0,9078 (Cap. 3).</p>`;
    },
  });

  // Arrastar pontos com mouse, caneta ou toque.
  let arrastando = null;
  const canvas = document.getElementById("g1");
  canvas.addEventListener("pointerdown", (ev) => {
    const est = lab.estado();
    const q = g.paraDados(ev);
    let melhor = null;
    let dist = Infinity;
    est.pontos.forEach((pt, i) => {
      const d = Math.hypot(g.px(pt.x) - g.px(q.x), g.py(pt.y) - g.py(q.y));
      if (d < dist) {
        dist = d;
        melhor = i;
      }
    });
    if (dist < 18) {
      arrastando = melhor;
      canvas.setPointerCapture(ev.pointerId);
    }
  });
  canvas.addEventListener("pointermove", (ev) => {
    if (arrastando === null) return;
    const q = g.paraDados(ev);
    const pt = lab.estado().pontos[arrastando];
    pt.x = Math.min(20, Math.max(4, q.x));
    pt.y = Math.min(16, Math.max(0, q.y));
    lab.atualizar();
  });
  const soltar = () => {
    arrastando = null;
  };
  canvas.addEventListener("pointerup", soltar);
  canvas.addEventListener("pointercancel", soltar);
  g.aoRedimensionar = () => lab.atualizar();
})();
