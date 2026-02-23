# Módulo 23: Simulação 27 Estados Governadores
import numpy as np
import pandas as pd
from config_geral import ESTADOS

def projetar_governadores():
    govs = {}
    for est in ESTADOS:
        # Gera 3 candidatos por estado (Situação, Oposição Direita, Oposição Centro)
        votos = np.random.dirichlet((5, 4, 2))
        govs[est] = {
            f'Candidato Lulista ({est})': votos[0],
            f'Candidato Bolsonarista ({est})': votos[1],
            f'Candidato Centro/Terceira Via ({est})': votos[2]
        }
    return pd.DataFrame(govs).T
