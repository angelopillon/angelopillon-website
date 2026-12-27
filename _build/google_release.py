#!/usr/bin/env python3
"""Open the next articles to Google.

    python3 _build/google_release.py        show what is open, hidden and next in the queue
    python3 _build/google_release.py 3      open the next 3 articles (every language of each)
    python3 _build/google_release.py slug   open one article by its group name

It only edits _build/google.json: run the build and deploy afterwards. A few per week, never a batch.
"""
import datetime
import json
import sys
from pathlib import Path

import yaml

B = Path(__file__).resolve().parent
F = B / "google.json"
ART_BASE = {"en": "/", "it": "/it/articoli/", "de": "/de/artikel/"}


def article_paths():
    """group -> {lang: path}, read from the same files the build reads."""
    out = {}
    for m in json.loads((B / "content/en/_articles.json").read_text()):
        out.setdefault(m["slug"], {})["en"] = "/" + m["slug"]
    for lang in ("it", "en", "de"):
        for f in sorted((B / f"content/{lang}").glob("*.md")):
            raw = f.read_text()
            meta = yaml.safe_load(raw.split("\n---\n", 1)[0].lstrip("-\n")) if raw.startswith("---") else {}
            out.setdefault(meta.get("group") or meta["slug"], {})[lang] = ART_BASE[lang] + meta["slug"]
    return out


def main():
    doc = json.loads(F.read_text())
    show = set(doc["show"])
    groups = article_paths()
    waiting = [g for g in doc["queue"] if any(p not in show for p in groups.get(g, {}).values())]
    if len(sys.argv) < 2:
        hidden = sum(1 for v in groups.values() for p in v.values() if p not in show)
        print(f"open: {len(show)} article pages   hidden: {hidden}   articles waiting in the queue: {len(waiting)}")
        print("next: " + ", ".join(waiting[:6]))
        return
    arg = sys.argv[1]
    if arg.isdigit():
        todo = waiting[:int(arg)]
    else:
        if arg not in groups:
            sys.exit(f"no article named {arg}")
        todo = [arg]
    if not todo:
        sys.exit("nothing left to open")
    opened = []
    for g in todo:
        new = sorted(p for p in groups[g].values() if p not in show)
        show.update(new)
        opened.append(dict(group=g, pages=new))
    doc["show"] = sorted(show)
    doc["queue"] = [g for g in doc["queue"] if g not in todo]
    doc["released"].append(dict(date=datetime.date.today().isoformat(), articles=opened))
    F.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    for o in opened:
        print("opened " + o["group"] + ": " + " ".join(o["pages"]))


if __name__ == "__main__":
    main()
