from pydantic import BaseModel

class LoanResult(BaseModel):
    status: str
    approved_amount: float | None
    interest_rate: float | None
    emi: float | None
    credit_score: int | None
    remarks: str
