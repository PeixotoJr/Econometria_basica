/* Laboratório: cobertura de ICs, regiões de rejeição, erros tipo I e II (Cap. 5). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), {
    rotuloX: "β₂", rotuloY: "Amostra", altura: 340,
  });
  const g2 = new Grafico(document.getElementById("g2"), {
    rotuloX: "t", rotuloY: "Densidade", altura: 240,
  });

  const lab = Lab.criar({
    parametros: [
      { id: "beta2", rotulo: "β₂ verdadeiro", min: 0, max: 1.5, passo: 0.01, valor: 0.72 },
      { id: "h0", rotulo: "β₂* em H₀", min: 0, max: 1.5, passo: 0.01, valor: 0.5 },
      { id: "n", rotulo: "n", min: 5, max: 100, passo: 1, valor: 13, casas: 0 },
      { id: "sigma", rotulo: "σ", min: 0.2, max: 3, passo: 0.1, valor: 0.94, casas: 2 },
      { id: "alfa", rotulo: "Nível de significância α", valor: "0.05",
        opcoes: [["0.10", "10%"], ["0.05", "5%"], ["0.01", "1%"]] },
    ],
    velocidade: 6,
    reiniciar: (p) => {
      const X = Array.from({ length: p.n }, (_, i) => 6 + (12 * i) / (p.n - 1));
      return { X, ics: [], cobre: 0, rejeita: 0, total: 0, ultimo: null, rng: E.criarRng(5) };
    },
    passo(est, p) {
      const a = Number(p.alfa);
      const Y = est.X.map((x) => -0.01 + p.beta2 * x + est.rng.normal(0, p.sigma));
      const m = E.mqoSimples(est.X, Y);
      const tc = E.tPpf(1 - a / 2, m.gl);
      const ic = [m.b2 - tc * m.ep2, m.b2 + tc * m.ep2];
      const t = (m.b2 - p.h0) / m.ep2;
      const contem = ic[0] <= p.beta2 && p.beta2 <= ic[1];
      est.total += 1;
      est.cobre += contem;
      est.rejeita += Math.abs(t) > tc;
      est.ultimo = { b2: m.b2, ep: m.ep2, t, p: 2 * (1 - E.tCdf(Math.abs(t), m.gl)), tc, gl: m.gl };
      est.ics.push({ ic, contem });
      if (est.ics.length > 40) est.ics.shift();
      return est.total < 5000;
    },
    desenhar(est, p) {
      const dp = p.sigma / Math.sqrt(E.soma(E.desvios(est.X).map((d) => d * d)));
      g1.limites(Math.min(p.beta2, p.h0) - 5 * dp, Math.max(p.beta2, p.h0) + 5 * dp, 0, 41)
        .limpar().eixos();
      est.ics.forEach((c, i) => g1.segmento(c.ic[0], i + 1, c.ic[1], i + 1,
        c.contem ? CORES.azul : CORES.vermelho, 3));
      g1.segmento(p.beta2, 0, p.beta2, 41, CORES.verde, 2);
      g1.segmento(p.h0, 0, p.h0, 41, CORES.laranja, 2, true);
      g1.legenda([[CORES.verde, "β₂ verdadeiro"], [CORES.laranja, "β₂* (H₀)"],
        [CORES.vermelho, "IC que não contém β₂"]]);
      const gl = est.X.length - 2;
      const tc = E.tPpf(1 - Number(p.alfa) / 2, gl);
      g2.limites(-6, 6, 0, 0.45).limpar().eixos();
      const xs = Array.from({ length: 121 }, (_, i) => -6 + i * 0.1);
      const ext = xs.filter((x) => Math.abs(x) >= tc);
      const esq = ext.filter((x) => x < 0);
      const dir = ext.filter((x) => x > 0);
      [esq, dir].forEach((z) => z.length && g2.faixa(z, z.map(() => 0), z.map((x) => E.tPdf(x, gl)),
        "rgba(215,0,0,0.3)"));
      g2.funcao((x) => E.tPdf(x, gl), CORES.azul, 2);
      if (est.ultimo) {
        const t = Math.max(-5.9, Math.min(5.9, est.ultimo.t));
        g2.segmento(t, 0, t, 0.42, CORES.verde, 3);
      }
    },
    resultados(est, p) {
      if (!est.total) return "<p>Execute para sortear amostras.</p>";
      const u = est.ultimo;
      const a = Number(p.alfa);
      const nome = Math.abs(p.beta2 - p.h0) < 1e-9 ? "tamanho (erro tipo I)" : "poder (1 − erro tipo II)";
      return Lab.tabela(["Medida", "Valor"], [
        ["Amostras", String(est.total)],
        [`Cobertura dos IC de ${f(100 * (1 - a), 0)}%`, `${f((100 * est.cobre) / est.total, 1)}%`],
        [`Taxa de rejeição de H₀ — ${nome}`, `${f((100 * est.rejeita) / est.total, 1)}%`],
      ]) + `<p>Última amostra: β̂₂ = ${f(u.b2, 4)}, ep = ${f(u.ep, 4)}, t = ${f(u.t, 2)}, `
        + `valor p = ${f(u.p, 4)}; t crítico (${u.gl} gl) = ${f(u.tc, 3)} → `
        + (Math.abs(u.t) > u.tc ? '<span class="destaque">rejeita H₀</span>' : '<span class="ok">não rejeita H₀</span>')
        + ".</p>";
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
