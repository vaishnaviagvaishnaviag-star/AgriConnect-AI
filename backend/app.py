import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from flask import Flask, jsonify
from database import get_db_connection
from routes.auth import auth_bp
from routes.listings import listings_bp
from routes.bids import bids_bp
from routes.rewards import rewards_bp
from member3.routes.market import market_bp
from member3.routes.advisor import advisor_bp
app = Flask(__name__)
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(listings_bp, url_prefix="/api/listings")
app.register_blueprint(bids_bp, url_prefix="/api/bids")
app.register_blueprint(rewards_bp, url_prefix="/api/rewards")
app.register_blueprint(market_bp)
app.register_blueprint(advisor_bp)
@app.route("/")
def home():
    return "Welcome to AgriConnect AI!"
@app.route("/api/test-db")
def test_db():
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        cursor.close()
        db.close()

        return jsonify({
            "message": "Database connected!",
            "tables": [table[0] for table in tables]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)