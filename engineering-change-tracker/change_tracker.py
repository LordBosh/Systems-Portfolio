import argparse
import sqlite3
from datetime import datetime, timezone

ALLOWED = {
    "Draft": {"Review"},
    "Review": {"Approved", "Rejected"},
    "Approved": {"Implemented", "Rejected"},
    "Implemented": set(),
    "Rejected": set(),
}


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def init_db(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS items(
      part_no TEXT PRIMARY KEY, revision TEXT NOT NULL, description TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS changes(
      id INTEGER PRIMARY KEY AUTOINCREMENT, part_no TEXT NOT NULL,
      title TEXT NOT NULL, owner TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'Draft',
      created_at TEXT NOT NULL, FOREIGN KEY(part_no) REFERENCES items(part_no));
    CREATE TABLE IF NOT EXISTS audit(
      id INTEGER PRIMARY KEY AUTOINCREMENT, change_id INTEGER NOT NULL,
      from_state TEXT, to_state TEXT NOT NULL, actor TEXT NOT NULL, at TEXT NOT NULL);
    """)
    db.commit()


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def add_item(db, part_no, revision, description):
    db.execute("INSERT INTO items VALUES(?,?,?)", (part_no, revision, description))
    db.commit()


def create_change(db, part_no, title, owner):
    if not db.execute("SELECT 1 FROM items WHERE part_no=?", (part_no,)).fetchone():
        raise ValueError("Controlled item does not exist")
    cursor = db.execute(
        "INSERT INTO changes(part_no,title,owner,created_at) VALUES(?,?,?,?)",
        (part_no, title, owner, utc_now()),
    )
    db.execute(
        "INSERT INTO audit(change_id,from_state,to_state,actor,at) VALUES(?,?,?,?,?)",
        (cursor.lastrowid, None, "Draft", owner, utc_now()),
    )
    db.commit()
    return cursor.lastrowid


def transition(db, change_id, new_state, actor):
    row = db.execute("SELECT state FROM changes WHERE id=?", (change_id,)).fetchone()
    if not row:
        raise ValueError("Change does not exist")
    old = row["state"]
    if new_state not in ALLOWED[old]:
        raise ValueError(f"Invalid transition: {old} -> {new_state}")
    db.execute("UPDATE changes SET state=? WHERE id=?", (new_state, change_id))
    db.execute(
        "INSERT INTO audit(change_id,from_state,to_state,actor,at) VALUES(?,?,?,?,?)",
        (change_id, old, new_state, actor, utc_now()),
    )
    db.commit()


def report(db):
    return db.execute(
        "SELECT c.id,c.part_no,i.revision,c.title,c.owner,c.state "
        "FROM changes c JOIN items i USING(part_no) ORDER BY c.id"
    ).fetchall()


def main():
    parser = argparse.ArgumentParser(description="Engineering change tracker")
    parser.add_argument("--db", default="changes.db")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    item = sub.add_parser("add-item")
    item.add_argument("part_no"); item.add_argument("revision"); item.add_argument("description")
    create = sub.add_parser("create-change")
    create.add_argument("part_no"); create.add_argument("title"); create.add_argument("owner")
    move = sub.add_parser("transition")
    move.add_argument("id", type=int); move.add_argument("state"); move.add_argument("actor")
    sub.add_parser("report")
    args = parser.parse_args()
    db = connect(args.db); init_db(db)
    if args.command == "add-item": add_item(db, args.part_no, args.revision, args.description)
    elif args.command == "create-change": print(create_change(db, args.part_no, args.title, args.owner))
    elif args.command == "transition": transition(db, args.id, args.state, args.actor)
    elif args.command == "report":
        for row in report(db): print(dict(row))


if __name__ == "__main__":
    main()

