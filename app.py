import streamlit as st
from google import genai
from google.genai import types

# =====================================================================
# 1. CONFIGURACIÓN DE LA PÁGINA VISUAL
# =====================================================================
st.set_page_config(
    page_title="Mentor de Pensamiento Sistémico | Universidad Amarilo",
    page_icon="🎓",
    layout="centered"
)

st.title("🏛️ Mentor de Pensamiento Sistémico")
st.markdown("### **Universidad Amarilo**")
st.write("Bienvenido. Este espacio está diseñado para guiarte a través de los principios del pensamiento sistémico.")
st.divider()

# =====================================================================
# 2. ENCENDIDO DEL MOTOR Y LA CAJA FUERTE DE MEMORIA
# =====================================================================
GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]

# Si el mensajero de Google no está en la caja fuerte, lo creamos y lo guardamos
if "cliente_google" not in st.session_state:
    # 1. Guardamos al mensajero en la memoria
    st.session_state.cliente_google = genai.Client(api_key=GOOGLE_API_KEY)
    
    # 2. Iniciamos el chat usando a ese mensajero guardado
    st.session_state.chat_session = st.session_state.cliente_google.chats.create(
        model="gemini-3-flash-preview",
        config=types.GenerateContentConfig(
            system_instruction="Eres el Mentor de Pensamiento Sistémico de la Universidad Grupo Amarilo. Habla de forma clara y motivadora."
        )
    )
    
    # 3. Mensaje inicial visual
    st.session_state.mensajes_visuales = [
        {"role": "assistant", "content": "¡Hola! Soy tu Mentor de Pensamiento Sistémico. ¿Qué desafío te gustaría analizar hoy?"}
    ]

# Dibujar los mensajes en la pantalla cada vez que la página se recarga
for mensaje in st.session_state.mensajes_visuales:
    with st.chat_message(mensaje["role"]):
        st.markdown(mensaje["content"])

# =====================================================================
# 3. CAJA INFERIOR Y RESPUESTA DE LA IA
# =====================================================================
if prompt := st.chat_input("Escribe tu pregunta o escenario aquí..."):
    
    # Guardar y mostrar tu pregunta
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.mensajes_visuales.append({"role": "user", "content": prompt})
    
    # Enviar a Google AI y mostrar la respuesta
    with st.chat_message("assistant"):
        respuesta_ia = st.session_state.chat_session.send_message(prompt)
        st.markdown(respuesta_ia.text)
        
    st.session_state.mensajes_visuales.append({"role": "assistant", "content": respuesta_ia.text})