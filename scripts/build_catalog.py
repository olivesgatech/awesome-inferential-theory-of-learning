#!/usr/bin/env python3
"""Regenerate the annotated reading list and the BibTeX export; no dependencies."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "foundations": ("Intellectual foundations", "Where do induction, deduction, and abduction enter a theory of changes to knowledge?"),
    "deployment": ("Representations and deployment", "What can be known from the initial state? Which aspects of an input, modality, or environment make that state unreliable?"),
    "reasoning": ("Reasoning and verification", "Which steps propose, compare, or verify candidate answers, and where does feedback come from?"),
    "prompting": ("Prompts and in-context learning", "How do instructions, demonstrations, and their order change the task a fixed model can perform?"),
    "systems": ("Retrieval, tools, memory, and search", "When is evidence acquired, copied, reordered, retained, or discarded by a program?"),
    "information": ("Information, computation, and stopping", "How should a system trade task relevance against compression, acquisition, execution, and the option to stop?"),
    "alternatives": ("Competing accounts and evaluation", "When would conditioning, belief-state planning, formal verification, or a simpler observable measure explain just as much?"),
    "abduction": ("Abduction across disciplines", "How are candidate explanations formed, and what independent observations or rules could distinguish them?"),
}
KINDS = {"preprint": "misc", "web": "misc", "conference": "inproceedings",
         "chapter": "incollection", "book": "book", "article": "article"}
CORPORATE = {"OpenAI", "DeepSeek-AI", "Anthropic"}


def records():
    rows = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    seen_ids, seen_urls, seen_refs = set(), set(), set()
    for r in rows:
        k = r["id"]
        if k in seen_ids or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", k):
            raise ValueError(f"Duplicate or invalid ID: {k}")
        if r["url"] in seen_urls:
            raise ValueError(f"Duplicate source URL: {k}")
        for field in ("title", "annotation", "venue"):
            if not isinstance(r.get(field), str) or not r[field].strip():
                raise ValueError(f"{k}: missing {field}")
        if not r["authors"] or not all(isinstance(s, str) and s.strip() for s in r["authors"]):
            raise ValueError(f"{k}: invalid authors")
        if not isinstance(r["year"], int) or not 1000 <= r["year"] <= 9999:
            raise ValueError(f"{k}: expected a four-digit year")
        if r["kind"] not in KINDS or r["topic"] not in TOPICS:
            raise ValueError(f"{k}: unrecognized kind or topic")
        for field in ("url", "project"):
            if field in r:
                u = urlsplit(r[field])
                if u.scheme != "https" or not u.hostname or any(c.isspace() for c in r[field]):
                    raise ValueError(f"{k}: expected an HTTPS {field}")
        n = r["paper_ref"]
        if n is not None:
            if type(n) is not int or not 1 <= n <= 66 or n in seen_refs:
                raise ValueError(f"{k}: unexpected or duplicate paper reference {n}")
            seen_refs.add(n)
        if r["kind"] == "preprint" and r["url"] != "https://arxiv.org/abs/" + r.get("arxiv", ""):
            raise ValueError(f"{k}: arXiv identifier and URL disagree")
        seen_ids.add(k)
        seen_urls.add(r["url"])
    if seen_refs != set(range(1, 67)):
        raise ValueError("Numbered reference coverage must match refs. 1–66 in the accepted paper")
    return rows


def short_authors(names):
    def surname(name):
        return name.split(",")[0] if "," in name else name.split()[-1]
    if len(names) == 1:
        return surname(names[0])
    if len(names) == 2:
        return surname(names[0]) + " and " + surname(names[1])
    return surname(names[0]) + " et al."


def md_label(value):
    return value.replace("[", "\\[").replace("]", "\\]")


def reading_list(rows):
    counts = Counter(r["topic"] for r in rows)
    core = sorted((r for r in rows if r["paper_ref"] is not None), key=lambda r: r["paper_ref"])
    extra = len(rows) - len(core)
    lines = ["# Annotated reading list", "",
             "[Collection](README.md) · [Paper map](docs/paper-map.md) · [BibTeX](references.bib) · [Index by reference number](#by-number)", "",
             f"**{len(core)} references from the position paper · {extra} further readings.** Each entry links to the source and explains its connection to the framework. **Paper ref.** is the number in the accepted manuscript; **Further reading** marks an addition to this collection. The year describes the linked version. A conference or journal publication is identified separately when the primary link is a preprint.", "",
             "| Topic | Readings | Guiding question |", "| --- | ---: | --- |"]
    for key, (name, question) in TOPICS.items():
        lines.append(f"| [{name}](#topic-{key}) | {counts[key]} | {question} |")
    for key, (name, _) in TOPICS.items():
        lines.extend(["", f'<a name="topic-{key}"></a>', "", f"## {name}", ""])
        section = [r for r in core if r["topic"] == key] + sorted(
            (r for r in rows if r["paper_ref"] is None and r["topic"] == key), key=lambda r: (r["year"], r["id"]))
        for r in section:
            label = f"Paper ref. {r['paper_ref']}" if r["paper_ref"] is not None else "Further reading"
            details = f"{short_authors(r['authors'])} · {r['venue']}, {r['year']}"
            if "publication" in r:
                details += " · Also published: " + r["publication"]
            if "project" in r:
                details += f" · [Project](<{r['project']}>)"
            lines.extend([f'<a name="{r["id"]}"></a>', "",
                          f"**[{md_label(r['title'])}](<{r['url']}>)** · **{label}**  ",
                          details + "  ", r["annotation"] + (" " + r["version_note"] if r.get("version_note") else ""), ""])
    lines.extend(['<a name="by-number"></a>', "", "## Index by paper reference number", "",
                  "The numbers follow the paper, including its historical and application references. Each link returns to the annotated entry.", "",
                  "| Reference | Reference | Reference |", "| --- | --- | --- |"])
    length = (len(core) + 2) // 3
    for i in range(length):
        cells = []
        for r in core[i::length]:
            cells.append(f"[{r['paper_ref']} · {short_authors(r['authors'])}](#{r['id']})")
        lines.append("| " + " | ".join(cells + [""] * (3 - len(cells))) + " |")
    return "\n".join(lines) + "\n"


def latex(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")


def bib_entry(r):
    authors = " and ".join("{" + name + "}" if name in CORPORATE else latex(name) for name in r["authors"])
    fields = [("author", authors), ("title", "{" + latex(r["title"]) + "}")]
    kind = r["kind"]
    where = {"article": "journal", "conference": "booktitle", "chapter": "booktitle",
             "book": "publisher", "web": "howpublished"}
    if kind in where:
        fields.append((where[kind], latex(r["venue"])))
    fields.append(("year", str(r["year"])))
    for source, key in (("publisher", "publisher"), ("volume", "volume"), ("issue", "number"),
                        ("pages", "pages"), ("edition", "edition"), ("isbn", "isbn"), ("doi", "doi")):
        if r.get(source) and not (source == "publisher" and kind == "book"):
            fields.append((key, r[source].replace("–", "--") if source in ("pages", "issue") else r[source]))
    if "arxiv" in r:
        fields.extend([("eprint", r["arxiv"]), ("archivePrefix", "arXiv")])
    notes = ([f"Also published: {r['publication']}."] if "publication" in r else [])
    if r.get("version_note"):
        notes.append(r["version_note"])
    if notes:
        fields.append(("note", latex(" ".join(notes))))
    fields.append(("url", r["url"]))
    return ("@" + KINDS[kind] + "{itl-" + r["id"] + ",\n"
            + ",\n".join("  " + k + " = {" + v + "}" for k, v in fields) + "\n}")


def outputs(rows):
    focal = (ROOT / "paper.bib").read_text(encoding="utf-8").strip()
    return {"READING-LIST.md": reading_list(rows),
            "references.bib": "\n\n".join([focal] + [bib_entry(r) for r in rows]) + "\n"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check tracked outputs without writing")
    args = parser.parse_args()
    rows = records()
    stale = []
    for name, content in outputs(rows).items():
        path = ROOT / name
        if path.exists() and path.read_bytes() == content.encode("utf-8"):
            continue
        if args.check:
            stale.append(name)
        else:
            path.write_bytes(content.encode("utf-8"))
            print("Wrote", name)
    if stale:
        print("Out of date: " + ", ".join(stale), file=sys.stderr)
        print("Run python3 scripts/build_catalog.py, then commit the regenerated files with the source change.", file=sys.stderr)
        return 1
    if args.check:
        print(f"Catalog matches its sources ({len(rows)} readings plus the position paper).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
