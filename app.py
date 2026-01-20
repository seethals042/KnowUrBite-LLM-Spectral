import streamlit as st
from llm_ai import llm_rag_predict

st.set_page_config(page_title="AI RAG Spectral Detection")

st.title("🔬 AI-Based Spectral Food Adulteration Detection")

food = st.text_input("Food Product Name")

mean_abs = st.number_input("Mean Absorbance", format="%.6f")
peak_int = st.number_input("Peak Intensity", format="%.6f")
variance = st.number_input("Spectral Variance", format="%.6f")
response = st.number_input("Key Wavelength Response", format="%.6f")

if st.button("Analyze with AI"):
    features = [mean_abs, peak_int, variance, response]

    result = llm_rag_predict(food, features)

    st.subheader("AI Decision")
    st.write(result)

