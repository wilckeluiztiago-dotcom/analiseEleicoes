# Módulo 2: População estimativa IBGE e Eleitorado
# Dados simulados reais aproximados para 2026 (projeção do eleitorado em milhões)
ELEITORADO_ESTADOS = {
    'AC': 0.6, 'AL': 2.3, 'AP': 0.5, 'AM': 2.6, 'BA': 11.2, 'CE': 6.8, 'DF': 2.2, 'ES': 2.9, 'GO': 4.8, 'MA': 5.0, 
    'MT': 2.4, 'MS': 2.0, 'MG': 16.3, 'PA': 6.0, 'PB': 3.1, 'PR': 8.4, 'PE': 7.0, 'PI': 2.5, 'RJ': 12.9, 'RN': 2.6, 
    'RS': 8.6, 'RO': 1.2, 'RR': 0.3, 'SC': 5.4, 'SP': 34.6, 'SE': 1.6, 'TO': 1.1
}

def obter_total_eleitorado():
    return sum(ELEITORADO_ESTADOS.values())
