#!/usr/bin/env python3
"""Recebe a flag lida pelo processo Java da Lab Machine IronHold."""

import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        flag = query.get("flag", [""])[0].strip()
        if flag:
            print("Flag recebida:", flag, flush=True)
        else:
            print("Conexão recebida:", self.path, flush=True)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("bind_ip", help="IP da interface VPN que a Lab Machine alcança")
    parser.add_argument("--port", type=int, default=18082)
    args = parser.parse_args()
    print(f"Aguardando em {args.bind_ip}:{args.port}", flush=True)
    HTTPServer((args.bind_ip, args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
