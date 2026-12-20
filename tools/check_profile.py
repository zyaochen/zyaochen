#!/usr/bin/env python3
"""Check that the book list and totals in README.md match the homepage.

Usage: python3 tools/check_profile.py [HOMEPAGE]

HOMEPAGE is a URL or a local index.html (default https://zyaochen.github.io/).
The homepage is generated from the series repos and checked against them in
zyaochen/zyaochen.github.io, so it is the reference here:

- every series in the homepage shelf appears in README.md (and vice versa)
- the headline book count and total chapter count match the homepage shelf
- the overview table's per-domain chapter totals add up to the homepage total
"""

import re
import sys
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
SHELF_UL = re.compile(r'<ul class="shelf">(.*?)</ul>', re.DOTALL)
SHELF_ITEM = re.compile(
    r'<li><a href="https://zyaochen\.github\.io/([^/]+)/">'
    r'<span class="name">[^<]*</span>'
    r'<span class="repo">[^<]*</span>'
    r'<span class="count">(\d+)\s*(?:篇|章)</span></a></li>',
)
README_BOOK = re.compile(r"\[[^\]]+\]\(https://zyaochen\.github\.io/([^/]+)/\)")
HEADLINE = re.compile(r"(\d+)\s*套工程电子书（(\d+)\s*章）")
OVERVIEW_ROW = re.compile(r"^\| \*\*[^*]+\*\* \|([^|]+)\|", re.MULTILINE)
NON_BOOK_PATHS = {"weft"}


def shelf_books(html):
    """Return {repo: chapters} parsed from the homepage shelf."""
    m = SHELF_UL.search(html)
    chunk = m.group(1) if m else html
    return {repo: int(n) for repo, n in SHELF_ITEM.findall(chunk)}


def readme_books(text):
    """Return the set of book repos linked in README.md."""
    return {r for r in README_BOOK.findall(text) if r not in NON_BOOK_PATHS}


def problems(html, text):
    home = shelf_books(html)
    listed = readme_books(text)
    bad = [f"{r}: on the homepage, missing from README.md" for r in home if r not in listed]
    bad += [f"{r}: in README.md, not on the homepage" for r in sorted(listed) if r not in home]

    want_books = len(home)
    want_chapters = sum(home.values())
    m = HEADLINE.search(text)
    if not m:
        bad.append("README: headline book/chapter count not found")
    else:
        got_books, got_chapters = int(m.group(1)), int(m.group(2))
        if got_books != want_books:
            bad.append(f"README: headline says {got_books} books, homepage has {want_books}")
        if got_chapters != want_chapters:
            bad.append(
                f"README: headline says {got_chapters} chapters, homepage has {want_chapters}"
            )

    table_chapters = 0
    for cell in OVERVIEW_ROW.findall(text):
        for n in re.findall(r"(\d+)\s*(?:篇|章)", cell):
            table_chapters += int(n)
    if table_chapters != want_chapters:
        bad.append(
            f"README: overview table totals {table_chapters} chapters, homepage has {want_chapters}"
        )
    return bad


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "https://zyaochen.github.io/"
    if src.startswith("http"):
        req = urllib.request.Request(src, headers={"User-Agent": "check-profile"})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode("utf-8")
    else:
        html = Path(src).read_text(encoding="utf-8")
    text = README.read_text(encoding="utf-8")
    bad = problems(html, text)
    print(f"compared {len(readme_books(text))} README books with {src}")
    if bad:
        print("\n".join(bad))
        sys.exit(f"{len(bad)} mismatches")


if __name__ == "__main__":
    main()
