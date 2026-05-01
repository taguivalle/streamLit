import pandas as pd
import numpy as np
import streamlit as st
import time
import requests
from streamlit_lottie import st_lottie  # type: ignore

# import pymongo  # Descomenta cuando configures la conexión

# Configuración de la página
st.set_page_config(
    page_title="Introducción a Demo Streamlit - Grupo Atrium",
    page_icon="Streamlit.ico",
    layout="centered"
)

# Icono + Título usando columnas
col1, col2 = st.columns([1, 4])

with col1:
    st.image("organization.ico", width=80)

with col2:
    st.title("Framework Proyecto Streamlit + MongoDB")

st.write("En este panel veremos los componentes básicos de Streamlit como utilidades aislados")

st.divider()

# Configuración de un botón
st.header("1. Un botón")

if st.button("Haz click aquí"):
    st.success("¡Has pulsado el botón!")
else:
    st.write("Esperando a que pulses...")

# para separar el bloque en el navegador
st.write("---")
# ------------------------------------------------------------------------------

# ahora creamos un ckeckbox
st.header("2. Ckeckbox")
# se crea la variable activado y dentro de esta se coloca el checkbos
activado = st.checkbox(
    "Mostrar el mensaje oculto"
)
if activado:
    st.info(
        "Este mensaje aparece si el Checkboz es activado..."
    )

# para separar el bloque en el navegador
st.write("---")
# ------------------------------------------------------------------------------

# vamos a insertar un selector
st.header("3. Selectbox")

# nuevamente creamos la variable opcion
opcion = st.selectbox(
    "¿Cuál es tu lenguaje favorito?",
    ("Python", "JavaScript", "C++", "Java")
)

st.write(
    f"Excelente has seleccionado: {opcion}"
)
# para separar el bloque en el navegador
st.write("---")
# ------------------------------------------------------------------------------

# vamos a insertar un selector

st.header(
    "Me quedé en el mijnuto 36"
)
