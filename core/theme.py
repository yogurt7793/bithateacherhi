import streamlit as st

def setup():
    st.set_page_config(page_title="BioField Lab",page_icon="⚛️",layout="wide")
    st.markdown('''<style>
    .stApp {background:#061719;color:#d8e9e8} [data-testid="stSidebar"] {background:#092326} h1,h2,h3 {font-family: 'Consolas','Courier New','Malgun Gothic',monospace;letter-spacing:0.02em;color:#9de9dc!important} [data-testid="stMetricValue"] {font-family:Consolas,monospace;color:#63d8c3} .brand {font-family:Consolas,monospace;font-size:36px;font-weight:700;color:#91e3d5;letter-spacing:2px} .sub {color:#8baeb0;letter-spacing:2px;font-size:12px} </style>''',unsafe_allow_html=True)
    st.markdown('<div class="brand">⚛ BIOFIELD LAB</div><div class="sub">PHYSICS / BIOLOGY / PHARMACY / ECOLOGY</div>',unsafe_allow_html=True)
    st.sidebar.caption("MODEL LAB / v2.0 · 이론 시뮬레이션")
    if "runs" not in st.session_state: st.session_state.runs=[]
