/* Laboratório: MQO empilhado × efeitos fixos (transformação dentro do grupo) (Cap. 16). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const d = globalThis.DADOS.painel_firmas;
  const fe = E.efeitosFixos(d.firma, d.invest, d.lucro);
  const emp = E.mqoSimples(d.invest, d.lucro);
  const cores = { A: CORES.azul, B: CORES.verde, C: CORES.laranja };
  const formas = { A: "circulo", B: "quadrado", C: "triangulo" };
  const g = new Grafico(document.getElementById("g1"), { rotuloX: "Investimento", rotuloY: "Lucro", altura: 380 });
  const FRAMES = 20;

  const lab = Lab.criar({
    parametros: [
      { id: "mostrar", rotulo: "Mostrar retas por firma", tipo: "checkbox", valor: true },
    ],
    velocidade: 10,
    reiniciar: () => ({ k: 0 }),
    passo(est) {
      est.k += 1;
      return est.k < FRAMES;
    },
    desenhar(est, p) {
      const a = est.k / FRAMES;
      const xs = d.invest.map((x, i) => x - a * fe.mx[d.firma[i]]);
      const ys = d.lucro.map((y, i) => y - a * fe.my[d.firma[i]]);
      g.limites(Math.min(...xs) - 1.5, Math.max(...xs) + 1.5, Math.min(...ys) - 3, Math.max(...ys) + 3)
        .limpar().eixos(a < 1 ? "Investimento" : "Investimento − média da firma",
          a < 1 ? "Lucro" : "Lucro − média da firma");
      if (a === 0) g.funcao((x) => emp.b1 + emp.b2 * x, CORES.vermelho, 2.5, true);
      ["A", "B", "C"].forEach((gr) => {
        const idx = d.firma.map((v, i) => (v === gr ? i : -1)).filter((i) => i >= 0);
        g.pontos(idx.map((i) => xs[i]), idx.map((i) => ys[i]), cores[gr], 6, formas[gr]);
        if (p.mostrar) {
          const x0 = Math.min(...idx.map((i) => xs[i])) - 0.5;
          const x1 = Math.max(...idx.map((i) => xs[i])) + 0.5;
          const c = (1 - a) * fe.interceptos[gr]; // reta da firma após subtrair as médias
          g.segmento(x0, c + fe.b2 * x0, x1, c + fe.b2 * x1, cores[gr], 2);
        }
      });
      if (a === 1) g.funcao((x) => fe.b2 * x, CORES.vermelho, 2.5);
      g.legenda([[CORES.azul, "Firma A"], [CORES.verde, "Firma B"], [CORES.laranja, "Firma C"],
        [CORES.vermelho, a === 0 ? "MQO empilhado" : "Efeitos fixos"]]);
    },
    resultados(est) {
      return Lab.tabela(["Estimador", "β̂₂", "ep"], [
        ["MQO empilhado", f(emp.b2, 3), f(emp.ep2, 3)],
        ["Efeitos fixos (dentro do grupo)", f(fe.b2, 3), f(fe.ep2, 3)],
      ]) + `<p>Interceptos das firmas: A = ${f(fe.interceptos.A, 2)}; B = ${f(fe.interceptos.B, 2)}; `
        + `C = ${f(fe.interceptos.C, 2)}.</p>`
        + `<p>Transformação: ${Math.round((100 * est.k) / FRAMES)}% das médias de cada firma subtraídas.</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
