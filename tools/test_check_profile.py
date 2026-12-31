"""Offline tests for check_profile.py (no network)."""

import unittest

import check_profile  # unittest discover -s tools puts tools/ on sys.path

HOME = """
<article id="guides">
  <a href="https://zyaochen.github.io/programmer-living-guide/">租房居家</a>
</article>
<ul class="shelf">
  <li><a href="https://zyaochen.github.io/sre-runbook/"><span class="name">SRE-RunBook</span><span class="repo">sre-runbook</span><span class="count">32 篇</span></a></li>
  <li><a href="https://zyaochen.github.io/zero-to-vllm/"><span class="name">vLLM</span><span class="repo">zero-to-vllm</span><span class="count">29 章</span></a></li>
</ul>
<section id="family">
  <a href="https://zyaochen.github.io/xiangxiang/">家庭总书架</a>
</section>
"""

README = """
<p>业余整理 2 套工程电子书（61 章）。</p>

| 板块 | 规模 | 核心内容 | 入口 |
|---|---|---|---|
| **SRE** | 1 正传（32 篇） | SRE | [专题页](https://zyaochen.github.io/sre.html) |
| **LLM** | 1 套 · 29 章 | vLLM | [专题页](https://zyaochen.github.io/llm.html) |
| **程序员通用手册** | 1 套 · 12 篇 | [租房](https://zyaochen.github.io/programmer-living-guide/) | [专题页](https://zyaochen.github.io/guides.html) |
| **写给家人 · 启蒙馆** | 1 座 PWA | [总书架](https://zyaochen.github.io/xiangxiang/) | [导览](https://zyaochen.github.io/#family) |

- [SRE-RunBook](https://zyaochen.github.io/sre-runbook/) · [vLLM](https://zyaochen.github.io/zero-to-vllm/)
"""


class Profile(unittest.TestCase):
    def test_matching_numbers_pass(self):
        self.assertEqual(check_profile.problems(HOME, README), [])

    def test_mismatches_are_reported(self):
        stale = README.replace("61 章", "60 章").replace("29 章", "28 章")
        self.assertEqual(
            check_profile.problems(HOME, stale),
            [
                "README: headline says 60 chapters, homepage has 61",
                "README: overview table totals 60 chapters, homepage has 61",
            ],
        )

    def test_missing_book_and_count(self):
        text = README.replace("2 套", "3 套").replace(
            " · [vLLM](https://zyaochen.github.io/zero-to-vllm/)", ""
        )
        self.assertEqual(
            check_profile.problems(HOME, text),
            [
                "zero-to-vllm: on the homepage, missing from README.md",
                "README: headline says 3 books, homepage has 2",
            ],
        )

    def test_missing_guide_or_family_is_reported(self):
        text = README.replace("[总书架](https://zyaochen.github.io/xiangxiang/)", "总书架")
        self.assertEqual(
            check_profile.problems(HOME, text),
            ["xiangxiang: on the homepage, missing from README.md"],
        )


if __name__ == "__main__":
    unittest.main()
