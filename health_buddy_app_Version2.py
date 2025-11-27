import streamlit as st
import json
from streamlit.components.v1 import html

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="My Health Buddy 💚",
    page_icon="🌿",
    layout="centered"
)

# -------------------------------------------------
# STYLING
# -------------------------------------------------
page_bg = """
<style>
.stApp {
    background: linear-gradient(135deg,#d4fc79,#96e6a1);
}
div.stButton > button {
    background-color:#2e8b57;
    color:white;
    border-radius:12px;
    padding:10px 20px;
    font-size:16px;
    border:none;
}
div.stButton > button:hover {
    background-color:#256f44;
}
h1 {text-align:center; font-weight:900; color:#064d2c !important;}
h2,h3 {font-weight:800; color:#0b5329 !important;}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# -------------------------------------------------
# FUNCTIONS
# -------------------------------------------------
def bmi_calc(weight, height_cm):
    if height_cm <= 0:
        return None
    h_m = height_cm / 100
    return
