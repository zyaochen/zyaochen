"""Offline tests for check_profile.py (no network)."""

import unittest

import check_profile  # unittest discover -s tools puts tools/ on sys.path

HOME = """
<article class="card series wide">
  <h3><a href="https://github.com/zyaochen/sre-runbook">sre-runbook</a></h3>
  <ul class="meta"><li><span>书稿</span><span>28 篇</span></li><li><span>配图</span><span>303 张</span></li></ul>
  <summary>章节目录（28 章）</summary>
</article>
<article class="card series">
  <h3><a href="https://github.com/zyaochen/zero-to-vllm">zero-to-vllm</a></h3>
  <ul class="meta"><li><span>配套代码</span><span>26 个章节目录，26 个 Colab notebook</span></li></ul>
  <summary>章节目录（26 章）</summary>
</article>
"""

README = """
<img src="https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E9%98%85%E8%AF%BB-2_%E5%A5%97%E4%B9%A6%E7%A8%BF-0891B2" />

| 系列 | 讲什么 | 篇幅 | 配套 |
|---|---|---|---|
| [从 0 开始 vLLM](https://zyaochen.github.io/zero-to-vllm/) | 显存账本 | 26 章 | [26 个代码目录](https://github.com/zyaochen/zero-to-vllm)，每章一个 Colab |
| [SRE-RunBook](https://zyaochen.github.io/sre-runbook/) | 闭环 | 26 篇 + 2 篇索引卷 + 总览 | 不配代码，[303 张配图](https://github.com/zyaochen/sre-runbook) |
"""


class Profile(unittest.TestCase):
    def test_matching_numbers_pass(self):
        self.assertEqual(check_profile.problems(HOME, README), [])

    def test_chapter_parts_are_added_up(self):
        self.assertEqual(check_profile.rows(README)["sre-runbook"]["chapters"], 28)

    def test_mismatches_are_reported(self):
        stale = README.replace("303 张配图", "293 张配图").replace("| 26 章 |", "| 25 章 |")
        self.assertEqual(
            check_profile.problems(HOME, stale),
            [
                "zero-to-vllm: README says chapters 25, homepage says 26",
                "sre-runbook: README says figures 293, homepage says 303",
            ],
        )

    def test_badge_and_missing_rows(self):
        text = README.replace("2_%E5%A5%97", "3_%E5%A5%97").split("| [SRE-RunBook]")[0]
        self.assertEqual(
            check_profile.problems(HOME, text),
            [
                "sre-runbook: on the homepage, missing from the README table",
                "README: badge says 3 series, homepage has 2",
            ],
        )


if __name__ == "__main__":
    unittest.main()
