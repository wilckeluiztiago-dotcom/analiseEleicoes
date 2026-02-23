# Módulo 6: Taxas de Rejeição e Teto de Votos
import numpy as np

def aplicar_teto_rejeicao(df_intencao, limites_rejeicao):
    df_ajustado = df_intencao.copy()
    for i, col in enumerate(df_ajustado.columns):
        if col in limites_rejeicao:
            teto = 1.0 - limites_rejeicao[col]
            df_ajustado[col] = np.minimum(df_ajustado[col], teto)
    # Renormaliza
    df_ajustado = df_ajustado.div(df_ajustado.sum(axis=1), axis=0)
    return df_ajustado
