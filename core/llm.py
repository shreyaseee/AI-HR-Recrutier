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

MODELS = [MODEL, "gemini-2.5-flash-lite"]   # backup model if the first one is overloaded


def ask_llm(prompt: str, retries: int = 4) -> dict:
    """Send a prompt, retry when the server is busy, and return a Python dict."""
    last_error = None
    for attempt in range(retries):
        model = MODELS[0] if attempt < 2 else MODELS[-1]   # last tries use the backup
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
            time.sleep(2 * (attempt + 1))   # wait 2s, 4s, 6s... then try again
    raise last_error