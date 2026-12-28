# Nível 3 — Aplicação com dados

Atividades propostas no roteiro de estudo de cada aula. Use o notebook do capítulo como ponto de partida e documente a fonte e a data de coleta dos dados.

## ECO-CH01 — Natureza da análise de regressão

Baixe do Ipeadata ou do SGS/BCB duas séries (ex.: renda e vendas no varejo).

Ponto de partida: [`python/capitulos/cap01/`](../../python/capitulos/cap01/README.md).

## ECO-CH01 — Natureza da análise de regressão

Faça o gráfico de dispersão e calcule $r$ em Python.

Ponto de partida: [`python/capitulos/cap01/`](../../python/capitulos/cap01/README.md).

## ECO-CH01 — Natureza da análise de regressão

Responda: a associação observada pode ser lida como causal? Por quê?

Ponto de partida: [`python/capitulos/cap01/`](../../python/capitulos/cap01/README.md).

## ECO-CH02 — Regressão com duas variáveis: ideias básicas

Com microdados da PNAD Contínua (ou uma amostra fornecida no AVA), agrupe os trabalhadores por anos de estudo e calcule o rendimento médio de cada grupo com `groupby`. As médias condicionais parecem lineares?

Ponto de partida: [`python/capitulos/cap02/`](../../python/capitulos/cap02/README.md).

## ECO-CH03 — Estimação por MQO

Estime a relação entre consumo das famílias e PIB do Brasil (Contas Nacionais, IBGE, valores reais). Compare a PMgC estimada com a do livro (0,72) e discuta o $r^2$.

Ponto de partida: [`python/capitulos/cap03/`](../../python/capitulos/cap03/README.md).

## ECO-CH04 — Modelo clássico de regressão linear normal

Refaça a simulação do TCL somando 2, 5 e 30 choques exponenciais. A partir de quantos choques a soma parece normal? Faça histogramas com `matplotlib`.

Ponto de partida: [`python/capitulos/cap04/`](../../python/capitulos/cap04/README.md).

## ECO-CH06 — Extensões do modelo de duas variáveis

Com o PIB real do Brasil (IBGE), estime a taxa de crescimento anual por log-lin (2000–2023).

Ponto de partida: [`python/capitulos/cap06/`](../../python/capitulos/cap06/README.md).

## ECO-CH06 — Extensões do modelo de duas variáveis

Compare a taxa composta com a média das variações anuais.

Ponto de partida: [`python/capitulos/cap06/`](../../python/capitulos/cap06/README.md).

## ECO-CH06 — Extensões do modelo de duas variáveis

Discuta: a tendência é estável em todo o período?

Ponto de partida: [`python/capitulos/cap06/`](../../python/capitulos/cap06/README.md).

## ECO-CH07 — Regressão múltipla: estimação

Com microdados da PNAD Contínua, estime $\ln(\text{rendimento})$ em anos de estudo e idade (*proxy* de experiência). Compare com a regressão só com estudo e explique a diferença usando a fórmula do viés.

Ponto de partida: [`python/capitulos/cap07/`](../../python/capitulos/cap07/README.md).

## ECO-CH08 — Regressão múltipla: inferência

Com a série de consumo e renda do Brasil (IBGE), aplique o teste de Chow com quebra em 2015 (recessão). Discuta se a hipótese de variâncias iguais é plausível.

Ponto de partida: [`python/capitulos/cap08/`](../../python/capitulos/cap08/README.md).

## ECO-CH09 — Variáveis binárias (dummies)

Com a PNAD Contínua, estime $\ln(\text{rendimento})$ em anos de estudo, sexo, cor/raça e região. Inclua a interação sexo $\times$ estudo e interprete os efeitos percentuais.

Ponto de partida: [`python/capitulos/cap09/`](../../python/capitulos/cap09/README.md).

## ECO-CH10 — Multicolinearidade

Carregue `statsmodels.datasets.longley`, estime o modelo completo, calcule todos os FIV e o índice de condição, e proponha uma especificação mais parcimoniosa justificada pela teoria.

Ponto de partida: [`python/capitulos/cap10/`](../../python/capitulos/cap10/README.md).

## ECO-CH11 — Heterocedasticidade

Com dados municipais do Ceará (PIB e receita de ICMS, IPECE), estime a regressão, aplique BP e White e compare os ep usuais com os robustos. A heterocedasticidade muda alguma conclusão?

Ponto de partida: [`python/capitulos/cap11/`](../../python/capitulos/cap11/README.md).

## ECO-CH12 — Autocorrelação

Com séries mensais do SGS/BCB (ex.: concessões de crédito e Selic), estime uma regressão em níveis, calcule $d$ e BG, e compare MQO, Newey-West e GLSAR. Os resultados mudam?

Ponto de partida: [`python/capitulos/cap12/`](../../python/capitulos/cap12/README.md).

## ECO-CH13 — Especificação e diagnóstico

Com microdados (PNAD), compare três especificações para $\ln$ rendimento (linear em idade, quadrática, com dummies de faixas). Use RESET, AIC e BIC e identifique as observações mais influentes.

Ponto de partida: [`python/capitulos/cap13/`](../../python/capitulos/cap13/README.md).

## ECO-CH14 — Regressão não linear

Com a série de casos acumulados de uma epidemia ou de clientes de uma fintech, ajuste um modelo logístico por `curve\_fit`. Teste diferentes valores iniciais e compare a saturação estimada.

Ponto de partida: [`python/capitulos/cap14/`](../../python/capitulos/cap14/README.md).

## ECO-CH15 — Resposta qualitativa (logit e probit)

Com a PNAD Contínua, estime um logit para a probabilidade de ter emprego formal em função de escolaridade, idade, sexo e região. Reporte razões de chances e efeitos marginais médios.

Ponto de partida: [`python/capitulos/cap15/`](../../python/capitulos/cap15/README.md).

## ECO-CH16 — Dados em painel

Com dados do IPECE (municípios do Ceará), monte um painel de PIB e receita tributária, estime empilhado, EF e EA e aplique Hausman. Interprete as diferenças.

Ponto de partida: [`python/capitulos/cap16/`](../../python/capitulos/cap16/README.md).

## ECO-CH17 — Modelos dinâmicos

Com dados mensais do BCB, estime um modelo de ajustamento parcial para o saldo de crédito em função da Selic. Calcule a elasticidade de curto e de longo prazo e teste Granger entre Selic e inflação (IPCA).

Ponto de partida: [`python/capitulos/cap17/`](../../python/capitulos/cap17/README.md).

## ECO-CH18 — Equações simultâneas

Com consumo das famílias e PIB do Brasil (IBGE), estime a função consumo por MQO e a forma reduzida usando investimento + gastos do governo + exportações líquidas como exógenas. Compare as PMgC.

Ponto de partida: [`python/capitulos/cap18/`](../../python/capitulos/cap18/README.md).

## ECO-CH20 — Métodos de equações simultâneas

Estime a demanda por gasolina no Brasil usando o preço do petróleo (Brent) como instrumento para o preço da gasolina. Compare MQO e MQ2E e verifique o $F$ do 1º estágio.

Ponto de partida: [`python/capitulos/cap20/`](../../python/capitulos/cap20/README.md).

## ECO-CH21 — Séries temporais: conceitos

Com o SGS/BCB, teste raiz unitária na Selic e no IPCA acumulado em 12 meses. Teste a cointegração entre consumo das famílias e PIB (IBGE) e estime o MCE.

Ponto de partida: [`python/capitulos/cap21/`](../../python/capitulos/cap21/README.md).

---

*Gerado por `scripts/gerar_exercicios.py`. Não edite à mão.*
