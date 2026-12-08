import os
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
import nostalgiabox as core

BASE = Path(__file__).parent
DB_PATH = Path(os.environ.get("NOSTALGIA_DB", BASE / "nostalgia.db"))
app = Flask(__name__)


def db():
    connection = core.connect(DB_PATH); core.init_db(connection); return connection


@app.get("/")
def index(): return send_from_directory(BASE / "demo", "index.html")


@app.get("/api/media")
def media(): return jsonify([dict(row) for row in db().execute("SELECT * FROM media ORDER BY title")])


@app.post("/api/media")
def add_media():
    data = request.get_json(force=True)
    try:
        connection=db(); connection.execute("INSERT INTO media(title,path,kind,rating,duration_minutes) VALUES(?,?,?,?,?)", (data["title"].strip(), data["path"].strip(), data.get("kind","episode"), data.get("rating","TV-G"), int(data.get("duration",24)))); connection.commit()
        return {"ok":True},201
    except Exception as exc: return {"error":str(exc)},400


@app.delete("/api/media/<int:media_id>")
def delete_media(media_id):
    connection=db(); connection.execute("DELETE FROM media WHERE id=?",(media_id,)); connection.commit(); return {"ok":True}


@app.get("/api/channels")
def channels(): return jsonify([dict(row) for row in db().execute("SELECT * FROM channels ORDER BY name")])


@app.post("/api/channels")
def add_channel():
    data=request.get_json(force=True)
    try: core.add_channel(db(),data["name"].strip(),data["rating"]); return {"ok":True},201
    except Exception as exc: return {"error":str(exc)},400


@app.get("/api/schedule/<path:name>")
def schedule(name):
    try: return jsonify(core.build_schedule(db(),name,int(request.args.get("minutes",120))))
    except ValueError as exc: return {"error":str(exc)},404


if __name__ == "__main__": app.run(debug=True, port=5002)

