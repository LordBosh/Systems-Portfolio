import argparse
import sqlite3
from datetime import datetime, timezone


def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect(path):
    db = sqlite3.connect(path); db.row_factory = sqlite3.Row; return db


def init_db(db):
    db.execute("""CREATE TABLE IF NOT EXISTS discrepancies(
      id INTEGER PRIMARY KEY AUTOINCREMENT, aircraft TEXT NOT NULL, system TEXT NOT NULL,
      description TEXT NOT NULL, owner TEXT NOT NULL, status TEXT NOT NULL,
      corrective_action TEXT, verification TEXT, opened_at TEXT NOT NULL, updated_at TEXT NOT NULL)""")
    db.commit()


def open_discrepancy(db, aircraft, system, description, owner):
    cursor = db.execute(
        "INSERT INTO discrepancies(aircraft,system,description,owner,status,opened_at,updated_at) VALUES(?,?,?,?,?,?,?)",
        (aircraft, system, description, owner, "Open", now(), now()),
    ); db.commit(); return cursor.lastrowid


def update_status(db, record_id, status, corrective_action=None, verification=None):
    valid = {"Open", "In Work", "Awaiting Test", "On Hold", "Closed"}
    if status not in valid: raise ValueError("Unknown status")
    if status == "Closed" and (not corrective_action or not verification):
        raise ValueError("Closing requires corrective action and verification")
    cursor = db.execute(
        "UPDATE discrepancies SET status=?, corrective_action=COALESCE(?,corrective_action), "
        "verification=COALESCE(?,verification), updated_at=? WHERE id=?",
        (status, corrective_action, verification, now(), record_id),
    )
    if cursor.rowcount != 1: raise ValueError("Discrepancy does not exist")
    db.commit()


def list_records(db, status=None):
    if status:
        return db.execute("SELECT * FROM discrepancies WHERE status=? ORDER BY id", (status,)).fetchall()
    return db.execute("SELECT * FROM discrepancies ORDER BY id").fetchall()


def main():
    p = argparse.ArgumentParser(); p.add_argument("--db", default="discrepancies.db")
    sub = p.add_subparsers(dest="command", required=True); sub.add_parser("init")
    create = sub.add_parser("open")
    for name in ("aircraft", "system", "description", "owner"): create.add_argument(name)
    show = sub.add_parser("list"); show.add_argument("--status")
    move = sub.add_parser("status"); move.add_argument("id", type=int); move.add_argument("status")
    move.add_argument("--action"); move.add_argument("--verification")
    args = p.parse_args(); db = connect(args.db); init_db(db)
    if args.command == "open": print(open_discrepancy(db,args.aircraft,args.system,args.description,args.owner))
    elif args.command == "list":
        for row in list_records(db,args.status): print(dict(row))
    elif args.command == "status": update_status(db,args.id,args.status,args.action,args.verification)


if __name__ == "__main__": main()

