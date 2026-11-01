#!/usr/bin/env python3
"""Integration check for the live research state files.

Checks PLAN.md, docs/idea-ledger.md, docs/frontier-tasks.yaml and
docs/frontier-graph.yaml for: resolvable relative links and Markdown anchors,
unique ids, known status/mode vocabulary, resolvable dependencies, and the
CLAUDE.md -> AGENTS.md symlink. This validates bookkeeping only; it verifies
no mathematics.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
MODES = {"DISCOVER", "FALSIFY", "REPAIR", "REVIEW", "INTEGRATE"}
TASK_STATUS = {"ready", "running", "blocked", "done", "retired"}
ROLES = {"creative", "falsifier", "reviewer", "implementer", "controller"}
LEDGER_STATUS = {
    "PROVED-POSITIVE",
    "PROVED-OBSTRUCTION",
    "CONDITIONAL",
    "EQUIVALENT",
    "OPEN-UNTESTED",
    "OPEN-ACTIVE",
    "ABANDONED-WITHOUT-PROOF",
}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def slug(heading: str) -> str:
    """GitHub-style heading anchor."""
    text = heading.strip().lower()
    out = []
    for ch in text:
        cat = unicodedata.category(ch)
        if ch in " -":
            out.append("-" if ch == " " else ch)
        elif ch == "_" or cat[0] in "LN":
            out.append(ch)
    return "".join(out)


_anchor_cache: dict[Path, set[str]] = {}


def anchors(path: Path) -> set[str]:
    if path not in _anchor_cache:
        found: set[str] = set()
        in_code = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                in_code = not in_code
            if not in_code and line.startswith("#"):
                found.add(slug(line.lstrip("#")))
        _anchor_cache[path] = found
    return _anchor_cache[path]


def check_target(base: Path, target: str, where: str) -> None:
    if re.match(r"^[a-z]+:", target):
        return
    file_part, _, frag = target.partition("#")
    path = (base / file_part).resolve() if file_part else None
    if path is None:
        return
    if not path.exists():
        err(f"{where}: missing link target {target}")
        return
    if frag and path.suffix == ".md" and frag not in anchors(path):
        err(f"{where}: missing anchor #{frag} in {file_part}")


def check_markdown_links(path: Path) -> None:
    in_code = False
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for target in LINK.findall(line):
            check_target(path.parent, target, f"{path.relative_to(ROOT)}:{n}")


def check_ledger() -> set[str]:
    path = DOCS / "idea-ledger.md"
    ids: set[str] = set()
    if not path.exists():
        err("docs/idea-ledger.md missing")
        return ids
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"^\|\s*([A-Z]+-\d+)\s*\|", line)
        if not m:
            continue
        rid = m.group(1)
        if rid in ids:
            err(f"idea-ledger:{n}: duplicate id {rid}")
        ids.add(rid)
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        statuses = [c for c in cells if c.strip("*") in LEDGER_STATUS]
        if not statuses:
            err(f"idea-ledger:{n}: row {rid} has no known status")
    if not ids:
        err("idea-ledger: no rows found")
    return ids


def check_tasks() -> None:
    data = yaml.safe_load((DOCS / "frontier-tasks.yaml").read_text(encoding="utf-8"))
    tasks = data.get("tasks", [])
    ids = [t.get("id") for t in tasks]
    if len(ids) != len(set(ids)):
        err("frontier-tasks: duplicate task ids")
    for t in tasks:
        tid = t.get("id", "?")
        for key in ("lane", "rung", "mode", "role", "status", "packet", "mechanism", "accept"):
            if key not in t:
                err(f"frontier-tasks {tid}: missing {key}")
        if t.get("mode") not in MODES:
            err(f"frontier-tasks {tid}: bad mode {t.get('mode')}")
        if t.get("status") not in TASK_STATUS:
            err(f"frontier-tasks {tid}: bad status {t.get('status')}")
        if t.get("role") not in ROLES:
            err(f"frontier-tasks {tid}: bad role {t.get('role')}")
        for dep in t.get("blocked_by", []):
            if dep not in ids:
                err(f"frontier-tasks {tid}: unknown blocker {dep}")
        if t.get("status") == "blocked" and not t.get("blocked_by"):
            err(f"frontier-tasks {tid}: blocked without blocked_by")
        check_target(ROOT, str(t.get("packet", "")), f"frontier-tasks {tid} packet")
        for inp in t.get("inputs", []):
            check_target(DOCS, str(inp), f"frontier-tasks {tid} input")


def check_graph() -> None:
    data = yaml.safe_load((DOCS / "frontier-graph.yaml").read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    ids = [n.get("id") for n in nodes]
    if len(ids) != len(set(ids)):
        err("frontier-graph: duplicate node ids")
    for node in nodes:
        nid = node.get("id", "?")
        for dep in node.get("depends_on", []):
            if dep not in ids:
                err(f"frontier-graph {nid}: unknown dependency {dep}")
        src = node.get("source")
        if src:
            check_target(DOCS, src, f"frontier-graph {nid} source")
    for key in ("status_authority", "task_record", "idea_ledger"):
        if key in data:
            check_target(DOCS, data[key], f"frontier-graph {key}")


def main() -> int:
    claude = ROOT / "CLAUDE.md"
    if not (claude.is_symlink() and claude.resolve() == (ROOT / "AGENTS.md").resolve()):
        err("CLAUDE.md must be a symlink to AGENTS.md")
    for rel in ("PLAN.md", "AGENTS.md", "docs/idea-ledger.md"):
        if (ROOT / rel).exists():
            check_markdown_links(ROOT / rel)
    ledger_ids = check_ledger()
    check_tasks()
    check_graph()
    if errors:
        print(f"FAIL: {len(errors)} problem(s)")
        for e in errors:
            print("  " + e)
        return 1
    print(f"PASS: state files consistent ({len(ledger_ids)} ledger rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
