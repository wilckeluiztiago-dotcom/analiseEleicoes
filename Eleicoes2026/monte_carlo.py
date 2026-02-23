# Módulo 13: 10.000 Simulações Monte Carlo
import numpy as np
import pandas as pd

def simulacao_monte_carlo(medias, desvios, n_simulacoes=1000):
    resultados = {cand: [] for cand in medias.index}
    vitorias = {cand: 0 for cand in medias.index}
    
    for _ in range(n_simulacoes):
        sim_atual = np.random.normal(medias, desvios)
        sim_atual = np.clip(sim_atual, 0, 1)
        sim_atual = sim_atual / sim_atual.sum()
        sim_atual = pd.Series(sim_atual, index=medias.index)
        
        vencedor = sim_atual.idxmax()
        vitorias[vencedor] += 1
        
        for cand in medias.index:
            resultados[cand].append(sim_atual[cand])
            
    return pd.DataFrame(resultados), {k: v/n_simulacoes for k,v in vitorias.items()}
