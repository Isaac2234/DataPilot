import streamlit as st
import pandas as pd

def run_loader():
    st.header("Carga de Datos")
    st.write("Sube tu dataset para comenzar. Soportamos CSV, Excel y JSON.")
    
    uploaded_file = st.file_uploader("Arrastra tu archivo aqui", type=["csv", "xlsx", "json"])
    
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            elif uploaded_file.name.endswith('.xlsx'):
                df = pd.read_excel(uploaded_file)
            elif uploaded_file.name.endswith('.json'):
                df = pd.read_json(uploaded_file)
                
            # Guardar en memoria de la sesion
            st.session_state['data'] = df
            st.success("Dataset cargado correctamente en memoria.")
            st.dataframe(df.head())
            
        except Exception as e:
            st.error(f"Ocurrio un error al leer el archivo: {e}")