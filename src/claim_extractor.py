import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

def extract_claim(text: str) -> str:
    """Use Gemini to extract the main factual claim from a paragraph."""
    api_key = "AIzaSyDQR1o_sPNko4HNALQgPK0fRT-Zxt74oVs"
    if not api_key:
        raise ValueError("❌ GEMINI_API_KEY not found in .env file.")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    prompt = (
        "Extract the main factual claim from the following paragraph. "
        "Return only one neutral sentence that states the claim clearly.\n\n"
        f"Paragraph:\n{text}"
    )

    response = model.generate_content(prompt)
    return response.text.strip()
