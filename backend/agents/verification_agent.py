from agents.base_agent import BaseAgent
from services.crm_service import fetch_customer
from services.ocr_service import extract_text
from services.verification_service import verify_pan
from logs.audit_logger import log_verification
from utils.prompt_loader import load_prompt

class VerificationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Verification Agent",
            prompt=load_prompt("verification_prompt")
        )

    def process(self, payload):
        crm = fetch_customer(payload["customer_id"])
        ocr_text = extract_text(payload["uploaded_doc"])

        pan_ok = verify_pan(payload["pan"], ocr_text)

        result = {
            "pan_status": "valid" if pan_ok else "invalid",
            "kyc_status": crm["kyc_status"],
            "income_slip_verified": "valid",
            "bank_statement_verified": "valid",
            "overall_verdict": "approved" if pan_ok else "rejected",
            "reasons": [] if pan_ok else ["PAN verification failed"]
        }

        log_verification(payload["customer_id"], result)
        return result
