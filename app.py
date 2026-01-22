import pandas as pd
import numpy as np
import streamlit as st

# interactive house price prediction model with Streamlit
# Load pre-trained model (dummy model for illustration)
def load_model():
    # In a real scenario, you would load a pre-trained model from a file
    # Here we create a dummy model that predicts price based on area and number of rooms
    def model(features):
        base_price = 50000
        price = base_price + (features['area'] * 300) + (features['rooms'] * 10000)
        return price
    return model
model = load_model()
st.title("House Price Prediction")
st.write("Predict house prices based on various features.")
# Input features
area = st.number_input("Area (in square feet)", min_value=100, max_value=10000, value=500)
rooms = st.number_input("Number of Rooms", min_value=1, max_value=20, value=3)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=10, value=2)
location = st.selectbox("Location", ["Downtown", "Suburb", "Rural"])
age = st.number_input("Age of the House (in years)", min_value=0, max_value=100, value=10)
# Prepare features for prediction 
features = {
    "area": area,
    "rooms": rooms,
    "bathrooms": bathrooms,
    "location": location,
    "age": age
}
# Predict button
if st.button("Predict Price"):
    price = model(features)
    st.success(f"The predicted house price is: ${price:,.2f}")
    