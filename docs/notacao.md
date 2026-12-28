# Notação

Todo o material (slides, notas, código, laboratórios) segue a notação de GUJARATI e PORTER (2011). Em caso de dúvida, prevalece o livro.

## 1. Modelo e funções de regressão

| Símbolo | Significado |
|---|---|
| $Y_i$ | Variável dependente (regressando, explicada) da observação $i$ |
| $X_i$; $X_{2i},\dots,X_{ki}$ | Variáveis explicativas (regressores). Na regressão múltipla, o índice começa em 2 |
| $E(Y \mid X_i)=\beta_1+\beta_2X_i$ | Função de regressão populacional (FRP) |
| $Y_i=\beta_1+\beta_2X_i+u_i$ | FRP na forma estocástica |
| $\hat{Y}_i=\hat{\beta}_1+\hat{\beta}_2X_i$ | Função de regressão amostral (FRA) |
| $\beta_1$ | Intercepto (o livro **não** usa $\beta_0$) |
| $\beta_2,\dots,\beta_k$ | Coeficientes angulares (de inclinação) |
| $u_i$ | Termo de erro estocástico (não observável) |
| $\hat{u}_i = Y_i-\hat{Y}_i$ | Resíduo |
| $k$ | Número de parâmetros, **incluindo** o intercepto |
| $n$ | Tamanho da amostra |
| $t$, $T$ | Índice e tamanho de séries temporais |

## 2. Desvios em relação à média

Letras minúsculas indicam desvios:

$$x_i = X_i-\bar{X}, \qquad y_i = Y_i-\bar{Y}.$$

Com essa notação, $\hat{\beta}_2 = \sum x_iy_i / \sum x_i^2$.

## 3. Somas de quadrados e ajuste

| Sigla | Definição | Em inglês |
|---|---|---|
| SQT | $\sum y_i^2$ — soma dos quadrados total | TSS |
| SQE | $\sum \hat{y}_i^2$ — soma dos quadrados explicada | ESS |
| SQR | $\sum \hat{u}_i^2$ — soma dos quadrados dos resíduos | RSS |

Identidade: **SQT = SQE + SQR**. Coeficiente de determinação: $r^2$ (regressão simples) e $R^2$ (múltipla), com $R^2 = \text{SQE}/\text{SQT} = 1-\text{SQR}/\text{SQT}$. $R^2$ ajustado: $\bar{R}^2 = 1-(1-R^2)\frac{n-1}{n-k}$.

## 4. Variâncias e inferência

| Símbolo | Significado |
|---|---|
| $\sigma^2$ | Variância do erro, $\operatorname{var}(u_i)$ |
| $\hat{\sigma}^2=\sum\hat{u}_i^2/(n-k)$ | Estimador não viesado de $\sigma^2$ ($n-2$ na regressão simples) |
| $\hat{\sigma}$ | Erro padrão da regressão |
| $\operatorname{ep}(\hat{\beta}_j)$ | Erro padrão do estimador |
| gl | Graus de liberdade |
| $\alpha$ | Nível de significância |
| $t=(\hat{\beta}_j-\beta_j^*)/\operatorname{ep}(\hat{\beta}_j)$ | Estatística $t$ com $n-k$ gl |
| $F$ | Estatística $F$ para restrições conjuntas |
| $H_0$, $H_1$ | Hipótese nula e alternativa |

## 5. Siglas em português (e equivalentes em inglês)

| Português | Inglês |
|---|---|
| MQO — mínimos quadrados ordinários | OLS |
| MQG — mínimos quadrados generalizados | GLS |
| MQP — mínimos quadrados ponderados | WLS |
| MQGF — MQG factíveis | FGLS |
| MQNL — mínimos quadrados não lineares | NLLS |
| MQI — mínimos quadrados indiretos | ILS |
| MQ2E — mínimos quadrados em dois estágios | 2SLS |
| MV — máxima verossimilhança | ML |
| MELNT — melhor estimador linear não tendencioso | BLUE |
| MCRL / MCRLN — modelo clássico de regressão linear (normal) | CLRM / CNLRM |
| MPL — modelo de probabilidade linear | LPM |
| FIV — fator de inflação da variância | VIF |
| FAC / FACP — função de autocorrelação (parcial) | ACF / PACF |
| EF / EA — efeitos fixos / aleatórios | FE / RE |

## 6. Equivalência no código

| Livro | Python (statsmodels) |
|---|---|
| $\hat{\beta}_j$ | `res.params` |
| $\operatorname{ep}(\hat{\beta}_j)$ | `res.bse` |
| $t$, valor-$p$ | `res.tvalues`, `res.pvalues` |
| $\hat{u}_i$ | `res.resid` |
| $\hat{Y}_i$ | `res.fittedvalues` |
| SQR | `res.ssr` |
| SQE | `res.ess` |
| SQT | `res.centered_tss` |
| $R^2$, $\bar{R}^2$ | `res.rsquared`, `res.rsquared_adj` |
| $\hat{\sigma}^2$ | `res.scale` |
| $n-k$ | `res.df_resid` |

Nos nomes de variáveis Python, use `beta1_hat`, `beta2_hat`, `residuos`, `y_hat`, `sqr`, `sqe`, `sqt`.
