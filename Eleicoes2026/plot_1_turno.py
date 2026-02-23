# Módulo 25: Plot 1º Turno (Gráfico 1)
import matplotlib.pyplot as plt
from config_geral import COR_PARTIDOS
import os

def gerar_plot_1_turno(res_1_turno):
    plt.figure(figsize=(10, 6))
    cands = res_1_turno.index
    cores = [COR_PARTIDOS.get(c, '#333333') for c in cands]
    
    bars = plt.bar(cands, res_1_turno.values * 100, color=cores)
    plt.title('Projeção Eleições Presidenciais 2026 - 1º Turno (Votos Válidos %)', fontsize=14, weight='bold')
    plt.ylabel('Porcentagem (%)')
    
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval + 1, f'{yval:.1f}%', ha='center', va='bottom', fontsize=12, weight='bold')
        
    plt.tight_layout()
    plt.savefig('grafico_1_projecao_1_turno.png')
    plt.close()
