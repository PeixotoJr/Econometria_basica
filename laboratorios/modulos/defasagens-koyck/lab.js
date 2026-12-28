/* Laboratório: defasagens distribuídas de Koyck (Cap. 17). */
(function () {
  "use strict";
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const H = 20;
  const g = new Grafico(document.getElementById("g1"), { rotuloX: "Período após o aumento de X", rotuloY: "Efeito sobre Y", altura: 360 });

  const lab = Lab.criar({
    parametros: [
      { id: "beta0", rotulo: "Efeito de curto prazo β₀", min: 0.1, max: 1, passo: 0.05, valor: 0.4 },
      { id: "lambda", rotulo: "Taxa de declínio λ", min: 0.05, max: 0.95, passo: 0.05, valor: 0.6 },
    ],
    velocidade: 3,
    reiniciar: () => ({ t: 0 }),
    passo(est) {
      est.t += 1;
      return est.t < H;
    },
    desenhar(est, p) {
      const longo = p.beta0 / (1 - p.lambda);
      g.limites(-0.5, H, 0, Math.max(1.1 * longo, p.beta0 * 1.2)).limpar().eixos();
      const ks = Array.from({ length: est.t + 1 }, (_, k) => k);
      const pesos = ks.map((k) => p.beta0 * p.lambda ** k);
      let acc = 0;
      const acum = pesos.map((w) => (acc += w));
      g.barras(ks, pesos, CORES.azul, 0.6);
      g.linha(ks, acum, CORES.vermelho, 2.5);
      g.pontos(ks, acum, CORES.vermelho, 3);
      g.segmento(-0.5, longo, H, longo, CORES.verde, 2, true);
      g.legenda([[CORES.azul, "Peso βₖ = β₀λᵏ"], [CORES.vermelho, "Efeito acumulado"],
        [CORES.verde, "Longo prazo β₀/(1−λ)"]]);
    },
    resultados(est, p) {
      const longo = p.beta0 / (1 - p.lambda);
      const acum = (p.beta0 * (1 - p.lambda ** (est.t + 1))) / (1 - p.lambda);
      return Lab.tabela(["Medida", "Valor"], [
        ["Efeito de longo prazo β₀/(1 − λ)", f(longo, 3)],
        ["Defasagem média λ/(1 − λ)", `${f(p.lambda / (1 - p.lambda), 2)} períodos`],
        ["Defasagem mediana −ln 2 / ln λ", `${f(-Math.log(2) / Math.log(p.lambda), 2)} períodos`],
        [`Efeito acumulado até t = ${est.t}`, `${f(acum, 3)} (${f((100 * acum) / longo, 1)}% do longo prazo)`],
      ]) + `<p>Forma de Koyck: Yₜ = α(1 − λ) + ${f(p.beta0, 2)}·Xₜ + ${f(p.lambda, 2)}·Yₜ₋₁ + vₜ.</p>`;
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
