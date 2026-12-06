#!/usr/bin/env python3
"""Stamps each launcher row in index.html with the day its deck last changed.

Run before committing deck changes:

    python3 tools/stamp_updated.py

For each <a class="row" href="deck/"> it reads `git log` for the deck's folder
(leaving out any other deck folder nested inside it). A deck with changes not
yet committed counts as changed today. The date goes into the row's
<time class="upd"> tag and its data-updated attribute; the page marks a deck
updated in the last 14 days with a leaf dot.
"""
import datetime as dt
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
# Decks built from a shared source: their own folder holds only the built page,
# so the shared pictures and engine count too.
SHARED = {"longevity/": ["longevity/assets", "longevity/deck-stage.js", "longevity/colors_and_type.css"]}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def changed_on(href, others):
    paths = [href.rstrip("/")]
    for prefix, extra in SHARED.items():
        if href.startswith(prefix):
            paths += extra
    spec = paths + [f":(exclude){o.rstrip('/')}" for o in others if o != href and o.startswith(href)]
    if git("status", "--porcelain", "--", *spec):
        return dt.date.today()
    day = git("log", "-1", "--format=%cs", "--", *spec)
    return dt.date.fromisoformat(day) if day else dt.date.today()


def label(day):
    text = day.strftime("%b ") + str(day.day)
    return text if day.year == dt.date.today().year else f"{text}, {day.year}"


def main():
    page = PAGE.read_text()
    hrefs = re.findall(r'<a class="row" data-key="\d+"[^>]*? href="([^"]+)"', page)

    def stamp(m):
        a, body = m.group(1), m.group(2)
        href = re.search(r'href="([^"]+)"', a).group(1)
        day = changed_on(href, hrefs)
        a = re.sub(r' data-updated="[^"]*"', "", a)
        a = a[:-1] + f' data-updated="{day.isoformat()}">'
        body = re.sub(r'<time class="upd"[^>]*>.*?</time>', "", body)
        tag = f'<time class="upd" datetime="{day.isoformat()}">Updated {label(day)}</time>'
        body, n = re.subn(r'(<span class="meta">.*?)(</span>)', lambda m: m.group(1) + tag + m.group(2), body, count=1)
        if not n:
            raise SystemExit(f"{href}: no .meta line to stamp")
        print(f"  {href:<46} {day.isoformat()}")
        return a + body

    page = re.sub(r'(<a class="row" data-key="\d+"[^>]*>)(.*?</a>)', stamp, page, flags=re.S)
    PAGE.write_text(page)


if __name__ == "__main__":
    main()
