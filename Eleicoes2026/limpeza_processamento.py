# Módulo 4: Limpeza e Normalização dos Dados
import pandas as pd

def processar_dados_raw(dados_brutos):
    df = pd.DataFrame(dados_brutos).T
    from config_geral import CANDIDATOS_PRESIDENTE
    df.columns = CANDIDATOS_PRESIDENTE
    df.fillna(0.01, inplace=True)
    
    # Normalizando para que as linhas somem a taxa válida (excluindo nulos)
    somas = df.sum(axis=1)
    for col in df.columns:
        df[col] = df[col] / somas
    return df
