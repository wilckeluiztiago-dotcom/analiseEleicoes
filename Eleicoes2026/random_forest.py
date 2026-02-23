# Módulo 14: Preditor Random Forest (Simulado - sklearn interface)
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import pandas as pd

def treinar_modelo_voto(X, y):
    # X: features estaduais, y: voto do candidato
    rf = RandomForestRegressor(n_estimators=50, random_state=42)
    rf.fit(X, y)
    return rf

def prever_rf(modelo, X_novos):
    return modelo.predict(X_novos)
