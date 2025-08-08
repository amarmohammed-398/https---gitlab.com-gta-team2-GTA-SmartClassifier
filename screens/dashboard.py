import streamlit as st
import matplotlib.pyplot as plt
from wordcloud import WordCloud

def render_dashboard(df, text_col):
    st.subheader("📊 Dashboard Overview")

    st.sidebar.header("🔍 Filters")
    selected_category = st.sidebar.multiselect("Category", options=["GTA", "EAA"], default=["GTA", "EAA"])
    min_score = st.sidebar.slider("Minimum Score", 0, 100, 0)

    filtered_df = df[df["Category"].isin(selected_category) & (df["Score"] >= min_score)]

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Nominations", len(df))
        st.metric("Filtered Nominations", len(filtered_df))

    with col2:
        category_counts = df["Category"].value_counts()
        fig, ax = plt.subplots()
        ax.pie(category_counts, labels=category_counts.index, autopct="%1.1f%%", startangle=90)
        ax.axis("equal")
        st.pyplot(fig)

    st.subheader("☁️ Word Cloud of High-Scoring Nominations")
    high_quality_text = " ".join(df[df["Score"] > 75][text_col].astype(str).tolist())
    if high_quality_text:
        wordcloud = WordCloud(width=800, height=300, background_color="white").generate(high_quality_text)
        fig_wc, ax_wc = plt.subplots(figsize=(10, 4))
        ax_wc.imshow(wordcloud, interpolation="bilinear")
        ax_wc.axis("off")
        st.pyplot(fig_wc)
    else:
        st.info("No high-scoring nominations to generate word cloud.")

    st.subheader("🔎 Search Nominations")
    search_term = st.text_input("Enter keyword to search:")
    if search_term:
        search_results = filtered_df[filtered_df[text_col].str.contains(search_term, case=False, na=False)]
        st.write(f"Found {len(search_results)} matching nominations:")
        st.dataframe(search_results)
    else:
        st.dataframe(filtered_df)
