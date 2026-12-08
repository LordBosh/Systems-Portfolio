import http.server, socketserver, threading, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from healthcheck import check


class HealthcheckTests(unittest.TestCase):
    def test_local_http_server_is_up(self):
        server = socketserver.TCPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        try:
            self.assertTrue(check(f"http://127.0.0.1:{server.server_address[1]}"))
        finally:
            server.shutdown(); server.server_close()


if __name__ == "__main__": unittest.main()
