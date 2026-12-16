#!/usr/bin/env python3
"""Create a draft; publishing requires explicitly setting draft: false."""
import argparse
import datetime
import pathlib
import re
import shutil

parser = argparse.ArgumentParser(description="Create a new article draft (not published by default)")
parser.add_argument("slug", help="URL slug: lowercase letters, numbers, and hyphens only")
args = parser.parse_args()
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
    parser.error("Use a slug such as rollout-notes: lowercase letters, numbers, and hyphens only")
root = pathlib.Path(__file__).resolve().parent.parent
destination = root / "posts" / args.slug
if destination.exists():
    parser.error(f"Directory already exists: {destination}")
shutil.copytree(root / "templates" / "post", destination)
article = destination / "index.qmd"
text = article.read_text(encoding="utf-8")
text = text.replace('date: "2026-12-17"', f'date: "{datetime.date.today().isoformat()}"')
article.write_text(text, encoding="utf-8")
print(f"Created draft: {article}\nWhen the article is ready, change draft: true to draft: false.")
