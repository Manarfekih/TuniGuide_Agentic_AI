from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
CSS_PATH = BASE_DIR / "styles" / "style.css"
LOGO_PATH = BASE_DIR / "assets" / "logo.png"

def configure_page():
    st.set_page_config(page_title="TuniGuide | Your Tunisia Guide", page_icon="TN", layout="wide", initial_sidebar_state="expanded")

def load_css():
    if CSS_PATH.exists():
        st.markdown(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def get_logo():
    return str(LOGO_PATH) if LOGO_PATH.exists() else None
