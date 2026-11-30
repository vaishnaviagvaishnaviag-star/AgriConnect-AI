
from flask import Blueprint, jsonify, request
from member3.common.bid_calculator import evaluate_bids

advisor_bp = Blueprint("advisor", __name__)


@advisor_bp.route("/api/ai/advisor", methods=["POST"])
def farmer_advisor():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Please provide valid JSON data."
        }), 400

    required_fields = [
        "crop",
        "quantity",
        "minimum_price",
        "market_price",
        "market_name",
        "bids"
    ]

    missing_fields = [
        field for field in required_fields
        if field not in data
    ]

    if missing_fields:
        return jsonify({
            "status": "error",
            "message": "Missing required fields.",
            "missing_fields": missing_fields
        }), 400

    try:
        crop = str(data["crop"]).strip()
        market_name = str(data["market_name"]).strip()
        quantity = float(data["quantity"])
        minimum_price = float(data["minimum_price"])
        market_price = float(data["market_price"])
        bids = data["bids"]

        if not crop or not market_name:
            raise ValueError("Crop and market name cannot be empty.")

        if not isinstance(bids, list):
            raise ValueError("Bids must be provided as a list.")

        result = evaluate_bids(
            quantity=quantity,
            minimum_price=minimum_price,
            bids=bids,
            market_price=market_price
        )

        if result["status"] == "no_bids":
            return jsonify({
                "status": "success",
                "crop": crop,
                "advice": result["message"]
            })

        difference = result["difference_from_market"]

        if result["highest_bid"] < minimum_price:
            advice = (
                "The highest bid is below your minimum expected price. "
                "Consider waiting for another offer."
            )
        elif difference >= 0:
            advice = (
                "The offer is at or above the reported mandi price. "
                "Compare transport costs and payment terms before deciding."
            )
        else:
            advice = (
                "The offer meets your minimum price but is below the "
                "reported mandi price. Compare other offers and selling "
                "costs before deciding."
            )

        return jsonify({
            "status": "success",
            "crop": crop,
            "market": market_name,
            "quantity_kg": quantity,
            "highest_buyer": result["buyer"],
            "highest_bid_per_kg": result["highest_bid"],
            "market_price_per_kg": market_price,
            "estimated_amount": result["total_amount"],
            "difference_from_market_per_kg": difference,
            "advice": advice,
            "note": "Rule-based price advice, not a guarantee of profit."
        })

    except (ValueError, TypeError, KeyError) as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to generate farmer advice."
        }), 500
