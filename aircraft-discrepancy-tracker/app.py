import os
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
import discrepancy_tracker as tracker

BASE = Path(__file__).parent
DB_PATH = Path(os.environ.get("DISCREPANCY_DB", BASE / "discrepancies.db"))
app = Flask(__name__)


def db():
    connection = tracker.connect(DB_PATH); tracker.init_db(connection); return connection


@app.get("/")
def index(): return send_from_directory(BASE / "demo", "index.html")


@app.get("/api/discrepancies")
def records(): return jsonify([dict(row) for row in tracker.list_records(db(), request.args.get("status"))])


@app.post("/api/discrepancies")
def create():
    data = request.get_json(force=True)
    try:
        record_id = tracker.open_discrepancy(db(), data["aircraft"].strip().upper(), data["system"].strip().upper(), data["description"].strip(), data["owner"].strip())
        return {"id": record_id}, 201
    except (KeyError, ValueError) as exc: return {"error": str(exc)}, 400


@app.post("/api/discrepancies/<int:record_id>/status")
def status(record_id):
    data = request.get_json(force=True)
    try:
        tracker.update_status(db(), record_id, data["status"], data.get("corrective_action"), data.get("verification"))
        return {"ok": True}
    except (KeyError, ValueError) as exc: return {"error": str(exc)}, 400


if __name__ == "__main__": app.run(debug=True, port=5001)

