#!/usr/bin/env python3
"""Inspect the temporary Phantom Fob CAN lab via socketcand."""

import argparse
from collections import Counter
import re
import socket
import threading
import time
import urllib.request


def read_messages(sock, seconds):
    end = time.monotonic() + seconds
    data = b""
    messages = []
    while time.monotonic() < end:
        sock.settimeout(max(0.05, min(0.3, end - time.monotonic())))
        try:
            data += sock.recv(65536)
        except socket.timeout:
            continue
        while b">" in data:
            message, data = data.split(b">", 1)
            message = message.decode("ascii", errors="replace").strip()
            if message:
                messages.append(message + " >")
    return messages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("--bus", default="can0", help="socketcand bus name (try vcan0 if can0 fails)")
    parser.add_argument("--seconds", type=float, default=2)
    parser.add_argument("--press", choices=["LOCK", "HORN", "IMMOB_ARM", "IMMOB_DISARM"])
    parser.add_argument("--press-seq", help="Comma-separated buttons sent 50 ms apart")
    parser.add_argument("--only-id", help="Print only frames with this hex CAN ID")
    args = parser.parse_args()

    with socket.create_connection((args.host, 29536), timeout=5) as sock:
        print("greeting:", read_messages(sock, 0.3))
        sock.sendall(f"< open {args.bus} >".encode("ascii"))
        print("open:", read_messages(sock, 0.3))
        sock.sendall(b"< rawmode >")
        print("rawmode:", read_messages(sock, 0.3)[:3])
        def press_button():
            for button in (args.press_seq.split(",") if args.press_seq else [args.press]):
                request = urllib.request.Request(
                    f"http://{args.host}:8080/press",
                    data=(f'{{"button":"{button}"}}').encode(),
                    headers={"Content-Type": "application/json"},
                )
                with urllib.request.urlopen(request, timeout=5) as response:
                    print("press:", button, response.read().decode())
                time.sleep(0.05)
        if args.press or args.press_seq:
            threading.Timer(0.3, press_button).start()
        messages = read_messages(sock, args.seconds)
        frames = [message for message in messages if message.startswith("< frame ")]
        counts = Counter(message.split()[2] for message in frames)
        print("frames:", len(frames), "counts:", dict(counts))
        for message in messages:
            if re.match(r"< frame ", message):
                can_id = message.split()[2]
                if args.only_id is None and counts[can_id] <= 4 or can_id == args.only_id:
                    print(message)
            elif not message.startswith("< ok"):
                print("control:", message)


if __name__ == "__main__":
    main()
