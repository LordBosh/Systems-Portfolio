import os
from pathlib import Path
import nostalgiabox as app

DB = Path(os.environ.get("NOSTALGIA_DB", Path(__file__).parent / "nostalgia.db"))
if DB.exists(): DB.unlink()
db = app.connect(DB); app.init_db(db)
fictional = [
    ("Morning Adventures", "/fiction/morning-adventures.mp4", "TV-Y", 24),
    ("Neighborhood Friends", "/fiction/neighborhood-friends.mp4", "TV-Y", 24),
    ("Rocket Club", "/fiction/rocket-club.mp4", "TV-Y7", 24),
]
db.executemany("INSERT INTO media(title,path,rating,duration_minutes) VALUES(?,?,?,?)", fictional)
db.commit(); app.add_channel(db, "Weekend Mix", "TV-Y7")
print(f"Created {DB} and a {len(app.build_schedule(db, 'Weekend Mix', 120))}-item fictional schedule")

