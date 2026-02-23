# Módulo 15: Clusterização K-Means (Machine Learning não-supervisionado)
from sklearn.cluster import KMeans
import pandas as pd

def clusterizar_estados(df_features, n_clusters=3):
    kmeans = KMeans(n_clusters=n_clusters, random_state=2026, n_init=10)
    clusters = kmeans.fit_predict(df_features)
    df_resp = df_features.copy()
    df_resp['Cluster'] = clusters
    return df_resp, kmeans
