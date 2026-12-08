import tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
import app as web

class WebTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); web.DB_PATH=Path(self.tmp.name)/"test.db"; self.client=web.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def test_create_item_and_change(self):
  self.assertEqual(self.client.post('/api/items',json={'part_no':'H-1','revision':'A','description':'Test'}).status_code,201)
  self.assertEqual(self.client.post('/api/changes',json={'part_no':'H-1','title':'Update','owner':'josh'}).status_code,201)
  self.assertEqual(len(self.client.get('/api/changes').get_json()),1)
