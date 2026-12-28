# ECO-CH05 — Capítulo 5: Regressão de duas variáveis: estimativa de intervalo e teste de hipóteses

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 5.1 a 5.12 · Duração prevista: 2 horas

> **Pergunta-guia.** O retorno estimado da educação, US&#36; 0,72/hora, é **estatisticamente diferente** de zero? E de US&#36; 0,50? Quão precisa é essa estimativa?

## Ementa

Intervalos de confiança; Teste de hipóteses: IC e significância; Aspectos práticos e valor $p$; Regressão e ANOVA; Previsão; Apresentação e avaliação dos resultados; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Construir** e **interpretar** intervalos de confiança para $\beta_1$, $\beta_2$ e $\sigma^2$.
2. **Testar** hipóteses pelas abordagens do intervalo de confiança e da significância.
3. **Calcular** e **interpretar** o valor $p$; distinguir significância estatística de relevância econômica.
4. **Montar** a tabela ANOVA e o teste $F$.
5. **Prever** a média e um valor individual de $Y$, com intervalos.
6. **Avaliar** a normalidade dos resíduos (Jarque-Bera).

## Pré-requisitos

Cap. 4 ($\hat{\beta}_2$ normal; $(n-2)\hat{\sigma}^2/\sigma^2\sim\chi^2_{n-2}$); distribuições $t$, $\chi^2$ e $F$ (Apêndice A do livro); leitura de tabelas estatísticas.

## Hipóteses do modelo

- MCRLN (Cap. 4): normalidade dos erros garante as distribuições $t$, $\chi^2$ e $F$ das estatísticas de teste.

## Conceitos e equações principais

**Fórmulas**

$$
\hat{\beta}_2 \pm t_{\alpha/2;\,n-2}\operatorname{ep}(\hat{\beta}_2)
$$

$$
t = \frac{\hat{\beta}_2-\beta_2^{*}}{\operatorname{ep}(\hat{\beta}_2)} \sim t_{n-2}
$$

$$
\chi^2 = \frac{(n-2)\hat{\sigma}^2}{\sigma^2}\sim\chi^2_{n-2}, \quad F = \frac{\text{SQE}/1}{\text{SQR}/(n-2)}
$$


**Ideias**

- IC e teste de significância são equivalentes.
- Não rejeitar $\neq$ aceitar.
- Valor $p$: nível exato de significância.
- Significância estatística $\neq$ relevância econômica.
- Previsão individual é mais incerta que a da média; ambas pioram longe de $\bar{X}$.
- Verifique a normalidade (JB).

## Estrutura da aula (slides)

1. Intervalos de confiança (5.2–5.4)
2. Teste de hipóteses (5.5–5.7)
3. Aspectos práticos e valor $p$ (5.8)
4. Regressão e ANOVA (5.9)
5. Previsão (5.10)
6. Apresentação e avaliação (5.11–5.12)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap05_aula.pdf](slides/cap05_aula.pdf) |
| Fonte LaTeX | [cap05_aula.tex](slides/cap05_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap05/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap05/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap05/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [intervalos-testes](../../../laboratorios/modulos/intervalos-testes/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seções 5.3 e 5.7: ICs e testes $t$ (Tabela 5.1).
- Seção 5.8: valor $p$, escolha de $\alpha$, significância $\times$ relevância.
- Seções 5.9 e 5.10: ANOVA e previsão.
- Seção 5.12: Jarque-Bera.

**Exercícios sugeridos**

- Questões conceituais do início da lista do Cap. 5 (verdadeiro/falso sobre ICs e testes).
- Refaça os Exemplos 3.1 e 3.2 (Cap. 3) com ICs, testes $t$, $F$ e JB.
- Com dados do Brasil, teste $H_0$: PMgC $=1$ na função consumo.

**Próxima aula**

- Cap. 6: regressão pela origem, escalas, variáveis padronizadas e formas funcionais (log-log, semilog, recíproco).

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 5.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
