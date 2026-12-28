# Dados

| Coleção | Pasta | Conteúdo | Versionado |
|---|---|---|---|
| Didáticos | `didaticos/` | Bases criadas ou simuladas para o curso | sim |
| Públicos | `publicos/` | Dados de IBGE, IPEA, BCB, IPECE etc., com fonte, data de coleta e licença | sim |
| Livro | `livro/` | Tabelas do Gujarati usadas nas aulas, com citação | sim, somente as listadas abaixo (ver [livro/README.md](livro/README.md)) |

## Formato

- CSV, codificação UTF-8, separador vírgula, ponto como separador decimal;
- nomes de colunas em minúsculas, sem acentos, em português (`renda`, `consumo`, `salario`, `educ`);
- uma linha de cabeçalho; valores ausentes como campo vazio.

Leitura no código:

```python
from econometria import dados
df = dados.carregar("nome_da_base")              # dados/didaticos/nome_da_base.csv
df = dados.carregar("nome", colecao="publicos")  # dados/publicos/nome.csv
```

## Dicionário de dados

Cada base deve ter uma entrada neste formato:

```markdown
### nome_da_base.csv

- **Coleção:** didática | pública
- **Origem:** script e semente (didática) ou fonte, URL, data de coleta e licença (pública)
- **Unidade e período:** por exemplo, "municípios do Ceará, 2021" ou "trimestral, 1996T1–2024T4"
- **Observações:** n
- **Usada em:** ECO-CHNN

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| ... | ... | ... | ... |
```

## Bases disponíveis

Gerado por `scripts/gerar_bases.py` (não edite esta seção à mão). As bases simuladas são reproduzidas a partir da semente indicada; `python scripts/gerar_bases.py --check` confere se os CSV versionados coincidem com a geração.

<!-- BASES:INICIO -->

### didaticos/horas_nota.csv

- **Coleção:** didática
- **Descrição:** Horas de estudo semanais e nota em uma prova.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 5
- **Usada em:** ECO-CH01

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `horas` | Horas de estudo por semana | horas | inteiro |
| `nota` | Nota na prova | pontos (0-10) | inteiro |

### didaticos/capm_retornos.csv

- **Coleção:** didática
- **Descrição:** Retornos excedentes de um ativo e do mercado.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 10
- **Usada em:** ECO-CH06

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `r_mercado` | Retorno excedente do mercado | % | real |
| `r_ativo` | Retorno excedente do ativo | % | real |

### didaticos/demanda_preco.csv

- **Coleção:** didática
- **Descrição:** Preço e quantidade demandada.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 6
- **Usada em:** ECO-CH06

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `preco` | Preço | R$ | inteiro |
| `quantidade` | Quantidade demandada | unidades | inteiro |

### didaticos/engel_alimentacao.csv

- **Coleção:** didática
- **Descrição:** Gasto total e gasto com alimentação (curva de Engel).
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 10
- **Usada em:** ECO-CH06

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `gasto_total` | Gasto total da família | R$ mil | real |
| `alimentacao` | Gasto com alimentação | R$ mil | real |

### didaticos/phillips.csv

- **Coleção:** didática
- **Descrição:** Desemprego e inflação salarial (curva de Phillips).
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 10
- **Usada em:** ECO-CH06

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `desemprego` | Taxa de desemprego | % | real |
| `infl_salarial` | Inflação salarial | % | real |

### didaticos/receita_empresa.csv

- **Coleção:** didática
- **Descrição:** Receita de uma empresa em 8 períodos.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 8
- **Usada em:** ECO-CH06

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `t` | Período | — | inteiro |
| `receita` | Receita | R$ mil | inteiro |

### didaticos/cobb_douglas.csv

- **Coleção:** didática
- **Descrição:** Produção, trabalho e capital de 10 firmas.
- **Origem:** Simulada: Y = e^1,5 L^0,55 K^0,45 e^u, u ~ N(0; 0,01²), semente 7.
- **Observações:** 10
- **Usada em:** ECO-CH07, ECO-CH08

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `L` | Trabalho | mil horas | inteiro |
| `K` | Capital | R$ mi | inteiro |
| `Y` | Produção | mil un. | real |

