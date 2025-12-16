from agents.sales_agent import SalesAgent
from agents.verification_agent import VerificationAgent
from agents.underwriting_agent import UnderwritingAgent
from agents.negotiation_agent import NegotiationAgent
from agents.sanction_agent import SanctionAgent
from config.constants import NEGOTIATION_REQUIRED

class MasterAgent:
    def start(self, payload):
        sales = SalesAgent().run(payload)
        verification = VerificationAgent().run(sales)

        if verification["overall_verdict"] == "rejected":
            return verification

        underwriting = UnderwritingAgent().run({**sales, **verification})

        negotiation = NegotiationAgent().run({**sales, **verification, **underwriting})
        if negotiation.get("negotiation_required"):
            return {
                "status": NEGOTIATION_REQUIRED,
                **negotiation
            }

        return SanctionAgent().run({**sales, **verification, **underwriting})
