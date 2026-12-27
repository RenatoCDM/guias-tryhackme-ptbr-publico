#!/usr/bin/env python3
"""Decodifica os quatro Road Poneglyphs da sala One Piece, na ordem da jornada."""

import argparse
import base64
from pathlib import Path


BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def from_base58(value: str) -> bytes:
    number = 0
    for character in value:
        number = number * 58 + BASE58.index(character)
    prefix = len(value) - len(value.lstrip("1"))
    size = (number.bit_length() + 7) // 8
    return b"\x00" * prefix + number.to_bytes(size, "big")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("poneglyph", type=Path, nargs=4, help="arquivos 1, 2, 3 e 4")
    args = parser.parse_args()

    fragments = [path.read_text(encoding="ascii").strip() for path in args.poneglyph]
    morse = base64.b32decode("".join(fragments), casefold=True).decode("ascii")
    tokens = morse.split()
    if any(token not in {"-----", ".----"} for token in tokens):
        raise SystemExit("A camada Morse contém símbolos diferentes de 0 e 1")
    bits = "".join("0" if token == "-----" else "1" for token in tokens)
    if len(bits) % 8:
        raise SystemExit("A camada binária não forma bytes completos")
    hex_text = bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits), 8))
    base58_text = bytes.fromhex(hex_text.decode("ascii")).decode("ascii")
    base64_text = from_base58(base58_text)
    print(base64.b64decode(base64_text, validate=True).decode("utf-8"))


if __name__ == "__main__":
    main()
