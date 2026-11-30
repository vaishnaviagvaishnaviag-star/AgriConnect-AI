
from flask import Blueprint, jsonify, request
from member3.market_intelligence.mandi_data import fetch_mandi_prices

market_bp = Blueprint("market", __name__)


@market_bp.route("/api/market/prices", methods=["GET"])
def get_market_prices():
    commodity = request.args.get("commodity", "").strip()
    state = request.args.get("state", "Karnataka").strip()

    if not commodity:
        return jsonify({
            "status": "error",
            "message": "Please provide a commodity."
        }), 400

    try:
        records = fetch_mandi_prices(
            commodity=commodity,
            state=state
        )

        prices = []

        for record in records:
            modal_price = float(record["modal_price"])

            prices.append({
                "market": record.get("market", "Unknown"),
                "district": record.get("district", "Unknown"),
                "modal_price_per_quintal": modal_price,
                "modal_price_per_kg": round(modal_price / 100, 2),
                "date": record.get("date", "Unknown")
            })

        return jsonify({
            "status": "success",
            "commodity": commodity,
            "state": state,
            "count": len(prices),
            "data": prices,
            "source": "Agmarknet via data.gov.in, accessed through a third-party API"
        })

    except (ValueError, KeyError, TypeError) as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to fetch market prices."
        }), 502


@market_bp.route("/api/market/recommendation", methods=["GET"])
def get_market_recommendation():
    commodity = request.args.get("commodity", "").strip()
    state = request.args.get("state", "Karnataka").strip()

    if not commodity:
        return jsonify({
            "status": "error",
            "message": "Please provide a commodity."
        }), 400

    try:
        records = fetch_mandi_prices(
            commodity=commodity,
            state=state
        )

        if not records:
            return jsonify({
                "status": "success",
                "message": "No market records available.",
                "recommendation": None
            })

        highest = max(
            records,
            key=lambda item: float(item["modal_price"])
        )

        return jsonify({
            "status": "success",
            "commodity": commodity,
            "recommended_market": highest.get("market", "Unknown"),
            "district": highest.get("district", "Unknown"),
            "modal_price_per_quintal": float(highest["modal_price"]),
            "modal_price_per_kg": round(
                float(highest["modal_price"]) / 100, 2
            ),
            "message": (
                "This market has the highest reported modal price "
                "among the returned records. Check transport costs, "
                "fees and quality requirements before choosing."
            )
        })

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to generate market recommendation."
        }), 502
