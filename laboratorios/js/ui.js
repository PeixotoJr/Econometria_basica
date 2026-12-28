/*
 * ui.js — estrutura comum dos laboratórios: parâmetros, execução passo a passo,
 * controle de velocidade, reinício, painel de resultados (aria-live) e KaTeX.
 *
 * Uso em cada módulo (lab.js):
 *   Lab.criar({
 *     parametros: [{ id, rotulo, min, max, passo, valor, casas }, { id, rotulo, opcoes }],
 *     reiniciar(p) { return estado },        // chamado no início e quando um parâmetro muda
 *     passo(estado, p) { return continuar }, // um passo da animação; false encerra
 *     desenhar(estado, p) {},                // redesenha os gráficos
 *     resultados(estado, p) { return html }, // texto do painel de resultados
 *   });
 */
(function (raiz) {
  "use strict";

  const fmt = (v, casas = 3) => {
    if (!Number.isFinite(v)) return "—";
    const s = v.toFixed(casas);
    return (Number(s) === 0 ? (0).toFixed(casas) : s).replace(".", ",");
  };

  function renderizarMatematica(el) {
    if (typeof raiz.renderMathInElement === "function") {
      raiz.renderMathInElement(el, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "\\(", right: "\\)", display: false },
          { left: "$", right: "$", display: false },
        ],
        throwOnError: false,
        ignoredClasses: ["sem-math"],
      });
    }
  }

  function criarParametro(def, aoMudar) {
    const caixa = document.createElement("div");
    caixa.className = "parametro";
    const id = `par-${def.id}`;
    const rotulo = document.createElement("label");
    rotulo.htmlFor = id;
    rotulo.innerHTML = def.rotulo;
    caixa.appendChild(rotulo);
    let entrada;
    let ler;
    if (def.opcoes) {
      entrada = document.createElement("select");
      def.opcoes.forEach(([v, t]) => {
        const o = document.createElement("option");
        o.value = v;
        o.textContent = t;
        if (v === def.valor) o.selected = true;
        entrada.appendChild(o);
      });
      ler = () => entrada.value;
      entrada.addEventListener("change", aoMudar);
    } else if (def.tipo === "checkbox") {
      entrada = document.createElement("input");
      entrada.type = "checkbox";
      entrada.checked = Boolean(def.valor);
      ler = () => entrada.checked;
      entrada.addEventListener("change", aoMudar);
      caixa.classList.add("caixa-selecao");
    } else {
      entrada = document.createElement("input");
      entrada.type = "range";
      Object.assign(entrada, { min: def.min, max: def.max, step: def.passo, value: def.valor });
      const saida = document.createElement("output");
      saida.htmlFor = id;
      const mostrar = () => {
        saida.textContent = fmt(Number(entrada.value), def.casas ?? 2);
      };
      mostrar();
      entrada.addEventListener("input", () => {
        mostrar();
        aoMudar();
      });
      ler = () => Number(entrada.value);
      caixa.appendChild(entrada);
      caixa.appendChild(saida);
      entrada.id = id;
      return { caixa, ler };
    }
    entrada.id = id;
    caixa.appendChild(entrada);
    return { caixa, ler };
  }

  function botao(rotulo, classe, acao) {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = rotulo;
    b.className = classe;
    b.addEventListener("click", acao);
    return b;
  }

  /** Cria e liga o laboratório à página. */
  function criar(cfg) {
    const doc = document;
    const area = doc.getElementById("parametros");
    const ctrl = doc.getElementById("controles");
    const saida = doc.getElementById("resultados");
    const leitores = {};
    let estado = null;
    let timer = null;
    let passos = 0;

    const lerParametros = () =>
      Object.fromEntries(Object.entries(leitores).map(([k, f]) => [k, f()]));

    const atualizar = () => {
      const p = lerParametros();
      cfg.desenhar(estado, p);
      saida.innerHTML = cfg.resultados(estado, p);
      const contador = doc.getElementById("contador-passos");
      if (contador) contador.textContent = String(passos);
      renderizarMatematica(saida);
    };

    const parar = () => {
      if (timer) clearInterval(timer);
      timer = null;
      bExec.disabled = false;
      bPausa.disabled = true;
    };

    const umPasso = () => {
      const continuar = cfg.passo(estado, lerParametros());
      passos += 1;
      atualizar();
      if (continuar === false) {
        parar();
        bPasso.disabled = true;
        bExec.disabled = true;
      }
      return continuar;
    };

    const reiniciar = () => {
      parar();
      passos = 0;
      estado = cfg.reiniciar(lerParametros());
      bPasso.disabled = false;
      bExec.disabled = false;
      atualizar();
    };

    (cfg.parametros || []).forEach((def) => {
      const { caixa, ler } = criarParametro(def, reiniciar);
      leitores[def.id] = ler;
      area.appendChild(caixa);
    });

    const vel = criarParametro(
      { id: "velocidade", rotulo: "Velocidade (passos por segundo)", min: 1, max: 60, passo: 1,
        valor: cfg.velocidade || 8, casas: 0 },
      () => {
        if (timer) {
          parar();
          executar();
        }
      },
    );
    const bExec = botao("▶ Executar", "primario", () => executar());
    const bPausa = botao("⏸ Pausar", "", () => parar());
    const bPasso = botao("Passo", "", () => {
      parar();
      umPasso();
    });
    const bReini = botao("↺ Reiniciar", "", () => reiniciar());
    bPausa.disabled = true;
    const executar = () => {
      if (timer) return;
      bExec.disabled = true;
      bPausa.disabled = false;
      timer = setInterval(() => {
        if (umPasso() === false) parar();
      }, 1000 / vel.ler());
    };
    const linha = doc.createElement("div");
    linha.className = "botoes";
    [bExec, bPausa, bPasso, bReini].forEach((b) => linha.appendChild(b));
    ctrl.appendChild(linha);
    ctrl.appendChild(vel.caixa);
    const info = doc.createElement("p");
    info.className = "contador";
    info.innerHTML = 'Passos executados: <span id="contador-passos">0</span>';
    ctrl.appendChild(info);

    renderizarMatematica(doc.body);
    reiniciar();
    const api = { atualizar, reiniciar, estado: () => estado, parametros: lerParametros };
    raiz.labAtual = api;
    return api;
  }

  /** Tabela HTML simples: cabecalho = [..], linhas = [[..], ..]. */
  function tabela(cabecalho, linhas) {
    const th = cabecalho.map((c) => `<th scope="col">${c}</th>`).join("");
    const tr = linhas.map((l) => `<tr>${l.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("");
    return `<table><thead><tr>${th}</tr></thead><tbody>${tr}</tbody></table>`;
  }

  raiz.Lab = { criar, fmt, tabela, renderizarMatematica };
})(typeof globalThis !== "undefined" ? globalThis : this);
