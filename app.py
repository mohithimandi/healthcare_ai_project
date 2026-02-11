import streamlit as st
from model import predict_disease

st.title("AI Healthcare Diagnostic Assistant")

st.write("Enter your symptoms below:")

fever = st.checkbox("Fever")
cough = st.checkbox("Cough")
headache = st.checkbox("Headache")
fatigue = st.checkbox("Fatigue")

if st.button("Predict"):
    symptoms = [
        int(fever),
        int(cough),
        int(headache),
        int(fatigue)
    ]

    result = predict_disease(symptoms)

    st.success(f"Predicted Disease: {result}")
    st.info("Please consult a doctor for confirmation.")