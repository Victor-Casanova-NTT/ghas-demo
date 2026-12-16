import sqlite3

from flask import Flask, request

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect("users.db")
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
    return conn


@app.route("/users")
def search_users():
    name = request.args.get("name", "")
    conn = get_db()
    # Fallo a propósito: la entrada del usuario se mete tal cual en la consulta SQL.
    rows = conn.execute(f"SELECT id, name FROM users WHERE name = '{name}'").fetchall()
    conn.close()
    return {"users": [{"id": r[0], "name": r[1]} for r in rows]}


if __name__ == "__main__":
    app.run()
