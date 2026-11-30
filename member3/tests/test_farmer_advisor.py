
from member3.ai_advisor.farmer_advisor import generate_farmer_advice
from member3.market_intelligence.mandi_data import fetch_mandi_prices


def main():

    # Fetch reported mandi prices
    records = fetch_mandi_prices(
        commodity="Maize",
        state="Karnataka"
    )

    if not records:
        print("No mandi prices available.")
        return

    # Find the highest reported market price
    best_market = max(
        records,
        key=lambda item: float(item["modal_price"])
    )

    market_price = float(best_market["modal_price"]) / 100

    # Farmer information for demonstration
    crop = "Maize"
    quantity = 500
    minimum_price = 28

    # Simulated buyer bids for demonstration
    bids = [
        {"buyer": "Buyer A", "price": 30},
        {"buyer": "Buyer B", "price": 32},
        {"buyer": "Buyer C", "price": 34}
    ]

    # Generate farmer advice
    generate_farmer_advice(
        crop=crop,
        quantity=quantity,
        minimum_price=minimum_price,
        bids=bids,
        market_price=market_price,
        market_name=best_market["market"]
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Error:", error)
