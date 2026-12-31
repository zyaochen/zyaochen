#!/usr/bin/env python3
"""Check that the book list, guides, family museums, and totals in README.md match the homepage.

Usage: python3 tools/check_profile.py [HOMEPAGE]

HOMEPAGE is a URL or a local index.html (default https://zyaochen.github.io/).
The homepage is generated from the series repos and checked against them in
zyaochen/zyaochen.github.io, so it is the reference here:

- every series in the homepage shelf appears in README.md (and vice versa)
- every programmer guide and family PWA museum on the homepage appears in README.md
- the headline engineering book count and total chapter count match the homepage shelf
- the overview table's engineering-book chapter totals add up to the homepage total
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
GUIDES_BLOCK = re.compile(r'<article[^>]*id="guides"[^>]*>(.*?)</article>', re.DOTALL)
FAMILY_BLOCK = re.compile(r'<section[^>]*id="family"[^>]*>(.*?)</section>', re.DOTALL)
SITE_REPO_HREF = re.compile(r'href="https://zyaochen\.github\.io/([^/"]+)/"')
README_BOOK = re.compile(r"\[[^\]]+\]\(https://zyaochen\.github\.io/([^/]+)/\)")
HEADLINE = re.compile(r"(\d+)\s*套工程电子书（(\d+)\s*章）")
OVERVIEW_ROW = re.compile(r"^\| \*\*([^*]+)\*\* \|([^|]+)\|", re.MULTILINE)
NON_BOOK_PATHS = {"weft"}
NON_SHELF_ROW_KEYWORDS = ("通用手册", "Agent", "启蒙")


def shelf_books(html):
    """Return {repo: chapters} parsed from the homepage shelf."""
    m = SHELF_UL.search(html)
    chunk = m.group(1) if m else html
    return {repo: int(n) for repo, n in SHELF_ITEM.findall(chunk)}


def extra_site_repos(html):
    """Return programmer guides and family museums linked on the homepage."""
    repos = set()
    for pattern in (GUIDES_BLOCK, FAMILY_BLOCK):
        m = pattern.search(html)
        if m:
            repos.update(SITE_REPO_HREF.findall(m.group(1)))
    return repos


def readme_books(text):
    """Return the set of site repos linked in README.md (excluding standalone tools)."""
    return {r for r in README_BOOK.findall(text) if r not in NON_BOOK_PATHS}


def problems(html, text):
    home = shelf_books(html)
    extras = extra_site_repos(html)
    expected = set(home) | extras
    listed = readme_books(text)
    bad = [f"{r}: on the homepage, missing from README.md" for r in sorted(expected - listed)]
    bad += [f"{r}: in README.md, not on the homepage" for r in sorted(listed - expected)]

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
    for title, cell in OVERVIEW_ROW.findall(text):
        if any(kw in title for kw in NON_SHELF_ROW_KEYWORDS):
            continue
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
    print(f"compared {len(readme_books(text))} README site links with {src}")
    if bad:
        print("\n".join(bad))
        sys.exit(f"{len(bad)} mismatches")


if __name__ == "__main__":
    main()
