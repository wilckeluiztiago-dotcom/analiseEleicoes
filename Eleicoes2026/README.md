# Análise Avançada - Eleições Presidenciais e Estaduais Brasil 2026

**Autor:** Luiz Tiago Wilcke  
**Linguagem:** Python  
**Módulos Estruturais:** 32  
**Gráficos Gerados:** 10  

## Descrição do Projeto
Este sistema implementa modelos de Machine Learning (K-Means, Random Forest simulated), Inferência Bayesiana, Cadeias de Markov, Séries Temporais (ARIMA) e simulações de Monte Carlo (10.000 iterações) utilizando estatística avançada para projetar cenários prováveis do 1º e 2º turno das Eleições de 2026. Utiliza dados demográficos do IBGE e dados reais de intenção de voto baseados em Fevereiro de 2026 para os pré-candidatos **(Lula, Flávio Bolsonaro, Ronaldo Caiado, Ciro Gomes)**, ajustando o abstencionismo.

## Execução
Execute `python main.py` para gerar os 10 relatórios visuais (formato .png) em alta qualidade gráfica.

---

## Fundamentação Matemática (Equações do Modelo)

### 1. Atualização Bayesiana (Intenção de Voto)
Usamos inferência por Dirichlet para calcular a distribuição a _posteriori_ das intenções de voto dadas as _priors_ e as pesquisas amostrais. O teorema de Bayes estabelece:

$$ P(\theta | X) \propto P(X | \theta) \cdot P(\theta) $$

A esperança do parâmetro atualizado (intenção de voto do candidato $k$), baseando-se nas contagens prévias $\alpha_k$ (prior) e intenção da pesquisa $x_k$ (amostra), resulta em:

$$ \mathbb{E}[\theta_k] = \frac{\alpha_k + x_k}{\sum_{j=1}^{C} (\alpha_j + x_j)} $$

### 2. Simulação de Monte Carlo (Múltiplos Cenários)
A projeção nacional probabilística, através de $N = 10.000$ simulações, é modelada usando uma distribuição normal multivariada com vetor de médias $\mu$ e matriz de covariância diagonal $\Sigma$:

$$ \hat{V}_k = \frac{1}{N} \sum_{i=1}^{N} \mathbb{I} \left[ \arg\max_j \left( \mathcal{N}_j(\mu, \Sigma) \right) = k \right] $$

*(Onde $\hat{V}_k$ é a probabilidade do candidato $k$ ganhar no 1º turno, e $\mathbb{I}$ é a função indicadora)*

### 3. Matriz de Transição e Cadeias de Markov
O fluxo de troca de eleitores entre blocos ao longo dos 30 dias de campanha final utiliza a matriz de probabilidade $P$:

$$ S_{t+n} = S_t \cdot P^n $$
$$ P_{i, j} = P(X_{t+1} = j | X_t = i) $$

### 4. Modelo Autoregressivo Dinâmico (Séries Temporais)
A tendência temporal macroeconômica simulada baseia-se em um modelo ARIMA simplificado com um termo senoidal refletindo a sazonalidade política:

$$ Y_t = c + \phi_1 Y_{t-1} + \theta_1 \epsilon_{t-1} + \epsilon_t + A \sin\left(\frac{2\pi t}{T}\right) $$

### 5. Transferência de Votos do 1º para o 2º Turno (Matriz Estática)
Sendo $T$ o conjunto de candidatos derrotados no 1º turno e $(c_1, c_2)$ os finalistas. A fração de votos válida para $c_1$ será:

$$ V'_{c_1} = V_{c_1} + \sum_{j \in T} V_j \cdot M_{j, c_1} $$

*(Onde $M_{j, c_1}$ é o elemento matriz representando a porcentagem de eleitores do candidato $j$ que migram para $c_1$)*

---
*Todos os modelos analíticos estocásticos instanciados nos \`32\` módulos operam com matrizes e vetores distribuídos (Numpy/Pandas).*
