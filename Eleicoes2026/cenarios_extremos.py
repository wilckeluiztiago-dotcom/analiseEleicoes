# Módulo 11: Cisnes Negros
import numpy as np

def simular_cisne_negro(df, alvo_coluna, impacto=-0.15):
    # Algo extremo acontece com um candidato, ele perde 15% que são distribuidos pros outros
    df_novo = df.copy()
    for est in df_novo.index:
        perda = df_novo.loc[est, alvo_coluna] * impacto
        df_novo.loc[est, alvo_coluna] += perda # perde votos
        # Distribui pro resto
        outros = [c for c in df_novo.columns if c != alvo_coluna]
        ganho_individual = -perda / len(outros)
        for out in outros:
            df_novo.loc[est, out] += ganho_individual
    return df_novo
