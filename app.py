
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("dhaka_load_model.pkl")
features = joblib.load("dhaka_features.pkl")

# Page configuration
st.set_page_config(
    page_title="Dhaka Load Forecast",
    page_icon="⚡",
    layout="centered"
)

st.title("⚡ Dhaka Load Shedding Prediction")

st.write(
    "Predict estimated Dhaka Load Shedding in MW"
)

st.divider()

st.subheader("Enter Previous Load Information")

# Prediction date
date = st.date_input("Prediction Date")

# Previous load information
lag_1 = st.number_input(
    "Previous Day Load (MW)",
    min_value=0.0,
    value=0.0
)

lag_2 = st.number_input(
    "Load 2 Days Ago (MW)",
    min_value=0.0,
    value=0.0
)

lag_7 = st.number_input(
    "Load 7 Days Ago (MW)",
    min_value=0.0,
    value=0.0
)

rolling_7 = st.number_input(
    "Previous 7 Days Average Load (MW)",
    min_value=0.0,
    value=0.0
)

# Prediction button
if st.button("Predict Load Shedding"):

    input_data = pd.DataFrame([{
        "Day": date.day,
        "Month": date.month,
        "DayOfWeek": date.weekday(),
        "Load_lag_1": lag_1,
        "Load_lag_2": lag_2,
        "Load_lag_7": lag_7,
        "Load_rolling_7": rolling_7
    }])[features]

    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed!")

    st.metric(
        "Predicted Load Shedding",
        f"{max(0, prediction):.2f} MW"
    )

    st.caption(
        "Experimental estimate, not an official forecast."
    )
