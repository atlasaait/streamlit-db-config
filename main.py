import streamlit as st

st.title("TEST LOCAL APP")
st.text("this is a test for a local app")
st.text("imma add an api and a database")

st.chat_input("Taper quelque chose...")

st.markdown("""
<style>

/* ===== GLOBAL BACKGROUND ===== */

.stApp {
    background: radial-gradient(
        circle at top center,
        #240808 0%,
        #100505 35%,
        #050505 75%,
        #000000 100%
    );
    color: #f5f5f5;
}

/* ===== MAIN CONTAINER ===== */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* ===== HEADERS ===== */

h1, h2, h3 {
    color: #ff3333 !important;
    text-shadow: 0 0 8px rgba(255, 0, 0, 0.6);
    letter-spacing: 1px;
}

h1 {
    border-bottom: 2px solid #ff2020;
    padding-bottom: 12px;
}

/* ===== TEXT ===== */

p, label, span {
    color: #e0e0e0;
}

/* ===== SIDEBAR ===== */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #140606,
        #050505
    );
    border-right: 1px solid #a00000;
    box-shadow: 4px 0 20px rgba(255, 0, 0, 0.15);
}

/* ===== BUTTONS ===== */

.stButton > button {
    background: linear-gradient(135deg, #8b0000, #e00000);
    color: white;
    border: 1px solid #ff3333;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: bold;
    letter-spacing: 1px;
    box-shadow: 0 0 10px rgba(255, 0, 0, 0.25);
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #ff2020;
    border-color: #ff5555;
    box-shadow: 0 0 20px rgba(255, 0, 0, 0.7);
    transform: translateY(-2px);
    color: white;
}

/* ===== INPUTS ===== */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #111111 !important;
    color: white !important;
    border: 1px solid #8b0000 !important;
    border-radius: 8px;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border: 1px solid #ff2222 !important;
    box-shadow: 0 0 10px rgba(255, 0, 0, 0.4) !important;
}

/* ===== SELECTBOX ===== */

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #111111;
    border: 1px solid #8b0000;
    border-radius: 8px;
    color: white;
}

/* ===== METRICS ===== */

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #180808, #090909);
    border: 1px solid #a00000;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 0 12px rgba(255, 0, 0, 0.15);
}

[data-testid="stMetricValue"] {
    color: #ff3333;
    text-shadow: 0 0 8px rgba(255, 0, 0, 0.5);
}

/* ===== DATAFRAMES ===== */

[data-testid="stDataFrame"] {
    border: 1px solid #a00000;
    border-radius: 10px;
    overflow: hidden;
}

/* ===== ALERTS ===== */

[data-testid="stAlert"] {
    background-color: #1a0808;
    border: 1px solid #b30000;
    border-radius: 8px;
    color: white;
}

/* ===== DIVIDERS ===== */

hr {
    border-color: #8b0000;
    box-shadow: 0 0 5px rgba(255, 0, 0, 0.4);
}

/* ===== SCROLLBAR ===== */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #050505;
}

::-webkit-scrollbar-thumb {
    background: #8b0000;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #ff2222;
}

/* ===== ANIMATION ===== */

.stButton > button,
[data-testid="stMetric"] {
    transition: all 0.3s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #ff3333;
    box-shadow: 0 0 18px rgba(255, 0, 0, 0.35);
    transform: translateY(-3px);
}

</style>
""", unsafe_allow_html=True)
