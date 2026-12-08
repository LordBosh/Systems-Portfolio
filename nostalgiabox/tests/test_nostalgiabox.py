import sqlite3, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
import nostalgiabox as app


class NostalgiaBoxTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:"); self.db.row_factory=sqlite3.Row; app.init_db(self.db)

    def test_pin_hash(self):
        stored=app.hash_pin("2468")
        self.assertTrue(app.verify_pin("2468",stored)); self.assertFalse(app.verify_pin("0000",stored))

    def test_rating_filter(self):
        self.db.execute("INSERT INTO media(title,path,rating,duration_minutes) VALUES('Kid Show','/fiction/kid.mp4','TV-Y',20)")
        self.db.execute("INSERT INTO media(title,path,rating,duration_minutes) VALUES('Adult Show','/fiction/adult.mp4','TV-MA',20)")
        self.db.commit(); app.add_channel(self.db,"Junior","TV-Y7")
        schedule=app.build_schedule(self.db,"Junior",40)
        self.assertEqual({item['title'] for item in schedule},{"Kid Show"})


if __name__ == "__main__": unittest.main()

