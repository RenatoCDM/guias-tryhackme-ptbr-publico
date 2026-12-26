#!/usr/bin/env python3
"""Reconstrói texto extraído por SQLi booleana de uma captura HTTP."""
import argparse
import collections
import re
import subprocess
from urllib.parse import unquote_plus

PATTERN = re.compile(r"LIMIT\s+(\d+),1\)\s*,\s*(\d+)\s*,\s*1\)\)\s*>\s*(\d+)", re.I)
FIELD = re.compile(r"CAST\(\s*`?([a-zA-Z_]+)`?\s+AS\s+NCHAR", re.I)
SELECT = re.compile(r"SELECT\s+(.+?)\s+FROM\s+", re.I)


def tshark(path, display_filter, fields):
    cmd = ["tshark", "-r", path, "-Y", display_filter, "-T", "fields"]
    for field in fields:
        cmd.extend(["-e", field])
    return subprocess.check_output(cmd, text=True, errors="replace")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", help="caminho de challenge.pcapng")
    parser.add_argument("--threshold", type=int, default=300,
                        help="tamanho mínimo de resposta verdadeira (padrão: 300)")
    args = parser.parse_args()

    requests = {}
    for line in tshark(args.capture, "http.request.uri", ["frame.number", "http.request.uri"]).splitlines():
        parts = line.split("\t", 1)
        if len(parts) != 2:
            continue
        uri = unquote_plus(parts[1])
        match = PATTERN.search(uri)
        if match:
            row, pos, guess = map(int, match.groups())
            field = FIELD.search(uri)
            expression = SELECT.search(uri)
            label = (field.group(1).lower() if field else
                     expression.group(1).strip() if expression else "consulta")
            requests[parts[0]] = (label, row, pos, guess)

    responses = {}
    sizes = collections.Counter()
    for line in tshark(args.capture, "http.response && http.request_in",
                       ["http.request_in", "frame.len"]).splitlines():
        parts = line.split("\t", 1)
        if len(parts) != 2 or not parts[0]:
            continue
        try:
            responses[parts[0]] = int(parts[1])
            sizes[int(parts[1])] += 1
        except ValueError:
            continue

    print("Tamanhos de resposta mais comuns:", sizes.most_common(10))
    print("Limiar de resposta verdadeira:", args.threshold)
    bounds = collections.defaultdict(lambda: collections.defaultdict(lambda: [-1, 256]))
    matched = 0
    for frame, (label, row, pos, guess) in requests.items():
        if frame not in responses:
            continue
        matched += 1
        if responses[frame] > args.threshold:
            bounds[(label, row)][pos][0] = max(bounds[(label, row)][pos][0], guess)
        else:
            bounds[(label, row)][pos][1] = min(bounds[(label, row)][pos][1], guess)

    print("Requisições SQLi pareadas:", matched)
    for label, row in sorted(bounds):
        chars = []
        uncertain = []
        for pos, (lower, upper) in sorted(bounds[(label, row)].items()):
            candidate = lower + 1
            if lower < 0 or candidate > upper or not 32 <= candidate <= 126:
                chars.append("?")
                uncertain.append(pos)
            else:
                chars.append(chr(candidate))
                if candidate < upper:
                    uncertain.append(pos)
        print(f"{label} [linha {row}]: {''.join(chars)}")
        if uncertain:
            print("  posições a verificar:", ", ".join(map(str, uncertain)))


if __name__ == "__main__":
    main()
