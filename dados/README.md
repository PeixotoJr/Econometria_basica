# Dados

| Coleção | Pasta | Conteúdo | Versionado |
|---|---|---|---|
| Didáticos | `didaticos/` | Bases criadas ou simuladas para o curso | sim |
| Públicos | `publicos/` | Dados de IBGE, IPEA, BCB, IPECE etc., com fonte, data de coleta e licença | sim |
| Livro | `livro/` | Tabelas do Gujarati obtidas legalmente pelo aluno | **não** (ver [livro/README.md](livro/README.md)) |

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

Nenhuma ainda. As bases didáticas usadas nos slides serão extraídas na **Fase 2**.
