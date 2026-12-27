#!/usr/bin/env python3
"""Execute a short command through the DX2 mail WebSocket.

The server limits the injected command to 25 characters. End the command
with ;# to discard the suffix added by the mail service.
"""

import argparse

import requests
import websocket


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ip")
    parser.add_argument("username")
    parser.add_argument("password")
    parser.add_argument("command")
    args = parser.parse_args()
    if len(args.command) > 25:
        parser.error("command is longer than the 25-character limit")

    session = requests.Session()
    response = session.post(
        f"http://{args.ip}:4346/",
        data={"user_name": args.username, "pass_word": args.password},
        allow_redirects=False,
        timeout=15,
    )
    if response.status_code != 303:
        raise RuntimeError(f"mail login returned HTTP {response.status_code}")

    ws = websocket.create_connection(
        f"ws://{args.ip}:4346/ws",
        cookie=f"id={session.cookies['id']}",
        timeout=10,
    )
    try:
        ws.send("UTC;" + args.command)
        ws.settimeout(5)
        print(ws.recv())
    finally:
        ws.close()


if __name__ == "__main__":
    main()
