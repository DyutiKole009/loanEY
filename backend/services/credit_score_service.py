import json

def get_credit_score(customer_id):
    with open("mock_data/credit_scores.json") as f:
        data = json.load(f)
    return data.get(customer_id, 700)
