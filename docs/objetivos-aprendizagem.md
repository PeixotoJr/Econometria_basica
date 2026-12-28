# Objetivos de aprendizagem

## Objetivos gerais

Ao concluir a disciplina, o estudante deverá ser capaz de:

1. **Formular** um problema econômico como modelo de regressão, com hipóteses explícitas.
2. **Estimar** modelos por MQO e por métodos alternativos (MQG, MQNL, MV, MQ2E) quando apropriado.
3. **Inferir**: construir intervalos de confiança e aplicar testes $t$, $F$ e de diagnóstico.
4. **Diagnosticar e corrigir** violações das hipóteses clássicas.
5. **Interpretar** resultados em termos estatísticos e econômicos, distinguindo associação de causalidade.
6. **Programar** análises reprodutíveis em Python.
7. **Comunicar** resultados empíricos em relatório técnico.

## Objetivos por capítulo

Extraídos dos slides de cada aula (quadro "Objetivos").

### ECO-CH01 — [A natureza da análise de regressão](../aulas/parte-1-equacao-unica/cap01-natureza-regressao/README.md)

1. **Explicar** o que é análise de regressão e o conceito de média condicional $E(Y\mid X)$.
2. **Diferenciar** relações estatísticas de relações determinísticas.
3. **Distinguir** regressão, correlação e causação.
4. **Calcular** e **interpretar** o coeficiente de correlação $r$.
5. **Identificar** variável dependente e variáveis explicativas em um problema econômico.
6. **Classificar** dados (série temporal, corte transversal, painel) e escalas de medida.

### ECO-CH02 — [Análise de regressão com duas variáveis: algumas ideias básicas](../aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/README.md)

1. **Calcular** médias condicionais $E(Y\mid X_i)$ a partir de uma tabela populacional.
2. **Explicar** o conceito de função de regressão populacional (FRP).
3. **Distinguir** linearidade nas variáveis de linearidade nos parâmetros.
4. **Interpretar** o termo de erro estocástico $u_i$ e as razões de sua existência.
5. **Diferenciar** FRP e função de regressão amostral (FRA); erro e resíduo; parâmetro e estimador.

### ECO-CH03 — [Modelo de regressão de duas variáveis: o problema da estimação](../aulas/parte-1-equacao-unica/cap03-estimacao-mqo/README.md)

1. **Derivar** os estimadores de MQO a partir da minimização de $\sum\hat{u}_i^2$.
2. **Calcular** $\hat{\beta}_1$, $\hat{\beta}_2$, seus erros padrão, $\hat{\sigma}^2$ e $r^2$ à mão e em Python.
3. **Enunciar** as hipóteses do modelo clássico de regressão linear (MCRL).
4. **Explicar** o teorema de Gauss-Markov (MQO é MELNT/BLUE).
5. **Interpretar** coeficientes e $r^2$ sem confundir ajuste com causalidade.

### ECO-CH04 — [Modelo clássico de regressão linear normal (MCRLN)](../aulas/parte-1-equacao-unica/cap04-mcrln/README.md)

1. **Explicar** por que a distribuição dos erros determina a distribuição de $\hat{\beta}_1$ e $\hat{\beta}_2$.
2. **Justificar** a hipótese de normalidade pelo teorema central do limite.
3. **Enunciar** as distribuições de $\hat{\beta}_2$ (normal) e de $(n-2)\hat{\sigma}^2/\sigma^2$ (qui-quadrado).
4. **Calcular** probabilidades com a padronização $Z$ e com a distribuição $\chi^2$.
5. **Derivar** os estimadores de máxima verossimilhança e **comparar** com o MQO.

### ECO-CH05 — [Regressão de duas variáveis: estimativa de intervalo e teste de hipóteses](../aulas/parte-1-equacao-unica/cap05-intervalos-testes/README.md)

1. **Construir** e **interpretar** intervalos de confiança para $\beta_1$, $\beta_2$ e $\sigma^2$.
2. **Testar** hipóteses pelas abordagens do intervalo de confiança e da significância.
3. **Calcular** e **interpretar** o valor $p$; distinguir significância estatística de relevância econômica.
4. **Montar** a tabela ANOVA e o teste $F$.
5. **Prever** a média e um valor individual de $Y$, com intervalos.
6. **Avaliar** a normalidade dos resíduos (Jarque-Bera).

### ECO-CH06 — [Extensões do modelo de regressão linear de duas variáveis](../aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/README.md)

