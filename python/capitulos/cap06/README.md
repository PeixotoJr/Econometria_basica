# ECO-CH06 — Regressão pela origem, escalas e formas funcionais

**Problema econômico.** Como medir o risco sistemático de um ativo (CAPM), uma
elasticidade-preço, uma taxa de crescimento, uma curva de Engel e a curva de Phillips?

**Modelos.** Pela origem $Y_i=\beta_2X_i+u_i$; mudança de escala; variáveis
padronizadas; log-log $\ln Q=\beta_1+\beta_2\ln P$; log-lin $\ln Y_t=\beta_1+\beta_2t$;
lin-log $Y=\beta_1+\beta_2\ln X$; recíproco $Y=\beta_1+\beta_2(1/X)$ (Gujarati,
Seções 6.1 a 6.8).

**Hipóteses.** MCRL no modelo transformado (linear nos parâmetros).

**Dados.** Didáticos: `capm_retornos`, `demanda_preco`, `receita_empresa`,
`engel_alimentacao`, `phillips`; e a Tabela 3.2 do livro para a mudança de escala.

**Limitações.** Não compare $r^2$ de modelos com $Y$ e com $\ln Y$; a regressão
pela origem só se justifica com forte razão teórica.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap06/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== CAPM pela origem ==
beta = 1,3173 (ep 0,0297); r² bruto = 0,9954
com intercepto: alfa = 0,1347 (p = 0,069)

== Escalas (salário em centavos) ==
beta2* = 72,41; beta1* = -1,45; t = 10,41 (igual ao original 10,41)
coeficiente padronizado = 0,9528

== Formas funcionais ==
log-log: ln Q = 4,801 -0,703 ln P (ep 0,013); r² = 0,999
linear: Q = 117,0 -15,71 P; elasticidade na média = -0,89
log-lin: crescimento instantâneo 5,67%, composto 5,84%
lin-log (Engel): F = 0,4026 + 0,3934 ln E
recíproco (Phillips): W = -0,8107 + 24,4757 (1/U); r² = 0,9946

== Interpretação ==
Alta de 1% no preço reduz a quantidade em 0,70%: demanda inelástica.
Mudar a escala de Y multiplica os coeficientes, mas não altera t nem r².
```

## Relação com a aula

- Capítulo: [ECO-CH06 — Extensões do modelo de regressão linear de duas variáveis](../../../aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/README.md)
- Slides: [cap06_aula.pdf](../../../aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/slides/cap06_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 6.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
