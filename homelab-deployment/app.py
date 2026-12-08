import time, urllib.request
from pathlib import Path
from flask import Flask, jsonify, send_from_directory

BASE=Path(__file__).parent; app=Flask(__name__)
TARGETS=[("Demo Application","http://localhost:8080"),("Uptime Kuma","http://localhost:3001")]

def probe(name,url):
    start=time.perf_counter()
    try:
        with urllib.request.urlopen(url,timeout=2) as response: up=200<=response.status<400
        error=None
    except Exception as exc: up=False; error=type(exc).__name__
    return {"name":name,"url":url,"up":up,"latency_ms":round((time.perf_counter()-start)*1000,1),"error":error}

@app.get("/")
def index(): return send_from_directory(BASE/"demo","index.html")
@app.get("/api/health")
def health(): return jsonify([probe(*target) for target in TARGETS])

if __name__=="__main__": app.run(debug=True,port=5004)

