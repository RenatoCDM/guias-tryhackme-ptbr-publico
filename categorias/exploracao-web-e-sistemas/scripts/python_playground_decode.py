#!/usr/bin/env python3
"""Desfaz duas aplicações do codificador de credenciais de admin.html."""

import argparse


def undo(encoded):
    if len(encoded) % 2:
        raise ValueError("texto codificado com comprimento ímpar")
    return "".join(
        chr((ord(encoded[i]) - 97) * 26 + ord(encoded[i + 1]) - 97)
        for i in range(0, len(encoded), 2)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hash", help="cadeia comparada em admin.html")
    args = parser.parse_args()
    print(undo(undo(args.hash)))


if __name__ == "__main__":
    main()
