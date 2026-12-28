# Tabelas do livro

Esta pasta contém **apenas** as tabelas de GUJARATI e PORTER, *Econometria básica*, 5. ed. (Porto Alegre: AMGH, 2011), usadas nos exemplos das aulas:

| Arquivo | Tabela do livro | Usada em |
|---|---|---|
| `tabela_2_1_renda_consumo.csv` | Tabela 2.1 | ECO-CH02 |
| `tabela_2_4_amostra.csv` | Tabela 2.4 | ECO-CH02 |
| `tabela_3_2_salario_educacao.csv` | Tabela 3.2 | ECO-CH03 a ECO-CH06, ECO-CH13 |
| `tabela_10_5_consumo_renda_riqueza.csv` | Tabela 10.5 | ECO-CH10 |

## Direitos

- As tabelas foram incluídas **com citação da fonte**, por decisão do professor responsável, para que os exemplos e os testes de reprodutibilidade rodem sem passos manuais.
- Elas **não** estão cobertas pelas licenças MIT ou CC BY-NC-SA deste repositório: permanecem sob os direitos da editora.
- Se a editora ou a UNIFOR solicitarem a remoção, apague os arquivos desta pasta e acrescente-os ao `.gitignore`. Os exemplos passarão a exigir que o aluno salve o CSV aqui, com o mesmo nome, a partir do livro.
- Não acrescente outras tabelas, PDFs ou digitalizações do livro sem a mesma decisão registrada no `CHANGELOG.md`.

## Uso

```python
from econometria import dados
df = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
```

O dicionário de cada tabela está em [../README.md](../README.md#bases-disponíveis).
