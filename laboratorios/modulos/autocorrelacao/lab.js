/* Laboratório: erros AR(1), Durbin-Watson e Cochrane-Orcutt (Cap. 12). */
(function () {
  "use strict";
  const E = globalThis.Econ;
  const { Grafico, CORES } = globalThis;
  const f = Lab.fmt;
  const g1 = new Grafico(document.getElementById("g1"), { rotuloX: "t", rotuloY: "ûₜ", altura: 260 });
  const g2 = new Grafico(document.getElementById("g2"), { rotuloX: "ûₜ₋₁", rotuloY: "ûₜ", altura: 260 });

  function simular(p) {
    const rng = E.criarRng(Math.round(p.semente));
    const u = [rng.normal() / Math.sqrt(1 - p.rho ** 2)];
    for (let t = 1; t < p.T; t++) u.push(p.rho * u[t - 1] + rng.normal());
    const x = Array.from({ length: p.T }, (_, t) => 20 + 0.4 * t + rng.normal(0, 2));
    return { x, y: x.map((v, t) => 10 + 1.5 * v + u[t]) };
  }

  function cochraneOrcutt(x, y, rho) {
    const xs = x.slice(1).map((v, t) => v - rho * x[t]);
    const ys = y.slice(1).map((v, t) => v - rho * y[t]);
    const m = E.mqoSimples(xs, ys);
    const b1 = m.b1 / (1 - rho);
    const res = y.map((v, t) => v - b1 - m.b2 * x[t]);
    const novo = E.soma(res.slice(1).map((e, t) => e * res[t])) / E.soma(res.slice(0, -1).map((e) => e * e));
    return { b1, b2: m.b2, ep2: m.ep2, rho: novo, d: E.durbinWatson(m.resid) };
  }

  const lab = Lab.criar({
    parametros: [
      { id: "rho", rotulo: "ρ verdadeiro", min: -0.9, max: 0.95, passo: 0.05, valor: 0.7 },
      { id: "T", rotulo: "Tamanho da série T", min: 20, max: 300, passo: 10, valor: 50, casas: 0 },
      { id: "semente", rotulo: "Semente", min: 1, max: 100, passo: 1, valor: 12, casas: 0 },
    ],
    velocidade: 1,
    reiniciar: (p) => {
      const s = simular(p);
      const m = E.mqoSimples(s.x, s.y);
      const r = m.resid;
      const rho0 = E.soma(r.slice(1).map((e, t) => e * r[t])) / E.soma(r.slice(0, -1).map((e) => e * e));
      return { ...s, mqo: m, iteracoes: [], rho: rho0 };
    },
    passo(est) {
      const it = cochraneOrcutt(est.x, est.y, est.rho);
      const conv = Math.abs(it.rho - est.rho) < 1e-6;
      est.iteracoes.push({ rhoUsado: est.rho, ...it });
      est.rho = it.rho;
      return !conv && est.iteracoes.length < 30;
    },
    desenhar(est) {
      const r = est.mqo.resid;
      const lim = Math.max(...r.map(Math.abs)) * 1.1;
      g1.limites(0, r.length, -lim, lim).limpar().eixos();
      g1.segmento(0, 0, r.length, 0, CORES.cinza);
      g1.linha(r.map((_, t) => t), r, CORES.azul, 1.5);
      g1.pontos(r.map((_, t) => t), r, CORES.azul, 2.5);
      g2.limites(-lim, lim, -lim, lim).limpar().eixos();
      g2.pontos(r.slice(0, -1), r.slice(1), CORES.roxo, 3.5);
    },
    resultados(est, p) {
      const m = est.mqo;
      const d = E.durbinWatson(m.resid);
      let t = `<p>MQO: β̂₂ = ${f(m.b2, 4)} (ep usual ${f(m.ep2, 4)}); d de Durbin-Watson = `
        + `<strong>${f(d, 3)}</strong>; ρ̂ ≈ 1 − d/2 = ${f(1 - d / 2, 3)} (verdadeiro ${f(p.rho, 2)}).</p>`;
      if (est.iteracoes.length) {
        t += Lab.tabela(["Iteração", "ρ usado", "β̂₁", "β̂₂", "ep(β̂₂)", "ρ̂ novo"],
          est.iteracoes.map((it, i) => [String(i + 1), f(it.rhoUsado, 4), f(it.b1, 3), f(it.b2, 4),
            f(it.ep2, 4), f(it.rho, 4)]));
      } else {
        t += "<p>Use <strong>Passo</strong> para iterar Cochrane-Orcutt (diferença generalizada).</p>";
      }
      return t + '<p class="nota">Valores verdadeiros: β₁ = 10, β₂ = 1,5.</p>';
    },
  });
  g1.aoRedimensionar = g2.aoRedimensionar = () => lab.atualizar();
})();
