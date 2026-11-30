
from flask import Flask
from member3.routes.market import market_bp
from member3.routes.advisor import advisor_bp


app = Flask(__name__)

app.register_blueprint(market_bp)
app.register_blueprint(advisor_bp)

client = app.test_client()


# Test 1: Market prices API
print("\nTEST 1: MARKET PRICES API")

response = client.get(
    "/api/market/prices?commodity=Maize&state=Karnataka"
)

print("Status code:", response.status_code)
print("Response:", response.json)

assert response.status_code == 200
assert response.json["status"] == "success"


# Test 2: Market recommendation API
print("\nTEST 2: MARKET RECOMMENDATION API")

response = client.get(
    "/api/market/recommendation"
    "?commodity=Maize&state=Karnataka"
    "&variety=Hybrid%2FLocal&grade=FAQ"
)

print("Status code:", response.status_code)
print("Response:", response.json)

assert response.status_code == 200
assert response.json["status"] == "success"
assert response.json["recommended_market"] == "Kustagi APMC"
assert response.json["variety"] == "Hybrid/Local"
assert response.json["grade"] == "FAQ"


# Test 3: Missing variety and grade validation
print("\nTEST 3: MISSING VARIETY AND GRADE VALIDATION")

response = client.get(
    "/api/market/recommendation?commodity=Maize&state=Karnataka"
)

print("Status code:", response.status_code)
print("Response:", response.json)

assert response.status_code == 400


# Test 4: Farmer advisor API
print("\nTEST 4: FARMER ADVISOR API")

response = client.post(
    "/api/ai/advisor",
    json={
        "crop": "Maize",
        "quantity": 500,
        "minimum_price": 28,
        "market_price": 31.92,
        "market_name": "Kustagi APMC",
        "bids": [
            {"buyer": "Buyer A", "price": 30},
            {"buyer": "Buyer B", "price": 32},
            {"buyer": "Buyer C", "price": 34}
        ]
    }
)

print("Status code:", response.status_code)
print("Response:", response.json)

assert response.status_code == 200
assert response.json["highest_buyer"] == "Buyer C"


# Test 5: Missing commodity validation
print("\nTEST 5: MISSING COMMODITY VALIDATION")

response = client.get("/api/market/prices")

print("Status code:", response.status_code)
print("Response:", response.json)

assert response.status_code == 400


print("\nALL MEMBER 3 API TESTS PASSED!")
