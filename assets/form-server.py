#!/usr/bin/env python3
"""Tiny one-shot workshop server: serves form.html, accepts one POST /submit,
writes answers.json, then shuts down so the waiting process can continue."""
import http.server, json, os, threading

DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, "answers.json")
PORT = 8765

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        with open(os.path.join(DIR, "form.html"), "rb") as f:
            body = f.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/submit":
            self.send_response(404); self.end_headers(); return
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length)
        json.loads(data)  # validate
        with open(OUT, "wb") as f:
            f.write(data)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')
        threading.Thread(target=self.server.shutdown, daemon=True).start()

    def log_message(self, *args):
        pass

if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Workshop form running at http://localhost:{PORT}")
    srv.serve_forever()
    print(f"Answers saved to {OUT}")
