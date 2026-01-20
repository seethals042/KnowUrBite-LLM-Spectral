import google.generativeai as genai
import os
from rag_engine import retrieve_knowledge

API_KEY = os.getenv("GOOGLE_API_KEY")

def llm_rag_predict(food, features):
    knowledge = retrieve_knowledge(food)
    mean_abs, peak_int, variance, response = features

    prompt = f"""
You are a food safety expert.

REFERENCE KNOWLEDGE:
{knowledge}

USER SPECTRAL FEATURES:
Mean absorbance: {mean_abs}
Peak intensity: {peak_int}
Spectral variance: {variance}
Key wavelength response: {response}

TASK:
Decide whether the food is PURE or ADULTERATED.
Give decision and reasoning.
"""

    # Try Gemini (online mode)
    try:
        genai.configure(api_key=API_KEY)
        model = genai.GenerativeModel("models/gemini-pro-latest")
        result = model.generate_content(prompt)
        return result.text

    except Exception:
        # Offline RAG fallback (NO API)
        if variance > 0.0012 or mean_abs < 0.0048:
            decision = "ADULTERATED"
            reason = (
                "Spectral instability and reduced absorbance deviate from "
                "expected pure food patterns based on reference knowledge."
            )
        else:
            decision = "PURE"
            reason = (
                "Stable absorbance and low variance align with "
                "reference spectral characteristics of pure food."
            )

        return f"""
Decision: {decision}
Reasoning (Offline RAG):
{reason}
"""
