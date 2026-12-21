import streamlit as st
import joblib
from sklearn.datasets import load_iris

model = joblib.load("model.pkl")
st.title("Iris Flower Predictor")
a = st.slider("Sepal length (cm)", 4.0, 8.0, 5.1)
b = st.slider("Sepal width (cm)", 2.0, 4.5, 3.5)
c = st.slider("Petal length (cm)", 1.0, 7.0, 1.4)
d = st.slider("Petal width (cm)", 0.1, 2.5, 0.2)
result = model.predict([[a, b, c, d]])[0]
st.success(f"Predicted flower: {load_iris().target_names[result]}")
