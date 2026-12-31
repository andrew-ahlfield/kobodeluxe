#!/usr/bin/env python3
"""Write docs/ from site/, so the website's facts live in one place: facts.json.

    python3 site/build.py          write docs/index.html, docs/index.md, docs/llms.txt
    python3 site/build.py --check  change nothing; fail if docs/ is not what site/ makes

{{line}} or {{windows.version}} in a template takes that value from facts.json.
"""
import json
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
DOCS = SITE.parent / "docs"
RELEASES = "https://github.com/andrew-ahlfield/kobodeluxe/releases/download"

facts = json.loads((SITE / "facts.json").read_text(encoding="utf-8"))
values = {}
for key, value in facts.items():
    if isinstance(value, dict):
        value["url"] = f"{RELEASES}/v{value['version']}/{value['file']}"
        values.update({f"{key}.{name}": text for name, text in value.items()})
    else:
        values[key] = value
for key, text in values.items():
    # One value goes into HTML, JSON and Markdown alike, so it must need no escaping.
    if re.search(r'[<>&"\\|]', text):
        sys.exit(f"facts.json: {key} has a character that needs escaping")


def render(name):
    def fill(match):
        if match[1] not in values:
            sys.exit(f"site/{name}: {match[0]} is not in facts.json")
        return values[match[1]]

    text = (SITE / name).read_text(encoding="utf-8")
    for key, value in values.items():
        if key == "line" or key.endswith(".file"):
            if value in text:
                sys.exit(f"site/{name}: {key} is typed out; use {{{{{key}}}}}")
    return re.sub(r"\{\{([\w.]+)\}\}", fill, text)


pages = {"index.html": render("index.html"), "index.md": render("index.md")}
pages["llms.txt"] = pages["index.md"]

if "--check" in sys.argv[1:]:
    stale = [n for n, t in pages.items()
             if not (DOCS / n).exists() or (DOCS / n).read_text(encoding="utf-8") != t]
    if stale:
        sys.exit(f"docs/ is out of date ({', '.join(stale)}). Edit site/, then run: python3 site/build.py")
else:
    for name, text in pages.items():
        (DOCS / name).write_text(text, encoding="utf-8")
