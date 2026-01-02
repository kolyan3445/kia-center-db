from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Test data
supplier_data = {
    "supply_date": "2025-12-31",
    "total_amount": 1000.0,
    "inn": "test",
    "address": "test",
    "name": "test",
    "passport": "test",
    "phone": "test",
    "birth_date": "2000-01-01T00:00:00",
    "email": "test@test.com"
}

warehouse_data = {
    "quantity": 10,
    "acceptance_date": "2025-12-31",
    "item_type": "test",
    "name": "test",
    "supplier_id": 1
}

service_data = {
    "name": "test",
    "price": 100.0,
    "warehouse_id": 1
}

buyer_data = {
    "personal_discount_percent": 10,
    "name": "test",
    "birth_date": "2000-01-01T00:00:00",
    "phone": "test",
    "email": "test@test.com"
}

employee_data = {
    "salary": 1000.0,
    "position": "test",
    "department": "test",
    "name": "test",
    "birth_date": "2000-01-01T00:00:00",
    "passport": "test",
    "phone": "test",
    "email": "test@test.com"
}

car_data = {
    "vin": "test",
    "model": "test",
    "release_year": "2025-12-31",
    "price": 1000.0,
    "body_type": "test",
    "engine": "test"
}

purchase_data = {
    "date": "2025-12-31",
    "amount": 1000.0,
    "payment_type": "test",
    "trade_in": False,
    "buyer_id": 1,
    "employee_id": 1,
    "service_id": 1,
    "car_id": 1
}

subscription_data = {
    "conclusion_date": "2025-12-31",
    "service_id": 1,
    "additional_discount": 10,
    "subscription_type": "A",
    "cost": 100.0,
    "purchase_id": 1
}

registration_data = {
    "registration_date": "2025-12-31",
    "term": "2026-12-31",
    "car_id": 1
}

insurance_data = {
    "insurance_type": "test",
    "insurer": "test",
    "date": "2025-12-31",
    "end_date": "2026-12-31",
    "car_id": 1
}

customer_document_data = {
    "document_type": "test",
    "series_number": "test",
    "issue_date": "2025-12-31",
    "issued_by": "test",
    "buyer_id": 1
}

# Test creates
tests = [
    ("suppliers", supplier_data),
    ("warehouses", warehouse_data),
    ("services", service_data),
    ("buyers", buyer_data),
    ("employees", employee_data),
    ("cars", car_data),
    ("purchases", purchase_data),
    ("subscriptions", subscription_data),
    ("registrations", registration_data),
    ("insurances", insurance_data),
    ("customer-documents", customer_document_data),
]

for endpoint, data in tests:
    response = client.post(f"/api/{endpoint}/", json=data)
    print(f"{endpoint}: {response.status_code}")
    if response.status_code != 201:
        print(f"Error: {response.text}")