import sqlite3, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
import discrepancy_tracker as tracker


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:"); self.db.row_factory = sqlite3.Row
        tracker.init_db(self.db)

    def test_close_requires_evidence(self):
        record = tracker.open_discrepancy(self.db,"TRAINER-01","AVIONICS","Blank display","josh")
        with self.assertRaises(ValueError): tracker.update_status(self.db,record,"Closed")
        tracker.update_status(self.db,record,"Closed","Reseated fictional connector","Operational check passed")
        self.assertEqual(tracker.list_records(self.db)[0]["status"], "Closed")


if __name__ == "__main__": unittest.main()

