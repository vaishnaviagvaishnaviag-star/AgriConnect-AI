from flask import Blueprint, jsonify
from database import get_db_connection

rewards_bp = Blueprint("rewards", __name__)

@rewards_bp.route("/<int:farmer_id>", methods=["GET"])
def get_rewards(farmer_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT id, farmer_id, points, description,
                   transaction_id, created_at
            FROM rewards
            WHERE farmer_id = %s
            ORDER BY created_at DESC
            """,
            (farmer_id,)
        )

        rewards = cursor.fetchall()

        for reward in rewards:
            reward["created_at"] = reward["created_at"].isoformat()

        return jsonify({"rewards": rewards}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        cursor.close()
        db.close()