#!/usr/bin/env python3
"""Listener TCP interativo para o shell reverso da sala Spring."""

import argparse
import socket
import sys
import threading


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bind", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()

    def copy_output(connection: socket.socket) -> None:
        while True:
            data = connection.recv(4096)
            if not data:
                break
            sys.stdout.write(data.decode("utf-8", "replace"))
            sys.stdout.flush()

    with socket.socket() as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((args.bind, args.port))
        server.listen(1)
        print(f"Ouvindo em {args.bind}:{args.port}", flush=True)
        connection, address = server.accept()
        print(f"Conexão de {address}", flush=True)
        with connection:
            threading.Thread(target=copy_output, args=(connection,), daemon=True).start()
            for line in sys.stdin:
                connection.sendall(line.encode("utf-8"))


if __name__ == "__main__":
    main()
