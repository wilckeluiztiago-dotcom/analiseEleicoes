# Módulo 20: Brancos e Nulos ajustados
def remover_brancos_nulos(df_bruto):
    # Força a somar 100% dos VÁLIDOS (TSE)
    df_validos = df_bruto.div(df_bruto.sum(axis=1), axis=0)
    return df_validos
