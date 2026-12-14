from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "gdn_hub.db"

app = Flask(__name__)
CORS(app)


@app.get("/")
def index():
    return send_from_directory(APP_DIR.parent, "index.html")


@app.get("/pessoas")
def pessoas_page():
    return send_from_directory(APP_DIR.parent, "pessoas.html")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pessoas (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              nome TEXT NOT NULL,
              sobrenome TEXT NOT NULL,
              created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


@app.get("/api/pessoas")
def api_pessoas():
    with get_conn() as conn:
        rows = conn.execute("SELECT id, nome, sobrenome FROM pessoas ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.post("/submit")
def submit():
    data = request.get_json(silent=True) or {}
    nome = (data.get("nome") or "").strip()
    sobrenome = (data.get("sobrenome") or "").strip()

    if len(nome) < 3 or len(sobrenome) < 3:
        return jsonify({"error": "Nome e Sobrenome precisam ter pelo menos 3 caracteres."}), 400

    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO pessoas (nome, sobrenome) VALUES (?, ?)",
            (nome, sobrenome),
        )
        conn.commit()

    return jsonify({"ok": True, "id": cur.lastrowid})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
