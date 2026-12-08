import tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
import app as web
class WebTests(unittest.TestCase):
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); web.DB_PATH=Path(self.tmp.name)/"test.db"; self.client=web.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def test_create(self):
  response=self.client.post('/api/discrepancies',json={'aircraft':'T-1','system':'AVIONICS','description':'Test','owner':'josh'})
  self.assertEqual(response.status_code,201); self.assertEqual(len(self.client.get('/api/discrepancies').get_json()),1)
