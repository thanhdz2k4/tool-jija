"""
Jija Tool - Entry Point
Chạy: streamlit run src/app.py
"""
import streamlit as st

st.set_page_config(
    page_title="Jija Tool",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Redirect to Login page
st.switch_page("pages/1_Login.py")
