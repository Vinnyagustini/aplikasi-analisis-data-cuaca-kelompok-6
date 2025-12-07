import pandas as pd
import os

DATA_FOLDER = "data"

def get_daftar_provinsi():
    files = os.listdir(DATA_FOLDER)
    provinsi = [f.replace(".csv", "").replace("_", " ") for f in files]
    return provinsi

def load_data_provinsi(nama_provinsi):
    filename = nama_provinsi.replace(" ", "_") + ".csv"
    filepath = os.path.join(DATA_FOLDER, filename)
    return pd.read_csv(filepath)