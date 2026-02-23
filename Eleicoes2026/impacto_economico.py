# Módulo 7: Ajuste de intenções baseado em inflação e desemprego (Regressão Teórica)
import pandas as pd
import numpy as np

# Simulação de um indicador econômico composto por Estado (1 = bomba, 10 = excelente)
ECONOMIA_ESTADOS = {est: np.random.uniform(3, 8) for est in ['AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO']}

def aplicar_choque_economico(df_intencao, sensitividade_sit=0.03):
    df = df_intencao.copy()
    for est in df.index:
        eco = ECONOMIA_ESTADOS[est]
        # Se economia boa (> 5), situação ganha, oposição perde
        delta = (eco - 5.5) * sensitividade_sit
        df.loc[est, df.columns[0]] += delta
        df.loc[est, df.columns[1]] -= delta * 0.7 # Transferindo parte para oposição
    df = df.clip(0.01)
    return df.div(df.sum(axis=1), axis=0)
