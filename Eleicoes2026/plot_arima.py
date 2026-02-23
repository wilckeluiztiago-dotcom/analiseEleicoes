# Módulo 29: Séries Temporais (Gráfico 7)
import matplotlib.pyplot as plt
import numpy as np
from config_geral import COR_PARTIDOS
from arima_tendencias import gerar_serie_historica

def gerar_plot_tendencias(candidatos):
    plt.figure(figsize=(12, 6))
    dias = np.arange(180)
    
    for i, c in enumerate(candidatos):
        serie = gerar_serie_historica(0.35 - (i*0.1))
        plt.plot(dias, serie * 100, label=c, color=COR_PARTIDOS.get(c, '#333'), lw=2)
        
    plt.title('Evolução das Intenções de Voto (Últimos 6 meses)', weight='bold')
    plt.xlabel('Dias')
    plt.ylabel('Intenção de Voto (%)')
    plt.legend()
    plt.savefig('grafico_7_tendencias_temporais.png')
    plt.close()
