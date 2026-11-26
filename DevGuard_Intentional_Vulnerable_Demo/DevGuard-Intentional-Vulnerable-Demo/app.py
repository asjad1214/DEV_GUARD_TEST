"""Intentionally vulnerable DevGuard demo app. LOCAL LAB ONLY."""
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
app.config["DEBUG"] = True  # DEMO: intentionally insecure; Semgrep low finding

# Synthetic placeholder only; this is not a real credential.
DEMO_GITHUB_TOKEN = "ghp_123456789012345678901234567890123456"

DB_PATH = "demo.db"

def get_db():
    return sqlite3.connect(DB_PATH)

@app.get("/")
def index():
    return jsonify({"app": "DevGuard scanner fixture", "environment": "local-lab"})

@app.get("/users")
def get_user():
    # DEMO: intentionally vulnerable SQL string interpolation.
    username = request.args.get("name", "")
    query = "SELECT id, username FROM users WHERE username = '%s'" % username
    with get_db() as conn:
        rows = conn.execute(query).fetchall()
    return jsonify([{"id": row[0], "username": row[1]} for row in rows])

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    # Bind to loopback only. Do not expose this lab app to a network.
    app.run(host="127.0.0.1", port=5000, debug=True)
