
from member3.common.bid_calculator import evaluate_bids
from member3.market_intelligence.mandi_data import fetch_mandi_prices


def main():
    # Fetch actual reported mandi prices
    records = fetch_mandi_prices(
        commodity="Maize",
        state="Karnataka"
    )

    if not records:
        print("No mandi prices available. Cannot calculate bids.")
        return

    # Select the highest reported modal price across returned markets
    best_market = max(
        records,
        key=lambda item: float(item["modal_price"])
    )

    # Convert price from per quintal to per kg
    market_price = float(best_market["modal_price"]) / 100

    # Demo farmer and buyer information
    # These bids are simulated, NOT real buyer offers.
    quantity = 500
    minimum_price = 28

    bids = [
        {"buyer": "Buyer A", "price": 30},
        {"buyer": "Buyer B", "price": 32},
        {"buyer": "Buyer C", "price": 34}
    ]

    result = evaluate_bids(
        quantity,
        minimum_price,
        bids,
        market_price
    )

    print("\n========== SMART BID CALCULATOR ==========")
    print("Crop: Maize")
    print("Mandi market:", best_market["market"])
    print("District:", best_market["district"])
    print("Mandi price: Rs.", round(market_price, 2), "per kg")
    print("Farmer quantity:", quantity, "kg")
    print("Farmer minimum price: Rs.", minimum_price, "per kg")
    print("\nBuyer bids: SIMULATED DEMO DATA")

    for bid in bids:
        print(bid["buyer"], ": Rs.", bid["price"], "per kg")

    print("\nHighest bidder:", result["buyer"])
    print("Highest bid: Rs.", result["highest_bid"], "per kg")
    print("Total amount: Rs.", result["total_amount"])
    print(
        "Difference from mandi price: Rs.",
        result["difference_from_market"],
        "per kg"
    )
    print("\nRecommendation:", result["recommendation"])
    print("=" * 45)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Error:", error)
