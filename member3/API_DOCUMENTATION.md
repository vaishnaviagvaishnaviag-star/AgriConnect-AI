
# AgriConnect AI – Member 3 API Documentation

**Module:** AI Agent and Market Intelligence  
**Team Role:** Member 3  
**Backend Framework:** Python Flask  
**Integration Method:** Flask Blueprints

---

## 1. Market Intelligence APIs

### API 1: Fetch Mandi Market Prices

- **Method:** GET
- **Endpoint:** `/api/market/prices`

**Purpose:** Fetch reported agricultural market prices for a selected crop and state.

**Query Parameters:**

| Parameter | Required | Example |
|---|---|---|
| commodity | Yes | Maize |
| state | No | Karnataka |
| district | No | Koppal |

**Example Request:**

`GET /api/market/prices?commodity=Maize&state=Karnataka`

**Expected Response:**

```json
{
  "status": "success",
  "commodity": "Maize",
  "state": "Karnataka",
  "data": [
    {
      "market": "Kustagi APMC",
      "district": "Koppal",
      "modal_price_per_quintal": 3192,
      "modal_price_per_kg": 31.92,
      "date": "2026-11-29"
    }
  ],
  "source": "Agmarknet via data.gov.in"
}
```

---

### API 2: Market Recommendation

- **Method:** GET
- **Endpoint:** `/api/market/recommendation`

**Purpose:** Compare reported modal prices and identify the highest-price market among the returned records.

**Query Parameters:**

- commodity (required)
- state (optional)
- district (optional)

**Example Request:**

`GET /api/market/recommendation?commodity=Maize&state=Karnataka`

**Expected Response:**

```json
{
  "status": "success",
  "recommended_market": "Kustagi APMC",
  "district": "Koppal",
  "modal_price_per_kg": 31.92,
  "basis": "Highest reported modal price among returned records",
  "note": "Check transportation costs, market fees and quality requirements before choosing."
}
```

---

### API 3: Market Price Trends

- **Method:** GET
- **Endpoint:** `/api/market/trends`

**Purpose:** Provide historical price records for trend analysis and frontend graphs.

**Query Parameters:**

- commodity (required)
- state (optional)
- district (optional)

**Example Request:**

`GET /api/market/trends?commodity=Maize&state=Karnataka`

**Expected Response:**

```json
{
  "status": "success",
  "commodity": "Maize",
  "data": [],
  "message": "Trend data depends on the historical records available."
}
```

**Note:** Actual trend calculations require historical records. A single day's prices cannot establish a price trend.

---

## 2. AI Farmer Advisor API

### API 4: Farmer Advice

- **Method:** POST
- **Endpoint:** `/api/ai/advisor`

**Purpose:** Compare farmer expectations, buyer bids and reported mandi prices to generate understandable selling advice.

**Example Request:**

```json
{
  "crop": "Maize",
  "quantity": 500,
  "minimum_price": 28,
  "market_price": 31.92,
  "market_name": "Kustagi APMC",
  "bids": [
    {
      "buyer": "Buyer A",
      "price": 30
    },
    {
      "buyer": "Buyer B",
      "price": 32
    },
    {
      "buyer": "Buyer C",
      "price": 34
    }
  ]
}
```

**Expected Response:**

```json
{
  "status": "success",
  "highest_buyer": "Buyer C",
  "highest_bid_per_kg": 34,
  "market_price_per_kg": 31.92,
  "estimated_amount": 17000,
  "price_difference_per_kg": 2.08,
  "advice": "The highest bid is above the reported mandi price. Compare transport costs and payment terms before deciding."
}
```

---

## 3. Required Python Packages

```text
Flask
requests
```

---

## 4. Important Data and Calculation Rules

1. Mandi prices are fetched from Agmarknet-derived data through a third-party API.
2. Mandi modal prices are reported per quintal (100 kg).
3. Prices must be converted into rupees per kg before comparison with bids.
4. Buyer bids used in demonstrations must be identified as simulated data.
5. Market recommendations are based on reported modal prices, not guaranteed profit.
6. Transportation, market fees, quality and payment terms must be considered.
7. Historical records are required for reliable price trend analysis.
8. Financial calculations are performed using Python logic, not invented by an AI response.

---

## 5. Integration Notes

- Member 3 modules will be maintained separately.
- Market and advisor routes will use Flask Blueprints.
- Member 1 will register the Blueprints in the main Flask application.
- Existing authentication, listing and bidding routes will not be modified by Member 3.
- Integration will be performed after coordination with Member 1.

**Document Owner:** Member 3 – AI Agent and Market Intelligence  
**Project:** AgriConnect AI – Grow. Connect. Earn.
