import pandas as pd
import plotly.express as px   

class WeatherAnalyzer:
    def __init__(self, filepath):
        self.data = pd.read_csv(filepath)

    def filter_provinsi(self, provinsi):
        return self.data[self.data["Provinsi"] == provinsi]

    def plot_suhu(self, data):
        fig = px.line(
            data,
            x="Hari",
            y="Suhu",
            markers=True,
            title="Grafik Suhu Mingguan"
        )
        return fig

    def plot_kelembapan(self, data):
        fig = px.line(
            data,
            x="Hari",
            y="Kelembapan",
            markers=True,
            title="Grafik Kelembapan Mingguan"
        )
        return fig

    def hari_terpanas(self, data):
        idx = data["Suhu"].idxmax()
        return data.loc[idx, "Hari"], data.loc[idx, "Suhu"]

    def hari_terdingin(self, data):
        idx = data["Suhu"].idxmin()
        return data.loc[idx, "Hari"], data.loc[idx, "Suhu"]