# Módulo 21: Agregação Nacional do Primeiro Turno
import pandas as pd
from analise_abstencao import calcular_votos_validos

def projetar_1_turno(df_proporcao_estados):
    # df contem % válidos por estado
    votos_validos_est = calcular_votos_validos(0.78)
    
    total_cand = pd.Series(0.0, index=df_proporcao_estados.columns)
    total_validos_br = sum(votos_validos_est.values())
    
    for est in df_proporcao_estados.index:
        votos_peso = votos_validos_est[est]
        for cand in df_proporcao_estados.columns:
            total_cand[cand] += df_proporcao_estados.loc[est, cand] * votos_peso
            
    return total_cand / total_validos_br, total_cand
