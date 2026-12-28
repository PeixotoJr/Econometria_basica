# Exemplos por capítulo

Cada pasta `capNN/` tem `exemplo.py` (fonte única), `exemplo.ipynb` e `README.md`, os dois últimos gerados por `scripts/gerar_exemplos.py`. Executar:

```bash
python python/capitulos/cap03/exemplo.py
```

| Cap. | Exemplo | Bases de dados |
|---|---|---|
| 01 | [Correlação × regressão: horas de estudo e nota](cap01/README.md) · [notebook](cap01/exemplo.ipynb) | `horas_nota` |
| 02 | [Função de regressão populacional e amostral](cap02/README.md) · [notebook](cap02/exemplo.ipynb) | `tabela_2_1_renda_consumo`, `tabela_2_4_amostra` |
| 03 | [MQO: salário e escolaridade](cap03/README.md) · [notebook](cap03/exemplo.ipynb) | `tabela_3_2_salario_educacao` |
| 04 | [Normalidade, máxima verossimilhança e distribuição amostral](cap04/README.md) · [notebook](cap04/exemplo.ipynb) | `tabela_3_2_salario_educacao` |
| 05 | [Intervalos de confiança, testes, ANOVA e previsão](cap05/README.md) · [notebook](cap05/exemplo.ipynb) | `tabela_3_2_salario_educacao` |
| 06 | [Regressão pela origem, escalas e formas funcionais](cap06/README.md) · [notebook](cap06/exemplo.ipynb) | `capm_retornos`, `demanda_preco`, `engel_alimentacao`, `phillips`, `receita_empresa`, `tabela_3_2_salario_educacao` |
| 07 | [Regressão múltipla: salário, escolaridade e experiência](cap07/README.md) · [notebook](cap07/exemplo.ipynb) | `cobb_douglas`, `custo_producao`, `salario_educ_exper` |
| 08 | [Inferência na regressão múltipla](cap08/README.md) · [notebook](cap08/exemplo.ipynb) | `cobb_douglas`, `poupanca_renda`, `salario_educ_exper` |
| 09 | [Variáveis binárias: ANOVA, ANCOVA, interação, sazonalidade e segmentos](cap09/README.md) · [notebook](cap09/exemplo.ipynb) | `comissao_vendas`, `salario_genero`, `salario_regiao`, `vendas_trimestrais` |
| 10 | [Multicolinearidade: consumo, renda e riqueza](cap10/README.md) · [notebook](cap10/exemplo.ipynb) | `tabela_10_5_consumo_renda_riqueza` |
| 11 | [Heterocedasticidade: P&D e vendas](cap11/README.md) · [notebook](cap11/exemplo.ipynb) | `pd_vendas` |
| 12 | [Autocorrelação: erros AR(1)](cap12/README.md) · [notebook](cap12/exemplo.ipynb) | `serie_ar1` |
| 13 | [Especificação e diagnóstico](cap13/README.md) · [notebook](cap13/exemplo.ipynb) | `consumo_renda_serie`, `custo_producao`, `salario_educ_exper`, `tabela_3_2_salario_educacao` |
| 14 | [Mínimos quadrados não lineares: crescimento exponencial](cap14/README.md) · [notebook](cap14/exemplo.ipynb) | `crescimento_app` |
| 15 | [Resposta qualitativa: MPL, logit, probit e Poisson](cap15/README.md) · [notebook](cap15/exemplo.ipynb) | `aprovacao_selecao` |
| 16 | [Dados em painel: empilhado, efeitos fixos e efeitos aleatórios](cap16/README.md) · [notebook](cap16/exemplo.ipynb) | `painel_firmas`, `painel_simulado` |
| 17 | [Modelos dinâmicos: Koyck, variáveis instrumentais e Granger](cap17/README.md) · [notebook](cap17/exemplo.ipynb) | `granger_xy`, `vendas_propaganda` |
| 18 | [Viés de simultaneidade no modelo keynesiano](cap18/README.md) · [notebook](cap18/exemplo.ipynb) | simulação no próprio script |
| 19 | [Identificação e teste de simultaneidade de Hausman](cap19/README.md) · [notebook](cap19/exemplo.ipynb) | `oferta_demanda` |
| 20 | [Métodos de equações simultâneas: MQI e MQ2E](cap20/README.md) · [notebook](cap20/exemplo.ipynb) | `oferta_demanda`, `oferta_demanda_riqueza` |
| 21 | [Raiz unitária, regressão espúria e cointegração](cap21/README.md) · [notebook](cap21/exemplo.ipynb) | `series_raiz_unitaria` |
| 22 | [Previsão: Box-Jenkins, VAR e ARCH](cap22/README.md) · [notebook](cap22/exemplo.ipynb) | `retornos_arch`, `serie_ar2`, `var_bivariado` |

O pacote auxiliar está em [`../econometria/`](../econometria/__init__.py).
