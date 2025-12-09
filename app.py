# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 16:55:14 2025

@author: carog
"""

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Descarga Matriz Nine-Box",
    layout="wide"
)

# =========================
# CARGAR DATOS
# =========================
df = pd.read_excel("ninebox_powerbi.xlsx")

st.title("📊 Analítica de Talento – Descarga de Matriz")

# =========================
# FILTROS
# =========================
col1, col2, col3, col4 = st.columns(4)

with col1:
    tienda = st.selectbox(
        "TIENDA",
        ["Todas"] + sorted(df["TIENDA"].dropna().unique())
    )

with col2:
    cluster = st.selectbox(
        "CLUSTER",
        ["Todos"] + sorted(df["CLUSTER_PAM"].dropna().unique())
    )

with col3:
    prioridad = st.selectbox(
        "PRIORIDAD RETENCIÓN",
        ["Todas"] + sorted(df["PRIORIDAD_RETENCION"].dropna().unique())
    )

with col4:
    cargo = st.selectbox(
        "CARGO",
        ["Todos"] + sorted(df["NOMBRE_CARGO"].dropna().unique())
    )

# =========================
# APLICAR FILTROS
# =========================
df_f = df.copy()

if tienda != "Todas":
    df_f = df_f[df_f["TIENDA"] == tienda]

if cluster != "Todos":
    df_f = df_f[df_f["CLUSTER_PAM"] == cluster]

if prioridad != "Todas":
    df_f = df_f[df_f["PRIORIDAD_RETENCION"] == prioridad]

if cargo != "Todos":
    df_f = df_f[df_f["NOMBRE_CARGO"] == cargo]

# =========================
# MOSTRAR MATRIZ
# =========================
st.dataframe(
    df_f[
        [
            "ID_EMPLEADO",
            "segmento_riesgo",
            "PRIORIDAD_RETENCION",
            "CLUSTER_PAM",
            "Resumen del Perfil",
            "Estrategias de Retención",
            "Áreas de RRHH que deben actuar"
        ]
    ],
    use_container_width=True
)

# =========================
# DESCARGA A EXCEL
# =========================
st.download_button(
    label="📥 Descargar matriz a Excel",
    data=df_f[
        [
            "ID_EMPLEADO",
            "segmento_riesgo",
            "PRIORIDAD_RETENCION",
            "CLUSTER_PAM",
            "Resumen del Perfil",
            "Estrategias de Retención",
            "Áreas de RRHH que deben actuar"
        ]
    ].to_excel(index=False),
    file_name="matriz_ninebox.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
