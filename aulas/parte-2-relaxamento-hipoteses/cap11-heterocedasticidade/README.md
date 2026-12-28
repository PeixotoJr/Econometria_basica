# ECO-CH11 — Capítulo 11: Heterocedasticidade: o que acontece se a variância do erro não é constante?

**Parte 2 — Relaxamento das hipóteses do modelo clássico** · Seções do livro: 11.1 a 11.8 · Duração prevista: 2 horas

> **Pergunta-guia.** Empresas grandes variam muito mais seus gastos com P&D do que as pequenas. Isso compromete a regressão? Como detectar e corrigir?

## Ementa

Natureza da heterocedasticidade; MQO sob heterocedasticidade; Mínimos quadrados generalizados; Consequências; Detecção: métodos informais e testes; Medidas corretivas; Advertência e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Explicar** as causas e consequências da heterocedasticidade.
2. **Derivar** o estimador de MQG/MQP e explicar por que é MELNT.
3. **Aplicar** os testes de Park, Glejser, Spearman, Goldfeld-Quandt, Breusch-Pagan-Godfrey e White.
4. **Corrigir** a inferência com erros padrão robustos de White.
5. **Escolher** transformações adequadas quando a forma da variância é conhecida.

## Pré-requisitos

Caps. 3 a 8 (hipóteses do MCRL, Gauss-Markov, testes $t$ e $F$); distribuição $\chi^2$.

## Hipóteses do modelo

- Relaxa-se a homocedasticidade: $\operatorname{var}(u_i)=\sigma_i^2$.
- MQO continua não viesado, mas deixa de ser eficiente e os ep usuais ficam incorretos.

## Conceitos e equações principais

**Diagnóstico**

- $\operatorname{var}(u_i)=\sigma_i^2$: comum em corte transversal.
- MQO: não viesado, mas ineficiente e com ep errados.
- Gráficos dos resíduos; Park, Glejser, Spearman, GQ, BPG, White.

**Correção**

- $\sigma_i$ conhecida: MQG/MQP com $w_i=1/\sigma_i^2$.
- Desconhecida: ep de White (amostras grandes).
- Transformações (log, divisão por $X$).
- Não exagere: verifique se a inferência muda e se há erro de especificação.

## Estrutura da aula (slides)

1. Natureza do problema (11.1)
2. MQO e MQG (11.2–11.3)
3. Detecção (11.5)
4. Medidas corretivas (11.6)
5. Exemplos e advertência (11.7–11.8)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap11_aula.pdf](slides/cap11_aula.pdf) |
| Fonte LaTeX | [cap11_aula.tex](slides/cap11_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap11/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap11/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap11/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [heterocedasticidade](../../../laboratorios/modulos/heterocedasticidade/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 11.3: MQG e MQP.
- Seção 11.5: todos os testes, em especial GQ, BPG e White.
- Seção 11.6: erros padrão de White e transformações.
- Seção 11.8: advertência sobre reações exageradas.

**Atividade com dados**

- Com dados municipais do Ceará (PIB e receita de ICMS, IPECE), estime a regressão, aplique BP e White e compare os ep usuais com os robustos. A heterocedasticidade muda alguma conclusão?

**Próxima aula**

- Cap. 12: autocorrelação dos erros em séries temporais.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 11.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
