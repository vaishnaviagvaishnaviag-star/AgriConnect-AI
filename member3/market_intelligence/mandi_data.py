
import requests
from datetime import datetime, timezone

API_URL = "https://api.dharun.dev/v1/mandi"


def fetch_mandi_prices(
    commodity,
    state="Karnataka",
    district=None
):
    """Fetch mandi prices from the data service."""

    params = {
        "commodity": commodity,
        "state": state,
        "limit": 100
    }

    if district:
        params["district"] = district

    response = requests.get(
        API_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    result = response.json()

    if "data" not in result:
        raise ValueError("Unexpected API response.")

    return result["data"]


def display_mandi_prices(records):
    """Display reported mandi prices."""

    if not records:
        print("No mandi records found.")
        return

    print("\n========== AGMARKNET MARKET PRICE REPORT ==========")
    print("Data source: Agmarknet via data.gov.in")
    print("Access method: Third-party API")
    print("Fetched at:", datetime.now(timezone.utc).isoformat())
    print("Prices are reported per quintal (100 kg).")
    print("=" * 55)

    for record in records:
        modal_price = float(record["modal_price"])

        print("\nDate:", record.get("date", "Unknown"))
        print("Crop:", record.get("commodity", "Unknown"))
        print("State:", record.get("state", "Unknown"))
        print("District:", record.get("district", "Unknown"))
        print("Market:", record.get("market", "Unknown"))
        print("Minimum price: Rs.", record.get("min_price"))
        print("Maximum price: Rs.", record.get("max_price"))
        print("Modal price: Rs.", modal_price, "per quintal")
        print("Price per kg: Rs.", round(modal_price / 100, 2))
        print("-" * 55)


def compare_markets(records):
    """Compare reported modal prices across markets."""

    if not records:
        print("\nNo market records available for comparison.")
        return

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

    difference = highest_price - lowest_price

    print("\n========== MARKET PRICE COMPARISON ==========")

    print("\nHighest-price market:")
    print("Market:", highest["market"])
    print("District:", highest["district"])
    print("Modal price: Rs.", highest_price, "per quintal")
    print("Price per kg: Rs.", round(highest_price / 100, 2))

    print("\nLowest-price market:")
    print("Market:", lowest["market"])
    print("District:", lowest["district"])
    print("Modal price: Rs.", lowest_price, "per quintal")
    print("Price per kg: Rs.", round(lowest_price / 100, 2))

    print("\nPrice difference: Rs.", round(difference, 2), "per quintal")
    print("Difference per kg: Rs.", round(difference / 100, 2))

    print("\nMarket recommendation:")
    print(
        "Based only on reported modal prices,",
        highest["market"],
        "has the highest price."
    )

    print(
        "Before choosing this market, check transportation, "
        "quality requirements, fees and other expenses."
    )

    print("=" * 55)


if __name__ == "__main__":
    try:
        prices = fetch_mandi_prices(
            commodity="Maize",
            state="Karnataka"
        )

        display_mandi_prices(prices)
        compare_markets(prices)

    except requests.RequestException as error:
        print("API connection error:", error)

    except (ValueError, KeyError, TypeError) as error:
        print("Data processing error:", error)
