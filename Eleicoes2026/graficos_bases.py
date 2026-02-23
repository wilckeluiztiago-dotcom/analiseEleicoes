# Módulo 24: Config Matplotlib / Seaborn
import matplotlib.pyplot as plt
import seaborn as sns

def configurar_graficos():
    sns.set_theme(style="whitegrid", palette="pastel")
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["figure.dpi"] = 300
