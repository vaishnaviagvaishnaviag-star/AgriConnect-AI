
def evaluate_bids(quantity, minimum_price, bids, market_price):
    """
    Compare buyer bids with the farmer's minimum price
    and actual reported mandi modal price.

    All prices are in INR per kg.
    """

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    if minimum_price < 0:
        raise ValueError("Minimum price cannot be negative.")

    if market_price is None or market_price <= 0:
        raise ValueError("A valid mandi market price is required.")

    if not bids:
        return {
            "status": "no_bids",
            "message": "No buyer bids are available."
        }

    for bid in bids:
        if "price" not in bid or "buyer" not in bid:
            raise ValueError("Each bid must contain buyer and price.")

        if bid["price"] <= 0:
            raise ValueError("Bid price must be greater than zero.")

    highest_bid = max(bids, key=lambda bid: bid["price"])
    highest_price = highest_bid["price"]

    return {
        "status": "success",
        "buyer": highest_bid["buyer"],
        "highest_bid": highest_price,
        "quantity_kg": quantity,
        "total_amount": round(quantity * highest_price, 2),
        "minimum_price": minimum_price,
        "market_modal_price": market_price,
        "difference_from_minimum": round(
            highest_price - minimum_price, 2
        ),
        "difference_from_market": round(
            highest_price - market_price, 2
        ),
        "recommendation": (
            "Bid is at or above the mandi modal price. "
            "Check transport and payment terms before accepting."
            if highest_price >= market_price
            else
            "Bid is below the mandi modal price. "
            "Compare other bids before accepting."
        )
    }
