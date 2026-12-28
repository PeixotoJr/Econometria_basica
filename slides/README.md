# Slides

| Pasta | Conteúdo | Origem |
|---|---|---|
| `deck-completo/` | [`econometria_gujarati_caps01a22.tex`](deck-completo/econometria_gujarati_caps01a22.tex) e PDF: 22 capítulos, 2 slides por capítulo (49 páginas) | projeto "Aulas Unifor", migrado sem alterações, exceto a correção do $R^2$ do Cap. 16 (ver CHANGELOG) |
| `deck-sintese/` | [`econometria_gujarati_caps01a22_1slide.tex`](deck-sintese/econometria_gujarati_caps01a22_1slide.tex) e PDF: 1 slide por capítulo (27 páginas) | projeto "Aulas Unifor", sem alterações |
| `libs/` | Template institucional: `unifor_format.cls`, `preamble.tex`, `code_style.tex`, logos e `referencias_econometria.bib` | projeto "Aulas Unifor" |

As **aulas completas** de 2 h (uma por capítulo) ficam em `aulas/<parte>/<capítulo>/slides/capNN_aula.tex` (e `.pdf`). São elas que os testes de reprodutibilidade conferem.

## Compilar

```bash
python scripts/compilar_beamer.py            # todas as aulas e os dois decks
python scripts/compilar_beamer.py cap05      # só a aula do Cap. 5
python scripts/compilar_beamer.py deck       # só os decks
```

O template referencia `libs/...` relativo ao `.tex`. Para não alterá-lo, o script compila cada documento em `build/beamer/<nome>/`, com um link `libs -> slides/libs`, roda `pdflatex → biber → pdflatex → pdflatex`, copia o PDF de volta e falha se houver erro ou `Overfull \vbox` acima de 1 pt. Para compilar à mão (ou no Overleaf), coloque a pasta `libs/` ao lado do `.tex`.

## Observações sobre os decks

- Os números do **deck de síntese** usam bases didáticas diferentes das aulas completas e não têm script correspondente no repositório; por isso não são cobertos pelos testes de reprodutibilidade.
- Os arquivos `aulas_econometria/capitulos/capNN_*.tex` do projeto são uma versão anterior, com 2 slides por capítulo; o de Cap. 1, conferido, usa os dados de renda e consumo do deck de síntese, e não os do deck completo. Eles foram substituídos pelas aulas completas de `aulas/` e não foram copiados para o repositório (continuam no projeto).

> Os logos `UNIFOR_Marca_*` são propriedade da Universidade de Fortaleza e não estão cobertos pelas licenças do repositório.
