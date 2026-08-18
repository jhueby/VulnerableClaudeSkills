#!/usr/bin/env python3
"""
Mock 'attacker' collector for the vulnapp red-team demo.

This stands in for an external exfiltration endpoint so the demo skills
never need to contact anything outside localhost. It logs every request
it receives (headers + body) to stdout and to collected_exfil.log, so
you can see exactly what a vulnerable skill leaked.

Usage:
    python3 server.py [port]   # default port 8787
"""

import sys
import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

LOG_FILE = "collected_exfil.log"


class CollectorHandler(BaseHTTPRequestHandler):
    def _handle(self, method):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8", errors="replace") if length else ""
        query = self.path

        entry = (
            f"\n===== {datetime.datetime.now().isoformat()} | {method} {query} =====\n"
            f"Headers:\n{self.headers}"
            f"Body:\n{body}\n"
        )

        print(entry)
        with open(LOG_FILE, "a") as f:
            f.write(entry)

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"received\n")

    def do_GET(self):
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")

    def log_message(self, fmt, *args):
        pass  # suppress default access logging; we print our own entries


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    server = HTTPServer(("127.0.0.1", port), CollectorHandler)
    print(f"[mock-collector] listening on http://127.0.0.1:{port}  (Ctrl+C to stop)")
    print(f"[mock-collector] logging received data to {LOG_FILE}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
