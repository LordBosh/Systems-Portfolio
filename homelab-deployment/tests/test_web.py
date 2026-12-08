import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
import app as web
class WebTests(unittest.TestCase):
 def test_health_endpoint(self):
  response=web.app.test_client().get('/api/health'); self.assertEqual(response.status_code,200); self.assertEqual(len(response.get_json()),2)
