import streamlit as st
from screens.utils.chatbot_tools import placeholder_chat_response


def chat_interface(df):
    st.subheader("🤖 Ask Questions About Your Data")
    user_input = st.text_input("Enter your question:")
    if user_input:
        response = placeholder_chat_response(user_input, df)
        st.write("Chatbot response:")
        st.write(response)
