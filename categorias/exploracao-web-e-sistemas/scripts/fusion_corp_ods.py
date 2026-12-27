#!/usr/bin/env python3
"""Print visible cell text from an OpenDocument spreadsheet."""

import argparse
import xml.etree.ElementTree as ET
from zipfile import ZipFile


TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
TEXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spreadsheet")
    args = parser.parse_args()

    with ZipFile(args.spreadsheet) as archive:
        root = ET.fromstring(archive.read("content.xml"))

    for row in root.iter(TABLE + "table-row"):
        fields = []
        for cell in row:
            if cell.tag not in (TABLE + "table-cell", TABLE + "covered-table-cell"):
                continue
            value = " ".join(
                "".join(part.itertext()).strip()
                for part in cell.iter(TEXT + "p")
            ).strip()
            repeat = min(int(cell.get(TABLE + "number-columns-repeated", "1")), 20)
            fields.extend([value] * repeat)
        if any(fields):
            print("\t".join(fields).rstrip())


if __name__ == "__main__":
    main()
