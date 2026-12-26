#!/usr/bin/env python3
"""Recover Dead Endpoint's JPEGs without executing the sample.

Run against the original read-only mounted ext4 volume so inode ctime is intact.
Requires the cryptography Python package supplied in the analysis VM.
"""

import argparse
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


MASK64 = (1 << 64) - 1


def splitmix64(state: int) -> tuple[int, int]:
    state = (state + 0x9E3779B97F4A7C15) & MASK64
    value = ((state ^ (state >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
    value = ((value ^ (value >> 27)) * 0x94D049BB133111EB) & MASK64
    return state, value ^ (value >> 31)


def key_for_seed(seed: int) -> bytes:
    state = seed
    key = bytearray()
    for _ in range(4):
        state, word = splitmix64(state)
        key.extend(word.to_bytes(8, "little"))
    return bytes(key)


def decrypt(data: bytes, key: bytes) -> bytes:
    if len(data) < 48 or data[:4] != b"GPH1":
        raise ValueError("Not a GPH1 locked image")
    nonce = data[16:28]
    tag = data[28:44]
    ciphertext = data[48:]
    return AESGCM(key).decrypt(nonce, ciphertext + tag, data[:28])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("originals", type=Path, help="originals directory on the mounted disk")
    parser.add_argument("--output", type=Path, default=Path("./recovered"))
    parser.add_argument("--window-ms", type=int, default=2000)
    args = parser.parse_args()

    files = sorted(args.originals.glob("*.jpg.locked"))
    if not files:
        parser.error("No *.jpg.locked files found")

    sample = files[0]
    data = sample.read_bytes()
    center_ms = sample.stat().st_ctime_ns // 1_000_000
    match = None
    for seed in range(center_ms - args.window_ms, center_ms + args.window_ms + 1):
        key = key_for_seed(seed)
        try:
            plaintext = decrypt(data, key)
        except Exception:
            continue
        if plaintext.startswith(b"\xff\xd8\xff"):
            match = (seed, key)
            break

    if match is None:
        raise SystemExit("No seed found; inspect the inode timestamp or widen --window-ms")

    seed, key = match
    print(f"Seed: {seed}")
    args.output.mkdir(parents=True, exist_ok=True)
    for locked in files:
        plaintext = decrypt(locked.read_bytes(), key)
        if not plaintext.startswith(b"\xff\xd8\xff"):
            raise SystemExit(f"Unexpected JPEG header in {locked}")
        destination = args.output / locked.name.removesuffix(".locked")
        destination.write_bytes(plaintext)
        print(f"Recovered: {destination}")


if __name__ == "__main__":
    main()
