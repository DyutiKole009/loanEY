import time
from logs.agent_logger import log_agent
from config.settings import LLM_PROVIDER
from services.llm_client import call_groq

class BaseAgent:
    def __init__(self, name, prompt=None):
        self.name = name
        self.prompt = prompt

    def run(self, payload):
        start = time.time()
        status = "SUCCESS"

        try:
            result = call_groq(self.prompt, payload)
        except Exception as e:
            status = "FAILED"
            result = {"error": str(e)}

        latency = round(time.time() - start, 3)

        # ✅ LOG CORRECTLY (matches signature)
        log_agent(
            agent=self.name,
            latency=latency,
            input_payload=payload,
            output_payload={
                "status": status,
                "result": result
            }
        )

        # ✅ RETURN STRUCTURED RESPONSE
        return {
            "agent": self.name,
            "status": status,
            "latency_sec": latency,
            "output": result
        }
