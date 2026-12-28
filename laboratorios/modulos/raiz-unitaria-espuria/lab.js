/* Laboratório: passeio aleatório, regressão espúria e cointegração (Cap. 21). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "t", rotuloY: "Nível", altura: 280 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "|t| de β̂₂", rotuloY: "Frequência", altura: 220 });

  function serie(rng, T, rho) {
    const y = [rng.normal()];
    for (let t = 1; t < T; t++) y.push(rho * y[t - 1] + rng.normal());
    return y;
  }

  const lab = Lab.criar({
    parametros: [
      { id: "rho", rotulo: "ρ (1 = raiz unitária)", min: 0, max: 1, passo: 0.05, valor: 1 },
      { id: "T", rotulo: "T", min: 30, max: 500, passo: 10, valor: 100, casas: 0 },
      { id: "coint", rotulo: "Gerar Y cointegrada com X (Y = 2 + 0,8X + u)", tipo: "checkbox", valor: false },
      { id: "lote", rotulo: "Regressões por passo", min: 1, max: 50, passo: 1, valor: 5, casas: 0 },
    ],
    velocidade: 8,
    reiniciar: () => ({ ts: [], rejeita: 0, ultima: null, rng: E.criarRng(21) }),
    passo(est, p) {
      for (let k = 0; k < p.lote; k++) {
        const x = serie(est.rng, p.T, p.rho);
        const y = p.coint ? x.map((v) => 2 + 0.8 * v + est.rng.normal()) : serie(est.rng, p.T, p.rho);
        const m = E.mqoSimples(x, y);
        est.ts.push(Math.abs(m.t[1]));
        est.rejeita += Math.abs(m.t[1]) > E.tPpf(0.975, m.gl);
        est.ultima = { x, y, m, d: E.durbinWatson(m.resid), dfx: E.dickeyFuller(x),
          dfu: E.dickeyFuller(m.resid) };
      }
      return est.ts.length < 5000;
    },
    desenhar(est) {
      const u = est.ultima;
      if (u) {
        const todos = u.x.concat(u.y);
        g1.limites(0, u.x.length, Math.min(...todos) - 1, Math.max(...todos) + 1).limpar().eixos();
        const ts = u.x.map((_, t) => t);
        g1.linha(ts, u.x, CORES.azul, 1.5);
        g1.linha(ts, u.y, CORES.vermelho, 1.5);
        g1.legenda([[CORES.azul, "X"], [CORES.vermelho, "Y"]]);
      } else g1.limites(0, 100, -10, 10).limpar().eixos();
      const max = est.ts.length ? Math.min(40, Math.max(5, ...est.ts)) : 10;
      g2.limites(0, max, 0, 1).limpar();
      if (est.ts.length) {
        const alt = Array(40).fill(0);
        est.ts.forEach((v) => { alt[Math.min(39, Math.floor((v / max) * 40))] += 1; });
        g2.limites(0, max, 0, Math.max(...alt) * 1.1).limpar().eixos();
        g2.histograma(est.ts, 40, 0, max, "rgba(19,33,144,0.55)", false);
      } else g2.eixos();
      g2.segmento(1.96, 0, 1.96, 1e9, CORES.vermelho, 2, true);
    },
    resultados(est) {
      if (!est.ts.length) return "<p>Execute para gerar pares de séries e regredir Y em X.</p>";
      const u = est.ultima;
      const alerta = u.m.r2 > u.d ? '<span class="destaque">R² > d: sinal de regressão espúria</span>' : "R² < d";
      return `<p>Última regressão: β̂₂ = ${f(u.m.b2, 3)}; t = ${f(u.m.t[1], 2)}; R² = ${f(u.m.r2, 3)}; `
        + `d = ${f(u.d, 3)} — ${alerta}.</p>`
        + `<p>Dickey-Fuller em X: τ = ${f(u.dfx.tau, 2)} (crítico 5%: −2,88). Nos resíduos `
        + `(Engle-Granger, sem a correção dos valores críticos): τ = ${f(u.dfu.tau, 2)}.</p>`
        + Lab.tabela(["Em " + est.ts.length + " regressões", "Valor"], [
          ["|t| > valor crítico de 5%", `${f((100 * est.rejeita) / est.ts.length, 1)}%`],
          ["Mediana de |t|", f([...est.ts].sort((a, b) => a - b)[Math.floor(est.ts.length / 2)], 2)],
        ]) + '<p class="nota">Séries independentes e estacionárias rejeitariam em cerca de 5% dos casos.</p>';
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
