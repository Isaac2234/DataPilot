import streamlit as st
from modules import data_loader, eda, modeling

st.set_page_config(page_title="DataPilot", layout="wide")

def main():
    st.title("DataPilot: Tu Asistente y Tutor de Ciencia de Datos")
    st.sidebar.title("Ruta de Navegacion")
    
    # Menu principal
    menu = ["1. Carga de Datos", "2. Exploracion (EDA)", "3. Modelado y Aprendizaje"]
    choice = st.sidebar.radio("Selecciona una etapa", menu)
    
    st.sidebar.markdown("---")
    st.sidebar.info("Plataforma educativa para automatizar y comprender proyectos de Machine Learning.")
    
    # Navegacion
    if choice == "1. Carga de Datos":
        data_loader.run_loader()
    elif choice == "2. Exploracion (EDA)":
        eda.run_eda()
    elif choice == "3. Modelado y Aprendizaje":
        modeling.run_modeling()

if __name__ == "__main__":
    main()