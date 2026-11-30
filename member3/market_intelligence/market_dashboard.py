
from member3.market_intelligence.mandi_data import fetch_mandi_prices


def generate_market_dashboard(commodity, state="Karnataka"):
    """Generate a market intelligence report for a crop."""

    records = fetch_mandi_prices(
        commodity=commodity,
        state=state
    )

    if not records:
        print("No market price records available.")
        return

    print("\n========== AGRICONNECT AI ==========")
    print("       MARKET INTELLIGENCE DASHBOARD")
    print("====================================")

    print("\nCrop:", commodity)
    print("State:", state)
    print("Number of reported markets:", len(records))

    print("\n---------- MARKET PRICE DETAILS ----------")

    for record in records:
        modal_price = float(record["modal_price"])

        print("\nMarket:", record.get("market", "Unknown"))
        print("District:", record.get("district", "Unknown"))
        print("Date:", record.get("date", "Unknown"))
        print("Modal price: Rs.", modal_price, "per quintal")
        print("Price per kg: Rs.", round(modal_price / 100, 2))

    highest = max(
        records,
        key=lambda item: float(item["modal_price"])
    )

    lowest = min(
        records,
        key=lambda item: float(item["modal_price"])
    )

    highest_price = float(highest["modal_price"])
    lowest_price = float(lowest["modal_price"])

    average_price = sum(
        float(record["modal_price"])
        for record in records
    ) / len(records)

    print("\n---------- MARKET INTELLIGENCE ----------")

    print("\nHighest-price market:", highest["market"])
    print("District:", highest["district"])
    print("Price per kg: Rs.", round(highest_price / 100, 2))

    print("\nLowest-price market:", lowest["market"])
    print("District:", lowest["district"])
    print("Price per kg: Rs.", round(lowest_price / 100, 2))

    print("\nAverage modal price: Rs.", round(average_price, 2),
          "per quintal")

    print(
        "Average price per kg: Rs.",
        round(average_price / 100, 2)
    )

    print(
        "Price difference: Rs.",
        round(highest_price - lowest_price, 2),
        "per quintal"
    )

    print("\n---------- FARMER RECOMMENDATION ----------")

    print(
        "Based on reported modal prices,",
        highest["market"],
        "has the highest price among the returned markets."
    )

    print(
        "Check transportation costs, market fees, "
        "crop quality and payment conditions before choosing."
    )

    print("\nData source: Agmarknet via data.gov.in")
    print("Access method: Third-party API")
    print("Prices are reported per quintal (100 kg).")
    print("This comparison uses available records only.")
    print("====================================")


if __name__ == "__main__":
    try:
        generate_market_dashboard(
            commodity="Maize",
            state="Karnataka"
        )

    except Exception as error:
        print("Dashboard error:", error)
