from pydantic import BaseModel

class LoanRequest(BaseModel):
    customer_id: str
    name: str
    phone: str
    email: str
    loan_amount: int
    tenure_months: int
    monthly_income: int
    pan: str
    uploaded_doc: str