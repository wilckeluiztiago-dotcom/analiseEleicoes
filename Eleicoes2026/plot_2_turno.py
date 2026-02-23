# Módulo 26: Plot 2º Turno (Gráfico 2 e 3: G2 barras, G3 Gauge/Pizza)
import matplotlib.pyplot as plt
from config_geral import COR_PARTIDOS

def gerar_plot_2_turno(res_2_turno):
    plt.figure(figsize=(8, 6))
    cands = res_2_turno.index
    cores = [COR_PARTIDOS.get(c, '#333333') for c in cands]
    
    plt.bar(cands, res_2_turno.values * 100, color=cores, width=0.5)
    plt.title('Projeção 2º Turno - Brasil 2026', fontsize=14, weight='bold')
    plt.ylabel('% Votos Válidos')
    
    for i, v in enumerate(res_2_turno.values * 100):
        plt.text(i, v + 1, f'{v:.2f}%', ha='center', fontsize=14, weight='bold')
        
    plt.savefig('grafico_2_projecao_2_turno.png')
    plt.close()
    
    # Gráfico 3: Pizza
    plt.figure(figsize=(7, 7))
    plt.pie(res_2_turno.values, labels=cands, colors=cores, autopct='%1.1f%%', startangle=90, explode=(0.05, 0), shadow=True)
    plt.title('Distribuição 2º Turno')
    plt.savefig('grafico_3_distribuicao_2_turno.png')
    plt.close()
