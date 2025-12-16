from agents.base_agent import BaseAgent
from config.rules import BASE_INTEREST_RATE
from utils.prompt_loader import load_prompt

class NegotiationAgent(BaseAgent):
    def __init__(self):
        super().__init__("Negotiation Agent")
        self.prompt = load_prompt("negotiation_prompt")

    def process(self, payload):
        if payload.get("eligible"):
            return {"negotiation_required": False}

        max_affordable = payload["monthly_income"] * 10

        return {
            "negotiation_required": True,
            "counter_offer": {
                "approved_amount": max_affordable,
                "tenure_months": min(payload["tenure_months"] + 12, 60),
                "interest_rate": BASE_INTEREST_RATE + 1.5
            },
            "message": "Counter-offer generated due to affordability constraints"
        }
