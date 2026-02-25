import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Hospital Executive Overview", layout="wide")

st.markdown("""
    <style>
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.08);
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)
FILE_PATH = r"C:\Users\amees\Downloads\Hospital_Management_Master_14Sheets_20k.xlsx"

@st.cache_data
def load_data(path):
    if not os.path.exists(path):
        return None
    xl = pd.ExcelFile(path, engine='openpyxl')
    sheets = {name.lower().strip(): xl.parse(name) for name in xl.sheet_names}
    for s in sheets:
        sheets[s].columns = [str(c).lower().strip().replace(" ", "_") for c in sheets[s].columns]
    return sheets

data = load_data(FILE_PATH)

if not data:
    st.error("Excel File Not Found! Check file path.")
    st.stop()
df_patients = data.get('patients', pd.DataFrame())
df_appointments = data.get('appointment', pd.DataFrame())
df_admissions = data.get('roomrecords', pd.DataFrame())  # Using roomrecords as admissions data

st.title(" Executive Overview & KPIs")

st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(" Total Patients", f"{len(df_patients):,}")

with col2:
    st.metric(" Appointments", f"{len(df_appointments):,}")

with col3:
    st.metric(" Admissions", f"{len(df_admissions):,}")
