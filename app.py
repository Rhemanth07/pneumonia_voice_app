import streamlit as st

st.title("Pneumonia Voice Detection Demo")

uploaded_file = st.file_uploader(
    "Upload cough / breathing audio",
    type=["wav", "mp3", "ogg"]
)

if uploaded_file is not None:
    st.audio(uploaded_file, format="audio/wav")

if st.button("Analyze"):
    # TODO: call model here later
    st.write("Prediction: Pneumonia (demo only)")

