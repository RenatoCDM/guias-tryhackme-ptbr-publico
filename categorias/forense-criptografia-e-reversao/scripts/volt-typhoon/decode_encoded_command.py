#!/usr/bin/env python3
"""Decodifica o argumento Base64 de um PowerShell -EncodedCommand."""

import argparse
import base64
import binascii
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base64_value", nargs="?", help="valor de -EncodedCommand; ou via stdin")
    args = parser.parse_args()

    value = args.base64_value or sys.stdin.read().strip()
    if not value:
        parser.error("informe o valor Base64")

    try:
        command = base64.b64decode(value, validate=True).decode("utf-16le")
    except (binascii.Error, UnicodeDecodeError) as exc:
        parser.error(f"Base64/UTF-16LE inválido: {exc}")
    print(command)


if __name__ == "__main__":
    main()
