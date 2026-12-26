#!/usr/bin/env python3
"""Extract the password list embedded in CherryBlossom's CherryTree XML."""

import argparse
import base64
from pathlib import Path
import re


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", type=Path, help="decrypted Journal.ctd XML file")
    parser.add_argument("--output", type=Path, default=Path("cherry-blossom.list"))
    args = parser.parse_args()

    xml = args.journal.read_text(encoding="utf-8", errors="replace")
    for match in re.finditer(r"<encoded_png\b([^>]*)>(.*?)</encoded_png>", xml, re.S):
        attributes, content = match.groups()
        if not re.search(r"\bfilename\s*=\s*['\"]cherry-blossom\.list['\"]", attributes):
            continue
        args.output.write_bytes(base64.b64decode("".join(content.split())))
        print(f"Extracted {args.output} ({args.output.stat().st_size} bytes)")
        return
    raise SystemExit("cherry-blossom.list attachment not found")


if __name__ == "__main__":
    main()
