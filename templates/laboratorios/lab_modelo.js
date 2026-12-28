/* Modelo de laboratório. Copie para laboratorios/modulos/<slug>/lab.js,
   registre o módulo em scripts/labs_registro.py (copie registro_modelo.py) e rode
   `python scripts/gerar_laboratorios.py` para gerar o index.html. */
(function () {
  "use strict";
  const E = globalThis.Econ; // biblioteca numérica (laboratorios/js/econ.js)
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt; // número com vírgula decimal
  // "g1" é o id do gráfico declarado em "graficos" no registro.
  const g = new Grafico(document.getElementById("g1"), { rotuloX: "X", rotuloY: "Y", altura: 340 });

  const lab = Lab.criar({
    // Cada parâmetro vira um controle deslizante (ou select, com "opcoes"; ou "tipo": "checkbox").
    parametros: [
      { id: "beta2", rotulo: "β₂ verdadeiro", min: -1, max: 1, passo: 0.1, valor: 0.5, casas: 1 },
      { id: "n", rotulo: "n", min: 10, max: 200, passo: 10, valor: 50, casas: 0 },
    ],
    velocidade: 5, // passos por segundo no modo ▶ Executar
    // Estado inicial; use sempre uma semente fixa para que o resultado seja reprodutível.
    reiniciar: () => ({ estimativas: [], rng: E.criarRng(1) }),
    // Um passo da simulação; retorne false para encerrar a execução.
    passo(est, p) {
      const x = Array.from({ length: p.n }, () => 10 * est.rng.uniforme());
      const y = x.map((v) => 1 + p.beta2 * v + est.rng.normal());
      est.ultimo = { x, y, ajuste: E.mqoSimples(x, y) };
      est.estimativas.push(est.ultimo.ajuste.b2);
      return est.estimativas.length < 1000;
    },
    desenhar(est) {
      g.limites(0, 10, -5, 15).limpar().eixos();
      if (!est.ultimo) return;
      const { x, y, ajuste } = est.ultimo;
      g.pontos(x, y, CORES.azul);
      g.funcao((v) => ajuste.b1 + ajuste.b2 * v, CORES.vermelho, 2);
    },
    // HTML exibido na área de resultados (região aria-live).
    resultados(est, p) {
      if (!est.estimativas.length) return "<p>Clique em Passo ou ▶ Executar.</p>";
      return Lab.tabela(["", "Valor"], [
        ["Média de β̂₂", f(E.media(est.estimativas), 4)],
        ["β₂ verdadeiro", f(p.beta2, 1)],
        ["Amostras", String(est.estimativas.length)],
      ]);
    },
  });
  g.aoRedimensionar = () => lab.atualizar();
})();
