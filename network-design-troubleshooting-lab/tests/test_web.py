import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
import app as web
class WebTests(unittest.TestCase):
 def test_diagnosis(self):
  client=web.app.test_client(); self.assertEqual(len(client.get('/api/scenarios').get_json()),5)
  self.assertTrue(client.post('/api/diagnose/3',json={'answer':'DNS failure'}).get_json()['correct'])
