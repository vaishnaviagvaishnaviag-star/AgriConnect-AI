from flask import Blueprint, request, jsonify
from database import get_db_connection

bids_bp = Blueprint("bids", __name__)


# Place a bid on a crop
@bids_bp.route("/<int:listing_id>", methods=["POST"])
def place_bid(listing_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Please provide bid details"}), 400

    buyer_id = data.get("buyer_id")
    bid_price = data.get("bid_price")
    quantity = data.get("quantity")

    if not all([buyer_id, bid_price, quantity]):
        return jsonify({"error": "Please fill all fields"}), 400

    try:
        bid_price = float(bid_price)
        quantity = float(quantity)

        if bid_price <= 0 or quantity <= 0:
            return jsonify({"error": "Price and quantity must be greater than zero"}), 400

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM crop_listings WHERE id = %s",
            (listing_id,)
        )
        listing = cursor.fetchone()

        if not listing:
            cursor.close()
            db.close()
            return jsonify({"error": "Crop listing not found"}), 404

        if listing["status"] != "available":
            cursor.close()
            db.close()
            return jsonify({"error": "This crop is not available"}), 400

        if quantity > float(listing["quantity"]):
            cursor.close()
            db.close()
            return jsonify({"error": "Requested quantity is too high"}), 400

        cursor.execute(
            """
            INSERT INTO bids (listing_id, buyer_id, bid_price, quantity)
            VALUES (%s, %s, %s, %s)
            """,
            (listing_id, buyer_id, bid_price, quantity)
        )

        db.commit()
        bid_id = cursor.lastrowid

        cursor.close()
        db.close()

        return jsonify({
            "message": "Bid placed successfully",
            "bid_id": bid_id
        }), 201

    except Exception as e:
        if "db" in locals():
            db.rollback()
            db.close()
        return jsonify({"error": str(e)}), 500


# View bids for a crop
@bids_bp.route("/<int:listing_id>", methods=["GET"])
def get_bids(listing_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM bids WHERE listing_id = %s ORDER BY bid_price DESC",
            (listing_id,)
        )
        bids = cursor.fetchall()

        return jsonify({"bids": bids}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        db.close()
@bids_bp.route("/accept/<int:bid_id>", methods=["POST"])
def accept_bid(bid_id):
    data = request.get_json()
    farmer_id = data.get("farmer_id") if data else None

    if not farmer_id:
        return jsonify({"error": "Farmer ID is required"}), 400

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT b.*, c.farmer_id, c.quantity AS available_quantity
            FROM bids b
            JOIN crop_listings c ON b.listing_id = c.id
            WHERE b.id = %s
        """, (bid_id,))

        bid = cursor.fetchone()

        if not bid:
            return jsonify({"error": "Bid not found"}), 404

        if bid["farmer_id"] != int(farmer_id):
            return jsonify({"error": "Only the farmer who owns this listing can accept the bid"}), 403

        if bid["status"] != "pending":
            return jsonify({"error": "This bid is not pending"}), 400

        if bid["quantity"] > bid["available_quantity"]:
            return jsonify({"error": "Bid quantity exceeds available quantity"}), 400

        cursor.execute("""
            INSERT INTO transactions
            (listing_id, bid_id, farmer_id, buyer_id, final_price, quantity, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            bid["listing_id"],
            bid_id,
            farmer_id,
            bid["buyer_id"],
            bid["bid_price"],
            bid["quantity"],
            "confirmed"
        ))

        transaction_id = cursor.lastrowid

        cursor.execute(
            "UPDATE bids SET status = 'accepted' WHERE id = %s",
            (bid_id,)
        )

        cursor.execute(
            "UPDATE bids SET status = 'rejected' WHERE listing_id = %s AND id != %s",
            (bid["listing_id"], bid_id)
        )

        cursor.execute(
            "UPDATE crop_listings SET status = 'sold' WHERE id = %s",
            (bid["listing_id"],)
        )
        cursor.execute("""
            INSERT INTO rewards
            (farmer_id, points, description, transaction_id)
            VALUES (%s, %s, %s, %s)
        """, (
            farmer_id,
            10,
            "Reward for successful crop sale",
            transaction_id
        ))
        db.commit()

        return jsonify({
            "message": "Bid accepted successfully",
            "transaction_id": transaction_id
        }), 200

    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        db.close()