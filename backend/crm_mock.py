# crm_mock.py

from fastapi import FastAPI

app = FastAPI(title="Mock CRM Service")

# Simulated CRM database
MOCK_CRM_DB = {
    "ABCDE1234F": {
        "existing_customer": True,
        "kyc_status": "VERIFIED",
        "risk_flag": "LOW"
    },
    "PQRSX5678L": {
        "existing_customer": True,
        "kyc_status": "VERIFIED",
        "risk_flag": "MEDIUM"
    },
    "XYZDE9999Q": {
        "existing_customer": False,
        "kyc_status": "NOT_FOUND",
        "risk_flag": "HIGH"
    }
}


@app.get("/crm/lookup")
def crm_lookup(pan: str):
    """
    Mock CRM lookup by PAN number.
    """

    # Return record if PAN exists
    if pan in MOCK_CRM_DB:
        return MOCK_CRM_DB[pan]

    # Default response for unknown PAN
    return {
        "existing_customer": False,
        "kyc_status": "UNKNOWN",
        "risk_flag": "MEDIUM"
    }
