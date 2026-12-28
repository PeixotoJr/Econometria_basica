# Perguntas frequentes

**Preciso saber programar para cursar a disciplina?**
Não no início. Os exemplos em Python são acompanhados de explicação linha a linha, e o cálculo à mão continua sendo cobrado. A partir do Cap. 3 você deve conseguir executar e adaptar os notebooks.

**Qual versão do Python devo usar?**
Python 3.11 ou superior. Instale as dependências com `pip install -r requirements.txt`; as versões estão fixadas para que todos obtenham os mesmos números.

**Posso usar o Google Colab?**
Sim. Use os links "Abrir no Colab" das páginas dos capítulos. Fora do repositório (como no Colab), a primeira célula baixa uma cópia de <https://github.com/PeixotoJr/Econometria_basica> para achar o pacote `econometria` e os dados; nos Caps. 16, 17 e 20 ela também instala o `linearmodels`. O Binder já abre com o repositório e o `requirements.txt`.

**Posso usar as tabelas do livro que estão em `dados/livro/`?**
Sim, para estudar. Só as quatro tabelas usadas nas aulas foram incluídas, com citação; elas continuam sob os direitos da editora e não estão cobertas pelas licenças do repositório. Veja [dados/livro/README.md](../dados/livro/README.md).

**Os números do meu código não batem com os dos slides. E agora?**
Confira, nesta ordem: (1) versões das bibliotecas (`pip freeze` comparado a `requirements.txt`); (2) semente aleatória; (3) a base de dados (número de linhas e período). Se o problema persistir, abra uma *issue* do tipo "Erro conceitual ou de cálculo".

**Encontrei um erro em um slide. Como aviso?**
Abra uma *issue* com o modelo "Erro conceitual ou de cálculo", indicando capítulo, número do slide, o que está escrito e o que deveria estar, com a justificativa (seção do livro ou saída do código).

**Posso usar inteligência artificial nos trabalhos?**
Como apoio ao estudo, sim, com declaração e verificação. As regras estão no [Código de Conduta](../CODE_OF_CONDUCT.md#32-uso-de-inteligência-artificial).

**Onde estão os gabaritos?**
Os dos exercícios estão em `exercicios/gabaritos/`. Os gabaritos de avaliações em andamento não são publicados.
