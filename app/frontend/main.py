import sys
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT_DIR))

from app.services.file_service import save_uploaded_file

st.set_page_config(
    page_title="MeetingIQ",
    page_icon="🎙️",
    layout="wide",
)

st.title("🎙️ MeetingIQ")
st.caption("AI-Powered Meeting Intelligence Platform")

st.markdown("""
Upload meeting recordings and turn them into transcripts, summaries,
action items, decisions, and searchable meeting knowledge.
""")

uploaded_file = st.file_uploader(
    "Upload your meeting recording",
    type=["mp3", "wav", "mp4"],
)

if uploaded_file:
    saved_path = save_uploaded_file(uploaded_file)

    st.success("File uploaded successfully.")
    st.write(f"Saved at: `{saved_path.resolve()}`")