# ECO-CH05 — Intervalos de confiança, testes, ANOVA e previsão

**Problema econômico.** O retorno estimado da educação (US\$ 0,72/hora) é
estatisticamente diferente de zero? E de 0,50? Quão precisa é a previsão do salário
médio para quem tem 18 anos de estudo?

**Modelo.** $\hat\beta_2\pm t_{\alpha/2}\operatorname{ep}(\hat\beta_2)$;
$t=(\hat\beta_2-\beta_2^*)/\operatorname{ep}(\hat\beta_2)\sim t_{n-2}$; IC para
$\sigma^2$ com $\chi^2_{n-2}$; $F=\text{SQE}/[\text{SQR}/(n-2)]=t^2$; previsões média
e individual; teste de Jarque-Bera (Gujarati, Seções 5.2 a 5.12).

**Hipóteses.** MCRLN (Cap. 4).

**Dados.** Tabela 3.2 do livro (`dados/livro/tabela_3_2_salario_educacao.csv`).

**Limitações.** "Não rejeitar" não é "aceitar"; significância estatística não
implica relevância econômica; previsões fora da faixa observada de $X$ não são
confiáveis.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap05/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Intervalos de confiança para beta2 ==
t crítico (11 gl, 5%): 2,201
IC 95%: [0,571; 0,877]
IC 99%: [0,508; 0,940]

== Testes t ==
H0: beta2 = 0   -> t = 10,41
H0: beta2 = 0,5 -> t = 3,22, p = 0,008

== sigma² e ANOVA ==
IC 95% para sigma²: [0,442; 2,540]
F = 108,3 = t² ; F crítico = 4,84

== Previsão (IC 95%) ==
X0 = 12: Ŷ0 = 8,67; média [8,10; 9,25]; individual [6,53; 10,82]
X0 = 18: Ŷ0 = 13,02; média [11,94; 14,10]; individual [10,69; 15,35]

== Normalidade ==
Jarque-Bera = 0,83, p = 0,66

== Interpretação ==
Com 95% de confiança, o retorno de um ano de estudo está entre US$ 0,57 e 0,88 por hora.
0,5 está fora do IC: rejeita-se H0: beta2 = 0,5 a 5%.
Os intervalos de previsão alargam-se longe da média de X (12 anos).
```

## Relação com a aula

- Capítulo: [ECO-CH05 — Regressão de duas variáveis: estimativa de intervalo e teste de hipóteses](../../../aulas/parte-1-equacao-unica/cap05-intervalos-testes/README.md)
- Slides: [cap05_aula.pdf](../../../aulas/parte-1-equacao-unica/cap05-intervalos-testes/slides/cap05_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 5.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
