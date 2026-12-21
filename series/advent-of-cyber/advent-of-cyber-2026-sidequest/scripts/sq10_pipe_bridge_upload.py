#!/usr/bin/env python3
"""Upload the named-pipe bridge source to an authorized Windows ADMIN$ share."""

import argparse
import os
from pathlib import Path

from impacket.smbconnection import SMBConnection


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--parent-ip", required=True)
    parser.add_argument("--parent-name", required=True)
    parser.add_argument("--username", required=True)
    parser.add_argument("--domain", required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--remote-path", required=True,
                        help="path relative to ADMIN$, for example Temp\\bridge.ps1")
    args = parser.parse_args()
    if not os.environ.get("KRB5CCNAME"):
        parser.error("KRB5CCNAME must point to a valid CIFS ccache")
    conn = SMBConnection(args.parent_name, args.parent_ip, sess_port=445, timeout=20)
    conn.kerberosLogin(args.username, "", args.domain, useCache=True)
    with args.source.open("rb") as source:
        conn.putFile("ADMIN$", args.remote_path, source.read)
    print(f"Uploaded {args.source.name} to ADMIN$\\{args.remote_path}")
    conn.logoff()


if __name__ == "__main__":
    main()
