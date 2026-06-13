import streamlit as st
import pandas as pd
import os

st.title("📂 Data Upload")

st.write("Upload a CSV dataset or load the sample dataset.")

uploaded_file = st.file_uploader(
    "Choose CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.session_state["df"] = df

    st.success("Dataset Uploaded Successfully")

    st.write("Shape:", df.shape)

    st.dataframe(
        df.head(),
        use_container_width=True
    )

st.divider()

if st.button("Load Sample Dataset"):

    sample_file = "data/raw/sample_sales.csv"

    if os.path.exists(sample_file):

        df = pd.read_csv(sample_file)

        st.session_state["df"] = df

        st.success("Sample Dataset Loaded Successfully")

        st.dataframe(
            df.head(),
            use_container_width=True
        )

    else:

        st.error("Sample dataset not found")