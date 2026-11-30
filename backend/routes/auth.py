from flask import Blueprint, request, jsonify
from database import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")
    phone = data.get("phone")

    if not all([name, email, password, role]):
        return jsonify({"error": "Please fill all required fields"}), 400

    if role not in ["farmer", "buyer"]:
        return jsonify({"error": "Role must be farmer or buyer"}), 400

    hashed_password = generate_password_hash(password)

    db = get_db_connection()
    cursor = db.cursor()

    try:
        cursor.execute(
            """INSERT INTO users (name, email, password, role, phone)
               VALUES (%s, %s, %s, %s, %s)""",
            (name, email, hashed_password, role, phone)
        )
        db.commit()
        return jsonify({"message": "Registration successful!"}), 201

    except Exception:
        db.rollback()
        return jsonify({"error": "Email may already be registered"}), 409

    finally:
        cursor.close()
        db.close()
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )
        user = cursor.fetchone()

        if not user or not check_password_hash(user["password"], password):
            return jsonify({"error": "Invalid email or password"}), 401

        return jsonify({
            "message": "Login successful",
            "user": {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
                "role": user["role"]
            }
        }), 200

    finally:
        cursor.close()
        db.close()