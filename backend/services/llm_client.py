import json
import re
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def call_gemini(prompt: str, payload: dict) -> dict:
    """
    Executes Gemini with strict JSON output enforcement
    """
    model = genai.GenerativeModel("gemini-flash-latest")

    response = model.generate_content(
        f"""
{prompt}

INPUT DATA (JSON):
{json.dumps(payload, indent=2)}

STRICT INSTRUCTIONS:
- Return ONLY valid JSON
- No explanations
- No markdown
"""
    )

    raw_text = response.text.strip()

    # 🔒 Extract JSON safely
    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if not match:
        raise ValueError("Gemini did not return valid JSON")

    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON returned by Gemini")
