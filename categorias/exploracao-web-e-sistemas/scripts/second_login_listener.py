#!/usr/bin/env python3
"""Listener HTTP local para o fluxo de login da sala Second."""

import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs


class Handler(BaseHTTPRequestHandler):
    page = b""

    def do_GET(self):
        print(f"GET {self.client_address[0]} {self.path} Authorization={self.headers.get('Authorization', '')}", flush=True)
        body = self.page or b'<form method="post"><input name="username"><input name="password"><button>Log in</button></form>'
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(min(length, 65536))
        fields = parse_qs(raw.decode("utf-8", errors="replace"), keep_blank_values=True)
        print(f"POST {self.client_address[0]} {self.path} Authorization={self.headers.get('Authorization', '')} fields={fields}", flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def do_CONNECT(self):
        print(f"CONNECT {self.client_address[0]} {self.path} Authorization={self.headers.get('Authorization', '')}", flush=True)
        self.send_response(200)
        self.end_headers()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", nargs="?", type=int, default=8080)
    parser.add_argument("--page", type=Path, help="Cópia local do formulário de login")
    args = parser.parse_args()
    if args.page:
        Handler.page = args.page.read_bytes()
    print(f"Escutando em 0.0.0.0:{args.port}", flush=True)
    HTTPServer(("0.0.0.0", args.port), Handler).serve_forever()
