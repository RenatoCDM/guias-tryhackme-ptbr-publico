#!/usr/bin/env python3
"""Check the public guide inventory and Challenge presentation rules.

This check uses only files in the public repository. It does not need answers or
access to the private flags repository.
"""

from collections import Counter
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "guide-manifest.json"
EXPECTED_HEADER = ["Tarefa", "#", "Pergunta", "Resposta mascarada"]
CODE_EXTENSIONS = {".py", ".sh", ".ps1", ".c", ".cpp", ".yml", ".yaml", ".sql", ".js", ".ts", ".go", ".rb", ".php", ".txt"}
LINK_RE = re.compile(r"\]\(([^)\n]+)\)")
FULL_THM_RE = re.compile(r"(?i)\bthm\{[A-Za-z0-9_!@#$%^&*.,:+\-]{6,}\}")


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def line_number(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def discover_guides() -> set[str]:
    found = set()
    for directory in (ROOT / "categorias", ROOT / "series"):
        for path in directory.rglob("*.md"):
            rel = path.relative_to(ROOT)
            if path.name in {"README.md", "PENDENTES.md"} or "scripts" in rel.parts:
                continue
            found.add(rel.as_posix())
    return found


def indexed_guides() -> set[Path]:
    """Resolve guide links from all public README indexes, including cross-folder links."""
    found = set()
    for directory in (ROOT / "categorias", ROOT / "series"):
        for index in directory.rglob("README.md"):
            for href in LINK_RE.findall(index.read_text(encoding="utf-8")):
                parsed = urlsplit(href.strip().strip("<>"))
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = (index.parent / unquote(parsed.path)).resolve()
                if target.suffix == ".md" and target.is_file():
                    found.add(target)
    return found


def check_link(guide: Path, href: str, issues: list[str]) -> Path | None:
    href = href.strip().strip("<>")
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc or href.startswith("#"):
        return None
    if not parsed.path:
        return None
    target = (guide.parent / unquote(parsed.path)).resolve()
    try:
        target.relative_to(ROOT)
    except ValueError:
        issues.append(f"{guide.relative_to(ROOT)}: link relativo sai do repositório: {href}")
        return None
    if not target.exists():
        issues.append(f"{guide.relative_to(ROOT)}: link relativo inexistente: {href}")
        return None
    return target


def check_full_flags(path: Path, text: str, issues: list[str]) -> None:
    for match in FULL_THM_RE.finditer(text):
        body = match.group(0)
        if "..." in body:
            continue
        # Report only the position; never print the possible answer.
        issues.append(f"{path.relative_to(ROOT)}:{line_number(text, match.start())}: possível flag THM completa")


def check_answer_section(guide: Path, text: str, headings: list[tuple[int, str]], issues: list[str]) -> None:
    marker = "## Perguntas e respostas mascaradas"
    occurrences = [position for position, heading in headings if heading == marker]
    if len(occurrences) != 1:
        issues.append(f"{guide.relative_to(ROOT)}: esperado exatamente um heading {marker}")
        return
    start = occurrences[0] + len(marker)
    end = next((position for position, _ in headings if position > start), len(text))
    section = text[start:end]
    lines = section.splitlines()
    table = []
    for i, line in enumerate(lines):
        if line.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                table.append(lines[j])
                j += 1
            break
    if not table:
        if "Pendente" not in section:
            issues.append(f"{guide.relative_to(ROOT)}: tabela de perguntas ausente, sem nota Pendente")
        return
    if len(table) < 3 or cells(table[0]) != EXPECTED_HEADER:
        issues.append(f"{guide.relative_to(ROOT)}: tabela exige colunas Tarefa | # | Pergunta | Resposta mascarada")
        return
    separator = cells(table[1])
    if len(separator) != 4 or any(not re.fullmatch(r":?-{3,}:?", c) for c in separator):
        issues.append(f"{guide.relative_to(ROOT)}: separador de tabela inválido")
    for number, line in enumerate(table[2:], 1):
        row = cells(line)
        if len(row) != 4 or not row[2] or not row[3]:
            issues.append(f"{guide.relative_to(ROOT)}: linha de pergunta {number} não tem quatro células preenchidas")
            continue
        answer = row[3]
        if answer.casefold().startswith(("sem resposta", "sem entrada", "pendente")):
            continue
        if not (answer.startswith("`") and answer.endswith("`")):
            issues.append(f"{guide.relative_to(ROOT)}: resposta {number} sem máscara isolada em crases")
            continue
        masked = answer[1:-1].replace("\\\\", "\\")
        if re.fullmatch(r"THM\{[^{}]{3}\.\.\.\}", masked):
            continue
        if re.fullmatch(r".{0,3}\.\.\.", masked, re.DOTALL):
            continue
        issues.append(f"{guide.relative_to(ROOT)}: formato de máscara da resposta {number} fora do padrão")


def check_guide(rel: str, kind: str, indexed: set[Path], issues: list[str]) -> None:
    guide = ROOT / rel
    text = guide.read_text(encoding="utf-8")
    if guide.resolve() not in indexed:
        issues.append(f"{rel}: guia não aparece em nenhum README.md de índice")
    if kind != "challenge":
        return
    headings = [(match.start(), match.group(0)) for match in re.finditer(r"^## [^\n]+", text, re.M)]
    check_answer_section(guide, text, headings, issues)
    aux = "## Arquivos auxiliares"
    aux_positions = [position for position, heading in headings if heading == aux]
    if len(aux_positions) != 1:
        issues.append(f"{rel}: esperado exatamente um heading {aux}")
        aux_section = ""
    else:
        answer_positions = [position for position, heading in headings if heading == "## Perguntas e respostas mascaradas"]
        if answer_positions and aux_positions[0] < answer_positions[0]:
            issues.append(f"{rel}: Arquivos auxiliares deve vir após as perguntas")
        aux_section = text[aux_positions[0] + len(aux):]
        next_heading = re.search(r"^## [^\n]+", aux_section, re.M)
        if next_heading:
            aux_section = aux_section[:next_heading.start()]
        if not aux_section.strip():
            issues.append(f"{rel}: Arquivos auxiliares está vazio")

    for match in re.finditer(r"^\s*Resposta:\s*", text, re.M):
        issues.append(f"{rel}:{line_number(text, match.start())}: placeholder legado Resposta:")
    check_full_flags(guide, text, issues)

    linked = set()
    for href in LINK_RE.findall(text):
        target = check_link(guide, href, issues)
        if target is None or target in linked:
            continue
        linked.add(target)
        is_auxiliary = target.is_file() and (target.suffix.lower() in CODE_EXTENSIONS or "scripts" in target.relative_to(ROOT).parts)
        if is_auxiliary and href not in aux_section:
            issues.append(f"{rel}: arquivo auxiliar não listado: {href}")
        if is_auxiliary:
            check_full_flags(target, target.read_text(encoding="utf-8", errors="replace"), issues)


def main() -> int:
    try:
        document = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Manifesto indisponível ou inválido: {exc}", file=sys.stderr)
        return 1
    if document.get("schema_version") != 1 or not isinstance(document.get("guides"), dict):
        print("Manifesto deve conter schema_version=1 e objeto guides", file=sys.stderr)
        return 1
    guides = document["guides"]
    issues = []
    discovered = discover_guides()
    indexed = indexed_guides()
    listed = set(guides)
    for rel in sorted(discovered - listed):
        issues.append(f"{rel}: guia não listado no manifesto")
    for rel in sorted(listed - discovered):
        issues.append(f"{rel}: entrada do manifesto não corresponde a guia existente")
    counts = Counter()
    for rel, kind in sorted(guides.items()):
        if kind not in {"challenge", "walkthrough"}:
            issues.append(f"{rel}: type inválido: {kind!r}")
            continue
        counts[kind] += 1
        if rel not in discovered:
            continue
        if PurePosixPath(rel).is_absolute() or ".." in PurePosixPath(rel).parts or "\\" in rel:
            issues.append(f"{rel}: caminho inválido no manifesto")
            continue
        check_guide(rel, kind, indexed, issues)
    print(f"Guias: {len(discovered)}; Challenge: {counts['challenge']}; Walkthrough: {counts['walkthrough']}; problemas: {len(issues)}")
    for issue in issues:
        print(issue)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
