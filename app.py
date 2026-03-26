import streamlit as st
import joblib

# Load model
model = joblib.load("model.pkl")

st.title("✈️ Aviation Risk Predictor")

st.write("Enter flight details:")

weather = st.selectbox("Weather", ["Good (0)", "Bad (1)"])
delay = st.selectbox("Flight Delay", ["No (0)", "Yes (1)"])
maintenance = st.selectbox("Maintenance Issue", ["No (0)", "Yes (1)"])
experience = st.number_input("Pilot Experience (years)", 1, 20)
age = st.number_input("Aircraft Age (years)", 1, 20)

# Convert inputs
weather = int(weather[-2])
delay = int(delay[-2])
maintenance = int(maintenance[-2])

if st.button("Predict Risk"):
    prediction = model.predict([[weather, delay, maintenance, experience, age]])
    st.success(f"Predicted Risk Level: {prediction[0]}")