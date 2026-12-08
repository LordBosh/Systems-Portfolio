import os
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
import change_tracker as tracker

BASE = Path(__file__).parent
DB_PATH = Path(os.environ.get("CHANGE_DB", BASE / "changes.db"))
app = Flask(__name__)


def db():
    connection = tracker.connect(DB_PATH)
    tracker.init_db(connection)
    return connection


@app.get("/")
def index(): return send_from_directory(BASE / "demo", "index.html")


@app.get("/api/changes")
def changes(): return jsonify([dict(row) for row in tracker.report(db())])


@app.get("/api/items")
def items():
    rows = db().execute("SELECT * FROM items ORDER BY part_no").fetchall()
    return jsonify([dict(row) for row in rows])


@app.post("/api/items")
def add_item():
    data = request.get_json(force=True)
    try:
        tracker.add_item(db(), data["part_no"].strip().upper(), data["revision"].strip().upper(), data["description"].strip())
        return {"ok": True}, 201
    except (KeyError, ValueError) as exc: return {"error": str(exc)}, 400
    except Exception as exc: return {"error": "Item already exists"}, 409


@app.post("/api/changes")
def add_change():
    data = request.get_json(force=True)
    try:
        change_id = tracker.create_change(db(), data["part_no"], data["title"].strip(), data["owner"].strip())
        return {"id": change_id}, 201
    except (KeyError, ValueError) as exc: return {"error": str(exc)}, 400


@app.post("/api/changes/<int:change_id>/transition")
def move_change(change_id):
    data = request.get_json(force=True)
    try:
        tracker.transition(db(), change_id, data["state"], data.get("actor", "web-user"))
        return {"ok": True}
    except (KeyError, ValueError) as exc: return {"error": str(exc)}, 400


@app.get("/api/changes/<int:change_id>/audit")
def audit(change_id):
    rows = db().execute("SELECT * FROM audit WHERE change_id=? ORDER BY id", (change_id,)).fetchall()
    return jsonify([dict(row) for row in rows])


if __name__ == "__main__": app.run(debug=True, port=5000)

