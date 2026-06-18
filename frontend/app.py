import streamlit as st

st.set_page_config(
    page_title="Vestaff RAG Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AWS Customer Agreement RAG System")

st.markdown("""
### Welcome

This application allows users to:

- Ask questions about the AWS Customer Agreement
- Retrieve answers using RAG
- View source passages
- Monitor system analytics

Use the navigation menu on the left.
""")

st.info(
    "Before asking questions, run the /ingest endpoint once."
)