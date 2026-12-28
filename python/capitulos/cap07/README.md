# ECO-CH07 — Regressão múltipla: salário, escolaridade e experiência

**Problema econômico.** Qual o efeito de um ano a mais de estudo sobre o salário,
**mantida a experiência constante**? E por que esse efeito difere da regressão simples?

**Modelo.** $Y_i=\beta_1+\beta_2X_{2i}+\beta_3X_{3i}+u_i$. Coeficientes parciais;
$R^2$ e $\bar R^2$; teorema de Frisch-Waugh; correlações parciais; Cobb-Douglas
$\ln Y=\beta_1+\beta_2\ln L+\beta_3\ln K$; custo cúbico (Gujarati, Seções 7.1 a 7.11).

**Hipóteses.** MCRL com ausência de colinearidade exata entre os regressores.

**Dados.** Didáticos: `salario_educ_exper` (12 trabalhadores), `cobb_douglas` e
`custo_producao` (simulados, semente 7).

**Limitações.** "Mantido constante" é estatístico, não experimental; variáveis
omitidas continuam podendo viesar os coeficientes (Cap. 13).

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap07/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Regressão múltipla (n = 12) ==
Sal = -11,37 + 1,979 Educ + 0,767 Exper
ep:  (1,105)   (0,057)        (0,054)
R² = 0,9927; R² ajustado = 0,9911

== Regressão simples e Frisch-Waugh ==
só educação: 1,693 (ep 0,244); R² ajustado = 0,810
r23 = -0,35; b32 = -0,373; FWL = 1,9793

== Cobb-Douglas e custo cúbico ==
ln Y = 1,480 + 0,527 ln L + 0,474 ln K; soma = 1,001
custo: 195,34 + 62,43Q -12,753Q² + 0,9287Q³; custo marginal mínimo em Q = 4,58

== Interpretação ==
Com a experiência fixa, um ano de estudo vale R$ 1,98/h a mais, em média.
Na regressão simples o efeito cai para 1,69: quem estuda mais tem menos experiência (r23 < 0).
A soma das elasticidades (1,001) indica retornos ~constantes.
```

## Relação com a aula

- Capítulo: [ECO-CH07 — Análise de regressão múltipla: o problema da estimação](../../../aulas/parte-1-equacao-unica/cap07-multipla-estimacao/README.md)
- Slides: [cap07_aula.pdf](../../../aulas/parte-1-equacao-unica/cap07-multipla-estimacao/slides/cap07_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 7.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
