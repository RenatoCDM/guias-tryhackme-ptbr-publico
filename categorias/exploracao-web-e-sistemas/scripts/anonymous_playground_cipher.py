#!/usr/bin/env python3
"""Decode the pairwise alphabet cipher used by Anonymous Playground."""

import argparse


def decode(part: str) -> str:
    if len(part) % 2:
        raise ValueError("each part must contain pairs of letters")
    result = []
    for left, right in zip(part[::2], part[1::2]):
        if not left.isalpha() or not right.isalpha():
            raise ValueError("ciphertext must contain only letters")
        number = ord(left.lower()) - 96 + ord(right.lower()) - 96
        result.append(chr(97 + (number - 1) % 26))
    return "".join(result)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ciphertext", help="USER::PASSWORD token from the web page")
    args = parser.parse_args()
    parts = args.ciphertext.split("::")
    if len(parts) != 2:
        parser.error("ciphertext must have USER::PASSWORD format")
    try:
        print("::".join(decode(part) for part in parts))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
