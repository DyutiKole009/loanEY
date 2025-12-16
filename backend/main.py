from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="Agentic AI Loan Processing Backend")

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "OK"}