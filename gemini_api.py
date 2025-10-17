import os
import json
from tenacity import retry, stop_after_attempt, wait_exponential
from dotenv import load_dotenv
import google.generativeai as genai
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE, JSON_FORMAT_INSTRUCTIONS

load_dotenv()

# Configure Gemini
_api_key = os.getenv("GEMINI_API_KEY", "")
if not _api_key:
    raise RuntimeError("GEMINI_API_KEY not set. Set it in the cell below or create a .env with GEMINI_API_KEY=<your_key>.")

genai.configure(api_key=_api_key)
MODEL_NAME = "gemini-1.5-flash"

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def reconstruct_text(fragment: str) -> dict:
    ""Calls Gemini to reconstruct text and returns a dict with keys:
    reconstructed_text, confidence, reasoning, suggested_queries
    ""
    model = genai.GenerativeModel(MODEL_NAME)

    user_prompt = USER_PROMPT_TEMPLATE.format(
        fragment=fragment.strip(),
        json_instructions=JSON_FORMAT_INSTRUCTIONS
    )

    response = model.generate_content([
        {"role": "system", "parts": [SYSTEM_PROMPT]},
        {"role": "user", "parts": [user_prompt]},
    ])

    # Extract text
    text = response.text if hasattr(response, "text") else str(response)

    # Try parsing as JSON; if model returns extra text, find first JSON block
    try:
        return json.loads(text)
    except Exception:
        # Fallback: find first { ... }
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            candidate = text[start:end+1]
            return json.loads(candidate)
        raise ValueError("Failed to parse Gemini response as JSON. Raw response:
" + text)
