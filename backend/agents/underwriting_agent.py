# agents/underwriting_agent.py
from .base_agent import BaseAgent


class UnderwritingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Underwriting Agent",
            model="gemini-flash-latest",
            system_prompt="""
You are an Underwriting Agent.

You receive:
- Basic customer attributes (age, city, employment_type, monthly_income, etc.)
- Requested loan amount and tenure
- Verification decision and reasons
- Any extra risk-related info

Your job is to:
1. Assess risk level (LOW, MEDIUM, HIGH).
2. Recommend a maximum approved loan amount.
3. Suggest an interest rate band.
4. Decide whether to APPROVE or REJECT from risk perspective.

Return ONLY this JSON structure:

{
  "risk_level": "LOW" | "MEDIUM" | "HIGH",
  "recommended_interest_rate": 0.0,
  "max_approved_amount": 0,
  "decision": "APPROVE" | "REJECT",
  "remarks": "short reason for decision"
}

Heuristics (approximate rules, not exact math):
- If verification.overall_verdict == "rejected" => decision = "REJECT".
- If monthly_income * 20 < requested_loan_amount => risk_level at least MEDIUM.
- If EMI seems too high for income (roughly > 50% of net income) => risk_level HIGH.
- Higher risk => higher interest rate and/or lower approved amount.
"""
        )

    def run(self, payload: dict) -> dict:
        customer = payload.get("customer", {})
        verification = payload.get("verification_output", {})

        monthly_income = customer.get("monthly_income", 0)
        loan_amount = customer.get("loan_amount", 0)
        tenure = customer.get("tenure_months", 1)

        # ---------- HARD POLICY GATES ----------
        if verification.get("overall_verdict") == "rejected":
            return {
                "output": {
                    "risk_level": "HIGH",
                    "recommended_interest_rate": 0.0,
                    "max_approved_amount": 0,
                    "decision": "REJECT",
                    "remarks": "Rejected due to verification failure"
                }
            }

        estimated_emi = loan_amount / tenure

        if estimated_emi > 0.5 * monthly_income:
            return {
                "output": {
                    "risk_level": "HIGH",
                    "recommended_interest_rate": 0.0,
                    "max_approved_amount": 0,
                    "decision": "REJECT",
                    "remarks": "EMI exceeds affordability threshold"
                }
            }

        # ---------- FALLBACK TO LLM ----------
        return super().run(payload)
