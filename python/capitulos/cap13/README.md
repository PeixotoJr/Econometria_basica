# ECO-CH13 — Especificação e diagnóstico

**Problema econômico.** A função custo é linear ou cúbica? O consumo responde à renda
corrente ou ao consumo passado? Erros de medida na renda distorcem a estimativa?

**Modelo.** Teste RESET de Ramsey; multiplicador de Lagrange ($nR^2$); critérios
$\ln\text{CIA}=2k/n+\ln(\text{SQR}/n)$ e $\ln\text{CIS}=(k/n)\ln n+\ln(\text{SQR}/n)$;
viés de atenuação por erro de medida em $X$; teste $J$ de Davidson-MacKinnon para
modelos não aninhados; alavancagem e distância de Cook (Gujarati, Seções 13.1 a 13.10).

**Hipóteses.** As do MCRL, agora sob suspeita de má especificação.

**Dados.** Didáticos: `custo_producao`, `salario_educ_exper`, `consumo_renda_serie`
(semente 7); Tabela 3.2 do livro com um ponto atípico acrescentado; Monte Carlo de
erro de medida com semente 13.

**Limitações.** Um teste que não rejeita não prova que a especificação está correta;
critérios de informação só desempatam modelos plausíveis pela teoria.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap13/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Função custo: linear × cúbica ==
linear: C = 218,46 + 20,04 Q; d = 0,723
RESET: F = 636,72 (crítico 5,14); ML: nR² = 9,95
ln CIA: linear 6,827, cúbica 1,865

== Viés de variável omitida (Cap. 7) ==
previsto 1,693 = estimado 1,693

== Erro de medida (3000 amostras) ==
erro em X: média de b = 0,398 (teórico 0,40); erro em Y: 0,798

== Teste J e observação influente ==
t(fB) no modelo A = 1,32; t(fA) no modelo B = 7,74
ponto atípico: alavancagem 0,650, Cook 9,71

== Interpretação ==
O RESET rejeita a função linear: a forma funcional cúbica é necessária.
Erro de medida em X atenua o coeficiente em direção a zero; em Y, não.
```

## Relação com a aula

- Capítulo: [ECO-CH13 — Modelagem econométrica: especificação de modelo e testes de diagnóstico](../../../aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/README.md)
- Slides: [cap13_aula.pdf](../../../aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/slides/cap13_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 13.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
