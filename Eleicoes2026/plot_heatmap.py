# Módulo 30: Heatmap Correlação Economia e Voto (Gráfico 8)
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def gerar_plot_economia():
    plt.figure(figsize=(8, 6))
    # Matrix dummy de correlação
    matrix = np.array([
        [1.0, -0.8, 0.6, -0.4],
        [-0.8, 1.0, -0.5, 0.3],
        [0.6, -0.5, 1.0, -0.2],
        [-0.4, 0.3, -0.2, 1.0]
    ])
    sns.heatmap(matrix, annot=True, cmap='coolwarm', xticklabels=['Desemprego', 'Aprovação Gov', 'Inflação', 'Voto Situação'], yticklabels=['Desemprego', 'Aprovação Gov', 'Inflação', 'Voto Situação'])
    plt.title('Impacto Econômico na Intenção de Voto (Matriz de Correlação)')
    plt.tight_layout()
    plt.savefig('grafico_8_heatmap_economia.png')
    plt.close()
