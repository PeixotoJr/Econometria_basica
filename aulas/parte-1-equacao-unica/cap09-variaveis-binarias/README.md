# ECO-CH09 — Capítulo 9: Modelos de regressão com variáveis binárias (dummies)

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 9.1 a 9.12 · Duração prevista: 2 horas

> **Pergunta-guia.** Mulheres recebem menos que homens com a **mesma** escolaridade? As vendas têm padrão sazonal? A relação poupança-renda mudou após uma recessão?

## Ementa

Natureza das dummies e modelos ANOVA; Modelos ANCOVA; Dummies como alternativa ao Chow; Efeitos de interação; Sazonalidade; Regressão segmentada e painel; Aspectos técnicos (semilog) e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Codificar** variáveis qualitativas como dummies, evitando a armadilha da dummy.
2. **Interpretar** interceptos diferenciais e coeficientes angulares diferenciais.
3. **Testar** diferenças entre grupos e mudanças estruturais com dummies.
4. **Modelar** sazonalidade e regressões segmentadas.
5. **Calcular** o efeito percentual de uma dummy em modelos semilog.

## Pré-requisitos

Cap. 7 (regressão múltipla) e Cap. 8 (testes $t$ e $F$, teste de Chow); modelo log-lin (Cap. 6).

## Hipóteses do modelo

- Dummies 0/1 para atributos qualitativos; com $m$ categorias e intercepto, usar $m-1$ dummies (evitar a armadilha das dummies).

## Conceitos e equações principais

**Conceitos**

- Dummy: 0/1; $m$ categorias $\Rightarrow$ $m-1$ dummies (com intercepto).
- Coeficiente da dummy: diferença em relação à referência.
- ANOVA: só dummies; ANCOVA: dummies + quantitativas.
- $D\times X$: inclinações diferentes por grupo.

**Aplicações**

- Alternativa ao Chow: identifica o que mudou.
- Sazonalidade e dessazonalização.
- Regressão segmentada com limiar.
- Painel: um intercepto por unidade.
- Semilog: efeito $=100(e^{\beta}-1)%$.

## Estrutura da aula (slides)

1. Dummies e modelos ANOVA (9.1–9.3)
2. Modelos ANCOVA (9.4)
3. Alternativa ao teste de Chow (9.5)
4. Efeitos de interação (9.6)
5. Análise sazonal (9.7)
6. Regressão segmentada e painel (9.8–9.9)
7. Aspectos técnicos (9.10–9.12)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap09_aula.pdf](slides/cap09_aula.pdf) |
| Fonte LaTeX | [cap09_aula.tex](slides/cap09_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap09/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap09/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap09/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [variaveis-binarias](../../../laboratorios/modulos/variaveis-binarias/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 9.2 e Exemplo 9.1: ANOVA e salário de professores.
- Seções 9.4 a 9.6: ANCOVA, Exemplo 9.4 e interações.
- Seção 9.7: dummies sazonais.
- Seção 9.10: interpretação em modelos semilog.

**Atividade com dados**

- Com a PNAD Contínua, estime $\ln(\text{rendimento})$ em anos de estudo, sexo, cor/raça e região. Inclua a interação sexo $\times$ estudo e interprete os efeitos percentuais.

**Próxima aula**

- Cap. 10: multicolinearidade, quando os regressores estão correlacionados.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 9.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
