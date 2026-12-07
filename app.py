
import os
import pymysql
from flask import Flask, request, jsonify

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("DB_HOST"),
    "user": os.environ.get("DB_USER", "admin"),
    "password": os.environ.get("DB_PASSWORD"),
    "db": os.environ.get("DB_NAME", "feedbackdb"),
    "cursorclass": pymysql.cursors.DictCursor
}


@app.route("/")
def health():
    return jsonify({"status": "Flask is running"})


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    email = data.get("email")
    feedback = data.get("feedback")

    if not all([name, email, feedback]):
        return jsonify({"error": "All fields are required"}), 400

    if not DB_CONFIG["host"] or not DB_CONFIG["password"]:
        return jsonify({"error": "Database configuration is incomplete"}), 500

    conn = None

    try:
        conn = pymysql.connect(**DB_CONFIG)

        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO feedback (name, email, feedback)
                VALUES (%s, %s, %s)
                """,
                (name, email, feedback)
            )

        conn.commit()

        return jsonify({
            "message": "Feedback submitted successfully!"
        }), 200

    except pymysql.MySQLError:
        app.logger.exception("Database operation failed")
        return jsonify({"error": "Unable to save feedback"}), 500

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
