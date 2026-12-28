"""Funções auxiliares da disciplina Econometria (UNIFOR).

Módulos
-------
dados
    Localização e carregamento das bases de ``dados/``.
estimacao
    Estimadores de MQO da regressão simples pelas fórmulas do livro.
diagnostico
    Testes de resíduos e medidas de multicolinearidade (FIV, Durbin-Watson,
    Breusch-Pagan, White, Jarque-Bera).
graficos
    Gráficos padronizados para as aulas.
relatorio
    Formatação de números com vírgula decimal para os relatórios.
"""

from econometria import dados, diagnostico, estimacao, graficos, relatorio

__all__ = ["dados", "diagnostico", "estimacao", "graficos", "relatorio", "__version__"]
__version__ = "0.1.0"
