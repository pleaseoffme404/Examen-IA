import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io
import base64
from matplotlib.figure import Figure

class ProcesadorDatos:
    def __init__(self, file_path):
        self.df = pd.read_csv(file_path)
        self.df['velocidad'] = pd.to_numeric(self.df['velocidad'], errors='coerce')
        self.df = self.df.dropna(subset=['velocidad'])

    def obtener_estadisticas(self):
        stats = {
            "media": self.df['velocidad'].mean(),
            "mediana": self.df['velocidad'].median(),
            "moda": self.df['velocidad'].mode()[0]
        }
        return stats

    def generar_frecuencias(self):
        counts = self.df['color'].value_counts().reset_index()
        counts.columns = ['color', 'absoluta']
        counts['relativa'] = counts['absoluta'] / counts['absoluta'].sum()
        counts['acumulada'] = counts['absoluta'].cumsum()
        return counts

    def crear_graficos(self):
        frecuencias = self.generar_frecuencias()
        
        fig = Figure(figsize=(10, 8), facecolor='#1a1d27')
        axs = fig.subplots(2, 2)
        fig.subplots_adjust(hspace=0.4, wspace=0.3)

        for ax in axs.flat:
            ax.set_facecolor('#1a1d27')
            ax.tick_params(colors='#e8eaf0')
            ax.xaxis.label.set_color('#e8eaf0')
            ax.yaxis.label.set_color('#e8eaf0')
            for spine in ax.spines.values():
                spine.set_edgecolor('#4f8ef7')

        axs[0, 0].bar(frecuencias['color'], frecuencias['absoluta'], color='#4f8ef7')
        axs[0, 0].set_title("Frecuencia Absoluta", color='#e8eaf0')

        axs[0, 1].pie(frecuencias['relativa'], labels=frecuencias['color'], 
                      colors=['#4f8ef7', '#7faeff', '#2a5eb2'], textprops={'color':"#e8eaf0"})
        axs[0, 1].set_title("Frecuencia Relativa", color='#e8eaf0')

        axs[1, 0].plot(frecuencias['color'], frecuencias['acumulada'], marker='o', color='#4f8ef7')
        axs[1, 0].set_title("Frecuencia Acumulada", color='#e8eaf0')

        axs[1, 1].plot(frecuencias['color'], frecuencias['absoluta'], marker='s', color='#4f8ef7')
        axs[1, 1].fill_between(frecuencias['color'], frecuencias['absoluta'], color='#4f8ef7', alpha=0.3)
        axs[1, 1].set_title("Polígono de Frecuencias", color='#e8eaf0')

        buf = io.BytesIO()
        fig.savefig(buf, format="png", facecolor=fig.get_facecolor())
        return base64.b64encode(buf.getbuffer()).decode("ascii")