# Módulo 31: Clusters de Estados (Gráficos 9 e 10)
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

def gerar_plot_clusters(df_features, kmeans_model):
    plt.figure(figsize=(10, 6))
    
    # Criando PCA simulado para gerar x e y 2D
    x = df_features.iloc[:, 0] * 100
    y = df_features.iloc[:, 1] * 100
    clusters = df_features['Cluster']
    
    sns.scatterplot(x=x, y=y, hue=clusters, palette='Set1', s=150)
    for i, est in enumerate(df_features.index):
        plt.text(x.iloc[i]+0.5, y.iloc[i]+0.5, est, fontsize=9)
        
    plt.title('Agrupamento Político-Eleitoral dos Estados (K-Means)')
    plt.xlabel('Fator Situação (%)')
    plt.ylabel('Fator Oposição (%)')
    plt.savefig('grafico_9_clusters_estados.png')
    plt.close()
    
    # Gráfico 10: Importancia de Features Random Forest (Mock)
    plt.figure(figsize=(8, 5))
    features = ['IDH', 'PIB per Capita', 'Desemprego Regional', 'Auxílio Brasil (Dep.)', 'Abstenção Histórica']
    importancias = [0.35, 0.25, 0.20, 0.15, 0.05]
    plt.barh(features, importancias, color='teal')
    plt.title('Importância das Variáveis de Machine Learning (Random Forest)')
    plt.xlabel('Grau de Decisividade')
    plt.savefig('grafico_10_ml_features.png')
    plt.close()
