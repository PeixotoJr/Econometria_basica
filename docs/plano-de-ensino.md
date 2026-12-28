# Plano de ensino

> **Atenção:** carga horária, datas e pesos de avaliação abaixo são uma **proposta de organização**. Confirme com o plano oficial da disciplina registrado na UNIFOR para o semestre.

## 1. Identificação

| Campo | Valor |
|---|---|
| Disciplina | Econometria |
| Instituição | Universidade de Fortaleza (UNIFOR) — CCG |
| Professor | Me. Júlio Peixoto (julio.peixoto@unifor.br) |
| Livro-texto | GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. AMGH, 2011 |
| Formato das aulas | 22 aulas de 2 horas, uma por capítulo do livro |
| Pré-requisitos | Estatística (inferência, distribuições $t$, $\chi^2$ e $F$), cálculo diferencial, noções de álgebra matricial |

## 2. Ementa

Natureza da análise de regressão. Modelo de regressão linear de duas variáveis: estimação por mínimos quadrados ordinários, hipóteses clássicas, teorema de Gauss-Markov, normalidade, intervalos de confiança e testes de hipóteses. Formas funcionais. Regressão múltipla: estimação e inferência. Variáveis binárias. Multicolinearidade, heterocedasticidade, autocorrelação e erros de especificação. Regressão não linear. Modelos de resposta qualitativa (MPL, logit, probit). Dados em painel. Modelos dinâmicos. Equações simultâneas: identificação e métodos de estimação. Séries temporais: estacionariedade, raiz unitária, cointegração e previsão (ARIMA, VAR, ARCH/GARCH). Aplicações computacionais em Python.

## 3. Objetivos

Ver [objetivos-aprendizagem.md](objetivos-aprendizagem.md).

## 4. Cronograma proposto

| Aula | Código | Capítulo | Seções do livro |
|---|---|---|---|
| 1 | ECO-CH01 | [A natureza da análise de regressão](../aulas/parte-1-equacao-unica/cap01-natureza-regressao/README.md) | 1.1 a 1.7, com a metodologia da econometria da Introdução (I.3) como motivação |
| 2 | ECO-CH02 | [Análise de regressão com duas variáveis: algumas ideias básicas](../aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/README.md) | 2.1 a 2.7 |
| 3 | ECO-CH03 | [Modelo de regressão de duas variáveis: o problema da estimação](../aulas/parte-1-equacao-unica/cap03-estimacao-mqo/README.md) | 3.1 a 3.8 |
| 4 | ECO-CH04 | [Modelo clássico de regressão linear normal (MCRLN)](../aulas/parte-1-equacao-unica/cap04-mcrln/README.md) | 4.1 a 4.4 e Apêndice 4A (máxima verossimilhança) |
| 5 | ECO-CH05 | [Regressão de duas variáveis: estimativa de intervalo e teste de hipóteses](../aulas/parte-1-equacao-unica/cap05-intervalos-testes/README.md) | 5.1 a 5.12 |
| 6 | ECO-CH06 | [Extensões do modelo de regressão linear de duas variáveis](../aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/README.md) | 6.1 a 6.9 |
| 7 | ECO-CH07 | [Análise de regressão múltipla: o problema da estimação](../aulas/parte-1-equacao-unica/cap07-multipla-estimacao/README.md) | 7.1 a 7.11 |
| 8 | ECO-CH08 | [Análise de regressão múltipla: o problema da inferência](../aulas/parte-1-equacao-unica/cap08-multipla-inferencia/README.md) | 8.1 a 8.10 |
| 9 | ECO-CH09 | [Modelos de regressão com variáveis binárias (dummies)](../aulas/parte-1-equacao-unica/cap09-variaveis-binarias/README.md) | 9.1 a 9.12 |
| 10 | ECO-CH10 | [Multicolinearidade: o que acontece se os regressores estiverem correlacionados?](../aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/README.md) | 10.1 a 10.10 |
| 11 | ECO-CH11 | [Heterocedasticidade: o que acontece se a variância do erro não é constante?](../aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/README.md) | 11.1 a 11.8 |
| 12 | ECO-CH12 | [Autocorrelação: o que acontece se os termos de erro são correlacionados?](../aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/README.md) | 12.1 a 12.13 |
| 13 | ECO-CH13 | [Modelagem econométrica: especificação de modelo e testes de diagnóstico](../aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/README.md) | 13.1 a 13.13 |
| 14 | ECO-CH14 | [Modelos de regressão não linear](../aulas/parte-3-topicos/cap14-regressao-nao-linear/README.md) | 14.1 a 14.5 e Apêndice 14A |
| 15 | ECO-CH15 | [Modelos de regressão de resposta qualitativa](../aulas/parte-3-topicos/cap15-resposta-qualitativa/README.md) | 15.1 a 15.13 |
| 16 | ECO-CH16 | [Modelos de regressão com dados em painel](../aulas/parte-3-topicos/cap16-dados-painel/README.md) | 16.1 a 16.10 |
| 17 | ECO-CH17 | [Modelos econométricos dinâmicos: modelos autorregressivos e com defasagens distribuídas](../aulas/parte-3-topicos/cap17-modelos-dinamicos/README.md) | 17.1 a 17.14 |
| 18 | ECO-CH18 | [Modelos de equações simultâneas](../aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/README.md) | 18.1 a 18.4 |
| 19 | ECO-CH19 | [O problema da identificação](../aulas/parte-4-simultaneas-series/cap19-identificacao/README.md) | 19.1 a 19.5 |
| 20 | ECO-CH20 | [Métodos de equações simultâneas](../aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/README.md) | 20.1 a 20.6 |
| 21 | ECO-CH21 | [Econometria de séries temporais: alguns conceitos básicos](../aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/README.md) | 21.1 a 21.12 |
| 22 | ECO-CH22 | [Econometria de séries temporais: previsão](../aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/README.md) | 22.1 a 22.11 |

Sugestão de distribuição das avaliações: uma ao fim da Parte 1 (após a aula 9), outra ao fim da Parte 3 (após a aula 17) e o projeto integrador ao fim da Parte 4.

## 5. Metodologia

Aulas expositivas dialogadas com exercícios resolvidos, demonstrações em Python e laboratórios interativos. Detalhes em [metodologia.md](metodologia.md).

## 6. Avaliação (proposta)

| Instrumento | Pasta | Descrição |
|---|---|---|
| Provas | `avaliacoes/provas-modelo/` | Questões conceituais e de cálculo |
| Listas e quizzes | `avaliacoes/listas/`, `avaliacoes/quizzes/` | Fixação por capítulo |
| Projeto integrador | `projetos/projeto-integrador/` | Estudo empírico com dados reais, código e relatório |

Critérios de correção em `avaliacoes/rubricas/`. Os pesos são definidos pelo professor no plano oficial.

## 7. Bibliografia

Ver [referencias.md](referencias.md).
