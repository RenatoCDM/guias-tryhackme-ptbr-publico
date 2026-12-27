#!/usr/bin/env python3
"""Recover a lab user's initial password from its double-MD5 hash."""

import argparse
from hashlib import md5


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username")
    parser.add_argument("stored_hash")
    args = parser.parse_args()
    expected = args.stored_hash.casefold()
    for month in range(1, 13):
        for day in range(1, 32):
            date = f"{day:02d}{month:02d}"
            initial = md5(f"{args.username}{date}".encode()).hexdigest()
            if md5(initial.encode()).hexdigest() == expected:
                print(f"ddmm={date} password={initial}")
                return
    raise SystemExit("No matching day and month")


if __name__ == "__main__":
    main()
