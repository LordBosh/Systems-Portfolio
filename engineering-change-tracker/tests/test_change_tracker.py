import sqlite3
import unittest

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
import change_tracker as tracker


class ChangeTrackerTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.row_factory = sqlite3.Row
        tracker.init_db(self.db)
        tracker.add_item(self.db, "HARNESS-100", "A", "Fictional harness")

    def test_workflow_and_audit(self):
        change_id = tracker.create_change(self.db, "HARNESS-100", "Update label", "josh")
        tracker.transition(self.db, change_id, "Review", "josh")
        tracker.transition(self.db, change_id, "Approved", "reviewer")
        self.assertEqual(tracker.report(self.db)[0]["state"], "Approved")
        count = self.db.execute("SELECT count(*) FROM audit").fetchone()[0]
        self.assertEqual(count, 3)

    def test_invalid_transition_rejected(self):
        change_id = tracker.create_change(self.db, "HARNESS-100", "Update label", "josh")
        with self.assertRaises(ValueError):
            tracker.transition(self.db, change_id, "Implemented", "josh")


if __name__ == "__main__": unittest.main()

