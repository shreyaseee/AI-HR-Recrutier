import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.5-flash-lite"   # change only this line if the model name changes
def _get_key():
    key = os.getenv("API_KEY")
    if key:
        return key
    try:
        import streamlit as st
        return st.secrets["API_KEY"]
    except Exception:
        return None

client = genai.Client(api_key=_get_key())

def ask_llm(prompt: str) -> dict:
    """Send a prompt and get back a Python dict (the model is told to reply in JSON)."""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.2,   # low = more consistent scoring
        ),
    )
    text = response.text.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)