# Módulo 9: Atualização Bayesiana
# Uso de Dirichlet prior para updating da intenção
import numpy as np

def atualizar_bayes(prior, poll_nova, tamanho_amostra=2000):
    pseudocounts = prior * 100 # forca da crença a priori
    evidencia = poll_nova * tamanho_amostra
    posterior = pseudocounts + evidencia
    return posterior / posterior.sum()
