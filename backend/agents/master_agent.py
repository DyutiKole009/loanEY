from agents.sales_agent import SalesAgent
from agents.verification_agent import VerificationAgent
from agents.underwriting_agent import UnderwritingAgent
from agents.negotiation_agent import NegotiationAgent
from agents.sanction_agent import SanctionAgent
from config.constants import NEGOTIATION_REQUIRED

class MasterAgent:
    def start(self, payload):
        sales = SalesAgent().run(payload)
        sales_out = sales.get("output", {})

        verification = VerificationAgent().run(sales_out)
        verification_out = verification.get("output", {})

        if verification_out.get("overall_verdict") == "rejected":
            return verification

        underwriting = UnderwritingAgent().run({
            **sales_out,
            **verification_out
        })
        underwriting_out = underwriting.get("output", {})

        negotiation = NegotiationAgent().run({
            **sales_out,
            **verification_out,
            **underwriting_out
        })
        negotiation_out = negotiation.get("output", {})

        if negotiation_out.get("negotiation_required"):
            return {
                "status": NEGOTIATION_REQUIRED,
                **negotiation_out
            }

        return SanctionAgent().run({
            **sales_out,
            **verification_out,
            **underwriting_out
        })