1. **Estimar** e **avaliar** uma regressão pela origem e o $r^2$ bruto.
2. **Prever** o efeito de mudanças de unidade sobre coeficientes, erros padrão, $t$ e $r^2$.
3. **Interpretar** coeficientes padronizados (coeficientes beta).
4. **Interpretar** $\beta_2$ nos modelos log-log, log-lin, lin-log e recíproco.
5. **Calcular** elasticidades e taxas de crescimento (instantânea e composta).
6. **Escolher** uma forma funcional com base na teoria e nos dados.

### ECO-CH07 — [Análise de regressão múltipla: o problema da estimação](../aulas/parte-1-equacao-unica/cap07-multipla-estimacao/README.md)

1. **Formular** um modelo de regressão múltipla e suas hipóteses.
2. **Interpretar** coeficientes parciais como efeitos *ceteris paribus*.
3. **Calcular** $\hat{\beta}_2$, $\hat{\beta}_3$, seus erros padrão, $R^2$ e $\bar{R}^2$.
4. **Explicar** o viés de variável omitida.
5. **Estimar** e **interpretar** Cobb-Douglas (retornos de escala) e modelos polinomiais.
6. **Distinguir** correlação simples de correlação parcial.

### ECO-CH08 — [Análise de regressão múltipla: o problema da inferência](../aulas/parte-1-equacao-unica/cap08-multipla-inferencia/README.md)

1. **Testar** coeficientes individuais com $t$ e construir ICs com $n-k$ gl.
2. **Testar** a significância conjunta com $F$ e a contribuição incremental de regressores.
3. **Testar** a igualdade de dois coeficientes usando a covariância estimada.
4. **Aplicar** mínimos quadrados restritos (ex.: retornos constantes de escala).
5. **Conduzir** o teste de Chow de estabilidade estrutural.
6. **Escolher** entre modelos linear e log-linear (teste MWD).

### ECO-CH09 — [Modelos de regressão com variáveis binárias (dummies)](../aulas/parte-1-equacao-unica/cap09-variaveis-binarias/README.md)

1. **Codificar** variáveis qualitativas como dummies, evitando a armadilha da dummy.
2. **Interpretar** interceptos diferenciais e coeficientes angulares diferenciais.
3. **Testar** diferenças entre grupos e mudanças estruturais com dummies.
4. **Modelar** sazonalidade e regressões segmentadas.
5. **Calcular** o efeito percentual de uma dummy em modelos semilog.

### ECO-CH10 — [Multicolinearidade: o que acontece se os regressores estiverem correlacionados?](../aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/README.md)

1. **Definir** multicolinearidade perfeita e imperfeita.
2. **Explicar** por que o MQO continua MELNT, mas impreciso.
3. **Identificar** os sintomas práticos (ep altos, $t$ baixos com $F$ alto, instabilidade).
4. **Calcular** correlações, regressões auxiliares, FIV e índice de condição.
5. **Avaliar** medidas corretivas e seus custos (viés de especificação).

### ECO-CH11 — [Heterocedasticidade: o que acontece se a variância do erro não é constante?](../aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/README.md)

1. **Explicar** as causas e consequências da heterocedasticidade.
2. **Derivar** o estimador de MQG/MQP e explicar por que é MELNT.
3. **Aplicar** os testes de Park, Glejser, Spearman, Goldfeld-Quandt, Breusch-Pagan-Godfrey e White.
4. **Corrigir** a inferência com erros padrão robustos de White.
5. **Escolher** transformações adequadas quando a forma da variância é conhecida.

### ECO-CH12 — [Autocorrelação: o que acontece se os termos de erro são correlacionados?](../aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/README.md)

1. **Definir** autocorrelação e o esquema AR(1).
2. **Explicar** por que o MQO deixa de ser eficiente e por que os ep usuais enganam.
3. **Aplicar** o teste das carreiras, o $d$ de Durbin-Watson e o teste de Breusch-Godfrey.
4. **Distinguir** autocorrelação pura de erro de especificação.
5. **Corrigir** com diferença generalizada (MQG/MQGF) ou com ep de Newey-West.

### ECO-CH13 — [Modelagem econométrica: especificação de modelo e testes de diagnóstico](../aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/README.md)

1. **Listar** os atributos de um bom modelo (Hendry e Richard).
2. **Explicar** as consequências de omitir variáveis relevantes e incluir irrelevantes.
3. **Aplicar** os testes RESET de Ramsey e do multiplicador de Lagrange.
4. **Analisar** o viés de atenuação causado por erros de medida em $X$.
5. **Comparar** modelos não aninhados (teste $J$) e usar critérios de informação.
6. **Identificar** observações atípicas e influentes.

