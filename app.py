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
col_logo, col_title, col_empty = st.columns([1, 3, 1])

with col_logo:
    st.image("logo.png", width=120)

with col_title:
    st.markdown(
        """
        <div style='text-align: center; margin-top: 10px;'>
            <h1 style='margin-bottom: -5px;'>🌤 WeatherTech Sumatera</h1>
            <p style='color: grey;'>Aplikasi Analisis Data Cuaca Provinsi di Pulau Sumatera • Data BMKG</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")


# ==============================
# SIDEBAR
# ==============================
st.sidebar.header("⚙ Pengaturan")


folder_data = "data"
daftar_file = os.listdir(folder_data)
daftar_provinsi = [file.replace(".csv", "") for file in daftar_file]

provinsi_pilih = st.sidebar.selectbox("📍 Pilih Provinsi", daftar_provinsi)

opsi_grafik = st.sidebar.radio(
    "📊 Pilih Grafik",
    ["Suhu", "Kelembapan", "Keduanya"]
)

st.sidebar.markdown("---")
st.sidebar.info("WeatherTech Sumatera © 2025")

# ==============================
# LOAD DATA 
# ==============================
with st.spinner("Memuat data cuaca…"):
    file_csv = f"{folder_data}/{provinsi_pilih}.csv"
    analyzer = WeatherAnalyzer(file_csv)
    data = analyzer.data

# ==============================
# TAMPILAN UTAMA 
# ==============================
st.subheader(f"📍 Analisis Cuaca Provinsi {provinsi_pilih}")

col1, col2 = st.columns(2)

# ==============================
# GRAFIK
# ==============================

if opsi_grafik == "Suhu":
    left, right = st.columns([1, 1])
    with left:
        st.markdown("### 🌡 Grafik Suhu Harian")
        fig_suhu = analyzer.plot_suhu(data)
        st.plotly_chart(fig_suhu, width="stretch")

elif opsi_grafik == "Kelembapan":
    left, right = st.columns([1, 1])
    with left:
        st.markdown("### 💧 Grafik Kelembapan Harian")
        fig_lembab = analyzer.plot_kelembapan(data)
        st.plotly_chart(fig_lembab, width="stretch")

elif opsi_grafik == "Keduanya":
    left, right = st.columns([1, 1])

    with left:
        st.markdown("### 🌡 Grafik Suhu Harian")
        fig_suhu = analyzer.plot_suhu(data)
        st.plotly_chart(fig_suhu, width="stretch")

    with right:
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

card_style = """
    padding: 18px;
    border-radius: 12px;
    background: linear-gradient(135deg, #1e1f2e 0%, #2b2d42 100%);
    border: 1px solid #3a3d5c;
    color: white;
    text-align: center;
    box-shadow: 0 4px 10px rgba(0,0,0,0.35);
"""

with col3:
    st.markdown(
        f"""
        <div style="{card_style}">
            <h3 style="margin-bottom: 5px;">🔥 Hari Terpanas</h3>
            <p style="font-size: 20px; margin: 0;"><b>{hari_panas}</b></p>
            <p style="font-size: 26px; margin: 0;"><b>{suhu_max}°C</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div style="{card_style}">
            <h3 style="margin-bottom: 5px;">❄ Hari Terdingin</h3>
            <p style="font-size: 20px; margin: 0;"><b>{hari_dingin}</b></p>
            <p style="font-size: 26px; margin: 0;"><b>{suhu_min}°C</b></p>
        </div>
        """,
        unsafe_allow_html=True
    )