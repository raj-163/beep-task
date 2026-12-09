"""GET /jobs?city=Pune&q=analyst  ->  JSON, newest first. Run: python -m jobfeed.server"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

JOBS = load()

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/jobs":
            return self._send(404, {"error": "not found"})
        qs = parse_qs(url.query)
        result = search(JOBS, city=qs.get("city", [None])[0], role_contains=qs.get("q", [None])[0])
        self._send(200, result)

    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    import os
    ThreadingHTTPServer(("", int(os.environ.get("PORT", 8000))), Handler).serve_forever()
