# Módulo 27: Heatmap/Barras Governadores (Gráfico 4)
import matplotlib.pyplot as plt
import seaborn as sns

def gerar_plot_governadores(df_govs):
    # Pegando top 10 estados por PIB (simplificado para plot)
    top10 = df_govs.head(10)
    top10.plot(kind='bar', stacked=True, figsize=(12, 6), colormap='viridis')
    plt.title('Disputa para Governadores (Principais Estados)')
    plt.ylabel('Proporção de Votos')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.subplots_adjust(bottom=0.25) # para caber labels
    plt.savefig('grafico_4_governadores_top10.png')
    plt.close()
