import json
import os
import re
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-pro")


def _extract_json(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{[\s\S]*?\}", text)
    if match:
        return json.loads(match.group())

    raise ValueError(f"Gemini returned invalid JSON:\n{text}")


def call_gemini(prompt, payload):

    full_prompt = (
        "You are a JSON API. "
        "Always respond with ONLY valid JSON.\n\n"
        f"Instruction:\n{prompt}\n\n"
        f"Data:\n{json.dumps(payload)}"
    )

    response = model.generate_content(
        full_prompt,
        generation_config={
            "temperature": 0
        }
    )

    text = response.text

    if not text:
        raise ValueError("Gemini returned empty response")

    return _extract_json(text)

"""
import json
import os
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def call_groq(prompt, payload):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    prompt
                    + "\n\nIMPORTANT: Respond with ONLY valid JSON. "
                      "No explanation, no markdown, no extra text."
                )
            },
            {
                "role": "user",
                "content": json.dumps(payload)
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Groq returned empty response")

    # 🔐 Safe JSON extraction
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", content, re.DOTALL)
        if match:
            return json.loads(match.group())

        raise ValueError(
            f"Groq returned invalid JSON:\n{content}"
        )
    """
