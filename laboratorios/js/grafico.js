/*
 * grafico.js — gráficos em <canvas> para os laboratórios (eixos, pontos, linhas,
 * histogramas, barras). Responsivo e nítido em telas de alta densidade.
 */
(function (raiz) {
  "use strict";

  const CORES = {
    azul: "#132190", verde: "#00923E", vermelho: "#D70000", cinza: "#6E6E6E",
    laranja: "#B35900", roxo: "#6A2C91", claro: "#E4EAF7", texto: "#1B1B1B",
  };

  /** Passo "redondo" para marcas de eixo. */
  function passoBonito(intervalo, alvo = 5) {
    const bruto = intervalo / alvo;
    const pot = 10 ** Math.floor(Math.log10(bruto));
    const r = bruto / pot;
    return (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * pot;
  }

  const fmt = (v, casas) => {
    if (casas === undefined) {
      const a = Math.abs(v);
      casas = a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3;
    }
    return v.toFixed(casas).replace(".", ",").replace(/^-0(,0+)?$/, "0$1");
  };

  class Grafico {
    /**
     * @param {HTMLCanvasElement} canvas
     * @param {object} op  {xmin, xmax, ymin, ymax, rotuloX, rotuloY, altura}
     */
    constructor(canvas, op = {}) {
      this.canvas = canvas;
      this.ctx = canvas.getContext("2d");
      this.op = { altura: 320, margem: { e: 56, d: 16, s: 16, i: 44 }, ...op };
      this.redimensionar();
      if (typeof ResizeObserver !== "undefined") {
        new ResizeObserver(() => {
          this.redimensionar();
          if (this.aoRedimensionar) this.aoRedimensionar();
        }).observe(canvas.parentElement);
      }
    }

    redimensionar() {
      const dpr = (typeof window !== "undefined" && window.devicePixelRatio) || 1;
      const largura = Math.max(280, this.canvas.parentElement.clientWidth || 600);
      this.L = largura;
      this.A = this.op.altura;
      this.canvas.width = Math.round(largura * dpr);
      this.canvas.height = Math.round(this.A * dpr);
      this.canvas.style.width = `${largura}px`;
      this.canvas.style.height = `${this.A}px`;
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }

    /** Define os limites dos eixos. */
    limites(xmin, xmax, ymin, ymax) {
      Object.assign(this.op, { xmin, xmax, ymin, ymax });
      return this;
    }

    px(x) {
      const { xmin, xmax, margem } = this.op;
      return margem.e + ((x - xmin) / (xmax - xmin)) * (this.L - margem.e - margem.d);
    }

    py(y) {
      const { ymin, ymax, margem } = this.op;
      return this.A - margem.i - ((y - ymin) / (ymax - ymin)) * (this.A - margem.s - margem.i);
    }

    /** Converte a posição de um evento de ponteiro em coordenadas dos dados. */
    paraDados(evento) {
      const r = this.canvas.getBoundingClientRect();
      const { xmin, xmax, ymin, ymax, margem } = this.op;
      const cx = evento.clientX - r.left;
      const cy = evento.clientY - r.top;
      return {
        x: xmin + ((cx - margem.e) / (this.L - margem.e - margem.d)) * (xmax - xmin),
        y: ymin + ((this.A - margem.i - cy) / (this.A - margem.s - margem.i)) * (ymax - ymin),
      };
    }

    limpar() {
      this.ctx.clearRect(0, 0, this.L, this.A);
      return this;
    }

    eixos(rotuloX = this.op.rotuloX || "", rotuloY = this.op.rotuloY || "") {
      const c = this.ctx;
      const { xmin, xmax, ymin, ymax, margem } = this.op;
      c.save();
      c.strokeStyle = "#C9CED8";
      c.fillStyle = CORES.texto;
      c.font = "12px system-ui, sans-serif";
      c.lineWidth = 1;
      const px = passoBonito(xmax - xmin);
      const py = passoBonito(ymax - ymin);
      c.textAlign = "center";
      c.textBaseline = "top";
      for (let x = Math.ceil(xmin / px) * px; x <= xmax + 1e-9; x += px) {
        c.beginPath();
        c.moveTo(this.px(x), this.py(ymin));
        c.lineTo(this.px(x), this.py(ymax));
        c.stroke();
        c.fillText(fmt(x, px < 1 ? Math.ceil(-Math.log10(px)) : 0), this.px(x), this.A - margem.i + 4);
      }
      c.textAlign = "right";
      c.textBaseline = "middle";
      for (let y = Math.ceil(ymin / py) * py; y <= ymax + 1e-9; y += py) {
        c.beginPath();
        c.moveTo(this.px(xmin), this.py(y));
        c.lineTo(this.px(xmax), this.py(y));
        c.stroke();
        c.fillText(fmt(y, py < 1 ? Math.ceil(-Math.log10(py)) : 0), margem.e - 6, this.py(y));
      }
      c.strokeStyle = "#5A6070";
      c.strokeRect(this.px(xmin), this.py(ymax), this.px(xmax) - this.px(xmin),
        this.py(ymin) - this.py(ymax));
      c.textAlign = "center";
      c.textBaseline = "bottom";
      c.fillText(rotuloX, (this.px(xmin) + this.px(xmax)) / 2, this.A - 2);
      c.translate(12, (this.py(ymin) + this.py(ymax)) / 2);
      c.rotate(-Math.PI / 2);
      c.textBaseline = "top";
      c.fillText(rotuloY, 0, -8);
      c.restore();
      return this;
    }

    pontos(xs, ys, cor = CORES.azul, raio = 4, forma = "circulo") {
      const c = this.ctx;
      c.save();
      c.fillStyle = cor;
      xs.forEach((x, i) => {
        const X = this.px(x);
        const Y = this.py(ys[i]);
        c.beginPath();
        if (forma === "quadrado") c.rect(X - raio, Y - raio, 2 * raio, 2 * raio);
        else if (forma === "triangulo") {
          c.moveTo(X, Y - raio * 1.2);
          c.lineTo(X + raio, Y + raio);
          c.lineTo(X - raio, Y + raio);
        } else c.arc(X, Y, raio, 0, 2 * Math.PI);
        c.fill();
      });
      c.restore();
      return this;
    }

    linha(xs, ys, cor = CORES.vermelho, espessura = 2, tracejada = false) {
      const c = this.ctx;
      c.save();
      c.strokeStyle = cor;
      c.lineWidth = espessura;
      if (tracejada) c.setLineDash([6, 4]);
      c.beginPath();
      let iniciou = false;
      xs.forEach((x, i) => {
        const y = ys[i];
        if (!Number.isFinite(y)) {
          iniciou = false;
          return;
        }
        if (!iniciou) c.moveTo(this.px(x), this.py(y));
        else c.lineTo(this.px(x), this.py(y));
        iniciou = true;
      });
      c.stroke();
      c.restore();
      return this;
    }

    funcao(f, cor, espessura = 2, tracejada = false, n = 200) {
      const { xmin, xmax } = this.op;
      const xs = Array.from({ length: n + 1 }, (_, i) => xmin + ((xmax - xmin) * i) / n);
      const ys = xs.map((x) => {
        const v = f(x);
        return v > this.op.ymax * 10 || v < this.op.ymin - Math.abs(this.op.ymin) * 10 ? NaN : v;
      });
      return this.linha(xs, ys, cor, espessura, tracejada);
    }

    segmento(x1, y1, x2, y2, cor = CORES.cinza, espessura = 1, tracejada = false) {
      return this.linha([x1, x2], [y1, y2], cor, espessura, tracejada);
    }

    faixa(xs, inf, sup, cor = "rgba(19,33,144,0.15)") {
      const c = this.ctx;
      c.save();
      c.fillStyle = cor;
      c.beginPath();
      xs.forEach((x, i) => (i ? c.lineTo(this.px(x), this.py(sup[i])) : c.moveTo(this.px(x), this.py(sup[i]))));
      for (let i = xs.length - 1; i >= 0; i--) c.lineTo(this.px(xs[i]), this.py(inf[i]));
      c.closePath();
      c.fill();
      c.restore();
      return this;
    }

    /** Histograma; com `densidade`, a área total é 1. Devolve as alturas. */
    histograma(valores, nClasses, xmin, xmax, cor = "rgba(19,33,144,0.55)", densidade = true) {
      const larg = (xmax - xmin) / nClasses;
      const cont = Array(nClasses).fill(0);
      valores.forEach((v) => {
        const k = Math.floor((v - xmin) / larg);
        if (k >= 0 && k < nClasses) cont[k] += 1;
      });
      const alt = cont.map((n) => (densidade ? n / (valores.length * larg) : n));
      const c = this.ctx;
      c.save();
      c.fillStyle = cor;
      c.strokeStyle = "#FFFFFF";
      alt.forEach((h, k) => {
        const x0 = this.px(xmin + k * larg);
        const x1 = this.px(xmin + (k + 1) * larg);
        c.fillRect(x0, this.py(h), x1 - x0, this.py(0) - this.py(h));
        c.strokeRect(x0, this.py(h), x1 - x0, this.py(0) - this.py(h));
      });
      c.restore();
      return alt;
    }

    barras(xs, alturas, cor = CORES.azul, largura = 0.4) {
      const c = this.ctx;
      c.save();
      xs.forEach((x, i) => {
        c.fillStyle = Array.isArray(cor) ? cor[i] : cor;
        const x0 = this.px(x - largura / 2);
        const x1 = this.px(x + largura / 2);
        const y0 = this.py(Math.max(0, alturas[i]));
        const y1 = this.py(Math.min(0, alturas[i]));
        c.fillRect(x0, y0, x1 - x0, y1 - y0);
      });
      c.restore();
      return this;
    }

    texto(x, y, t, cor = CORES.texto, alinhamento = "left") {
      const c = this.ctx;
      c.save();
      c.fillStyle = cor;
      c.font = "12px system-ui, sans-serif";
      c.textAlign = alinhamento;
      c.fillText(t, this.px(x), this.py(y));
      c.restore();
      return this;
    }

    /** Legenda no canto superior direito: [[cor, texto], ...]. */
    legenda(itens) {
      const c = this.ctx;
      c.save();
      c.font = "12px system-ui, sans-serif";
      const larg = Math.max(...itens.map(([, t]) => c.measureText(t).width)) + 30;
      const x0 = this.L - this.op.margem.d - larg - 6;
      let y = this.op.margem.s + 8;
      c.fillStyle = "rgba(255,255,255,0.9)";
      c.fillRect(x0, y - 6, larg, itens.length * 18 + 4);
      itens.forEach(([cor, t]) => {
        c.fillStyle = cor;
        c.fillRect(x0 + 6, y, 14, 4);
        c.fillStyle = CORES.texto;
        c.textBaseline = "middle";
        c.fillText(t, x0 + 26, y + 2);
        y += 18;
      });
      c.restore();
      return this;
    }
  }

  const API = { Grafico, CORES, fmt, passoBonito };
  if (typeof module !== "undefined" && module.exports) module.exports = API;
  else Object.assign(raiz, API);
})(typeof globalThis !== "undefined" ? globalThis : this);
