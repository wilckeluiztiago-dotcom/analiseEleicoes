# Módulo 32: Orquestrador Principal
import pandas as pd
from config_geral import CANDIDATOS_PRESIDENTE
from dados_simulados import simular_intencao_votos_estados
from limpeza_processamento import processar_dados_raw
from impacto_economico import aplicar_choque_economico
from cenarios_extremos import simular_cisne_negro
from monte_carlo import simulacao_monte_carlo
from graficos_bases import configurar_graficos
import plot_1_turno, plot_2_turno, plot_governadores, plot_monte_carlo, plot_arima, plot_heatmap, plot_clusters
from projecao_1_turno import projetar_1_turno
from projecao_2_turno import simular_2_turno_nacional
from projecao_governadores import projetar_governadores
from estatistica_base import estatisticas_descritivas
from populacao_ibge import ELEITORADO_ESTADOS
from kmeans_cluster import clusterizar_estados

def run():
    print("Iniciando Sistema de Previsão Eleitoral 2026 - Autor: Luiz Tiago Wilcke")
    
    # Configuração
    configurar_graficos()
    
    # 1. Pipeline de Dados
    raw = simular_intencao_votos_estados()
    df_raw = processar_dados_raw(raw)
    df_choque = aplicar_choque_economico(df_raw)
    df_final = simular_cisne_negro(df_choque, CANDIDATOS_PRESIDENTE[0], impacto=-0.05) # Pequeno viés negativo simulado
    
    # 2. Estatistica de base
    media, desvio = estatisticas_descritivas(df_final, ELEITORADO_ESTADOS)
    
    # 3. Projeção 1º Turno
    res_1 = projetar_1_turno(df_final)
    print("\nResultado 1º Turno:")
    print(res_1[0])
    
    plot_1_turno.gerar_plot_1_turno(res_1[0])
    
    # 4. Projeção 2º Turno
    res_2 = simular_2_turno_nacional(res_1[0])
    print("\nResultado 2º Turno:")
    print(res_2)
    
    plot_2_turno.gerar_plot_2_turno(res_2)
    
    # 5. Governadores
    govs = projetar_governadores()
    plot_governadores.gerar_plot_governadores(govs)
    
    # 6. Simulacao Monte carlo
    df_mc, probs = simulacao_monte_carlo(res_1[0], pd.Series([0.03]*4, index=res_1[0].index), n_simulacoes=10000)
    plot_monte_carlo.gerar_plot_mc(df_mc, probs)
    
    # 7. Series temporais ARIMA mock
    plot_arima.gerar_plot_tendencias(CANDIDATOS_PRESIDENTE)
    
    # 8. Heatmap Economia
    plot_heatmap.gerar_plot_economia()
    
    # 9. Machine Learning Clustering e Feature Importance
    df_clusters, modelo_km = clusterizar_estados(df_final, n_clusters=4)
    plot_clusters.gerar_plot_clusters(df_clusters, modelo_km)
    
    print("\nSucesso! 10 Gráficos exportados com sucesso no diretório.")

if __name__ == '__main__':
    run()
