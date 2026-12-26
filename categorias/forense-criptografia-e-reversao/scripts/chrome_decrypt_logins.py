#!/usr/bin/env python3
"""Decifra as entradas do Chrome a partir da chave mestra DPAPI recuperada."""

import argparse
import base64
import json
import sqlite3
from pathlib import Path

from Crypto.Cipher import AES
from impacket.dpapi import DPAPI_BLOB


def defang(url: str) -> str:
    return url.replace("https://", "hxxps[://]").replace("http://", "hxxp[://]").replace(".", "[.]")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path, help="Diretório 'Chrome/User Data' do ZIP")
    parser.add_argument("masterkey", help="Chave mestra DPAPI em hexadecimal (saída do impacket-dpapi)")
    args = parser.parse_args()

    local_state = args.profile / "Local State"
    login_data = args.profile / "Default" / "Login Data"
    encrypted_key = base64.b64decode(json.loads(local_state.read_text(encoding="utf-8"))["os_crypt"]["encrypted_key"])
    if not encrypted_key.startswith(b"DPAPI"):
        raise SystemExit("Formato inesperado em Local State")

    masterkey = bytes.fromhex(args.masterkey.removeprefix("0x"))
    aes_key = DPAPI_BLOB(encrypted_key[5:]).decrypt(masterkey)
    if aes_key is None:
        raise SystemExit("A chave mestra não decifrou o segredo do Chrome")

    with sqlite3.connect(login_data) as db:
        rows = db.execute("SELECT origin_url, username_value, password_value FROM logins ORDER BY id")
        for index, (url, username, encrypted_password) in enumerate(rows, 1):
            if encrypted_password[:3] not in (b"v10", b"v11"):
                raise SystemExit(f"Entrada {index}: formato de senha inesperado")
            nonce = encrypted_password[3:15]
            ciphertext = encrypted_password[15:-16]
            tag = encrypted_password[-16:]
            password = AES.new(aes_key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ciphertext, tag).decode("utf-8")
            print(f"{index}\t{defang(url)}\t{username}\t{password}")


if __name__ == "__main__":
    main()
