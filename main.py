import streamlit as st
import pandas as pd
from screens.dashboard import render_dashboard
from screens.spreadsheet import show_raw_data
from screens.chatbot import chat_interface
from screens.utils.data_analysis import classify_nomination, score_nomination

st.set_page_config(page_title="GTA EAA Tool", layout="wide")
st.image("assets/Barclays_Logo_CMYK_Cyan.png", width=250)
st.title("🏆 GTA & EAA Nominator")

uploaded_file = st.file_uploader("📂 Choose an Excel file", type=["xlsx", "xls"])

# Scoring sliders
st.sidebar.header("🔧 Scoring Weights")
clarity_weight = st.sidebar.slider("Clarity", 0.0, 1.0, 0.25)
evidence_weight = st.sidebar.slider("Evidence", 0.0, 1.0, 0.25)
alignment_weight = st.sidebar.slider("Alignment", 0.0, 1.0, 0.25)
originality_weight = st.sidebar.slider("Originality", 0.0, 1.0, 0.25)

total_weight = clarity_weight + evidence_weight + alignment_weight + originality_weight
if total_weight == 0:
    total_weight = 1.0

if uploaded_file:
    file_ext = uploaded_file.name.split(".")[-1]
    engine = "openpyxl" if file_ext == "xlsx" else "xlrd"
    df = pd.read_excel(uploaded_file, engine=engine)

    df.columns = [str(col) for col in df.columns]
    text_col = df.columns[0]
    df["Category"] = df[text_col].astype(str).apply(classify_nomination)
    df["Score"] = df[text_col].astype(str).apply(
        lambda text: score_nomination(text, clarity_weight, evidence_weight, alignment_weight, originality_weight, total_weight)
    )

    tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📁 Raw Data", "🤖 Chatbot"])

    with tab1:
        render_dashboard(df, text_col)

    with tab2:
        show_raw_data(df, uploaded_file)

    with tab3:
        chat_interface(df)
else:
    st.info("Please upload an Excel file to begin.")
