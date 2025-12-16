from fastapi import APIRouter
from api.schemas import LoanRequest
from agents.master_agent import MasterAgent

router = APIRouter(prefix="/api")

@router.post("/loan/apply")
def apply_loan(payload: LoanRequest):
    return MasterAgent().start(payload.dict())

@router.post("/loan/accept-counter")
def accept_counter(payload: dict):
    from agents.sanction_agent import SanctionAgent
    return SanctionAgent().run(payload)