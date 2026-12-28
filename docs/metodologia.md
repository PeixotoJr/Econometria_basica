# Metodologia

## 1. Sequência pedagógica de cada aula

Toda aula segue a mesma progressão:

1. **Problema econômico.** Uma pergunta concreta (quanto vale um ano de estudo? a variância dos gastos em P&D cresce com o tamanho da firma?).
2. **Intuição.** Gráfico ou exemplo numérico pequeno, antes da formalização.
3. **Conceito econométrico.** Definições e hipóteses, com a seção correspondente do livro.
4. **Modelo matemático.** Equações com a notação do Gujarati ([notacao.md](notacao.md)).
5. **Estimação.** À mão (exemplos pequenos) e em Python (statsmodels).
6. **Interpretação.** Estatística (sinal, magnitude, significância) e econômica (relevância, unidade, *ceteris paribus*).
7. **Aplicação.** Exercício resolvido, laboratório e atividade com dados.

## 2. Formato da aula (2 horas)

| Bloco | Tempo aproximado | Atividade |
|---|---|---|
| Abertura | 10 min | Pergunta-guia, objetivos, pré-requisitos |
| Teoria | 50 min | Conceitos, modelo, propriedades |
| Exercícios resolvidos | 30 min | Enunciado projetado primeiro; resolução no slide seguinte |
| Python / laboratório | 20 min | Execução do exemplo do capítulo |
| Síntese | 10 min | Pontos-chave e roteiro de estudo |

Nos slides, cada exercício resolvido ocupa dois quadros: o primeiro só com o enunciado, para a turma tentar; o segundo com enunciado e resolução.

## 3. Papel de cada componente

| Componente | Para quê |
|---|---|
| Slides (Beamer) | Conduzir a aula; síntese das seções do livro |
| Notas de aula | Leitura de apoio, com derivações mais completas |
| Python (script e notebook) | Estimar, testar e diagnosticar; reproduzir os números dos slides |
| Laboratórios | Experimentar: mudar parâmetros e ver o efeito (Monte Carlo, viés, cobertura) |
| Exercícios por nível | Compreensão → cálculo e estimação → aplicação com dados |
| Projetos | Estudo empírico completo, do problema ao relatório |

## 4. Princípios

- **Correlação não é causalidade.** Toda interpretação causal exige argumento teórico ou desenho de identificação.
- **Significância estatística não é relevância econômica.** Sempre discutir a magnitude e a unidade do coeficiente.
- **Reprodutibilidade.** Nenhum número é apresentado sem ter sido gerado pelo código do repositório.
- **Python como complemento.** O cálculo à mão de exemplos pequenos continua sendo parte da aprendizagem.

## 5. Níveis dos exercícios

| Nível | Pasta | Exige |
|---|---|---|
| 1 — Compreensão | `exercicios/nivel-01-compreensao/` | Conceitos, interpretação, verdadeiro/falso justificado |
| 2 — Cálculo e estimação | `exercicios/nivel-02-calculo-e-estimacao/` | Contas à mão ou com calculadora; uso direto de fórmulas |
| 3 — Aplicação com dados | `exercicios/nivel-03-aplicacao-com-dados/` | Python, dados reais ou didáticos, relatório curto |
