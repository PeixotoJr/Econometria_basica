# ECO-CH01 — Correlação × regressão: horas de estudo e nota

**Problema econômico.** Quanto a nota de uma prova aumenta, em média, com mais
horas de estudo? E a correlação entre as duas variáveis responde a essa pergunta?

**Modelo.** Correlação amostral $r=\sum x_iy_i/\sqrt{\sum x_i^2\sum y_i^2}$ e as duas
regressões simples: $Y$ sobre $X$ (inclinação $b_{YX}=\sum x_iy_i/\sum x_i^2$) e
$X$ sobre $Y$ ($b_{XY}=\sum x_iy_i/\sum y_i^2$), com $b_{YX}\,b_{XY}=r^2$
(Gujarati, Seções 1.4 e 1.5).

**Hipóteses.** Apenas descritivo: não há inferência neste capítulo.

**Dados.** `dados/didaticos/horas_nota.csv` (didática, 5 observações).

**Limitações.** A correlação é simétrica e não indica direção causal; a regressão
escolhe $Y$ por um argumento teórico. Associação forte não prova causalidade
(motivação, por exemplo, afeta horas e nota ao mesmo tempo).

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap01/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Somas de desvios ==
média de X (horas): 6,0
média de Y (nota): 6,6
soma x*y: 26,0
soma x²: 40,0
soma y²: 17,2

== Correlação e regressões ==
r: 0,991
b_YX (nota sobre horas): 0,65
b_XY (horas sobre nota): 1,51
b_YX * b_XY = r²: 0,983

== Interpretação ==
Cada hora de estudo a mais está associada a 0,65 ponto a mais na
nota, em média. O r é o mesmo nos dois sentidos, mas as inclinações não:
1/b_XY = 0,66 ≠ b_YX = 0,65.
```

## Relação com a aula

- Capítulo: [ECO-CH01 — A natureza da análise de regressão](../../../aulas/parte-1-equacao-unica/cap01-natureza-regressao/README.md)
- Slides: [cap01_aula.pdf](../../../aulas/parte-1-equacao-unica/cap01-natureza-regressao/slides/cap01_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 1.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
