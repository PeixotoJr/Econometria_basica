# Portal (GitHub Pages)

Interface web da disciplina com 11 áreas: início, plano de ensino, conteúdo programático, aulas (com uma página por capítulo), códigos em Python, bases de dados, laboratórios interativos, exercícios, projetos, avaliações e referências.

Esta pasta guarda só os recursos próprios do portal (`css/portal.css`, `js/portal.js`, `assets/favicon.svg`). As páginas são geradas a partir do conteúdo do repositório — nada é escrito à mão duas vezes:

```bash
python scripts/gerar_site.py      # gera _site/ (não versionado)
python scripts/validar_site.py    # links, âncoras, título, um <h1>, lang, alt
```

Abra `_site/index.html` no navegador para conferir localmente. A cada *push* na `main`, o workflow `deploy-pages.yml` gera, valida e publica o portal em <https://peixotojr.github.io/Econometria_basica/>.

## Fontes de cada página

| Página | Fonte |
|---|---|
| `plano.html` | `docs/plano-de-ensino.md`, `docs/objetivos-aprendizagem.md`, `docs/metodologia.md` |
| `conteudo.html`, `aulas.html` | `aulas/capitulos.json` |
| `capitulos/capNN.html` | `aulas/capitulos.json`, README do exemplo e dos exercícios do capítulo |
| `python.html` | `python/capitulos/` |
| `dados.html` | `dados/README.md` |
| `exercicios.html` | `exercicios/` |
| `projetos.html`, `avaliacoes.html` | README das pastas |
| `referencias.html` | `docs/referencias.md`, `docs/notacao.md`, `docs/faq.md` |

Os links "Abrir no Colab" e "Abrir no Binder" usam o repositório de `scripts/config.json` (ou `--repositorio`). Notas de aula aparecem como "em desenvolvimento".

## Acessibilidade

`lang="pt-BR"`, link "Pular para o conteúdo", um `<h1>` por página, navegação por teclado com foco visível, contraste das cores UNIFOR, `prefers-reduced-motion` respeitado, gráficos com `aria-label` e resultados em região `aria-live`.
