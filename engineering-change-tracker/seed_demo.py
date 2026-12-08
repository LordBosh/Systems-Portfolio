import os
from pathlib import Path
import change_tracker as tracker

DB = Path(os.environ.get("CHANGE_DB", Path(__file__).parent / "changes.db"))
if DB.exists(): DB.unlink()
db = tracker.connect(DB); tracker.init_db(db)
tracker.add_item(db, "HARNESS-100", "A", "Fictional avionics test harness")
tracker.add_item(db, "PANEL-210", "C", "Fictional control panel")
first = tracker.create_change(db, "HARNESS-100", "Update connector callout", "joshua")
tracker.transition(db, first, "Review", "joshua")
second = tracker.create_change(db, "PANEL-210", "Clarify installation note", "joshua")
tracker.transition(db, second, "Review", "joshua")
tracker.transition(db, second, "Approved", "reviewer")
print(f"Created {DB} with {len(tracker.report(db))} fictional changes")