### ECO-CH14 — [Modelos de regressão não linear](../aulas/parte-3-topicos/cap14-regressao-nao-linear/README.md)

1. **Distinguir** modelos intrinsecamente lineares de intrinsecamente não lineares.
2. **Explicar** por que as equações normais do MQNL não têm solução fechada.
3. **Executar** iterações de Gauss-Newton à mão e em Python.
4. **Interpretar** estimativas de MQNL e seus erros padrão assintóticos.
5. **Comparar** MQNL com a estimação após linearização (log).

### ECO-CH15 — [Modelos de regressão de resposta qualitativa](../aulas/parte-3-topicos/cap15-resposta-qualitativa/README.md)

1. **Identificar** situações com variável dependente binária, censurada ou de contagem.
2. **Explicar** as limitações do MPL.
3. **Estimar** e **interpretar** logit e probit: coeficientes, razão de chances e efeitos marginais.
4. **Avaliar** o ajuste: razão de verossimilhança, pseudo-$R^2$, taxa de acertos.
5. **Reconhecer** quando usar tobit e regressão de Poisson.

### ECO-CH16 — [Modelos de regressão com dados em painel](../aulas/parte-3-topicos/cap16-dados-painel/README.md)

1. **Descrever** as vantagens dos dados em painel e sua notação.
2. **Explicar** o viés do MQO empilhado com heterogeneidade não observada.
3. **Estimar** efeitos fixos por MQVD e pelo estimador dentro do grupo.
4. **Estimar** e **interpretar** o modelo de efeitos aleatórios.
5. **Escolher** entre EF e EA com o teste de Hausman.

### ECO-CH17 — [Modelos econométricos dinâmicos: modelos autorregressivos e com defasagens distribuídas](../aulas/parte-3-topicos/cap17-modelos-dinamicos/README.md)

1. **Distinguir** modelos de defasagens distribuídas e autorregressivos.
2. **Calcular** multiplicadores de curto e longo prazo, defasagem média e mediana.
3. **Derivar** o modelo de Koyck e suas justificativas econômicas.
4. **Explicar** por que MQO é inconsistente e como usar variáveis instrumentais.
5. **Aplicar** o teste $h$ de Durbin e o teste de causalidade de Granger.

### ECO-CH18 — [Modelos de equações simultâneas](../aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/README.md)

1. **Reconhecer** relações de causalidade em duas vias.
2. **Classificar** variáveis em endógenas, exógenas e predeterminadas.
3. **Derivar** a forma reduzida a partir da forma estrutural.
4. **Demonstrar** por que MQO é viesado e inconsistente em equações simultâneas.
5. **Calcular** o limite em probabilidade do estimador de MQO.

### ECO-CH19 — [O problema da identificação](../aulas/parte-4-simultaneas-series/cap19-identificacao/README.md)

1. **Explicar** o problema da identificação a partir da forma reduzida.
2. **Classificar** equações em subidentificadas, exatamente identificadas e superidentificadas.
3. **Aplicar** as condições de ordem e de posto.
4. **Conduzir** o teste de Hausman para simultaneidade.
5. **Testar** a exogeneidade de um regressor.

### ECO-CH20 — [Métodos de equações simultâneas](../aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/README.md)

1. **Distinguir** métodos de equação única e de sistema.
2. **Reconhecer** modelos recursivos em que MQO é adequado.
3. **Aplicar** MQI a equações exatamente identificadas.
4. **Aplicar** MQ2E a equações exatas e superidentificadas, com erros padrão corretos.
5. **Avaliar** a qualidade dos instrumentos e testar restrições de sobreidentificação.

### ECO-CH21 — [Econometria de séries temporais: alguns conceitos básicos](../aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/README.md)

1. **Definir** estacionariedade fraca e ruído branco.
2. **Distinguir** passeio aleatório, tendência estacionária e diferença estacionária.
3. **Reconhecer** regressões espúrias.
4. **Aplicar** correlograma, $Q$ de Ljung-Box e testes Dickey-Fuller (DF/DFA).
5. **Testar** cointegração (Engle-Granger) e **estimar** um MCE.

### ECO-CH22 — [Econometria de séries temporais: previsão](../aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/README.md)

1. **Comparar** as abordagens de previsão econômica.
2. **Identificar** modelos AR, MA e ARMA pela FAC e pela FACP.
3. **Aplicar** as quatro etapas de Box-Jenkins e produzir previsões com intervalos.
4. **Estimar** e **interpretar** um VAR (causalidade de Granger, resposta a impulso).
5. **Testar** e **interpretar** efeitos ARCH em séries financeiras.
