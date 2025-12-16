# agents/document_agent.py
import os
from typing import Dict, Any

# Uncomment these later when enabling real OCR
# import pytesseract
# from PIL import Image

UPLOAD_DIR = "uploads"
SAMPLE_OCR_FILE = "data/sample_ocr_text.txt"

# Uncomment ONLY when enabling real OCR
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class DocumentAgent:
    """
    DocumentAgent (FREE OCR READY)

    - Tesseract OCR code is present (commented)
    - For now, returns sample extracted text from file
    - Swap to real OCR by uncommenting 2 lines
    """

    def extract(self, file_meta: Dict[str, Any]) -> Dict[str, Any]:
        filename = file_meta.get("filename", "")

        # ---------- MOCK FILE CHECK ----------
        if not filename:
            return {
                "error": "DOCUMENT_NOT_FOUND",
                "message": "No document provided"
            }

        # ======================================================
        # 🔹 SAMPLE OCR MODE (CURRENT)
        # ======================================================
        if not os.path.exists(SAMPLE_OCR_FILE):
            return {
                "error": "SAMPLE_OCR_NOT_FOUND",
                "message": "Sample OCR file missing"
            }

        with open(SAMPLE_OCR_FILE, "r", encoding="utf-8") as f:
            sample_text = f.read()

        return {
            "raw_text": sample_text,
            "source": "sample_text",
            "document_found": True
        }
