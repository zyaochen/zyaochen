#!/usr/bin/env python3
"""Check that the numbers in README.md match the cards on the homepage.

Usage: python3 tools/check_profile.py [HOMEPAGE]

HOMEPAGE is a URL or a local index.html (default https://zyaochen.github.io/).
The homepage is generated from the series repos and checked against them in
zyaochen/zyaochen.github.io, so it is the reference here. Per series row:

- 篇幅: the numbers before 篇 / 章 add up to the chapter count of the card
- 配套: "N 张配图" equals the card's 配图, "N 段代码 / 个代码目录 / 个实验目录" its 配套代码
- the 在线阅读 badge counts the series cards
"""

import re
import sys
import urllib.request
from html import unescape
from pathlib import Path
from urllib.parse import unquote

README = Path(__file__).resolve().parent.parent / "README.md"
CARD = re.compile(r'<article class="card series.*?</article>', re.DOTALL)
ROW = re.compile(r"^\| \[[^\]]+\]\(https://zyaochen\.github\.io/([^/]+)/\) \|(.*)$", re.MULTILINE)


def cards(html):
    """Return {repo: {"chapters": n, "figures": n, "code": n}} from the homepage cards."""
    out = {}
    for card in CARD.findall(html):
        repo = re.search(r'<h3><a href="https://github\.com/zyaochen/([^"]+)"', card).group(1)
        nums = {"chapters": int(re.search(r"章节目录（(\d+) 章）", card).group(1))}
        for key, label in (("figures", "配图"), ("code", "配套代码")):
            m = re.search(rf"<span>{label}</span><span>(\d+)", card)
            if m:
                nums[key] = int(m.group(1))
        out[repo] = nums
    return out


def rows(text):
    """Return {repo: {...}} with the numbers written in the README table."""
    out = {}
    for repo, rest in ROW.findall(text):
        cells = [c.strip() for c in rest.split("|")]
        size, extra = cells[1], cells[2]
        nums = {"chapters": sum(int(n) for n in re.findall(r"(\d+) (?:篇|章)", size))}
        m = re.search(r"(\d+) 张配图", extra)
        if m:
            nums["figures"] = int(m.group(1))
        m = re.search(r"(\d+) (?:段代码|个代码目录|个实验目录)", extra)
        if m:
            nums["code"] = int(m.group(1))
        out[repo] = nums
    return out


def problems(html, text):
    home, readme = cards(html), rows(text)
    bad = [f"{r}: on the homepage, missing from the README table" for r in home if r not in readme]
    bad += [f"{r}: in the README table, not on the homepage" for r in readme if r not in home]
    for repo, nums in readme.items():
        for key, n in nums.items():
            want = home.get(repo, {}).get(key)
            if want is not None and n != want:
                bad.append(f"{repo}: README says {key} {n}, homepage says {want}")
    badge = re.search(r"在线阅读-(\d+)_套书稿", unquote(unescape(text)))
    if not badge:
        bad.append("README: 在线阅读 badge with the series count not found")
    elif int(badge.group(1)) != len(home):
        bad.append(f"README: badge says {badge.group(1)} series, homepage has {len(home)}")
    return bad


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "https://zyaochen.github.io/"
    if src.startswith("http"):
        req = urllib.request.Request(src, headers={"User-Agent": "check-profile"})
        with urllib.request.urlopen(req, timeout=30) as r:
            html = r.read().decode("utf-8")
    else:
        html = Path(src).read_text(encoding="utf-8")
    bad = problems(html, README.read_text(encoding="utf-8"))
    print(f"compared {len(rows(README.read_text(encoding='utf-8')))} README rows with {src}")
    if bad:
        print("\n".join(bad))
        sys.exit(f"{len(bad)} mismatches")


if __name__ == "__main__":
    main()
