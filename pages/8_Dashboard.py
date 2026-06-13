import streamlit as st
import plotly.express as px

st.title("📊 Executive Dashboard")

if "df" not in st.session_state:
    st.warning("Upload dataset first")
    st.stop()

df = st.session_state["df"]

c1, c2, c3 = st.columns(3)

c1.metric(
    "Revenue",
    f"₹{df['Revenue'].sum():,.0f}"
)

c2.metric(
    "Units Sold",
    int(df["Units_Sold"].sum())
)

c3.metric(
    "Customers",
    df["Customer_ID"].nunique()
)

fig = px.bar(
    df.groupby("Product")["Revenue"]
    .sum()
    .reset_index(),
    x="Product",
    y="Revenue"
)

st.plotly_chart(
    fig,
    use_container_width=True
)