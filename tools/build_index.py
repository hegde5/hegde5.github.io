#!/usr/bin/env python3
"""Rebuild posts/index.json from the front matter of posts/*.md.

Front matter (top of each .md file):
---
title: My post
date: 2026-11-17
summary: One line shown on the card.
tags: python, kafka
draft: true      (optional: hides the post)
---
"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent / "posts"
posts = []
for f in sorted(root.glob("*.md")):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", f.read_text(encoding="utf-8"), re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
    if meta.get("draft", "").lower() in ("true", "yes", "1"):
        continue
    slug = f.stem
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit(f"File name must use only a-z, 0-9 and '-': {f.name}")
    posts.append({
        "slug": slug,
        "title": meta.get("title", slug.replace("-", " ").title()),
        "date": meta.get("date", ""),
        "summary": meta.get("summary", ""),
        "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
    })
posts.sort(key=lambda p: p["date"], reverse=True)
(root / "index.json").write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {len(posts)} post(s) to posts/index.json")
