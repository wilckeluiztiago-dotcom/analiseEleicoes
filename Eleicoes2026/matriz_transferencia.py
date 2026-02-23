# Módulo 12: Movimentação 1º para 2º turno
import pandas as pd
import numpy as np

def calcular_transferencia_2_turno(resultado_1_turno, mat_transf):
    # A e B vao pro segundo turno
    cands = resultado_1_turno.index
    top2 = resultado_1_turno.nlargest(2).index
    
    votos_2_turno = pd.Series(0.0, index=top2)
    votos_2_turno[top2[0]] = resultado_1_turno[top2[0]]
    votos_2_turno[top2[1]] = resultado_1_turno[top2[1]]
    
    derrotados = [c for c in cands if c not in top2]
    
    for der in derrotados:
        votos_2_turno[top2[0]] += resultado_1_turno[der] * mat_transf[der][top2[0]]
        votos_2_turno[top2[1]] += resultado_1_turno[der] * mat_transf[der][top2[1]]
        
    return votos_2_turno / votos_2_turno.sum()
