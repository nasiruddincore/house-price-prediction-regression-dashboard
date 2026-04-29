import streamlit as st
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pandas as pd

st.title("🏠 House Price Prediction")

area = st.slider("Area", 500, 5000)
bedrooms = st.slider("Bedrooms", 1, 5)
bathrooms = st.slider("Bathrooms", 1, 4)
age = st.slider("Age", 0, 20)

# Dummy model (for demo)
model = RandomForestRegressor()
X = np.random.rand(100, 4)
y = np.random.rand(100) * 10000000
model.fit(X, y)

if st.button("Predict Price"):
    pred = model.predict([[area, bedrooms, bathrooms, age]])
    st.success(f"Estimated Price: ₹{int(pred[0])}")