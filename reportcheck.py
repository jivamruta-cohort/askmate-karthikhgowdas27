"""Check REPORT.md the way a reader would: every section written in your own words, with your real numbers and your
live address. It does not judge your writing: your mentor does."""

import re
from pathlib import Path

SECTIONS = ["## What AskMate does", "## My numbers", "## What was hardest, and how I solved it", "## What I would build next"]


def problems(path="REPORT.md"):
    text = Path(path).read_text(encoding="utf-8")
    out = []
    if not re.search(r"https://\S+", text):
        out.append("add your live app's https address")
    if "(" in text and re.search(r"^\((Paste|Two|Right|Three)", text, re.M):
        out.append("replace every line in brackets with your own words")
    for i, heading in enumerate(SECTIONS):
        if heading not in text:
            out.append(f"keep the heading: {heading}")
            continue
        body = text.split(heading, 1)[1].split("## ", 1)[0]
        if len(body.split()) < 15:
            out.append(f"write at least 15 words under: {heading}")
    if len(re.findall(r"\d+ ?%", text)) < 2:
        out.append("give at least two of your percentages, like 88%")
    if not re.search(r"p95", text, re.I):
        out.append("give your p95 from speedtest.py")
    return out
