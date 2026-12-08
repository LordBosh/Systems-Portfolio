import tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
import app as web
class WebTests(unittest.TestCase):
 def setUp(self): self.tmp=tempfile.TemporaryDirectory(); web.DB_PATH=Path(self.tmp.name)/"test.db"; self.client=web.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def test_library_and_channel(self):
  self.assertEqual(self.client.post('/api/media',json={'title':'Demo','path':'/fiction/demo.mp4','rating':'TV-Y','duration':20}).status_code,201)
  self.assertEqual(self.client.post('/api/channels',json={'name':'Kids','rating':'TV-Y'}).status_code,201)
  self.assertTrue(self.client.get('/api/schedule/Kids').get_json())
