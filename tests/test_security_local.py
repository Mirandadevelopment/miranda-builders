"""Local-server hardening: Host/Origin/CSRF, body cap, headers."""
import tempfile
from pathlib import Path

import http.client, json, threading, unittest

def call(port, method, path, body=None, headers=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    conn.request(method, path, body=body, headers=headers or {})
    r = conn.getresponse(); data = r.read(); hdrs = dict(r.getheaders()); conn.close()
    return r.status, hdrs, data

JSON = {"Content-Type": "application/json"}

from http.server import ThreadingHTTPServer
from miranda_builders.core import Store
from miranda_builders.webapp import make_handler

class LocalSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(Store(Path(cls.tmp.name) / "d.json")))
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown(); cls.tmp.cleanup()

    def test_rebinding_host_rejected_on_read(self):
        s, _, _ = call(self.port, "GET", "/api/state", headers={"Host": "rebind.evil.example"})
        self.assertEqual(s, 403)
    def test_cross_site_origin_rejected_on_delete_project(self):
        s, _, _ = call(self.port, "POST", "/api/projects/delete", json.dumps({"project_id": "x"}),
                       {**JSON, "Origin": "https://evil.example", "Sec-Fetch-Site": "cross-site"})
        self.assertEqual(s, 403)
    def test_form_content_type_rejected(self):
        s, _, _ = call(self.port, "POST", "/api/projects", "name=x",
                       {"Content-Type": "application/x-www-form-urlencoded"})
        self.assertEqual(s, 415)
    def test_oversized_body_rejected(self):
        s, _, _ = call(self.port, "POST", "/api/projects", json.dumps({"name": "x" * 70000}), JSON)
        self.assertEqual(s, 413)
    def test_same_origin_ok_and_headers_present(self):
        s, h, _ = call(self.port, "GET", "/api/status")
        self.assertEqual(s, 200)
        self.assertIn("frame-ancestors 'none'", h.get("Content-Security-Policy", ""))
        s, _, _ = call(self.port, "POST", "/api/projects",
                       json.dumps({"name": "Seguro", "idea": "Dor real"}),
                       {**JSON, "Origin": f"http://127.0.0.1:{self.port}", "Sec-Fetch-Site": "same-origin"})
        self.assertEqual(s, 201)
if __name__ == "__main__": unittest.main()
