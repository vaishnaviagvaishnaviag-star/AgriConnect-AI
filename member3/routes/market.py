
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
                "variety": record.get("variety", "Unknown"),
                "grade": record.get("grade", "Unknown"),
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
    variety = request.args.get("variety", "").strip()
    grade = request.args.get("grade", "").strip()

    if not commodity:
        return jsonify({
            "status": "error",
            "message": "Please provide a commodity."
        }), 400

    if not variety or not grade:
        return jsonify({
            "status": "error",
            "message": "Please provide both variety and grade for a fair market comparison."
        }), 400

    try:
        records = fetch_mandi_prices(
            commodity=commodity,
            state=state
        )

        matching_records = [
            record for record in records
            if (record.get("variety") or "").strip().lower() == variety.lower()
            and (record.get("grade") or "").strip().lower() == grade.lower()
        ]

        if not matching_records:
            return jsonify({
                "status": "success",
                "message": "No matching market records available for this variety and grade.",
                "recommendation": None
            })

        highest = max(
            matching_records,
            key=lambda item: float(item["modal_price"])
        )

        return jsonify({
            "status": "success",
            "commodity": commodity,
            "variety": highest.get("variety", "Unknown"),
            "grade": highest.get("grade", "Unknown"),
            "recommended_market": highest.get("market", "Unknown"),
            "district": highest.get("district", "Unknown"),
            "modal_price_per_quintal": float(highest["modal_price"]),
            "modal_price_per_kg": round(
                float(highest["modal_price"]) / 100, 2
            ),
            "message": (
                "This market has the highest reported modal price "
                "among returned records with the same variety and grade. "
                "Check transport costs, fees and quality requirements "
                "before choosing."
            )
        })

    except Exception:
        return jsonify({
            "status": "error",
            "message": "Unable to generate market recommendation."
        }), 502
