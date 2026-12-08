from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory

BASE=Path(__file__).parent; app=Flask(__name__)
SCENARIOS=[
 {"id":1,"title":"Client cannot reach gateway","symptom":"Address shows 10.20.30.55/16","answer":"subnet mask","explanation":"The Test Lab uses /24, not /16."},
 {"id":2,"title":"Engineering laptop receives guest address","symptom":"Client receives 10.20.40.21","answer":"wrong vlan","explanation":"The access port is assigned to Guest VLAN 40 instead of Engineering VLAN 20."},
 {"id":3,"title":"Hostnames fail but IP works","symptom":"Ping 1.1.1.1 succeeds; nslookup times out","answer":"dns","explanation":"IP routing works. The configured DNS service is unavailable or incorrect."},
 {"id":4,"title":"Test Lab receives APIPA address","symptom":"Client address is 169.254.10.8","answer":"dhcp","explanation":"The client did not receive a DHCP lease. Check relay, scope, and server reachability."},
 {"id":5,"title":"Guest reaches Engineering","symptom":"Guest client can ping 10.20.20.10","answer":"acl","explanation":"The guest isolation ACL is missing or applied in the wrong direction."},
]

@app.get("/")
def index(): return send_from_directory(BASE/"demo","index.html")
@app.get("/api/scenarios")
def scenarios(): return jsonify([{k:v for k,v in s.items() if k not in {"answer","explanation"}} for s in SCENARIOS])
@app.post("/api/diagnose/<int:scenario_id>")
def diagnose(scenario_id):
    scenario=next((s for s in SCENARIOS if s["id"]==scenario_id),None)
    if not scenario: return {"error":"Scenario not found"},404
    guess=request.get_json(force=True).get("answer","").strip().lower()
    return {"correct":scenario["answer"] in guess,"explanation":scenario["explanation"]}

if __name__=="__main__": app.run(debug=True,port=5003)

