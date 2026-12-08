import argparse, hashlib, json, os, secrets, sqlite3
from pathlib import Path

VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov", ".m4v"}
RATING_LEVEL = {"TV-Y": 0, "TV-Y7": 1, "TV-G": 2, "TV-PG": 3, "TV-14": 4, "TV-MA": 5}


def connect(path):
    db = sqlite3.connect(path); db.row_factory = sqlite3.Row; return db


def init_db(db):
    db.executescript("""
    CREATE TABLE IF NOT EXISTS media(id INTEGER PRIMARY KEY, title TEXT NOT NULL, path TEXT UNIQUE NOT NULL,
      kind TEXT NOT NULL DEFAULT 'episode', rating TEXT NOT NULL DEFAULT 'TV-G', duration_minutes INTEGER NOT NULL DEFAULT 24);
    CREATE TABLE IF NOT EXISTS channels(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, max_rating TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT NOT NULL);
    """); db.commit()


def hash_pin(pin, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", pin.encode(), bytes.fromhex(salt), 200_000).hex()
    return f"{salt}:{digest}"


def verify_pin(pin, stored):
    salt, _ = stored.split(":", 1)
    return secrets.compare_digest(hash_pin(pin, salt), stored)


def import_media(db, root):
    count = 0
    for path in Path(root).rglob("*"):
        if path.is_file() and path.suffix.lower() in VIDEO_EXTENSIONS:
            kind = "interstitial" if "commercial" in path.stem.lower() or "interstitial" in path.stem.lower() else "episode"
            db.execute("INSERT OR IGNORE INTO media(title,path,kind) VALUES(?,?,?)", (path.stem, str(path.resolve()), kind))
            count += 1
    db.commit(); return count


def add_channel(db, name, max_rating):
    if max_rating not in RATING_LEVEL: raise ValueError("Unsupported rating")
    db.execute("INSERT INTO channels(name,max_rating) VALUES(?,?)", (name,max_rating)); db.commit()


def build_schedule(db, channel_name, minutes):
    channel = db.execute("SELECT * FROM channels WHERE name=?", (channel_name,)).fetchone()
    if not channel: raise ValueError("Channel does not exist")
    allowed = [key for key,value in RATING_LEVEL.items() if value <= RATING_LEVEL[channel["max_rating"]]]
    placeholders = ",".join("?" for _ in allowed)
    episodes = db.execute(f"SELECT * FROM media WHERE kind='episode' AND rating IN ({placeholders}) ORDER BY title", allowed).fetchall()
    if not episodes: return []
    result=[]; elapsed=0; index=0
    while elapsed < minutes:
        row=episodes[index % len(episodes)]; duration=row["duration_minutes"]
        if elapsed + duration > minutes: break
        result.append({"start_minute":elapsed,"title":row["title"],"path":row["path"],"duration":duration})
        elapsed += duration; index += 1
    return result


def main():
    p=argparse.ArgumentParser(); p.add_argument("--db",default="nostalgia.db")
    sub=p.add_subparsers(dest="command",required=True); sub.add_parser("init")
    imp=sub.add_parser("import-media"); imp.add_argument("folder")
    chan=sub.add_parser("add-channel"); chan.add_argument("name"); chan.add_argument("rating")
    sched=sub.add_parser("schedule"); sched.add_argument("name"); sched.add_argument("--minutes",type=int,default=120)
    args=p.parse_args(); db=connect(args.db); init_db(db)
    if args.command=="import-media": print(import_media(db,args.folder))
    elif args.command=="add-channel": add_channel(db,args.name,args.rating)
    elif args.command=="schedule": print(json.dumps(build_schedule(db,args.name,args.minutes),indent=2))


if __name__ == "__main__": main()

