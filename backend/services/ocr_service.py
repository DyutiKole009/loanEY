import json

def extract_text(filename):
    with open("mock_data/ocr_outputs.json") as f:
        return json.load(f).get(filename, "")
