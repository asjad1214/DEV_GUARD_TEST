
"""DevGuard demo app with HIGH-severity issues remediated."""
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)

# Intentionally retained lower-severity demo issue.
app.config["DEBUG"] = True

DB_PATH = "demo.db"


def get_db():
    return sqlite3.connect(DB_PATH)


@app.get("/")
def index():
    return jsonify({
        "app": "DevGuard scanner fixture",
        "environment": "local-lab"
    })


@app.get("/users")
def get_user():
    username = request.args.get("name", "")

    # FIXED: parameterized query prevents SQL injection.
    query = "SELECT id, username FROM users WHERE username = ?"

    with get_db() as conn:
        rows = conn.execute(query, (username,)).fetchall()

    return jsonify([
        {"id": row[0], "username": row[1]}
        for row in rows
    ])


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    # Keep the demo bound to loopback.
    app.run(host="127.0.0.1", port=5000, debug=True)
