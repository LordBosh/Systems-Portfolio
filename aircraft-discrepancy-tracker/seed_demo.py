import os
from pathlib import Path
import discrepancy_tracker as tracker

DB = Path(os.environ.get("DISCREPANCY_DB", Path(__file__).parent / "discrepancies.db"))
if DB.exists(): DB.unlink()
db = tracker.connect(DB); tracker.init_db(db)
one = tracker.open_discrepancy(db, "TRAINER-01", "AVIONICS", "Display intermittently blanks", "joshua")
tracker.update_status(db, one, "In Work")
two = tracker.open_discrepancy(db, "TRAINER-02", "ELECTRICAL", "Panel light fails operational check", "joshua")
tracker.update_status(db, two, "Awaiting Test", "Replaced fictional lamp assembly")
three = tracker.open_discrepancy(db, "LAB-AIRCRAFT", "COMMUNICATIONS", "Intermittent audio condition", "joshua")
tracker.update_status(db, three, "Closed", "Reseated fictional connector", "Operational check passed")
print(f"Created {DB} with {len(tracker.list_records(db))} fictional discrepancies")

