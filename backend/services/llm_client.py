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