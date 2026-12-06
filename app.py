import streamlit as st
from transformers import pipeline

st.title("BERT CHECK-IN CLASSIFICATION")

MODEL_ID = "harish2410/bert-checkin-classifier"

classifier = pipeline(
    "text-classification",
    model=MODEL_ID,
    tokenizer=MODEL_ID
)

text = st.text_area("Enter your check-in:")

if st.button("Predict"):
    if text.strip():
        result = classifier(text)
        st.write("Prediction:", result[0]["label"])
        st.write("Confidence:", round(result[0]["score"] * 100, 2), "%")
    else:
        st.warning("Please enter a check-in.")