import streamlit as st
from utils.preprocessing import (
    remove_missing_values,
    remove_duplicates,
    convert_date,
    dataset_summary
)

st.title("🧹 Data Preprocessing")

if "df" not in st.session_state:
    st.warning("Please upload dataset first")
    st.stop()

df = st.session_state["df"]

summary = dataset_summary(df)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", summary["Rows"])
c2.metric("Columns", summary["Columns"])
c3.metric("Missing", summary["Missing Values"])
c4.metric("Duplicates", summary["Duplicates"])

st.divider()

if st.button("Remove Missing Values"):
    df = remove_missing_values(df)
    st.session_state["df"] = df
    st.success("Missing values removed")

if st.button("Remove Duplicates"):
    df = remove_duplicates(df)
    st.session_state["df"] = df
    st.success("Duplicates removed")

if st.button("Convert Date Column"):
    df = convert_date(df)
    st.session_state["df"] = df
    st.success("Date converted")

st.dataframe(df.head(20), use_container_width=True)