#!/usr/bin/env python3
"""Check the public collection offline. Validation is printed, never written to a report."""
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_catalog import ROOT, records

# Inline links with either an angle-delimited destination or one level of balanced parentheses.
LINK = re.compile(r'!?\[(?:\\.|[^\]\\\n])*\]\((?:<([^>\n]*)>|((?:[^()\s]|\([^()\s]*\))*))\)')
ANCHOR = re.compile(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', re.I)


def visible_markdown(text):
    # Link-looking text in fenced examples is not a navigation target.
    return re.sub(r"(?ms)^`{3,}[^\n]*\n.*?^`{3,}[ \t]*$", "", text)


@lru_cache(maxsize=None)
def anchors(path):
    source = visible_markdown(path.read_text(encoding="utf-8"))
    found = set(ANCHOR.findall(source))
    used = {}
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+)$", source):
        key = re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-")
        n = used.get(key, 0)
        found.add(key if n == 0 else f"{key}-{n}")
        used[key] = n + 1
    return found


def links():
    errors, checked = [], 0
    for path in sorted(ROOT.rglob("*.md")):
        if any(p in {".git", ".venv", "node_modules"} for p in path.relative_to(ROOT).parts):
            continue
        for a, b in LINK.findall(visible_markdown(path.read_text(encoding="utf-8"))):
            href = (a or b).strip()
            url = urlsplit(href)
            if url.scheme in ("http", "https", "mailto"):
                continue
            checked += 1
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not href or url.scheme or url.netloc or (target != ROOT and ROOT not in target.parents):
                errors.append(f"{path.relative_to(ROOT)}: invalid destination {href!r}")
            elif not target.is_file():
                errors.append(f"{path.relative_to(ROOT)}: missing {href}")
            elif url.fragment and target.suffix.lower() == ".md" and unquote(url.fragment) not in anchors(target):
                errors.append(f"{path.relative_to(ROOT)}: missing anchor {href}")
    if errors:
        raise ValueError("\n".join(errors))
    print(f"Local links and anchors: {checked} checked.", flush=True)


def citations_and_trace(rows):
    focal = (ROOT / "paper.bib").read_text(encoding="utf-8").strip()
    guide = (ROOT / "docs/cite.md").read_text(encoding="utf-8")
    if "```bibtex\n" + focal + "\n```" not in guide:
        raise ValueError("The copyable citation in docs/cite.md must match paper.bib.")
    bib = (ROOT / "references.bib").read_text(encoding="utf-8")
    keys = re.findall(r"(?m)^@\w+\{([^,]+),", bib)
    expected = ["prabhushankar2026itl"] + ["itl-" + r["id"] for r in rows]
    if keys != expected or len(set(keys)) != len(keys):
        raise ValueError("Bibliography keys must match the focal paper and every reading.")
    trace = json.loads((ROOT / "examples/museum-trace.json").read_text(encoding="utf-8"))
    atlas = (ROOT / "docs/operators.md").read_text(encoding="utf-8")
    operators = set(re.findall(r"\(`([a-z]+)`\)", atlas))
    if len(operators) != 21:
        raise ValueError("The atlas must cover the 21 operators in Table 1.")
    known = set(trace["initial_sources"])
    for i, step in enumerate(trace["steps"]):
        if step["step"] != i or (set(step["uses_sources"]) - known):
            raise ValueError(f"Museum trace step {i}: unknown or premature source reference.")
        if not set(step["operator_interpretation"]) <= operators:
            raise ValueError(f"Museum trace step {i}: unknown operator.")
        observation = step["observation"]
        if observation:
            source_id = observation["source_id"]
            if observation["first_seen_step"] != i or source_id in known:
                raise ValueError(f"Museum trace step {i}: inconsistent evidence provenance.")
            known.add(source_id)
    print(f"Bibliography: {len(keys)} unique entries. Trace: {len(trace['steps'])} ordered events.", flush=True)


def run():
    py = [sys.executable, "-B"]
    subprocess.run(py + [str(ROOT / "scripts/build_catalog.py"), "--check"], check=True)
    rows = records()
    links()
    citations_and_trace(rows)
    subprocess.run(py + [str(ROOT / "examples/information_budget.py"), "--check"], check=True)
    print("Collection checks passed.")


if __name__ == "__main__":
    try:
        run()
    except (OSError, KeyError, TypeError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