### didaticos/custo_producao.csv

- **Coleção:** didática
- **Descrição:** Custo total e quantidade produzida (função de custo).
- **Origem:** Simulada para a aula: custo cúbico com ruído, semente 7 (após a base cobb_douglas).
- **Observações:** 10
- **Usada em:** ECO-CH07, ECO-CH13

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `quantidade` | Quantidade produzida | unidades | inteiro |
| `custo` | Custo total | R$ mil | real |

### didaticos/salario_educ_exper.csv

- **Coleção:** didática
- **Descrição:** Salário, escolaridade e experiência de 12 trabalhadores.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 12
- **Usada em:** ECO-CH07, ECO-CH08, ECO-CH10, ECO-CH13

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `salario` | Salário-hora | R$/hora | real |
| `educ` | Escolaridade | anos | inteiro |
| `exper` | Experiência | anos | inteiro |

### didaticos/poupanca_renda.csv

- **Coleção:** didática
- **Descrição:** Poupança e renda em dois períodos (teste de Chow).
- **Origem:** Criada para a aula (valores fixos, simulados com quebra na propensão a poupar).
- **Observações:** 20
- **Usada em:** ECO-CH08

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `poupanca` | Poupança | R$ bi | real |
| `renda` | Renda | R$ bi | inteiro |
| `periodo2` | 1 se segundo período | 0/1 | inteiro |

### didaticos/comissao_vendas.csv

- **Coleção:** didática
- **Descrição:** Comissão e vendas de 10 vendedores (regressão segmentada).
- **Origem:** Simulada: Y = 1 + 0,5X + 0,6(X-10)·D, D=1 se X>10; erro N(0; 0,3²); semente 9 (após salario_genero).
- **Observações:** 10
- **Usada em:** ECO-CH09

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `comissao` | Comissão | R$ mil | real |
| `vendas` | Vendas | R$ mil | real |

### didaticos/salario_genero.csv

- **Coleção:** didática
- **Descrição:** Log do salário, escolaridade e sexo de 16 trabalhadores.
- **Origem:** Simulada: ln w = 1 + 0,09 educ - 0,20 fem + 0,01 fem·educ + e, e ~ N(0; 0,04²); semente 9.
- **Observações:** 16
- **Usada em:** ECO-CH09

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `lnw` | Log do salário-hora | ln(R$/hora) | real |
| `educ` | Escolaridade | anos | real |
| `fem` | 1 se mulher | 0/1 | inteiro |

### didaticos/salario_regiao.csv

- **Coleção:** didática
- **Descrição:** Salário médio em 12 estabelecimentos de três regiões.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 12
- **Usada em:** ECO-CH09

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `salario` | Salário médio | R$ mil | real |
| `regiao` | Região (NE, SE, S) | categoria | texto |

### didaticos/vendas_trimestrais.csv

- **Coleção:** didática
- **Descrição:** Vendas trimestrais de uma loja em 4 anos.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 16
- **Usada em:** ECO-CH09

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `vendas` | Vendas | R$ mil | inteiro |
| `t` | Tendência (trimestre) | — | inteiro |
| `trim` | Trimestre do ano (1 a 4) | categoria | inteiro |

### didaticos/pd_vendas.csv

- **Coleção:** didática
- **Descrição:** Gastos com P&D e vendas de 50 empresas (heterocedástico).
- **Origem:** Simulada: pd = 0,2 + 0,05·vendas + u, dp(u) = 0,012·vendas; semente 2024.
- **Observações:** 50
- **Usada em:** ECO-CH11

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `vendas` | Vendas | R$ mi | real |
| `pd` | Gasto em P&D | R$ mi | real |

### didaticos/serie_ar1.csv

- **Coleção:** didática
- **Descrição:** Série temporal com erros AR(1).
- **Origem:** Simulada: y = 10 + 1,5x + u, u_t = 0,7u_(t-1) + e_t; semente 12.
- **Observações:** 50
- **Usada em:** ECO-CH12

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `y` | Variável dependente | — | real |
| `x` | Regressor | — | real |

