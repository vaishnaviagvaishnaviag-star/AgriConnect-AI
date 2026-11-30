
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


# Test 2: Market recommendation API
print("\nTEST 2: MARKET RECOMMENDATION API")

response = client.get(
    "/api/market/recommendation?commodity=Maize&state=Karnataka"
)

print("Status code:", response.status_code)
print("Response:", response.json)


# Test 3: Farmer advisor API
print("\nTEST 3: FARMER ADVISOR API")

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


# Test 4: Missing commodity validation
print("\nTEST 4: INPUT VALIDATION")

response = client.get("/api/market/prices")

print("Status code:", response.status_code)
print("Response:", response.json)
