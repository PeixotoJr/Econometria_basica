# Tabelas do livro

As tabelas de dados de GUJARATI e PORTER, *Econometria básica*, 5. ed. (AMGH, 2011), são material protegido por direitos autorais. **Não as distribuímos neste repositório.** O `.gitignore` impede que arquivos `.csv`, `.xls` e `.xlsx` desta pasta sejam versionados.

## Como usar uma tabela do livro

1. Obtenha os dados por um meio legítimo: o material de apoio da editora para quem possui o livro, a biblioteca da UNIFOR ou a digitação a partir do exemplar.
2. Salve o arquivo nesta pasta como CSV em UTF-8, com o nome indicado no exemplo do capítulo (por exemplo, `tabela_3_2.csv`).
3. Carregue com:

```python
from econometria import dados
df = dados.carregar("tabela_3_2", colecao="livro")
```

Se o arquivo não existir, a função informa que ele precisa ser obtido pelo aluno.

## Tabelas referenciadas nos exemplos

A lista com tabela, página e colunas esperadas será preenchida na Fase 2, à medida que os exemplos dos capítulos forem migrados.
