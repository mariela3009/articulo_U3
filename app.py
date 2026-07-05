import streamlit as st
import sqlite3
import pandas as pd
from huggingface_hub import InferenceClient

st.title("🗣️ Text-to-SQL con Hugging Face & Streamlit")
st.write("Convierte tus preguntas en lenguaje natural a consultas SQL automáticamente.")

api_key = st.text_input("Introduce tu token de Hugging Face:", type="password")

# Esquema de la base de datos como contexto para la IA
schema = """
Tabla: products
Columnas: id (INT), name (TEXT), category (TEXT), price (REAL)

Tabla: sales
Columnas: id (INT), product_id (INT), quantity (INT), sale_date (DATE)
"""

with st.expander("Ver Esquema de la Base de Datos"):
    st.code(schema)

question = st.text_input("Haz una pregunta sobre las ventas:", "¿Cuántas Laptops se vendieron en total?")

if st.button("Generar y Ejecutar SQL"):
    if not api_key:
        st.error("Por favor, introduce tu token de Hugging Face.")
    else:
        with st.spinner("Generando consulta SQL..."):
            try:
                client = InferenceClient(token=api_key)
                prompt = f"Given the following SQL schema:\n{schema}\n\nWrite a SQL query to answer this question: {question}\n\nOnly return the SQL code.\nSQL Query:"
                
                # Usamos un modelo open-source rápido y bueno para instrucciones
                response = client.text_generation(prompt, model="mistralai/Mistral-7B-Instruct-v0.2", max_new_tokens=100)
                
                # Limpiamos la salida para obtener solo el SQL
                sql_query = response.split(';')[0].strip().replace('```sql', '').replace('```', '')
                if not sql_query.upper().startswith("SELECT"):
                     sql_query = "SELECT " + sql_query.split("SELECT", 1)[-1]
                
                st.success("Consulta Generada Exitosamente:")
                st.code(sql_query, language="sql")
                
                # Ejecutamos en SQLite
                conn = sqlite3.connect("sales.db")
                df = pd.read_sql_query(sql_query, conn)
                
                st.write("### Resultados:")
                st.dataframe(df)
            except Exception as e:
                st.error(f"Ocurrió un error: {e}")
