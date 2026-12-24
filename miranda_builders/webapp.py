from __future__ import annotations
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from . import __version__
from .core import Store
from .webui import HTML


def make_handler(store):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _host_ok(self):
            # Anti DNS-rebinding: a rebound page arrives with the attacker Host.
            return self.headers.get("Host", "").split(":")[0].strip().lower() in {"127.0.0.1", "localhost"}

        def _mutation_ok(self):
            # Anti CSRF: browser POST always sends Origin; form posts are
            # cross-site. Local tools without Origin (curl) stay allowed.
            if not self._host_ok():
                return False
            if self.headers.get("Sec-Fetch-Site") not in (None, "same-origin", "none"):
                return False
            origin = self.headers.get("Origin")
            if not origin:
                return True
            u = urlparse(origin)
            return u.scheme == "http" and u.hostname in {"127.0.0.1", "localhost"}

        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else body.encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(data)

        def _json(self, code, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False))

        def do_GET(self):
            if not self._host_ok():
                return self._json(403, {"error": "Somente acesso local"})
            u = urlparse(self.path)
            try:
                if u.path == "/":
                    return self._send(200, HTML.replace("__VERSION__", __version__), "text/html; charset=utf-8")
                if u.path == "/api/state":
                    return self._json(200, store.state())
                if u.path == "/api/status":
                    return self._json(200, {"name": "Miranda Builders", "version": __version__, "local_only": True, "external_ai_calls": False})
                if u.path == "/api/export":
                    pid = parse_qs(u.query).get("project_id", [""])[0]
                    return self._send(200, store.export_markdown(pid), "text/markdown; charset=utf-8")
                return self._json(404, {"error": "Não encontrado"})
            except ValueError as e:
                return self._json(400, {"error": str(e)})

        def do_POST(self):
            if not self._mutation_ok():
                return self._json(403, {"error": "Somente acesso local"})
            if not (self.headers.get("Content-Type") or "").startswith("application/json"):
                return self._json(415, {"error": "Content-Type deve ser application/json"})
            try:
                length = int(self.headers.get("Content-Length", 0))
                if length < 0 or length > 65536:
                    return self._json(413, {"error": "Corpo grande demais"})
                data = json.loads(self.rfile.read(length) or b"{}")
                if self.path == "/api/projects":
                    return self._json(201, store.create_project(data.get("name"), data.get("idea"), data.get("audience", ""), data.get("template", "saas")))
                if self.path == "/api/tasks":
                    return self._json(201, store.add_task(data.get("project_id"), data.get("title"), data.get("agent", "builder")))
                if self.path == "/api/tasks/status":
                    return self._json(200, store.set_task_status(data.get("task_id"), data.get("status")))
                if self.path == "/api/projects/delete":
                    store.delete_project(data.get("project_id"))
                    return self._json(200, {"ok": True})
                return self._json(404, {"error": "Não encontrado"})
            except (ValueError, json.JSONDecodeError) as e:
                return self._json(400, {"error": str(e)})
    return Handler


def serve(port=8772, store=None):
    store = store or Store()
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(store))
    print(f"Miranda Builders v{__version__}: http://127.0.0.1:{port}/")
    server.serve_forever()
