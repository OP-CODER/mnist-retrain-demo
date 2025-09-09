import streamlit as st
import json

st.title("MNIST Model Retraining Metrics")

try:
    with open("metrics.json", "r") as f:
        metrics = json.load(f)

    st.write("Test Loss:", metrics.get("test_loss", "N/A"))
    st.write("Test Accuracy:", metrics.get("test_accuracy", "N/A"))
except Exception as e:
    st.error(f"Could not load metrics file: {e}")
