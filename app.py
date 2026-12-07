import os
import sqlite3
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = os.path.join(app.root_path, "notes.db")
MAX_LEN = 1000


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()
    try:
        rows = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    finally:
        conn.close()
    return jsonify([dict(r) for r in rows])


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    text = data.get("text")

    # Server-side validation: refuse empty / whitespace-only / non-string notes
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400
    text = text.strip()
    if len(text) > MAX_LEN:
        return jsonify({"error": f"Note is too long (max {MAX_LEN} characters)."}), 400

    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    conn = get_db()
    try:
        with conn:
            cur = conn.execute(
                "INSERT INTO notes (text, created_at) VALUES (?, ?)",
                (text, created_at),
            )
        note = {"id": cur.lastrowid, "text": text, "created_at": created_at}
    finally:
        conn.close()
    return jsonify(note), 201


init_db()

if __name__ == "__main__":
    app.run(debug=True)
