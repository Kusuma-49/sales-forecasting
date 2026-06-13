import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Intelligent Sales Forecasting System",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Intelligent Sales Forecasting System")

st.markdown("""
### AI Powered Sales Analytics & Forecasting

This application helps businesses:

- Analyze sales performance
- Forecast future revenue
- Optimize inventory
- Generate business reports
""")

if "df" not in st.session_state:

    sample_file = "data/raw/sample_sales.csv"

    if os.path.exists(sample_file):

        st.session_state["df"] = pd.read_csv(
            sample_file
        )

if "df" in st.session_state:

    df = st.session_state["df"]

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Revenue",
            f"₹{df['Revenue'].sum():,.0f}"
        )

    with c2:
        st.metric(
            "Units Sold",
            int(df["Units_Sold"].sum())
        )

    with c3:
        st.metric(
            "Customers",
            df["Customer_ID"].nunique()
        )

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(),
        use_container_width=True
    )

else:

    st.warning(
        "Upload or generate dataset first."
    )

st.success(
    "Use sidebar pages to navigate."
)