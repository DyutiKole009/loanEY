from pydantic import BaseModel
from typing import Optional

class StartRequest(BaseModel):
    customer_id: str
    name: str
    phone: str
    email: str

    loan_amount: float
    tenure_months: int
    monthly_income: float
    pan: str # Permanent Account Number used as primary identity for KYC verification

    # Reference to uploaded KYC document used for OCR and identity verification
    uploaded_doc: Optional[str] = None      