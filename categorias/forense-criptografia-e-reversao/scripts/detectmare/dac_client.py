#!/usr/bin/env python3
"""Small client for the DetectMare lab's Detection-as-Code API."""

import argparse
import json
import re
from pathlib import Path

import requests


CHECKS = ("syntax", "convert", "validate", "redteam")


def render_rule(path: Path, values: list[str]) -> str:
    """Fill only the answer placeholders that the investigator supplied."""
    content = path.read_text(encoding="utf-8")
    for entry in values:
        if "=" not in entry:
            raise ValueError("--set requires NAME=VALUE")
        name, value = entry.split("=", 1)
        if not re.fullmatch(r"[A-Z_]+", name) or not value:
            raise ValueError("--set requires a nonempty uppercase NAME and VALUE")
        token = "{{" + name + "}}"
        if token not in content:
            raise ValueError(f"placeholder {token} not found in YAML")
        content = content.replace(token, value)
    missing = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", content)))
    if missing:
        raise ValueError("provide --set for: " + ", ".join(missing))
    return content


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="Lab base URL shown in the TryHackMe room")
    parser.add_argument("action", choices=("list", "get", "save", "run", "approve", "merge"))
    parser.add_argument("pr", nargs="?", help="PR id returned by the list action")
    parser.add_argument("file", nargs="?", help="YAML file to send with save")
    parser.add_argument("--set", dest="values", action="append", default=[], metavar="NAME=VALUE")
    args = parser.parse_args()

    api = args.base.rstrip("/") + "/dac-site/api/prs"
    session = requests.Session()
    session.headers["Accept"] = "application/json"

    if args.action == "list":
        result = session.get(api, timeout=20)
        result.raise_for_status()
        print(json.dumps(result.json(), indent=2))
        return

    if not args.pr:
        parser.error("this action needs a PR id")
    pr_url = api + "/" + args.pr

    if args.action == "get":
        result = session.get(pr_url, timeout=20)
    elif args.action == "save":
        if not args.file:
            parser.error("save needs a YAML file")
        try:
            content = render_rule(Path(args.file), args.values)
        except ValueError as exc:
            parser.error(str(exc))
        result = session.put(
            pr_url + "/rule",
            json={"content": content},
            timeout=20,
        )
    elif args.action == "run":
        for check in CHECKS:
            result = session.post(pr_url + "/checks/" + check, timeout=60)
            result.raise_for_status()
            print("===", check, "===")
            print(json.dumps(result.json(), indent=2))
            if not result.json().get("ok", False):
                raise SystemExit(1)
        return
    elif args.action == "approve":
        result = session.post(pr_url + "/approve", timeout=20)
    else:
        result = session.post(pr_url + "/merge", timeout=20)

    result.raise_for_status()
    print(json.dumps(result.json(), indent=2))


if __name__ == "__main__":
    main()
