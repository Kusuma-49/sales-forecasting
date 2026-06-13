import streamlit as st
from utils.forecasting import train_model

st.title("🤖 Model Training")

if "df" not in st.session_state:
    st.warning("Upload dataset first")
    st.stop()

df = st.session_state["df"]

if st.button("Train Model"):

    score = train_model(df)

    st.success("Model Trained Successfully")

    st.metric(
        "R² Score",
        round(score, 3)
    )