### didaticos/consumo_renda_serie.csv

- **Coleção:** didática
- **Descrição:** Consumo e renda em 40 períodos (teste J).
- **Origem:** Simulada: C_t = 10 + 0,5Y_t + 0,2C_(t-1) + e, e ~ N(0; 1,5²); semente 7.
- **Observações:** 40
- **Usada em:** ECO-CH13

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `consumo` | Consumo | R$ bi | real |
| `renda` | Renda | R$ bi | real |

### didaticos/crescimento_app.csv

- **Coleção:** didática
- **Descrição:** Usuários de um aplicativo nos 7 primeiros meses.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 7
- **Usada em:** ECO-CH14

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `mes` | Mês | 1 a 7 | inteiro |
| `usuarios` | Usuários | mil | real |

### didaticos/aprovacao_selecao.csv

- **Coleção:** didática
- **Descrição:** Aprovação em processo seletivo e nota de 300 candidatos.
- **Origem:** Simulada: P(aprov) = logística(-6 + 0,9·nota); semente 15.
- **Observações:** 300
- **Usada em:** ECO-CH15

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `aprov` | 1 se aprovado | 0/1 | inteiro |
| `nota` | Nota na prova | pontos (0-10) | real |

### didaticos/painel_firmas.csv

- **Coleção:** didática
- **Descrição:** Painel de 3 firmas em 4 anos: investimento e lucro.
- **Origem:** Criada para a aula (valores fixos).
- **Observações:** 12
- **Usada em:** ECO-CH16

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `firma` | Firma | categoria | texto |
| `ano` | Ano | 1 a 4 | inteiro |
| `invest` | Investimento | R$ mi | inteiro |
| `lucro` | Lucro | R$ mi | real |

### didaticos/painel_simulado.csv

- **Coleção:** didática
- **Descrição:** Painel de 50 unidades em 8 períodos (EF × EA).
- **Origem:** Simulada: y = 3 + 0,5x + a_i + e, a_i ~ N(0; 1,3²), x = 5 + 0,3a_i + N(0; 1,5²); semente 16.
- **Observações:** 400
- **Usada em:** ECO-CH16

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `unidade` | Unidade | 1 a 50 | inteiro |
| `periodo` | Período | 1 a 8 | inteiro |
| `y` | Variável dependente | — | real |
| `x` | Regressor | — | real |

### didaticos/granger_xy.csv

- **Coleção:** didática
- **Descrição:** Duas séries em que x precede y (causalidade de Granger).
- **Origem:** Simulada: x AR(1); y_t = 0,4y_(t-1) + 0,3x_(t-1) + 0,2x_(t-2) + e; semente 171.
- **Observações:** 120
- **Usada em:** ECO-CH17

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `y` | Série y | — | real |
| `x` | Série x | — | real |

### didaticos/vendas_propaganda.csv

- **Coleção:** didática
- **Descrição:** Vendas e propaganda em 200 períodos (Koyck).
- **Origem:** Simulada: V_t = 4 + 0,4A_t + 0,6V_(t-1) + u_t - 0,6u_(t-1); semente 17.
- **Observações:** 200
- **Usada em:** ECO-CH17

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `vendas` | Vendas | R$ mil | real |
| `propaganda` | Gasto com propaganda | R$ mil | real |

### didaticos/oferta_demanda.csv

- **Coleção:** didática
- **Descrição:** Preço e quantidade de equilíbrio, renda e custo do insumo.
- **Origem:** Simulada: demanda Q = 100 - 2P + R + u1; oferta Q = 10 + 3P - 4C + u2; semente 19.
- **Observações:** 100
- **Usada em:** ECO-CH19, ECO-CH20

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `Q` | Quantidade | unidades | real |
| `P` | Preço | R$ | real |
| `R` | Renda | R$ mil | real |
| `C` | Custo do insumo | R$ | real |

### didaticos/oferta_demanda_riqueza.csv

