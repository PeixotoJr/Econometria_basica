// Teste de interface dos laboratórios em Chrome headless (puppeteer-core).
// Para cada módulo: abre a página, executa passos, Executar/Pausar, muda um parâmetro,
// reinicia e verifica que não houve erro de JavaScript e que há resultados na tela.
// Uso: node tests/laboratorios/ui.mjs [--capturas] [--raiz _site]
//      (CHROME = executável; --raiz testa os laboratórios copiados para o portal gerado)
import { readdirSync, mkdirSync, existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import puppeteer from "puppeteer-core";

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const iRaiz = process.argv.indexOf("--raiz");
const raiz = iRaiz > 0 ? path.resolve(repo, process.argv[iRaiz + 1]) : repo;
const modulos = readdirSync(path.join(raiz, "laboratorios/modulos")).sort();
const capturas = process.argv.includes("--capturas");
const chrome = process.env.CHROME || ["/usr/bin/google-chrome", "/usr/bin/chromium",
  "/usr/bin/chromium-browser"].find((c) => existsSync(c));
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

// Números que o laboratório deve exibir com os dados reais, após N passos a partir do
// reinício. Os valores esperados vêm dos exemplos Python (python/capitulos/).
const VALORES = {
  "mqo-ajuste": { passos: 10, esperado: ["0,7241", "0,9078"] },
  "mq-nao-lineares": { passos: 4, esperado: ["2,2720", "0,2962"] },
  "logit-probit": { passos: 12, esperado: ["1,0174", "2,766"] },
  "formas-funcionais": { passos: 0, esperado: ["-0,7028"] },
  "regressao-multipla": { passos: 0, esperado: ["1,9793"] },
  "dados-painel": { passos: 0, esperado: ["1,967", "-1,316"] },
  "variaveis-binarias": { passos: 1, esperado: ["-6,6%"] },
};

const navegador = await puppeteer.launch({ executablePath: chrome, headless: true,
  args: ["--no-sandbox", "--allow-file-access-from-files"] });
let falhas = 0;
if (capturas) mkdirSync(path.join(repo, "build/ui"), { recursive: true });
for (const m of modulos) {
  try {
    await testar(m);
  } catch (e) {
    falhas += 1;
    console.log(`FALHA ${m} :: ${e.message.split("\n")[0]}`);
  }
}
await navegador.close();
console.log(`${modulos.length - falhas}/${modulos.length} laboratórios sem erro.`);
process.exit(falhas ? 1 : 0);

async function testar(m) {
  const pagina = await navegador.newPage();
  await pagina.setViewport({ width: 1200, height: 900 });
  const erros = [];
  pagina.on("pageerror", (e) => erros.push(e.message));
  pagina.on("console", (msg) => {
    if (msg.type() === "error" && !/ERR_|Failed to load resource/.test(msg.text())) erros.push(msg.text());
  });
  const url = pathToFileURL(path.join(raiz, "laboratorios/modulos", m, "index.html")).href;
  await pagina.goto(url, { waitUntil: "load", timeout: 30000 });
  const clicar = async (texto) => {
    const ok = await pagina.evaluate((t) => {
      const b = [...document.querySelectorAll("#controles button")].find((x) => x.textContent.includes(t));
      if (!b || b.disabled) return false;
      b.click();
      return true;
    }, texto);
    return ok;
  };
  for (let i = 0; i < 4; i++) await clicar("Passo");
  await clicar("Executar");
  await espera(700);
  await clicar("Pausar");
  await pagina.evaluate(() => {
    const r = document.querySelector("#parametros input[type=range]");
    if (r) {
      r.value = String((Number(r.min) + Number(r.max)) / 2);
      r.dispatchEvent(new Event("input"));
    }
    const s = document.querySelector("#parametros select");
    if (s && s.options.length > 1) {
      s.selectedIndex = 1;
      s.dispatchEvent(new Event("change"));
    }
  });
  for (let i = 0; i < 3; i++) await clicar("Passo");
  if (capturas) await pagina.screenshot({ path: path.join(repo, `build/ui/${m}.png`), fullPage: true });
  await clicar("Reiniciar");
  const v = VALORES[m];
  if (v) {
    await pagina.reload({ waitUntil: "load" });
    for (let i = 0; i < v.passos; i++) await clicar("Passo");
    const txt = await pagina.$eval("#resultados", (el) => el.textContent);
    v.esperado.filter((n) => !txt.includes(n)).forEach((n) => erros.push(`não exibe ${n}`));
    await clicar("Reiniciar");
  }
  const texto = await pagina.$eval("#resultados", (el) => el.textContent.trim());
  const passos = await pagina.$eval("#contador-passos", (el) => el.textContent);
  const ok = erros.length === 0 && texto.length > 20 && passos === "0";
  if (!ok) falhas += 1;
  console.log(`${ok ? "ok  " : "FALHA"} ${m}${erros.length ? " :: " + erros.join(" | ") : ""}`
    + (texto.length > 20 ? "" : " :: sem resultados"));
  await pagina.close();
}
