#!/usr/bin/env python3
"""Print two-character password variants based on the Middle Camp clue."""

import argparse
from itertools import product


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("base", help="word inferred from the notes on the target")
    args = parser.parse_args()

    for digit, special in product("0123456789", "!@#$%^&*?"):
        for candidate in (
            args.base + digit + special,
            args.base + special + digit,
            digit + special + args.base,
            special + digit + args.base,
            digit + args.base + special,
            special + args.base + digit,
        ):
            print(candidate)


if __name__ == "__main__":
    main()
