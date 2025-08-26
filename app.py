import streamlit as st
import torch
from model import DanceModel  # import your AI model

# Load the model
model = DanceModel()
model.load_state_dict(torch.load("dance_model.pt"))
model.eval()

st.title("💃 Dancing AI Model")
st.write("Upload music and see AI generate dance moves!")

uploaded_file = st.file_uploader("Upload a music file", type=["mp3", "wav"])

if uploaded_file is not None:
    # Process the music file and generate dance moves
    st.audio(uploaded_file, format="audio/wav")
    st.write("🎶 Generating dance moves...")

    # Dummy output (replace with real AI logic)
    moves = ["Step left", "Step right", "Spin", "Jump"]
    st.write("AI Dance Sequence: ", " → ".join(moves))
