# Módulo 19: Cálculo inteligente de abstenção histórica (Média 20%)
import numpy as np
from populacao_ibge import ELEITORADO_ESTADOS

def calcular_votos_validos(participacao=0.8):
    validos = {}
    for est, pop in ELEITORADO_ESTADOS.items():
        # Norte/Nordeste historicamente abstenção sutilmente maior
        if est in ['AM', 'PA', 'AC', 'MA', 'PI', 'CE', 'RN', 'PB', 'PE', 'AL', 'SE', 'BA']:
            taxa = participacao - 0.02
        else:
            taxa = participacao + 0.02
        validos[est] = pop * taxa
    return validos
