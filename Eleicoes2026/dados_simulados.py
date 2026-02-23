# Módulo 3: Geração de dados simulados da eleição atual usando distribuições normais e beta
import numpy as np
from config_geral import ESTADOS, CANDIDATOS_PRESIDENTE
from populacao_ibge import ELEITORADO_ESTADOS

def simular_intencao_votos_estados():
    dados_estados = {}
    base_nacional = [0.35, 0.30, 0.15, 0.05] # Sobra para brancos/nulos
    for est in ESTADOS:
        # Adicionando ruído geográfico realístico
        viés = np.random.normal(0, 0.05, len(CANDIDATOS_PRESIDENTE))
        intencao = np.array(base_nacional) + viés
        intencao = np.clip(intencao, 0.01, 1.0)
        dados_estados[est] = intencao / intencao.sum() * 0.85 # Deixando 15% brancos e nulos
    return dados_estados
