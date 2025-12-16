from agents.base_agent import BaseAgent
from config.rules import BASE_INTEREST_RATE
from config.constants import APPROVED, REJECTED
from utils.prompt_loader import load_prompt

class SanctionAgent(BaseAgent):
    def __init__(self):
        super().__init__("Sanction Agent")
        self.prompt = load_prompt("sanction_prompt")

    def process(self, payload):
        if not payload.get("eligible", True):
            return {
                "status": REJECTED,
                "approved_amount": 0,
                "interest_rate": 0,
                "emi": 0,
                "reasons": ["Underwriting failed"]
            }

        amount = payload["loan_amount"]
        tenure = payload["tenure_months"]
        interest = BASE_INTEREST_RATE

        emi = int((amount * (1 + interest / 100)) / tenure)

        return {
            "status": APPROVED,
            "approved_amount": amount,
            "interest_rate": interest,
            "emi": emi,
            "reasons": []
        }
