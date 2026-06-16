import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]
sys.path.append(str(project_root))

import streamlit as st

from app.main import DocPlaygroundApp


app = DocPlaygroundApp()

st.set_page_config(
    page_title="Doc Playground", 
    layout="wide"
)

st.title("📄 Doc Playground")

st.success(app.start()) 