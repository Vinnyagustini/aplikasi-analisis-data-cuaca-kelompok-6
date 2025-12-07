import streamlit as st
import pandas as pd
import plotly.express as px
import os
from weather_analyzer import WeatherAnalyzer

# ==============================
# KONFIGURASI HALAMAN
# ==============================
st.set_page_config(
    page_title="WeatherTech Sumatera",
    page_icon="⛅",
    layout="wide"
)

# ==============================
# LOGO & JUDUL
# ==============================
st.image("logo.png", width=150)
st.title("🌤 WeatherTech Sumatera")
st.markdown("Aplikasi Analisis Data Cuaca Provinsi di Pulau Sumatera Berbasis Data BMKG")

st.markdown("---")


# ==============================
# SIDEBAR (MENU SAMPING)
# ==============================
st.sidebar.header("⚙ Pengaturan")

# Ambil semua file CSV dari folder data
folder_data = "data"
daftar_file = os.listdir(folder_data)
daftar_provinsi = [file.replace(".csv", "") for file in daftar_file]

provinsi_pilih = st.sidebar.selectbox(
    "📍 Pilih Provinsi",
    daftar_provinsi
)

opsi_grafik = st.sidebar.radio(
    "📊 Pilih Grafik",
    ["Suhu", "Kelembapan", "Keduanya"]
)

st.sidebar.markdown("---")
st.sidebar.info("WeatherTech Sumatera © 2025")

# ==============================
# LOAD DATA SESUAI PROVINSI
# ==============================
file_csv = f"{folder_data}/{provinsi_pilih}.csv"
analyzer = WeatherAnalyzer(file_csv)
data = analyzer.data

# ==============================
# TAMPILAN UTAMA
# ==============================
st.subheader(f"📍 Analisis Cuaca Provinsi {provinsi_pilih}")

col1, col2 = st.columns(2)

# ==============================
# GRAFIK SUHU
# ==============================
if opsi_grafik in ["Suhu", "Keduanya"]:
    with col1:
        st.markdown("### 🌡 Grafik Suhu Harian")
        fig_suhu = analyzer.plot_suhu(data)
        st.plotly_chart(fig_suhu, width="stretch")

# ==============================
# GRAFIK KELEMBABAN
# ==============================
if opsi_grafik in ["Kelembapan", "Keduanya"]:
    with col2:
        st.markdown("### 💧 Grafik Kelembapan Harian")
        fig_lembab = analyzer.plot_kelembapan(data)
        st.plotly_chart(fig_lembab, width="stretch")

# ==============================
# ANALISIS OTOMATIS
# ==============================
st.markdown("---")
st.subheader("📌 Ringkasan Analisis")

hari_panas, suhu_max = analyzer.hari_terpanas(data)
hari_dingin, suhu_min = analyzer.hari_terdingin(data)

col3, col4 = st.columns(2)

with col3:
    st.success(f"🔥 Hari Terpanas: {hari_panas} ({suhu_max}°C)")

with col4:
    st.info(f"❄ Hari Terdingin: {hari_dingin} ({suhu_min}°C)")