import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.title("TEST LOCAL APP")
st.text("this is a test for a local app")
st.text("imma add an api and a database")

if st.button("Récupérer les données"):
    try:
        # On appelle le service 'api' via son nom de service Docker
        response = requests.get(f"{API_URL}/data")
        st.write(response.json())
    except Exception as e:
        st.error(f"Erreur de connexion à l'API : {e}")

st.chat_input("Taper quelque chose...")

st.markdown("""
<style>
/* Fond général */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    color: #e2e8f0;
}

/* Titres avec dégradé */
h1, h2, h3 {
    background: linear-gradient(90deg, #38bdf8, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

/* Boutons */
.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.4rem;
    font-weight: 600;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

/* Champs de saisie */
.stTextInput input, .stNumberInput input, .stTextArea textarea {
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 10px;
    color: #e2e8f0;
}

/* Masquer le menu et le footer Streamlit */
#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)