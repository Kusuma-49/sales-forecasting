import streamlit as st

st.title("📄 Report Generation")

if "df" not in st.session_state:
    st.warning("Upload dataset first")
    st.stop()

df = st.session_state["df"]

csv = df.to_csv(index=False)

st.download_button(
    "Download Report",
    csv,
    "sales_report.csv",
    "text/csv"
)