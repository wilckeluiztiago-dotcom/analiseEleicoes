# Módulo 16: Regressão Logística e Linear misturada para inferência de margens
from sklearn.linear_model import LinearRegression
import numpy as np

def analisar_elasticidade(X, y):
    lr = LinearRegression()
    lr.fit(X, y)
    return lr.coef_, lr.intercept_
