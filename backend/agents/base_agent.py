import json
import google.generativeai as genai
from dotenv import load_dotenv
import os
import time
import re

load_dotenv()

# Configure Gemini client using API key from environment
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

class BaseAgent:
    def __init__(self, name: str, model: str, system_prompt: str):
        # Base agent supports configurable LLM models.
        # Future versions may evaluate multiple models and
        # automatically choose the best one per task.
        self.name = name
        self.model = model
        self.system_prompt = system_prompt

    def run(self, payload: dict) -> dict:
        start_time = time.time()

        # Build deterministic prompt with structured input
        prompt = (
            self.system_prompt
            + "\n\nINPUT DATA:\n"
            + json.dumps(payload, indent=2) # Serialize payload into formatted JSON for clear and structured LLM input
            + "\n\nReturn ONLY valid JSON. Do not use markdown or code blocks."
        )

        model = genai.GenerativeModel(self.model)
        response = model.generate_content(prompt)

        if not response.candidates:
            raise RuntimeError(f"{self.name}: No response from Gemini")

        candidate = response.candidates[0]

        if not candidate.content or not candidate.content.parts:
            raise RuntimeError(f"{self.name}: Empty response from Gemini")

        # Extract text safely
        text = ""
        for part in candidate.content.parts:
            if hasattr(part, "text") and part.text:
                text += part.text

        text = text.strip()

        # Remove markdown code fences that may break JSON parsing
        text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"^```\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

        try:
            parsed = json.loads(text)
        except Exception as e:
            raise ValueError(f"{self.name}: Invalid JSON\n{text}") from e

        return {
            "agent": self.name,
            "status": "SUCCESS",
            "latency_sec": round(time.time() - start_time, 3),
            "input_snapshot": payload,   # great for PPT / debugging
            "output": parsed
        }
