import streamlit as st
import pandas as pd
from openai import OpenAI

# -----------------------------
# CONFIG
# -----------------------------
st.set_page_config(page_title="Vigía de Datos", layout="wide")

st.title("🧠 Vigía Algorítmico de Datos (Abducción)")
st.caption("Detecta anomalías, genera hipótesis y explica los datos")

# -----------------------------
# OPENROUTER
# -----------------------------
if "OPENROUTER_API_KEY" not in st.secrets:
    st.error("Falta API KEY")
    st.stop()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"]
)

# -----------------------------
# SUBIR ARCHIVO
# -----------------------------
archivo = st.file_uploader("Sube tu archivo Excel", type=["xlsx"])

if archivo:
    df = pd.read_excel(archivo)

    st.subheader("📄 Vista previa")
    st.dataframe(df.head())

    # -----------------------------
    # INFO
    # -----------------------------
    st.subheader("📊 Estructura de datos")
    st.write("Filas:", df.shape[0])
    st.write("Columnas:", df.shape[1])
    st.write("Columnas:", list(df.columns))

    # -----------------------------
    # RESUMEN ABDUCTIVO
    # -----------------------------
    if st.button("🧠 Analizar con lógica abductiva"):

        with st.spinner("Detectando patrones y anomalías..."):

            sample = df.head(30).to_string()

            prompt = f"""
Actúa como un analista experto que utiliza la lógica abductiva de Charles Sanders Peirce.

Dataset (muestra):
{sample}

Tareas:

1. Identifica hechos sorprendentes o anomalías en los datos
2. Genera entre 3 y 5 hipótesis explicativas para cada anomalía
3. Prioriza la hipótesis más plausible (economía de la investigación)
4. Explica por qué esa hipótesis hace que el dato sea "natural"
5. Sugiere qué datos adicionales verificar

Formato:

Hechos sorprendentes:
- ...

Hipótesis:
1.
2.
3.

Hipótesis más plausible:
...

Qué verificar:
...
"""

            response = client.chat.completions.create(
                model="openai/gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )

            st.subheader("🧠 Diagnóstico abductivo")
            st.write(response.choices[0].message.content)

    # -----------------------------
    # CHAT ABDUCTIVO
    # -----------------------------
    st.subheader("💬 Pregunta sobre los datos (modo abductivo)")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    pregunta = st.text_input("Haz una pregunta")

    if st.button("Responder"):

        with st.spinner("Razonando..."):

            sample = df.head(30).to_string()

            prompt = f"""
Actúa como un analista que utiliza abducción (Peirce).

Dataset (muestra):
{sample}

Pregunta:
{pregunta}

Responde:

1. Identificando si hay algo sorprendente
2. Generando hipótesis explicativas
3. Seleccionando la mejor explicación
4. Indicando qué verificar

Sé claro, lógico y orientado a explicación.
"""

            response = client.chat.completions.create(
                model="openai/gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )

            respuesta = response.choices[0].message.content

            st.session_state.chat.append((pregunta, respuesta))

    # Mostrar historial
    for q, r in reversed(st.session_state.chat):
        with st.expander(f"❓ {q}"):
            st.write(r)