- **Coleção:** didática
- **Descrição:** Mercado com demanda deslocada por renda e riqueza (oferta superidentificada).
- **Origem:** Simulada: demanda Q = 100 - 2P + R + 0,2W + u1; oferta Q = 10 + 3P - 4C + u2; semente 20.
- **Observações:** 100
- **Usada em:** ECO-CH20

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `Q` | Quantidade | unidades | real |
| `P` | Preço | R$ | real |
| `R` | Renda | R$ mil | real |
| `W` | Riqueza | R$ mil | real |
| `C` | Custo do insumo | R$ | real |

### didaticos/series_raiz_unitaria.csv

- **Coleção:** didática
- **Descrição:** Passeios aleatórios, série cointegrada e tendências.
- **Origem:** Simulada: pa1, pa2 passeios independentes; y = 2 + 0,8·pa1 + e; TE e DE; semente 21.
- **Observações:** 150
- **Usada em:** ECO-CH21

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `pa1` | Passeio aleatório 1 | — | real |
| `pa2` | Passeio aleatório 2 | — | real |
| `y` | Série cointegrada com pa1 | — | real |
| `te` | Tendência estacionária | — | real |
| `de` | Diferença estacionária | — | real |

### didaticos/retornos_arch.csv

- **Coleção:** didática
- **Descrição:** Retornos com volatilidade ARCH(1).
- **Origem:** Simulada: s²_t = 0,2 + 0,6r²_(t-1); r_t = s_t·e_t; semente 23.
- **Observações:** 500
- **Usada em:** ECO-CH22

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `r` | Retorno | % | real |

### didaticos/serie_ar2.csv

- **Coleção:** didática
- **Descrição:** Série AR(2) com média 100.
- **Origem:** Simulada: y_t = 0,5y_(t-1) + 0,3y_(t-2) + e_t, somada a 100; semente 13.
- **Observações:** 150
- **Usada em:** ECO-CH22

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `y` | Série | — | real |

### didaticos/var_bivariado.csv

- **Coleção:** didática
- **Descrição:** Duas séries geradas por um VAR(1).
- **Origem:** Simulada: VAR(1) com A = [[0,5; 0,2]; [0,1; 0,4]]; semente 22.
- **Observações:** 200
- **Usada em:** ECO-CH22

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `y1` | Série 1 | — | real |
| `y2` | Série 2 | — | real |

### livro/tabela_2_1_renda_consumo.csv

- **Coleção:** tabela do livro
- **Descrição:** População hipotética de 60 famílias: renda e consumo semanais.
- **Origem:** GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Tabela 2.1.
- **Observações:** 60
- **Usada em:** ECO-CH02

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `renda` | Renda familiar semanal X | US$ | inteiro |
| `consumo` | Consumo semanal Y | US$ | inteiro |

### livro/tabela_2_4_amostra.csv

- **Coleção:** tabela do livro
- **Descrição:** Amostra aleatória (uma família por nível de renda) da população da Tabela 2.1.
- **Origem:** GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Tabela 2.4.
- **Observações:** 10
- **Usada em:** ECO-CH02

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `renda` | Renda familiar semanal X | US$ | inteiro |
| `consumo` | Consumo semanal Y | US$ | inteiro |

### livro/tabela_3_2_salario_educacao.csv

- **Coleção:** tabela do livro
- **Descrição:** Salário-hora médio por anos de escolaridade.
- **Origem:** GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Tabela 3.2.
- **Observações:** 13
- **Usada em:** ECO-CH03, ECO-CH04, ECO-CH05, ECO-CH06, ECO-CH13

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `educ` | Anos de escolaridade | anos | inteiro |
| `salario` | Salário-hora médio | US$/hora | real |

### livro/tabela_10_5_consumo_renda_riqueza.csv

- **Coleção:** tabela do livro
- **Descrição:** Dados hipotéticos de consumo, renda e riqueza (multicolinearidade).
- **Origem:** GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Tabela 10.5.
- **Observações:** 10
- **Usada em:** ECO-CH10

| Variável | Descrição | Unidade | Tipo |
|---|---|---|---|
| `consumo` | Gasto de consumo Y | US$ | inteiro |
| `renda` | Renda X2 | US$ | inteiro |
| `riqueza` | Riqueza X3 | US$ | inteiro |

<!-- BASES:FIM -->
