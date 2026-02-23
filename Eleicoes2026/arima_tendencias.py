# Módulo 10: Modelagem ARIMA Simulada (Statsmodels-like mock)
import numpy as np
import pandas as pd

def gerar_serie_historica(media_final, dias=180):
    t = np.arange(dias)
    ruido = np.random.normal(0, 0.01, dias)
    tendencia = np.linspace(media_final - 0.1, media_final, dias)
    serie = tendencia + ruido + 0.02 * np.sin(t / 10) # sazonalidade
    return np.clip(serie, 0.01, 0.99)

def prever_arima_simulado(serie):
    # Simula projeção usando última janela
    mm7 = np.mean(serie[-7:])
    tendencia = mm7 - np.mean(serie[-14:-7])
    return np.clip(mm7 + tendencia * 7, 0, 1) # prevendo 7 dias a frente
