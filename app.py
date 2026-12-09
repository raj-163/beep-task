"""Vercel entrypoint (WSGI): GET /jobs?city=Pune&q=analyst"""
import json
from urllib.parse import parse_qs
from jobfeed.feed import load, search

JOBS = load()

def app(environ, start_response):
    if environ["PATH_INFO"] != "/jobs":
        status, body = "404 Not Found", {"error": "not found"}
    else:
        qs = parse_qs(environ.get("QUERY_STRING", ""))
        status = "200 OK"
        body = search(JOBS, city=qs.get("city", [None])[0], role_contains=qs.get("q", [None])[0])
    data = json.dumps(body).encode()
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(data)))])
    return [data]
