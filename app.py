import streamlit as st
import groq
import os

# Configuración de la página
st.set_page_config(page_title="El Chat de Jorgelin", page_icon="💬")

# Título de la aplicación
st.title("El Chat de Jorgelin")

# Inicializar el historial de chat en session_state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar mensajes del historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input del usuario
if prompt := st.chat_input("¿Cuál es tu pregunta?"):
    # Agregar mensaje del usuario al historial
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Mostrar mensaje del usuario
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Imprimir en terminal el mensaje recibido
    print(f"Usuario: {prompt}")
    
    # Generar respuesta (simulada por ahora)
    response = f"Recibí tu mensaje: '{prompt}'. Esta es una respuesta de ejemplo."
    
    # Imprimir en terminal la respuesta
    print(f"Asistente: {response}")
    
    # Agregar respuesta al historial
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Mostrar respuesta
    with st.chat_message("assistant"):
        st.markdown(response)
