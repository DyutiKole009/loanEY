from fastapi import APIRouter
from typing import Dict

from agents.master_agent import MasterAgent

router = APIRouter()
master_agent = MasterAgent()


@router.post("/analyze")
async def analyze(payload: Dict):
    """
    Runs the agentic workflow and returns
    step-by-step outputs from each agent.
    (DEBUG / PPT endpoint)
    """

    # Convert dict → object (required by MasterAgent)
    class Customer:
        pass

    customer = Customer()
    for k, v in payload.items():
        setattr(customer, k, v)

    # 🔥 IMPORTANT: use simulate(), not start()
    results = master_agent.simulate(customer)

    return {
        "status": "SUCCESS",
        "workflow": results
    }