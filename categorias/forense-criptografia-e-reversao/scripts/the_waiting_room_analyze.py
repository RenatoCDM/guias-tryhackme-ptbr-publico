#!/usr/bin/env python3
"""Analyze The Waiting Room artifacts without executing the embedded HTA/JS.

Requirements: one-extract, python-evtx and tshark. Run with the three original
artifacts from the room; the OneNote attachment is extracted in a temp folder.
"""

import argparse
import base64
from email import policy
from email.parser import BytesParser
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

from Evtx.Evtx import Evtx


NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def rc4(ciphertext, key):
    state = list(range(256))
    j = 0
    for i in range(256):
        j = (j + state[i] + key[i % len(key)]) % 256
        state[i], state[j] = state[j], state[i]
    i = j = 0
    output = bytearray()
    for byte in ciphertext:
        i = (i + 1) % 256
        j = (j + state[i]) % 256
        state[i], state[j] = state[j], state[i]
        output.append(byte ^ state[(state[i] + state[j]) % 256])
    return bytes(output)


def onenote_from_email(email_path, output):
    message = BytesParser(policy=policy.default).parsebytes(email_path.read_bytes())
    for part in message.iter_attachments():
        if part.get_content_type() == "application/onenote":
            output.write_bytes(part.get_payload(decode=True))
            return
    raise ValueError("No OneNote attachment in email")


def disguised_name(one):
    for offset in (0, 1):
        text = one[offset:].decode("utf-16le", errors="ignore")
        for candidate in re.findall(r"[\x20-\x7e\u202e]{5,100}", text):
            if "\u202e" in candidate and ".hta" in candidate:
                return candidate
    raise ValueError("No filename containing U+202E and .hta found")


def extracted_hta(one_path, folder):
    subprocess.run(
        ["one-extract", "--extract-files", "--output-directory", str(folder), str(one_path)],
        check=True,
        capture_output=True,
        text=True,
    )
    for file in folder.glob("*.extracted"):
        content = file.read_bytes()
        if b"<hta:application" in content:
            return content
    raise ValueError("No HTA object extracted from OneNote")


def decoded_hta_values(hta):
    text = hta.decode("latin1")
    match = re.search(r"var entries=\[(.*?)\];function value", text, re.S)
    if not match:
        raise ValueError("No encoded string array in HTA")
    encoded = re.findall(r'"([0-9a-fA-F]+)"', match.group(1))
    values = [bytes(byte ^ 57 for byte in bytes.fromhex(value)).decode("latin1") for value in encoded]
    key_index = int(re.search(r"h=value\((\d+)\)", text).group(1))
    key = bytes.fromhex(values[key_index])
    url = next(value for value in values if value.startswith("http://") or value.startswith("https://"))
    return key, url


def interpreter_pid(evtx_path):
    with Evtx(str(evtx_path)) as log:
        for record in log.records():
            try:
                event = ET.fromstring(record.xml())
            except ET.ParseError:
                continue
            if event.findtext("./e:System/e:EventID", namespaces=NS) != "1":
                continue
            fields = {
                item.attrib.get("Name", ""): item.text or ""
                for item in event.findall("./e:EventData/e:Data", NS)
            }
            if "cscript.exe" in fields.get("Image", "").lower() and "receipt.js" in fields.get("CommandLine", "").lower():
                return fields["ProcessId"]
    raise ValueError("No Sysmon process-creation event for receipt.js")


def posted_document(pcap_path, key):
    result = subprocess.run(
        ["tshark", "-r", str(pcap_path), "-Y", "http.request.method == POST", "-T", "fields", "-e", "http.file_data"],
        check=True,
        capture_output=True,
        text=True,
    )
    for line in result.stdout.splitlines():
        try:
            request = json.loads(bytes.fromhex(line).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            continue
        if "data" in request and "document" in request:
            document = rc4(base64.b64decode(request["data"]), key)
            return request["document"], document
    raise ValueError("No JSON POST containing an encrypted document")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("email", type=Path)
    parser.add_argument("evtx", type=Path)
    parser.add_argument("pcap", type=Path)
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="waiting-room-") as temporary:
        folder = Path(temporary)
        one_path = folder / "Remittance.one"
        onenote_from_email(args.email, one_path)
        name = disguised_name(one_path.read_bytes())
        hta = extracted_hta(one_path, folder)
        key, url = decoded_hta_values(hta)
        pid = interpreter_pid(args.evtx)
        document_name, document = posted_document(args.pcap, key)

    print("Q1 embedded HTA SHA-256:", sha256(hta))
    print("Q2 original filename:", repr(name))
    print("Q2 Unicode control:", " ".join(f"U+{ord(c):04X}" for c in name if ord(c) > 127))
    print("Q3 downloaded stage URL:", url)
    print("Q3 hostname:", urlparse(url).hostname)
    print("Q4 interpreter PID:", pid)
    print("Q5 RC4 key (hex):", key.hex())
    print("Q6 transferred document:", document_name, f"({len(document)} bytes)")
    print("Q6 transferred document SHA-256:", sha256(document))
    print("Q6 CSV header:", document.splitlines()[0].decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()
