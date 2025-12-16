# loanEY – Agentic AI Loan Processing Backend

An **agentic AI backend** for automated loan processing, built with **Python and FastAPI**, using **Groq with LLaMA 3.1** for prompt-driven reasoning.  
The system follows a **multi-agent architecture** with mocked enterprise integrations for safe, offline evaluation.

---

## Overview

loanEY demonstrates a **modular, explainable, and reliable agentic AI system** for loan workflows.  
It focuses on **agent orchestration**, **hybrid AI + rule execution**, and **audit-friendly decisions**, making it ideal for hackathons and MVP evaluation.

---

## Key Features

- End-to-end loan processing pipeline  
- Multi-agent orchestration (Sales → Verification → Underwriting → Negotiation → Sanction)  
- Prompt-governed reasoning using **Groq with LLaMA 3.1**  
- Explainable approval and rejection decisions  
- Safe fallback to deterministic rule-based logic  
- API-first, backend-only design  

---

## Technology Stack

- **Backend**: Python, FastAPI, Pydantic, Uvicorn  
- **AI**: Google Gemini (`gemini-flash-latest`)  
- **Integrations (Mocked)**: CRM, OCR, Credit Score  

---

## Backend APIs

- **POST /api/loan/apply** – Loan evaluation entry point  
- **POST /api/loan/accept-counter** – Accept negotiated counter-offer  
- **GET /health** – Service health check  

---

## AI Execution Modes

- **Groq Mode** – Prompt-based AI reasoning (applied in the code) 
- **Mock Mode** – Rule-based execution for safe demos  

---

## Notes

- Backend-only system (no frontend)  
- Designed for local or cloud execution  
- Environment variables managed via `.env`  

---

## License

This project is licensed under the MIT License.
