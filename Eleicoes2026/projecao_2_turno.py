# Módulo 22: Estrutura do 2º Turno
from matriz_transferencia import calcular_transferencia_2_turno

def simular_2_turno_nacional(res_1_turno_perc):
    # Matriz ficticia: Onde C (3a via) transfere votos, etc.
    cands = res_1_turno_perc.index
    top2 = res_1_turno_perc.nlargest(2).index
    
    mat_transf = {}
    for c in cands:
        if c not in top2:
            mat_transf[c] = {top2[0]: 0.45, top2[1]: 0.55} # Divisão de transferencia
            
    return calcular_transferencia_2_turno(res_1_turno_perc, mat_transf)
