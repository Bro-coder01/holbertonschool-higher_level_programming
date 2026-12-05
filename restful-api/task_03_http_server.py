#!/usr/bin/python3
"""A simple API built using the standard HTTP server."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


class SimpleAPIHandler(BaseHTTPRequestHandler):
    """Handle GET requests for the simple API."""

    def do_GET(self):
        """Send a response according to the requested endpoint."""
        path = urlsplit(self.path).path
        status = 200
        content_type = "text/plain"
        if path == "/":
            body = "Hello, this is a simple API!"
        elif path == "/data":
            content_type = "application/json"
            body = json.dumps({"name": "John", "age": 30, "city": "New York"})
        elif path == "/status":
            body = "OK"
        elif path == "/info":
            content_type = "application/json"
            body = json.dumps({
                "version": "1.0",
                "description": "A simple API built with http.server"
            })
        else:
            status = 404
            body = "Endpoint not found"

        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    with HTTPServer(("", 8000), SimpleAPIHandler) as server:
        server.serve_forever()
