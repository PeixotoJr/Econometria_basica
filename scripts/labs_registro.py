"""Registro dos 17 laboratórios: textos, equações, gráficos e ligações.

Fonte única para gerar ``laboratorios/modulos/<slug>/index.html``, o índice dos
laboratórios e as páginas do portal. A lógica de cada laboratório fica no
``lab.js`` do módulo.
"""

LABS = [
    {
        "slug": "mqo-ajuste",
        "titulo": "Ajuste por MQO: arraste os pontos",
        "capitulos": [2, 3],
        "secoes": "2.6, 3.1 a 3.5",
        "resumo": "Mova os pontos e veja a reta de MQO, os resíduos, a SQR e o r² mudarem.",
        "conceito": "<p>O MQO escolhe a reta que minimiza a soma dos quadrados dos resíduos "
        "(SQR). Arraste qualquer ponto com o mouse ou o dedo. Com <strong>Passo</strong>, os "
        "pontos da Tabela 3.2 entram um a um e as estimativas são recalculadas. Compare com a "
        "reta manual definida pelos controles: a SQR dela nunca é menor que a do MQO.</p>",
        "equacoes": [
            r"\hat\beta_2=\frac{\sum x_iy_i}{\sum x_i^2},\qquad "
            r"\hat\beta_1=\bar Y-\hat\beta_2\bar X",
            r"r^2=1-\frac{\text{SQR}}{\text{SQT}},\qquad \text{SQR}=\sum\hat u_i^2",
        ],
        "graficos": [
            [
                "g1",
                "Dispersão com a reta de MQO (vermelha), a reta manual (tracejada) "
                "e os resíduos (segmentos).",
            ]
        ],
        "dados": ["tabela_3_2_salario_educacao"],
        "observar": "<ul><li>A reta de MQO passa sempre por $(\\bar X,\\bar Y)$.</li><li>Um ponto "
        "distante da média de $X$ (alavanca) muda muito a inclinação.</li><li>Os resíduos somam "
        "zero.</li></ul>",
    },
    {
        "slug": "distribuicao-amostral",
        "titulo": "Distribuição amostral de β̂₂ (Monte Carlo)",
        "capitulos": [4, 5],
        "secoes": "3.3, 4.2 a 4.3",
        "resumo": "Sorteie milhares de amostras e veja o histograma de β̂₂ se aproximar da normal.",
        "conceito": "<p>Cada passo sorteia uma nova amostra de $Y_i=\\beta_1+\\beta_2X_i+u_i$ com os "
        "mesmos $X$ e estima $\\hat\\beta_2$. O histograma mostra a distribuição amostral; a "
        "curva é a normal teórica do MCRLN. Troque a distribuição do erro para ver o papel da "
        "hipótese de normalidade e do tamanho da amostra (teorema central do limite).</p>",
        "equacoes": [r"\hat\beta_2\sim N\!\left(\beta_2,\ \frac{\sigma^2}{\sum x_i^2}\right)"],
        "graficos": [["g1", "Histograma das estimativas de β̂₂ e densidade normal teórica."]],
        "dados": [],
        "observar": "<ul><li>A média das estimativas fica perto de $\\beta_2$: não viés.</li><li>O "
        "desvio padrão cai com $n$ e com a dispersão de $X$.</li><li>Com erros assimétricos e $n$ "
        "pequeno, a forma se afasta da normal.</li></ul>",
    },
    {
        "slug": "intervalos-testes",
        "titulo": "Intervalos de confiança e testes de hipóteses",
        "capitulos": [5],
        "secoes": "5.2 a 5.8",
        "resumo": "Cobertura de ICs em amostras repetidas, regiões de rejeição, erros tipo I e II.",
        "conceito": "<p>Cada passo gera uma amostra, calcula o IC de $(1-\\alpha)$ para "
        "$\\beta_2$ e o teste $t$ de $H_0:\\beta_2=\\beta_2^*$. Os intervalos que não contêm o "
        "verdadeiro $\\beta_2$ aparecem em vermelho. Se o $\\beta_2$ verdadeiro difere de "
        "$\\beta_2^*$, a taxa de rejeição estima o <strong>poder</strong>; se são iguais, estima "
        "o <strong>tamanho</strong> (erro tipo I).</p>",
        "equacoes": [
            r"\hat\beta_2\pm t_{\alpha/2;\,n-2}\operatorname{ep}(\hat\beta_2),\qquad "
            r"t=\frac{\hat\beta_2-\beta_2^*}{\operatorname{ep}(\hat\beta_2)}"
        ],
        "graficos": [
            ["g1", "Últimos 40 intervalos de confiança; a linha vertical é o β₂ verdadeiro."],
            ["g2", "Distribuição t sob H₀ com as regiões de rejeição e o t da última amostra."],
        ],
        "dados": [],
        "observar": "<ul><li>Cerca de $100(1-\\alpha)\\%$ dos ICs contêm $\\beta_2$.</li><li>O poder "
        "cresce com a distância entre $\\beta_2$ e $\\beta_2^*$ e com $n$.</li><li>Diminuir "
        "$\\alpha$ reduz o erro tipo I e aumenta o tipo II.</li></ul>",
    },
    {
        "slug": "formas-funcionais",
        "titulo": "Formas funcionais",
        "capitulos": [6],
        "secoes": "6.4 a 6.8",
        "resumo": "Compare log-log, log-lin, lin-log, recíproco e linear nos mesmos dados.",
        "conceito": "<p>Escolha uma base e uma forma funcional. O modelo é estimado por MQO na "
        "escala transformada e desenhado na escala original. <strong>Passo</strong> percorre as "
        "formas. Atenção: o $r^2$ de modelos com $Y$ e com $\\ln Y$ não é comparável.</p>",
        "equacoes": [
            r"\ln Y=\beta_1+\beta_2\ln X\ (\text{elasticidade }\beta_2)",
            r"\ln Y=\beta_1+\beta_2 t\ (\text{crescimento }e^{\beta_2}-1)",
            r"Y=\beta_1+\beta_2\ln X,\qquad Y=\beta_1+\beta_2\tfrac{1}{X}",
        ],
        "graficos": [["g1", "Dados e curva ajustada pela forma funcional escolhida."]],
        "dados": ["demanda_preco", "receita_empresa", "engel_alimentacao", "phillips"],
        "observar": "<ul><li>No log-log a elasticidade é constante; no linear, varia ao longo da "
        "curva.</li><li>O recíproco tem assíntota em $\\beta_1$.</li></ul>",
    },
    {
        "slug": "regressao-multipla",
        "titulo": "Regressão múltipla e Frisch-Waugh",
        "capitulos": [7, 8],
        "secoes": "7.1 a 7.8, 8.3 a 8.5",
        "resumo": "Coeficientes parciais, R² e R̄², teste F e a ideia de “manter constante”.",
        "conceito": "<p>Salário em escolaridade e experiência. Os passos mostram o teorema de "
        "Frisch-Waugh: (1) regressão simples; (2) escolaridade “limpa” da experiência; (3) "
        "salário “limpo” da experiência; (4) a inclinação entre os dois resíduos é o "
        "coeficiente parcial da regressão múltipla.</p>",
        "equacoes": [
            r"Y_i=\beta_1+\beta_2X_{2i}+\beta_3X_{3i}+u_i",
            r"F=\frac{R^2/(k-1)}{(1-R^2)/(n-k)},\qquad \bar R^2=1-(1-R^2)\frac{n-1}{n-k}",
        ],
        "graficos": [["g1", "Gráfico da etapa atual do procedimento de Frisch-Waugh."]],
        "dados": ["salario_educ_exper"],
        "observar": "<ul><li>O coeficiente da escolaridade muda ao controlar a experiência porque "
        "as duas são correlacionadas.</li><li>O $R^2$ nunca cai ao incluir regressores; o "
        "$\\bar R^2$ pode cair.</li></ul>",
    },
    {
        "slug": "variaveis-binarias",
        "titulo": "Variáveis binárias: intercepto e inclinação",
        "capitulos": [9],
        "secoes": "9.2 a 9.6, 9.10",
        "resumo": "Retas de homens e mulheres com dummy de intercepto e de inclinação.",
        "conceito": "<p>Log do salário em escolaridade e sexo ($D=1$ para mulheres). Os passos "
        "acrescentam a dummy de intercepto e depois a interação $D\\cdot X$. A diferença "
        "percentual é $100(e^{\\hat\\beta}-1)$ no modelo semilog.</p>",
        "equacoes": [r"\ln w_i=\beta_1+\beta_2D_i+\beta_3X_i+\beta_4(D_iX_i)+u_i"],
        "graficos": [
            [
                "g1",
                "Log do salário por escolaridade: homens (azul) e mulheres "
                "(verde), com as retas ajustadas.",
            ]
        ],
        "dados": ["salario_genero"],
        "observar": "<ul><li>$\\beta_2$ desloca o intercepto; $\\beta_4$ muda a inclinação.</li><li>"
        "Retas paralelas: só a dummy de intercepto é necessária.</li></ul>",
    },
    {
        "slug": "multicolinearidade",
        "titulo": "Multicolinearidade e FIV",
        "capitulos": [10],
        "secoes": "10.4 a 10.7",
        "resumo": "Aumente a correlação entre X₂ e X₃ e veja a variância de β̂₂ explodir.",
        "conceito": "<p>Cada passo sorteia uma amostra com $\\operatorname{corr}(X_2,X_3)=r_{23}$ e "
        "estima o modelo. O histograma de $\\hat\\beta_2$ alarga-se quando $r_{23}\\to1$, embora "
        "o estimador continue não viesado. O FIV mede quanto a variância aumenta.</p>",
        "equacoes": [
            r"\operatorname{var}(\hat\beta_2)=\frac{\sigma^2}{\sum x_{2i}^2}\cdot"
            r"\frac{1}{1-r_{23}^2},\qquad \text{FIV}=\frac{1}{1-r_{23}^2}"
        ],
        "graficos": [
            ["g1", "Histograma das estimativas de β̂₂ nas amostras simuladas."],
            ["g2", "FIV em função de r₂₃, com o valor atual marcado."],
        ],
        "dados": [],
        "observar": "<ul><li>Com $r_{23}=0{,}9$ o FIV é 5,3; com 0,99, cerca de 50.</li><li>A média "
        "das estimativas continua em $\\beta_2$: o problema é de precisão, não de viés.</li></ul>",
    },
    {
        "slug": "heterocedasticidade",
        "titulo": "Heterocedasticidade: funil e erros padrão robustos",
        "capitulos": [11],
        "secoes": "11.1 a 11.6",
        "resumo": "Dispersão em funil, testes de Breusch-Pagan e White, ep usual × robusto.",
        "conceito": "<p>O desvio padrão do erro é $\\sigma_i=0{,}3\\,(X_i/25)^{\\gamma}$. Com "
        "$\\gamma=0$ há homocedasticidade. Cada passo sorteia uma amostra, aplica os testes e "
        "verifica se os ICs de 95% com ep usual e com ep de White (HC1) contêm o "
        "$\\beta_2$ verdadeiro.</p>",
        "equacoes": [
            r"\operatorname{var}(\hat\beta_2)=\frac{\sum x_i^2\sigma_i^2}{(\sum x_i^2)^2}",
            r"\text{BP: } nR^2_{\text{aux}}\sim\chi^2_{k-1}",
        ],
        "graficos": [
            ["g1", "Última amostra com a reta de MQO."],
            ["g2", "Resíduos ao quadrado contra X."],
        ],
        "dados": [],
        "observar": "<ul><li>Com $\\gamma>0$ a cobertura do IC usual fica abaixo de 95%; a do "
        "robusto aproxima-se de 95% em amostras grandes.</li><li>As estimativas pontuais "
        "continuam não viesadas.</li></ul>",
    },
    {
        "slug": "autocorrelacao",
        "titulo": "Autocorrelação AR(1) e Durbin-Watson",
        "capitulos": [12],
        "secoes": "12.1 a 12.9",
        "resumo": "Erros AR(1), estatística d, e correção de Cochrane-Orcutt passo a passo.",
        "conceito": "<p>Uma série é simulada com $u_t=\\rho u_{t-1}+\\varepsilon_t$. Os passos "
        "aplicam o procedimento iterativo de Cochrane-Orcutt: estima $\\hat\\rho$ pelos "
        "resíduos, transforma as variáveis (diferença generalizada) e reestima, até "
        "convergir.</p>",
        "equacoes": [
            r"d=\frac{\sum_{t=2}^n(\hat u_t-\hat u_{t-1})^2}{\sum\hat u_t^2}"
            r"\approx 2(1-\hat\rho)",
            r"Y_t-\rho Y_{t-1}=\beta_1(1-\rho)+\beta_2(X_t-\rho X_{t-1})+\varepsilon_t",
        ],
        "graficos": [
            ["g1", "Resíduos de MQO ao longo do tempo."],
            ["g2", "Resíduo em t contra resíduo em t-1."],
        ],
        "dados": [],
        "observar": "<ul><li>Com $\\rho>0$ os resíduos formam ondas longas e $d<2$.</li><li>O "
        "$\\hat\\rho$ de Cochrane-Orcutt converge em poucas iterações.</li></ul>",
    },
    {
        "slug": "vies-omissao",
        "titulo": "Viés de variável omitida",
        "capitulos": [13],
        "secoes": "13.3",
        "resumo": "Compare o modelo completo com o que omite X₃ em muitas amostras.",
        "conceito": "<p>O modelo verdadeiro é $Y=\\beta_1+\\beta_2X_2+\\beta_3X_3+u$. Cada passo "
        "estima o modelo completo e o modelo curto, sem $X_3$. A média de $\\hat\\alpha_2$ "
        "converge para $\\beta_2+\\beta_3b_{32}$, e não para $\\beta_2$.</p>",
        "equacoes": [r"E(\hat\alpha_2)=\beta_2+\beta_3\,b_{32}"],
        "graficos": [
            ["g1", "Histogramas de β̂₂ (modelo completo, azul) e α̂₂ (modelo curto, vermelho)."]
        ],
        "dados": [],
        "observar": "<ul><li>O viés tem o sinal de $\\beta_3\\cdot r_{23}$.</li><li>Sem correlação "
        "entre $X_2$ e $X_3$, a omissão não vicia $\\hat\\alpha_2$ (só aumenta a variância).</li>"
        "</ul>",
    },
    {
        "slug": "mq-nao-lineares",
        "titulo": "Gauss-Newton passo a passo",
        "capitulos": [14],
        "secoes": "14.2 a 14.4",
        "resumo": "Iterações de Gauss-Newton para um modelo exponencial com erro aditivo.",
        "conceito": "<p>O modelo $Y_i=\\beta_1e^{\\beta_2X_i}+u_i$ não é linear nos parâmetros. "
        "Escolha os valores iniciais; cada passo lineariza a função em torno da estimativa atual "
        "e resolve um MQO para a correção.</p>",
        "equacoes": [
            r"f(X_i,\beta)\approx f(X_i,\beta^{(j)})+\sum_k\frac{\partial f}"
            r"{\partial\beta_k}\Big|_{\beta^{(j)}}(\beta_k-\beta_k^{(j)})"
        ],
        "graficos": [
            ["g1", "Dados e a curva da iteração atual."],
            ["g2", "SQR (escala log) em cada iteração."],
        ],
        "dados": ["crescimento_app"],
        "observar": "<ul><li>Com bons valores iniciais, converge em 3 a 4 iterações.</li><li>"
        "Valores iniciais ruins podem divergir: experimente $\\beta_2^{(0)}$ grande.</li></ul>",
    },
    {
        "slug": "logit-probit",
        "titulo": "Logit × modelo de probabilidade linear",
        "capitulos": [15],
        "secoes": "15.2 a 15.9",
        "resumo": "Iterações de máxima verossimilhança do logit e comparação com o MPL.",
        "conceito": "<p>Aprovação (0/1) em função da nota. Cada passo é uma iteração de Newton "
        "da máxima verossimilhança do logit (ou probit). O MPL, estimado por MQO, pode prever "
        "probabilidades fora de $[0,1]$.</p>",
        "equacoes": [
            r"P_i=\frac{1}{1+e^{-(\beta_1+\beta_2X_i)}},\qquad "
            r"\frac{\partial P}{\partial X}=\beta_2P(1-P)"
        ],
        "graficos": [
            [
                "g1",
                "Aprovação (pontos com leve deslocamento vertical), curva logit "
                "da iteração atual e reta do MPL.",
            ]
        ],
        "dados": ["aprovacao_selecao"],
        "observar": "<ul><li>O efeito marginal é máximo em $P=0{,}5$.</li><li>A razão de "
        "chances é $e^{\\beta_2}$.</li></ul>",
    },
    {
        "slug": "dados-painel",
        "titulo": "MQO empilhado × efeitos fixos",
        "capitulos": [16],
        "secoes": "16.3 a 16.5",
        "resumo": "Veja a transformação “dentro do grupo” e o sinal do efeito se inverter.",
        "conceito": "<p>Três firmas observadas em quatro anos. Os passos subtraem as médias de "
        "cada firma (transformação dentro do grupo): os pontos se deslocam para a origem e a "
        "inclinação passa a medir a variação <em>dentro</em> de cada firma.</p>",
        "equacoes": [
            r"\tilde Y_{it}=Y_{it}-\bar Y_i,\quad \tilde X_{it}=X_{it}-\bar X_i,\quad "
            r"\hat\beta_2=\frac{\sum\tilde x\tilde y}{\sum\tilde x^2}"
        ],
        "graficos": [["g1", "Lucro por investimento, por firma, ao longo da transformação."]],
        "dados": ["painel_firmas"],
        "observar": "<ul><li>O empilhado mistura diferenças entre firmas com o efeito dentro de "
        "cada firma.</li><li>Com heterogeneidade correlacionada com $X$, só os efeitos fixos "
        "são consistentes.</li></ul>",
    },
    {
        "slug": "defasagens-koyck",
        "titulo": "Defasagens distribuídas de Koyck",
        "capitulos": [17],
        "secoes": "17.1 a 17.4",
        "resumo": "Pesos geométricos, efeito de longo prazo e defasagens média e mediana.",
        "conceito": "<p>No modelo de Koyck, o efeito de $X$ sobre $Y$ decai à taxa $\\lambda$. "
        "Cada passo avança um período após um aumento permanente de uma unidade em $X$; a "
        "resposta acumulada converge para o efeito de longo prazo.</p>",
        "equacoes": [
            r"\beta_k=\beta_0\lambda^k,\qquad \text{longo prazo}=\frac{\beta_0}{1-\lambda}",
            r"\text{defasagem média}=\frac{\lambda}{1-\lambda},\qquad "
            r"\text{mediana}=-\frac{\ln 2}{\ln\lambda}",
        ],
        "graficos": [["g1", "Pesos β_k (barras) e resposta acumulada (linha)."]],
        "dados": [],
        "observar": "<ul><li>Com $\\lambda$ perto de 1, o ajuste é lento e o longo prazo é muito "
        "maior que o curto prazo.</li></ul>",
    },
    {
        "slug": "simultaneidade",
        "titulo": "Simultaneidade: MQO × MQ2E",
        "capitulos": [18, 19, 20],
        "secoes": "18.3, 19.2 a 19.4, 20.4",
        "resumo": "Equilíbrios de oferta e demanda, viés do MQO e estimação por MQ2E.",
        "conceito": "<p>Demanda $Q=100-2P+R+u_1$ e oferta $Q=10+3P-4C+u_2$. Cada passo sorteia "
        "uma amostra de equilíbrios e estima a oferta por MQO e por MQ2E (renda $R$ como "
        "instrumento). Quando $R$ varia pouco, a oferta deixa de ser identificada na prática.</p>",
        "equacoes": [
            r"P=\frac{90+R+4C+u_1-u_2}{5}",
            r"\text{1º estágio: }\hat P=\hat\Pi_0+\hat\Pi_1R+\hat\Pi_2C",
        ],
        "graficos": [
            ["g1", "Equilíbrios da última amostra e a oferta verdadeira."],
            ["g2", "Histogramas da inclinação da oferta: MQO (vermelho) e MQ2E (azul)."],
        ],
        "dados": [],
        "observar": "<ul><li>O MQO é viesado e o viés não some com $n$.</li><li>O MQ2E centra-se "
        "no valor verdadeiro (3), com mais dispersão quando o instrumento é fraco.</li></ul>",
    },
    {
        "slug": "raiz-unitaria-espuria",
        "titulo": "Passeio aleatório e regressão espúria",
        "capitulos": [21],
        "secoes": "21.3 a 21.9",
        "resumo": "Regressões entre passeios independentes, Dickey-Fuller e cointegração.",
        "conceito": "<p>Cada passo gera duas séries independentes $Y_t=\\rho Y_{t-1}+u_t$ e "
        "regride uma na outra. Com $\\rho=1$ (raiz unitária), o $|t|$ supera 2 com muito mais "
        "frequência que 5%: regressão espúria. Ative a cointegração para gerar "
        "$Y=2+0{,}8X+u$.</p>",
        "equacoes": [r"\Delta Y_t=\beta_1+\delta Y_{t-1}+u_t,\qquad H_0:\delta=0"],
        "graficos": [
            ["g1", "As duas séries da última amostra."],
            ["g2", "Distribuição dos |t| das regressões simuladas."],
        ],
        "dados": [],
        "observar": "<ul><li>Sinal de alerta: $R^2>d$.</li><li>Com $\\rho<1$ a taxa de rejeição "
        "volta perto de 5%.</li></ul>",
    },
    {
        "slug": "arima-previsao",
        "titulo": "Identificação ARIMA e previsão",
        "capitulos": [22],
        "secoes": "22.2 a 22.7",
        "resumo": "FAC e FACP, ajuste AR(p) e previsões com intervalos de 95%.",
        "conceito": "<p>Escolha um processo e simule. Os passos acrescentam observações; a FAC e "
        "a FACP são recalculadas e um AR($p$) é ajustado por MQO condicional, com previsões "
        "para os próximos períodos.</p>",
        "equacoes": [
            r"Y_t=\delta+\alpha_1Y_{t-1}+\alpha_2Y_{t-2}+u_t+\theta u_{t-1}",
            r"\text{IC 95\%: }\hat Y_{T+h}\pm1{,}96\,\hat\sigma\sqrt{\textstyle\sum_{j<h}"
            r"\psi_j^2}",
        ],
        "graficos": [
            ["g1", "Série, previsões e intervalos de 95%."],
            ["g2", "FAC (azul) e FACP (verde) com bandas ±1,96/√n."],
        ],
        "dados": [],
        "observar": "<ul><li>AR($p$): FACP corta após $p$. MA($q$): FAC corta após $q$.</li><li>As "
        "previsões convergem para a média e os intervalos alargam.</li></ul>",
    },
]
