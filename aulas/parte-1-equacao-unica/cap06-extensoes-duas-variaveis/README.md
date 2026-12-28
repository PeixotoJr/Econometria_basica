# ECO-CH06 — Capítulo 6: Extensões do modelo de regressão linear de duas variáveis

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 6.1 a 6.9 · Duração prevista: 2 horas

> **Pergunta-guia.** Como medir uma **elasticidade**, uma **taxa de crescimento** ou um efeito que **se esgota**, usando ainda um modelo linear nos parâmetros?

## Ementa

Regressão pela origem; Escalas e unidades de medida; Variáveis padronizadas; Modelo log-log (elasticidade); Modelos semilog: log-lin e lin-log; Modelos recíprocos; Escolha da forma funcional e o termo de erro.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Estimar** e **avaliar** uma regressão pela origem e o $r^2$ bruto.
2. **Prever** o efeito de mudanças de unidade sobre coeficientes, erros padrão, $t$ e $r^2$.
3. **Interpretar** coeficientes padronizados (coeficientes beta).
4. **Interpretar** $\beta_2$ nos modelos log-log, log-lin, lin-log e recíproco.
5. **Calcular** elasticidades e taxas de crescimento (instantânea e composta).
6. **Escolher** uma forma funcional com base na teoria e nos dados.

## Pré-requisitos

Caps. 3 a 5; logaritmo natural, $\ln(1+g)\approx g$ para $g$ pequeno; derivada $d\ln Y = dY/Y$; elasticidade $\varepsilon = (dY/Y)/(dX/X)$.

## Hipóteses do modelo

- Modelos lineares nos parâmetros após transformação (log-log, log-lin, lin-log, recíproco).
- Regressão pela origem só se justifica quando há forte razão teórica para $\beta_1=0$.

## Conceitos e equações principais

**Extensões**

- Pela origem: só com forte razão teórica; $r^2$ bruto; gl $=n-1$.
- Escalas mudam coeficientes e ep, não $t$ nem $r^2$.
- Coeficiente padronizado: efeito em desvios padrão.

**Formas funcionais**

- Log-log: $\beta_2$ = elasticidade constante.
- Log-lin: $100\beta_2$ = crescimento % por unidade de $X$.
- Lin-log: $0{,}01\beta_2$ = $\Delta Y$ por 1% em $X$.
- Recíproco: efeito que se esgota; assíntota $\beta_1$.
- Não compare $r^2$ com dependentes diferentes.

## Estrutura da aula (slides)

1. Regressão pela origem (6.1)
2. Escalas e padronização (6.2–6.3)
3. Formas funcionais: log-log (6.4–6.5)
4. Modelos semilogarítmicos (6.6)
5. Modelos recíprocos (6.7)
6. Escolha da forma funcional (6.8–6.9)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap06_aula.pdf](slides/cap06_aula.pdf) |
| Fonte LaTeX | [cap06_aula.tex](slides/cap06_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap06/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap06/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap06/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [formas-funcionais](../../../laboratorios/modulos/formas-funcionais/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 6.1: CAPM e o $r^2$ bruto.
- Seção 6.2: Equações (6.2.15) a (6.2.20).
- Seções 6.5 a 6.7 e Tabela 6.6: inclinações e elasticidades.
- Seção 6.9: termo de erro aditivo $\times$ multiplicativo.

**Atividade com dados**

- Com o PIB real do Brasil (IBGE), estime a taxa de crescimento anual por log-lin (2000–2023).
- Compare a taxa composta com a média das variações anuais.
- Discuta: a tendência é estável em todo o período?

**Próxima aula**

- Cap. 7: regressão múltipla, coeficientes parciais e $\bar{R}^2$.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 6.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
