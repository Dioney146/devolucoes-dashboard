import streamlit as st
import pandas as pd

# CONFIG
st.set_page_config(layout="wide")

# FUNDO (tema fiscal desfocado)
page_bg = """
<style>
.stApp {
    background-image: url("https://img.freepik.com/free-photo/accounting-finance-business-concept_53876-129818.jpg");
    background-size: cover;
    background-attachment: fixed;
    background-position: center;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

st.title("📊 Demonstrativo de Devoluções")

# LINK DIRETO DA SUA PLANILHA
url = "https://docs.google.com/spreadsheets/d/1YU_IHg5OrDrT0ZuNRJ_R96z45Y165pl72Xa_e72Z09o/export?format=csv"

# CARREGAR DADOS
df = pd.read_csv(url)

# TRATAR VALOR
df["VLTOTAL"] = pd.to_numeric(df["VLTOTAL"], errors="coerce")

# =========================
# FILTROS
# =========================
st.sidebar.header("🔎 Filtros")

cliente = st.sidebar.text_input("Cliente")
motivo_filtro = st.sidebar.text_input("Motivo")

if cliente:
    df = df[df["CLIENTE"].str.contains(cliente, case=False, na=False)]

if motivo_filtro:
    df = df[df["MOTIVO"].str.contains(motivo_filtro, case=False, na=False)]

# =========================
# GRÁFICO 1 - VEÍCULO
# =========================
st.subheader("🚚 Devoluções por Veículo")

graf_veiculo = (
    df.groupby("PLACA")["VLTOTAL"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(graf_veiculo)

# =========================
# GRÁFICO 2 - MOTIVO
# =========================
st.subheader("📌 Devoluções por Motivo")

graf_motivo = (
    df.groupby("MOTIVO")["VLTOTAL"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(graf_motivo)
