# Automação (GitHub Actions)

Quatro workflows em [`.github/workflows/`](../.github/workflows/) validam o repositório a cada *push* na branch `main` e a cada *pull request*; todos também podem ser disparados manualmente (*Actions → Run workflow*). Todos usam `ubuntu-24.04`, o mesmo sistema (e o mesmo TeX Live 2023) em que os PDFs e os testes do repositório foram gerados.

| Workflow | Arquivo | Quando roda | O que verifica | Artefatos |
|---|---|---|---|---|
| Validação Python | [`test-python.yml`](../.github/workflows/test-python.yml) | *push* em `main`, *pull request* | instala `requirements.txt` (Python 3.11) e `poppler-utils`; `ruff`; geradores em modo `--check`; estrutura e links; executa os 22 scripts; `pytest` (unitários e 593 números dos slides); executa os 22 notebooks (`pytest -m lento`) | `relatorios-pytest` (JUnit XML, 14 dias) |
| Compilação Beamer | [`build-beamer.yml`](../.github/workflows/build-beamer.yml) | alterações em `aulas/**/*.tex`, `slides/**` ou no compilador | compila as 22 aulas e os 2 decks (`pdflatex → biber → pdflatex ×2`); falha com erro de LaTeX ou `Overfull \vbox` acima de 1 pt; `Overfull \hbox` acima de 1 pt vira aviso | `slides-pdf` (PDFs e `.log`, 30 dias) |
| Validação dos laboratórios | [`test-laboratorios.yml`](../.github/workflows/test-laboratorios.yml) | *push* em `main`, *pull request* | arquivos essenciais e páginas geradas; KaTeX local igual ao do `package-lock.json`; valores de referência (statsmodels, SciPy, linearmodels) atualizados; ESLint; `econ.js` contra as referências; os 17 laboratórios no Chrome sem interface | `capturas-laboratorios` (PNG, 14 dias) |
| Publicação do portal | [`deploy-pages.yml`](../.github/workflows/deploy-pages.yml) | *push* em `main` | estrutura; gera `_site/` com links para Colab e Binder do próprio repositório; valida links, âncoras e acessibilidade básica; testa os laboratórios dentro do portal; publica no GitHub Pages | site publicado |

Os erros aparecem como anotações no *pull request* (ruff e compilação Beamer apontam o arquivo) e a compilação grava uma tabela-resumo na página da execução.

## Configuração única no GitHub

1. **Pages:** *Settings → Pages → Build and deployment → Source: GitHub Actions*. Sem isso, o passo `configure-pages` do workflow de publicação falha com a mensagem "Get Pages site failed".
2. **Proteção da `main` (recomendado):** *Settings → Branches* → exigir os *status checks* "Python 3.11", "JavaScript e interface" e "pdflatex + biber" antes do *merge*.
3. `repositorio_github` e `url_portal` em [`scripts/config.json`](../scripts/config.json) definem os selos do README e os links do Colab e do Binder (rode `python scripts/gerar_readmes.py` depois de alterá-los). Valores atuais: `PeixotoJr/Econometria_basica` e <https://peixotojr.github.io/Econometria_basica/>.

O [Dependabot](../.github/dependabot.yml) abre um *pull request* mensal quando sai uma nova versão de alguma ação. As bibliotecas Python e npm ficam fixas de propósito.

## Rodar as mesmas verificações localmente

```bash
./scripts/validar-projeto.sh               # equivalente aos workflows 1, 3 e à validação do 4
pytest -m lento                            # notebooks (parte do workflow 1)
python scripts/compilar_beamer.py          # workflow 2 (requer TeX Live e biber)
```

Pacotes do TeX Live usados pelo workflow 2 (Ubuntu/Debian): `texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-pictures texlive-fonts-recommended texlive-lang-portuguese texlive-bibtex-extra texlive-science biber`.

### Teste dos workflows antes da publicação

Antes de existir o repositório no GitHub, os quatro workflows foram verificados assim:

- [`actionlint`](https://github.com/rhysd/actionlint) 1.7.12 (com `shellcheck`): sem problemas;
- execução com [`act`](https://github.com/nektos/act) 0.2.99 em modo *self-hosted* numa máquina Ubuntu 24.04 (o mesmo sistema do *runner*), a partir de um clone limpo. O servidor de artefatos do `act` não aceita o protocolo do `upload-artifact@v7`, por isso, só nesse teste, a ação foi trocada pela `v4`, que tem as mesmas entradas:
  - **Validação Python:** todos os passos (654 testes, 22 scripts e 22 notebooks), artefato enviado;
  - **Compilação Beamer:** 24/24 documentos, PDFs enviados como artefato;
  - **Validação dos laboratórios:** todos os passos, 17/17 laboratórios no Chrome;
  - **Publicação do portal:** geração, validação de links (50 páginas, 0 problema) e teste dos laboratórios passaram. `configure-pages`, `upload-pages-artifact` e `deploy-pages` dependem da API do GitHub e só podem ser verificados no próprio GitHub (Fase 5).

### Primeira execução no GitHub (28/12/2026)

A publicação mostrou duas diferenças entre a máquina de teste e o *runner*, que o `act` em modo *self-hosted* não podia revelar:

- o *runner* não tem `pdftotext`, usado por `gerar_exercicios.py --check`: o workflow Python passou a instalar `poppler-utils`;
- o BLAS do *runner* altera os últimos dígitos de alguns valores de referência: `gerar_referencias.py --check` passou a comparar os números com tolerância relativa de 10⁻⁸ em vez de comparar o texto;
- a saída esperada dos exemplos mudava conforme o processador do *runner* em valores exatamente no meio do arredondamento (por exemplo, 7,675 calculado como 7,674999… ou 7,675000…) e numa diferença da ordem do epsilon da máquina (Cap. 3). `econometria.relatorio.num` passou a descartar esse ruído (12 algarismos significativos) e a arredondar "metade para cima", a convenção dos slides; o Cap. 3 informa só se as fórmulas coincidem. `gerar_exemplos.py --check` agora mostra a diferença encontrada.

A Compilação Beamer (24/24) e a Publicação do portal foram aprovadas já na primeira execução. O resultado atual de cada workflow está nos selos do [README](../README.md) e em [Actions](https://github.com/PeixotoJr/Econometria_basica/actions).
