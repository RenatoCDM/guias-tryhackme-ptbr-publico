#!/usr/bin/env python3
"""Forward one TCP port from a Windows VPN interface to the Kali NFS server."""

import argparse
import select
import socket
import socketserver


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("listen_ip", help="Windows VPN address")
    parser.add_argument("listen_port", type=int)
    parser.add_argument("kali_ip", help="Kali WSL address")
    parser.add_argument("kali_port", type=int)
    parser.add_argument("target_ip", help="only this Lab Machine may connect")
    args = parser.parse_args()

    class Handler(socketserver.BaseRequestHandler):
        def handle(self) -> None:
            if self.client_address[0] != args.target_ip:
                return
            with socket.create_connection((args.kali_ip, args.kali_port), timeout=5) as backend:
                endpoints = (self.request, backend)
                while True:
                    ready, _, _ = select.select(endpoints, [], [], 30)
                    if not ready:
                        return
                    for source in ready:
                        chunk = source.recv(65536)
                        if not chunk:
                            return
                        destination = backend if source is self.request else self.request
                        destination.sendall(chunk)

    class Server(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True

    with Server((args.listen_ip, args.listen_port), Handler) as server:
        server.serve_forever()


if __name__ == "__main__":
    main()
