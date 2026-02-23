# Módulo 28: Histograma Monte Carlo (Gráfico 5 e 6)
import matplotlib.pyplot as plt
import seaborn as sns
from config_geral import COR_PARTIDOS

def gerar_plot_mc(df_simulacoes, probs_vitoria):
    plt.figure(figsize=(10, 6))
    for cand in df_simulacoes.columns:
        sns.kdeplot(df_simulacoes[cand] * 100, label=cand, color=COR_PARTIDOS.get(cand, '#333'), fill=True, alpha=0.3)
    plt.title('Simulação de Monte Carlo (10.000 iterações) - 1º Turno', fontsize=14, weight='bold')
    plt.xlabel('% Votos')
    plt.ylabel('Densidade de Probabilidade')
    plt.legend()
    plt.savefig('grafico_5_monte_carlo.png')
    plt.close()
    
    # Grafico 6: Barras de probabilidade de vitória
    plt.figure(figsize=(8, 5))
    cands = list(probs_vitoria.keys())
    probs = [probs_vitoria[c]*100 for c in cands]
    plt.barh(cands, probs, color='skyblue', edgecolor='black')
    plt.title('Probabilidade de Vitória no 1º Turno (%)')
    plt.xlabel('Probabilidade (%)')
    plt.savefig('grafico_6_probabilidades.png')
    plt.close()
