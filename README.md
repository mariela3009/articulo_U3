# Proyecto Text-to-SQL AI

Este proyecto es parte del artículo sobre cómo construir un generador de consultas SQL usando **Streamlit**, **Hugging Face** y **SQLite**.

## Requisitos

1. Python 3.8 o superior
2. Instalar dependencias:
   ```bash
   pip install streamlit pandas huggingface_hub
   ```

## Instrucciones de uso

1. **Crear la base de datos de prueba:**
   Ejecuta el script de base de datos para generar `sales.db`.
   ```bash
   python database.py
   ```

2. **Iniciar la aplicación web:**
   Ejecuta la app de Streamlit.
   ```bash
   streamlit run app.py
   ```

3. **Interactuar:**
   Abre tu navegador, introduce tu Token de Hugging Face y haz preguntas a la base de datos en español o inglés.
