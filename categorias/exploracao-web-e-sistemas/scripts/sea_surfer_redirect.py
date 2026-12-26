#!/usr/bin/env python3
"""Serve um redirecionamento de teste para um arquivo local da Lab Machine."""

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--path", required=True, help="Caminho absoluto no host do PDF")
    args = parser.parse_args()
    if not args.path.startswith("/"):
        parser.error("--path deve ser absoluto")
    target = "file://" + args.path

    class Redirect(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            self.send_response(302)
            self.send_header("Location", target)
            self.send_header("Content-Length", "0")
            self.end_headers()

    print(f"Escutando na porta {args.port}; destino {target}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", args.port), Redirect).serve_forever()


if __name__ == "__main__":
    main()
