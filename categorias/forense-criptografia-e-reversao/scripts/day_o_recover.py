#!/usr/bin/env python3
"""Recover the Day-O key and approval reference from dumped lab artifacts.

The input report comes from Speakeasy emulating the VAD dumped by Volatility.
The cache is the DataSectionObject dump of review-cache.dat. Nothing from the
sample is executed by this helper; OpenSSL only decrypts the cache bytes.
"""

import argparse
import base64
import io
import json
import re
import subprocess
import zipfile
from pathlib import Path


def recover_key(report: dict) -> bytes:
    for entry in report.get("entry_points", []):
        for call in entry.get("apis", []):
            if call.get("api_name") != "kernel32.WinExec":
                continue
            for argument in call.get("args", []):
                match = re.search(r"-EncodedCommand\s+([A-Za-z0-9+/=]+)", str(argument))
                if not match:
                    continue
                stage = base64.b64decode(match.group(1)).decode("utf-16le")
                encoded_key = re.search(r"FromBase64String\('([^']+)'\)", stage)
                if encoded_key:
                    print("Decoded PowerShell stage:", stage)
                    return base64.b64decode(encoded_key.group(1))
    raise ValueError("No WinExec call with an encoded PowerShell AES key was found")


def recover_zip(cache: bytes, key: bytes) -> zipfile.ZipFile:
    iv = cache[:16]
    # Volatility's data-section dump is page-aligned, so trailing zeroes are
    # not necessarily part of the original encrypted file.
    nonzero_end = len(cache.rstrip(b"\0"))
    for end in range(((nonzero_end + 15) // 16) * 16, min(len(cache), nonzero_end + 48) + 1, 16):
        decrypted = subprocess.run(
            ["openssl", "enc", "-d", "-aes-256-cbc", "-K", key.hex(), "-iv", iv.hex()],
            input=cache[16:end], capture_output=True, check=False,
        )
        if decrypted.returncode:
            continue
        try:
            archive = zipfile.ZipFile(io.BytesIO(decrypted.stdout))
            if archive.testzip() is None:
                print("Encrypted file length:", end, "bytes (including IV)")
                return archive
        except zipfile.BadZipFile:
            pass
    raise ValueError("Could not decrypt a valid ZIP from the cache dump")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("speakeasy_report", type=Path)
    parser.add_argument("cache_dump", type=Path)
    args = parser.parse_args()

    report = json.loads(args.speakeasy_report.read_text())
    key = recover_key(report)
    print("Windows API: kernel32.WinExec")
    print("AES-256 key (hex):", key.hex())
    archive = recover_zip(args.cache_dump.read_bytes(), key)
    print("ZIP entries:", ", ".join(archive.namelist()))
    for name in archive.namelist():
        if name.endswith("approval.txt"):
            text = archive.read(name).decode("utf-8", errors="replace")
            match = re.search(r"THM\{[^}\r\n]+\}", text)
            if match:
                print("Flag:", match.group(0))
                return
    raise ValueError("No approval flag found in the decrypted ZIP")


if __name__ == "__main__":
    main()
