import time
from logs.agent_logger import log_agent
from config.settings import LLM_PROVIDER
from services.llm_client import call_gemini

class BaseAgent:
    def __init__(self, name, prompt=None):
        self.name = name
        self.prompt = prompt

    def run(self, payload):
        start = time.time()

        if self.prompt and LLM_PROVIDER == "gemini":
            try:
                result = call_gemini(self.prompt, payload)
            except Exception as e:
                # 🔁 Safe fallback
                result = self.process(payload)
                result["_fallback_reason"] = str(e)
        else:
            result = self.process(payload)

        latency = round(time.time() - start, 3)
        log_agent(self.name, latency, payload, result)
        return result

    def process(self, payload):
        """
        Rule-based fallback logic (already exists in your agents)
        """
        raise NotImplementedError
