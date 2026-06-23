import streamlit as st
import pandas as pd

def run_eda():
    st.header("Analisis Exploratorio de Datos (EDA)")
    
    if 'data' not in st.session_state:
        st.warning("Por favor, carga un dataset en la seccion anterior primero.")
        return
        
    df = st.session_state['data']
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Dimensiones del Dataset")
        st.write(f"Filas: {df.shape[0]}")
        st.write(f"Columnas: {df.shape[1]}")
        
    with col2:
        st.subheader("Tipos de Datos")
        st.dataframe(df.dtypes.astype(str))
        
    st.markdown("---")
    st.subheader("Analisis de Calidad")
    
    if st.checkbox("Ver valores nulos por columna"):
        st.write(df.isnull().sum())
        
    if st.checkbox("Ver estadisticas descriptivas (Variables numericas)"):
        st.write(df.describe())