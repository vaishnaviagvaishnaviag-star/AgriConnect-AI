
from member3.common.bid_calculator import evaluate_bids


def generate_farmer_advice(
    crop,
    quantity,
    minimum_price,
    bids,
    market_price,
    market_name
):
    """Generate farmer-friendly advice using mandi prices and buyer bids."""

    result = evaluate_bids(
        quantity,
        minimum_price,
        bids,
        market_price
    )

    if result["status"] == "no_bids":
        return "No buyer bids are available. Wait for buyers or try listing your crop again."

    highest_bid = result["highest_bid"]
    difference = result["difference_from_market"]

    print("\n========== AI FARMER ADVISOR ==========")

    print("\nCrop:", crop)
    print("Quantity:", quantity, "kg")
    print("Market:", market_name)
    print("Reported mandi price: Rs.", market_price, "per kg")

    print("\nHighest buyer:", result["buyer"])
    print("Highest bid: Rs.", highest_bid, "per kg")

    if difference > 0:
        print(
            "\nPrice insight: The highest buyer bid is Rs.",
            round(difference, 2),
            "per kg above the reported mandi price."
        )
    elif difference < 0:
        print(
            "\nPrice insight: The highest buyer bid is Rs.",
            round(abs(difference), 2),
            "per kg below the reported mandi price."
        )
    else:
        print("\nPrice insight: The highest buyer bid matches the mandi price.")

    if highest_bid < minimum_price:
        print(
            "\nFarmer advice: The highest bid is below your minimum "
            "expected price. Consider waiting for another offer."
        )
    elif highest_bid >= market_price:
        print(
            "\nFarmer advice: This offer is at or above the reported "
            "mandi price. Compare transport costs and payment terms "
            "before deciding."
        )
    else:
        print(
            "\nFarmer advice: This offer meets your minimum price "
            "but is below the reported mandi price. Compare other "
            "offers and selling costs before deciding."
        )

    print("\nEstimated offer amount: Rs.", result["total_amount"])
    print("\nNote: This is a price-based suggestion, not a guarantee "
          "of profit or a command to sell.")

    print("=" * 45)

    return result


if __name__ == "__main__":
    print("AI Farmer Advisor module is ready.")
