from flask import Blueprint, request, jsonify
from database import get_db_connection

listings_bp = Blueprint("listings", __name__)


@listings_bp.route("/", methods=["POST"])
def add_listing():
    data = request.get_json()

    farmer_id = data.get("farmer_id")
    crop_name = data.get("crop_name")
    quantity = data.get("quantity")
    unit = data.get("unit")
    price_per_unit = data.get("price_per_unit")
    location = data.get("location")

    if not all([farmer_id, crop_name, quantity, unit, price_per_unit, location]):
        return jsonify({"error": "Please fill all fields"}), 400

    db = get_db_connection()
    cursor = db.cursor()

    try:
        cursor.execute(
             """
             INSERT INTO crop_listings
            (farmer_id, crop_name, quantity, unit, price_per_unit, location)
             VALUES (%s, %s, %s, %s, %s, %s)
             """,
             (farmer_id, crop_name, quantity, unit, price_per_unit, location)
             )
        db.commit()

        return jsonify({"message": "Crop listed successfully"}), 201

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        db.close()

@listings_bp.route("/", methods=["GET"])
def get_listings():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM crop_listings")
        listings = cursor.fetchall()

        for listing in listings:
            for key, value in listing.items():
                if value is not None and hasattr(value, "isoformat"):
                    listing[key] = value.isoformat()
                elif value is not None and key == "price_per_unit":
                    listing[key] = float(value)

        return jsonify({"listings": listings}), 200

    finally:
        cursor.close()
        db.close()