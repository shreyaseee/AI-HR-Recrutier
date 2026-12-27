import os
import json
import time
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

MODEL = "gemini-3.5-flash-lite"
MODELS = [MODEL, "gemini-flash-latest", "gemini-3.5-flash"]   # tried in turn if one is busy   # backup model if the first one is overloaded


def ask_llm(prompt: str, retries: int = 6) -> dict:
    """Send a prompt, rotate models and retry when the server is busy."""
    last_error = None
    for attempt in range(retries):
        model = MODELS[attempt % len(MODELS)]     # a different model on each try
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2,
                ),
            )
            text = response.text.strip()
            text = text.replace("```json", "").replace("```", "").strip()
            return json.loads(text)
        except Exception as e:
            last_error = e
            time.sleep(3 * (attempt + 1))         # wait 3s, 6s, 9s...
    raise last_error