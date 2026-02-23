# Módulo 8: Cadeias de Markov para Transição Diária de Votos
import numpy as np

def simular_markov(intencao_inicial, dias=30):
    # Matriz de transição 4x4
    P = np.array([
        [0.95, 0.02, 0.02, 0.01],
        [0.01, 0.94, 0.04, 0.01],
        [0.05, 0.05, 0.88, 0.02],
        [0.10, 0.10, 0.20, 0.60]
    ])
    
    estado_atual = intencao_inicial.copy()
    for _ in range(dias):
        estado_atual = estado_atual.dot(P)
    return estado_atual
