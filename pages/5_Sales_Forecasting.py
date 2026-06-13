import streamlit as st
import pandas as pd
import joblib
import os

st.title("📈 Sales Forecasting")

if not os.path.exists(
    "models/sales_model.pkl"
):
    st.warning("Train model first")
    st.stop()

model = joblib.load(
    "models/sales_model.pkl"
)

units = st.number_input(
    "Units Sold",
    1,
    1000,
    10
)

inventory = st.number_input(
    "Inventory",
    1,
    1000,
    100
)

lead_time = st.number_input(
    "Lead Time",
    1,
    30,
    5
)

order_cost = st.number_input(
    "Order Cost",
    1,
    5000,
    500
)

holding_cost = st.number_input(
    "Holding Cost",
    1,
    1000,
    50
)

if st.button("Predict Revenue"):

    data = pd.DataFrame([[
        units,
        inventory,
        lead_time,
        order_cost,
        holding_cost
    ]], columns=[
        "Units_Sold",
        "Inventory",
        "Lead_Time",
        "Order_Cost",
        "Holding_Cost"
    ])

    prediction = model.predict(data)

    st.success(
        f"Predicted Revenue: ₹{prediction[0]:,.0f}"
    )