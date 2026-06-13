import streamlit as st
import plotly.express as px

st.title("📊 Exploratory Data Analysis")

if "df" not in st.session_state:
    st.warning("Upload dataset first")
    st.stop()

df = st.session_state["df"]

st.dataframe(df.head())

product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    product_revenue,
    x="Product",
    y="Revenue",
    color="Revenue"
)

st.plotly_chart(fig1, use_container_width=True)

region_revenue = (
    df.groupby("Region")["Revenue"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    region_revenue,
    names="Region",
    values="Revenue"
)

st.plotly_chart(fig2, use_container_width=True)