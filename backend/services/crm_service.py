import json

def fetch_customer(customer_id):
    with open("mock_data/crm.json") as f:
        return json.load(f)[customer_id]
