import streamlit as st
from st_excel_table import Table
import pandas as pd
from st_aggrid import AgGrid


def show_raw_data(df, uploaded_file):
    st.subheader("📁 Raw Excel Data (Excel-style Table)")

   
    df = pd.read_excel(uploaded_file)

    AgGrid(df)
