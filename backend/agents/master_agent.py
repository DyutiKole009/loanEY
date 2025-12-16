from typing import Dict, Any

from .sales_agent import SalesAgent
from .verification_agent import VerificationAgent
from .underwriting_agent import UnderwritingAgent
from .sanction_agent import SanctionAgent
from .document_agent import DocumentAgent

import time
import csv
import os
from datetime import datetime

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
CSV_PATH = os.path.join(OUTPUT_DIR, "agent_timings.csv")


class MasterAgent:
    """
    Orchestrates the full loan flow using LLM-based sub-agents.
    Execution order (SEQUENTIAL):
    Sales → Document OCR → Verification → Underwriting → Sanction
    """

    def __init__(self):
        self.sales = SalesAgent()
        self.document_agent = DocumentAgent()
        self.verification = VerificationAgent()
        self.underwriting = UnderwritingAgent()
        self.sanction = SanctionAgent()

    # ---------------- UTILS ----------------
    def _customer_to_dict(self, customer_obj) -> Dict[str, Any]:
        if isinstance(customer_obj, dict):
            return customer_obj
        return {
            k: v for k, v in customer_obj.__dict__.items()
            if not k.startswith("_")
        }

    def _log_agent_timings(self, timings: Dict[str, float]):
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        file_exists = os.path.isfile(CSV_PATH)

        with open(CSV_PATH, mode="a", newline="") as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow([
                    "timestamp",
                    "sales_agent_sec",
                    "document_agent_sec",
                    "verification_agent_sec",
                    "underwriting_agent_sec",
                    "sanction_agent_sec",
                    "total_time_sec"
                ])

            writer.writerow([
                datetime.utcnow().isoformat(),
                timings.get("sales", 0.0),
                timings.get("document", 0.0),
                timings.get("verification", 0.0),
                timings.get("underwriting", 0.0),
                timings.get("sanction", 0.0),
                timings.get("total", 0.0),
            ])

    # ---------------- MAIN ORCHESTRATION ----------------
    def start(self, customer_obj):

        timings = {}
        start_total = time.time()

        customer_dict = self._customer_to_dict(customer_obj)

        # -------- 1. SALES --------
        t0 = time.time()
        sales_result = self.sales.run({"customer": customer_dict})
        timings["sales"] = round(time.time() - t0, 3)
        sales_output = sales_result["output"]

        # -------- 2. DOCUMENT OCR --------
        t0 = time.time()
        doc_data = self.document_agent.extract({
            "filename": customer_dict.get("uploaded_doc", "")
        })
        timings["document"] = round(time.time() - t0, 3)

        # -------- 3. VERIFICATION --------
        t0 = time.time()
        verification_result = self.verification.run({
            "customer": customer_dict,
            "sales_output": sales_output,
            "doc_data": doc_data
        })
        timings["verification"] = round(time.time() - t0, 3)
        verification_output = verification_result["output"]

        # ---- SHORT-CIRCUIT ON VERIFICATION FAILURE ----
        if verification_output.get("overall_verdict") == "rejected":
            t0 = time.time()
            sanction_result = self.sanction.run({
                "customer": customer_dict,
                "verification": verification_output,
                "approved_amount": 0,
                "interest_rate": 0.0,
                "emi": 0.0,
            })
            timings["sanction"] = round(time.time() - t0, 3)
            timings["underwriting"] = 0.0
            timings["total"] = round(time.time() - start_total, 3)

            self._log_agent_timings(timings)
            return sanction_result

        # -------- 4. UNDERWRITING --------
        t0 = time.time()
        underwriting_result = self.underwriting.run({
            "customer": customer_dict,
            "sales_output": sales_output,
            "verification_output": verification_output,
        })
        timings["underwriting"] = round(time.time() - t0, 3)
        underwriting_output = underwriting_result["output"]

        # -------- 5. SANCTION --------
        t0 = time.time()
        sanction_result = self.sanction.run({
            "customer": customer_dict,
            "verification": verification_output,
            "underwriting": underwriting_output,
            "requested_loan_amount": customer_dict.get("loan_amount", 0),
            "requested_tenure_months": customer_dict.get("tenure_months", 0),
        })
        timings["sanction"] = round(time.time() - t0, 3)

        timings["total"] = round(time.time() - start_total, 3)
        self._log_agent_timings(timings)

        return sanction_result
