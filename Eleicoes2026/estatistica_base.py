# Módulo 5: Estatistica Básica ponderada
import pandas as pd
import numpy as np

def estatisticas_descritivas(df, eleitorado):
    pesos = np.array([eleitorado[est] for est in df.index])
    pesos = pesos / pesos.sum()
    
    media_ponderada = (df.T * pesos).sum(axis=1)
    variancia = np.average((df - media_ponderada)**2, weights=pesos, axis=0)
    desvio_padrao = np.sqrt(variancia)
    
    return media_ponderada, desvio_padrao
