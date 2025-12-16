# main.py
import sys
import os
import uuid
import shutil

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, UploadFile, File
from models.start_request import StartRequest
from agents.master_agent import MasterAgent

# --------------------------------------------------
# APP SETUP
# --------------------------------------------------
app = FastAPI(title="Agentic Personal Loan Prototype — stdio.h (LLM-only Agents)")

# Initialize MasterAgent
master_agent = MasterAgent()

# Upload directory
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# --------------------------------------------------
# 1️⃣ DOCUMENT UPLOAD ENDPOINT (FIXED)
# --------------------------------------------------
@app.post("/upload_document")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document (image).
    Saves file to backend and returns filename.
    """

    # Create unique filename
    uploaded_doc = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, uploaded_doc)

    # 🔥 SAVE FILE TO DISK (THIS WAS MISSING)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "message": "Document uploaded successfully",
        "uploaded_doc": uploaded_doc,
        "file_path": file_path,
        "original_name": file.filename,
        "content_type": file.content_type
    }


# --------------------------------------------------
# 2️⃣ MAIN WORKFLOW
# --------------------------------------------------
@app.post("/start", response_model=dict)
def start_workflow(req: StartRequest):
    """
    Runs the full agentic workflow.
    """

    class Customer:
        pass

    customer = Customer()
    for k, v in req.model_dump().items():
        setattr(customer, k, v)

    final_result = master_agent.start(customer)
    return final_result


# --------------------------------------------------
# 3️⃣ DEBUG / DEMO ENDPOINT
# --------------------------------------------------
@app.post("/simulate_agents", response_model=dict)
def simulate_agents(req: StartRequest):
    """
    Shows outputs from each agent.
    """

    class Customer:
        pass

    customer = Customer()
    for k, v in req.model_dump().items():
        setattr(customer, k, v)

    outputs = master_agent.simulate_agents(customer)
    return outputs
