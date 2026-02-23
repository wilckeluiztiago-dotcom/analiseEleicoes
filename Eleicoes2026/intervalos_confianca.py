# Módulo 17: Intervalos de Confiança via Bootstrap
import numpy as np

def calcular_ic_95(dados_simulados):
    inferior = np.percentile(dados_simulados, 2.5, axis=0)
    superior = np.percentile(dados_simulados, 97.5, axis=0)
    media = np.mean(dados_simulados, axis=0)
    return media, inferior, superior
