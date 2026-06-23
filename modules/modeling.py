import streamlit as st
import pandas as pd

def run_modeling():
    st.header("Modelado y Aprendizaje Automatico")
    
    if 'data' not in st.session_state:
        st.warning("Carga un dataset para iniciar el modelado.")
        return
        
    df = st.session_state['data']
    
    st.write("Selecciona la tarea que deseas realizar con tus datos:")
    task = st.selectbox("Tarea de Machine Learning", 
                        ["Clasificacion", "Regresion", "Clustering", "Reglas de Asociacion", "Series de Tiempo"])
    
    st.markdown("---")
    
    if task in ["Clasificacion", "Regresion"]:
        handle_supervised(df, task)
    elif task == "Clustering":
        handle_clustering(df)
    else:
        st.info("Modulos de Series de Tiempo y Reglas de Asociacion en construccion.")

def handle_supervised(df, task):
    target_col = st.selectbox("Selecciona la variable objetivo (Target)", df.columns)
    
    if st.button("Validar viabilidad del algoritmo"):
        is_numeric = pd.api.types.is_numeric_dtype(df[target_col])
        unique_vals = df[target_col].nunique()
        
        if task == "Clasificacion":
            if is_numeric and unique_vals > 15:
                st.error("Alerta: Tu variable objetivo tiene muchos valores unicos numericos. Podria ser un problema de Regresion en lugar de Clasificacion.")
            else:
                st.success("Validacion exitosa: La variable objetivo es apta para clasificacion.")
                show_educational_panel("Clasificacion")
                
        elif task == "Regresion":
            if not is_numeric:
                st.error("Error: Para regresion, tu variable objetivo DEBE ser numerica.")
            else:
                st.success("Validacion exitosa: La variable objetivo es continua y apta para regresion.")
                show_educational_panel("Regresion")

def handle_clustering(df):
    st.info("Para clustering no necesitamos variable objetivo (Aprendizaje No Supervisado).")
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    
    if len(numeric_cols) < 2:
        st.error("Necesitas al menos dos variables numericas para aplicar clustering clasico eficientemente.")
    else:
        st.success(f"Se encontraron {len(numeric_cols)} variables numericas utiles para el modelo.")
        show_educational_panel("Clustering")

def show_educational_panel(task_type):
    st.markdown("### Modulo Educativo: Conoce los Algoritmos")
    
    if task_type == "Clasificacion":
        with st.expander("Regresion Logistica"):
            st.write("Predice la probabilidad de que una instancia pertenezca a una clase usando una funcion sigmoide. Ideal para clasificacion binaria base.")
        with st.expander("Random Forest Classifier"):
            st.write("Crea multiples arboles de decision y los hace 'votar'. Es robusto contra el sobreajuste y maneja bien relaciones no lineales.")
            
    elif task_type == "Regresion":
        with st.expander("Regresion Lineal Multiple"):
            st.write("Traza un hiperplano que mejor se ajuste a los datos minimizando el error cuadratico. Asume una relacion lineal entre variables.")
        with st.expander("XGBoost Regressor"):
            st.write("Un algoritmo avanzado de ensamble (Gradient Boosting) que corrige los errores de modelos anteriores de forma secuencial.")
            
    elif task_type == "Clustering":
        with st.expander("K-Means"):
            st.write("Agrupa los datos en 'K' cantidad de clusters, buscando que los datos dentro de un grupo esten lo mas cerca posible de su centro (centroide).")
        with st.expander("DBSCAN"):
            st.write("Agrupa datos basandose en la densidad espacial. Es excelente para encontrar clusters con formas irregulares y detectar ruido (outliers).")