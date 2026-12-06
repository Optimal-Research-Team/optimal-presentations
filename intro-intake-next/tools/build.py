#!/usr/bin/env python3
"""Builds index.html for the Introductory Meeting & Possible Intake deck.

The deck is written in pieces so it can be worked on a slide at a time:

  src/shell.html     the page, with {{CSS}} {{COVERS}} {{SLIDES}} {{RUNTIME}}
  src/kit.css        the shared look: tokens, type, paper, glass, engravings, motion
  src/covers.css     the cover screens and the floating controls
  src/covers.html    the preparation and welcome screens
  src/runtime.js     slide activation, live slides, covers, export, fullscreen
  src/slides/*.html  one slide per file, in file-name order. A file may start
                     with <style> blocks; they are lifted into the page head.

  python3 tools/build.py                        -> index.html (every slide)
  python3 tools/build.py --only 08,09 --out x   -> a review page with just those
                                                   slides (by file-name prefix)
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated file-name prefixes, e.g. 08,09,system")
    ap.add_argument("--out", default=str(ROOT / "index.html"))
    a = ap.parse_args()

    files = sorted((SRC / "slides").glob("*.html"))
    if a.only:
        keys = [k.strip() for k in a.only.split(",") if k.strip()]
        files = [f for f in files if any(f.name.startswith(k) for k in keys)]
    if not files:
        raise SystemExit("no slides matched")

    css = [(SRC / "kit.css").read_text(), (SRC / "covers.css").read_text()]
    slides = []
    for f in files:
        text = f.read_text()
        for style in re.findall(r"<style>(.*?)</style>", text, re.S):
            css.append(f"/* ── {f.name} ── */\n{style.strip()}\n")
        body = re.sub(r"<style>.*?</style>\s*", "", text, flags=re.S).strip()
        if body.count("<section") != 1:
            raise SystemExit(f"{f.name}: expected exactly one <section>")
        slides.append(f"<!-- {f.name} -->\n{body}")

    page = (SRC / "shell.html").read_text()
    page = (page.replace("{{CSS}}", "\n".join(css))
                .replace("{{COVERS}}", (SRC / "covers.html").read_text())
                .replace("{{SLIDES}}", "\n\n".join(slides))
                .replace("{{RUNTIME}}", (SRC / "runtime.js").read_text()))
    Path(a.out).write_text(page)
    print(f"{len(slides)} slides -> {Path(a.out).relative_to(ROOT) if Path(a.out).is_relative_to(ROOT) else a.out}")


if __name__ == "__main__":
    main()
