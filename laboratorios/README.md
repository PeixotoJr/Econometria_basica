# Laboratórios interativos

Laboratórios em HTML5/JavaScript, independentes entre si, com cálculos reais (MQO, testes, Monte Carlo) validados contra o statsmodels.

| Módulo | Capítulos | Conceito |
|---|---|---|
| `mqo-ajuste` | 2–3 | Ajuste de MQO arrastando pontos; $\hat\beta$, resíduos e $r^2$ |
| `distribuicao-amostral` | 4–5 | Distribuição amostral de $\hat\beta_2$ por Monte Carlo |
| `intervalos-testes` | 5 | Cobertura de IC; regiões de rejeição, erros tipo I e II, valor-$p$ |
| `formas-funcionais` | 6 | Log-log, log-lin, lin-log, recíproco |
| `regressao-multipla` | 7–8 | Coeficientes parciais, $R^2$ e $\bar R^2$, teste $F$ |
| `variaveis-binarias` | 9 | Interceptos e inclinações diferenciais |
| `multicolinearidade` | 10 | FIV e inflação da variância com $r_{23}$ |
| `heterocedasticidade` | 11 | Dispersão em funil; ep robustos de White |
| `autocorrelacao` | 12 | Erros AR(1), estatística $d$ e correção |
| `vies-omissao` | 13 | Viés de variável omitida |
| `mq-nao-lineares` | 14 | Iterações de Gauss-Newton |
| `logit-probit` | 15 | Curva logística × MPL |
| `dados-painel` | 16 | MQO empilhado × efeitos fixos |
| `defasagens-koyck` | 17 | Defasagens distribuídas e transformação de Koyck |
| `simultaneidade` | 18–20 | Viés de simultaneidade; MQI e MQ2E |
| `raiz-unitaria-espuria` | 21 | Passeio aleatório, regressão espúria, cointegração |
| `arima-previsao` | 22 | Identificação pela FAC/FACP e previsão com intervalos |

Cada módulo fica em `modulos/<slug>/` (`index.html` gerado + `lab.js` escrito à mão) e abre direto no navegador, sem servidor (`file://`) e sem internet: o KaTeX está em `assets/katex/` (licença MIT).

## Como usar

Abra `laboratorios/index.html` ou a página do módulo. Ajuste os parâmetros e use **▶ Executar**, **Passo**, **⏸ Pausar** e **↺ Reiniciar**; a velocidade é ajustável. Os resultados aparecem ao lado do gráfico.

## Arquitetura

| Arquivo | Papel |
|---|---|
| `js/econ.js` | Biblioteca numérica: MQO (ep clássicos e HC1), distribuições $t$, $\chi^2$, $F$, normal, testes (DW, BP, White, Ljung-Box, Dickey-Fuller), FAC/FACP, AR, logit/probit, efeitos fixos, MQ2E, Gauss-Newton, gerador com semente |
| `js/grafico.js` | Gráficos em `<canvas>` (eixos, pontos, retas, faixas, histogramas, legendas) |
| `js/ui.js` | Painel de parâmetros, botões, contador de passos e área de resultados acessível (`aria-live`) |
| `js/dados.js` | Bases de `dados/` exportadas (gerado) |
| `css/lab.css` | Estilo comum (cores UNIFOR), também usado pelo portal |

As páginas são geradas por `scripts/gerar_laboratorios.py` a partir de `scripts/labs_registro.py` (título, conceito, equações, o que observar).

## Validação

- `tests/laboratorios/econ.test.js` (`npm test`): compara `econ.js` com valores de referência do statsmodels, SciPy e linearmodels (`referencias.json`, gerado por `tests/laboratorios/gerar_referencias.py`).
- `tests/laboratorios/ui.mjs` (`npm run test:ui`): abre os 17 módulos num Chrome sem interface, executa passos, confere números (por exemplo, $\hat\beta_2 = 0{,}7241$ na Tabela 3.2) e falha em qualquer erro de JavaScript.
- `npm run lint`: ESLint.

Para criar um novo laboratório, veja [`templates/laboratorios/`](../templates/laboratorios/).
