import streamlit as st
import pandas as pd

def render_dashboard():
    st.set_page_config(page_title="Executive Analytics App", layout="wide")
    st.title("📊 Strategic Executive KPI Dashboard")
    st.write("Welcome to the performance visualization app interface.")

if __name__ == "__main__":
    render_dashboard()