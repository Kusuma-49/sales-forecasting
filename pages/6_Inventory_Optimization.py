import streamlit as st
from utils.inventory import calculate_eoq

st.title("📦 Inventory Optimization")

demand = st.number_input(
    "Annual Demand",
    100
)

ordering_cost = st.number_input(
    "Ordering Cost",
    100
)

holding_cost = st.number_input(
    "Holding Cost",
    10
)

if st.button("Calculate EOQ"):

    eoq = calculate_eoq(
        demand,
        ordering_cost,
        holding_cost
    )

    st.success(
        f"EOQ = {eoq:.2f}"
    )