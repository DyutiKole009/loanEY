from agents.base_agent import BaseAgent
from utils.prompt_loader import load_prompt

class SalesAgent(BaseAgent):
    def __init__(self):
        super().__init__("Sales Agent")
        self.prompt = load_prompt("sales_prompt")

    def process(self, payload):
        payload["intent_valid"] = True
        return payload
