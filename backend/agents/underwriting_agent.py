from agents.base_agent import BaseAgent
from services.credit_score_service import get_credit_score
from config.rules import MIN_INCOME
from utils.prompt_loader import load_prompt

class UnderwritingAgent(BaseAgent):
    def __init__(self):
        super().__init__("Underwriting Agent")
        self.prompt = load_prompt("underwriting_prompt")

    def process(self, payload):
        score = get_credit_score(payload["customer_id"])

        if payload["monthly_income"] < MIN_INCOME:
            return {"eligible": False, "risk": "high"}

        return {
            "eligible": score >= 650,
            "risk": "low" if score >= 700 else "medium"
        }
