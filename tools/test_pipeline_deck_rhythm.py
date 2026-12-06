# -*- coding: utf-8 -*-
"""不调用网络或模型，回归跨页节奏的解析、提示语与流水线接入。

    python -m tools.test_pipeline_deck_rhythm

覆盖三件事：首页不受约束、提示语只回看最近几页、history 参数不会改变旧版输出。
"""
from __future__ import annotations

import unittest

from myppt import pipeline, rhythm
from tools.test_r36 import skeletons


def page_body(layout: str, declared: str, html: str) -> str:
    return (f'<body><!-- components: {declared} -->'
            f'<div class="slide-container" id="slideContainer">'
            f'<div class="content-wrapper" id="slideContent">'
            f'<div class="slide-header"><div class="slide-kicker">运营时效</div>'
            f'<div class="main-title">跨系统核验超时占比最高的环节</div></div>'
            f'<div class="row row-main" data-layout="{layout}">'
            f'<div data-slot="main">{html}</div></div></div></div></body></html>')


class FakeModel:
    model = "fixture"
    thinking = False
    _session_usage = {}

    def __init__(self, body: str):
        self.body = body
        self.user_messages: list[str] = []

    def chat(self, messages, max_tokens):
        self.user_messages.append(messages[-1]["content"])
        return self.body


class DeckRhythmUnitTests(unittest.TestCase):
    def test_parse_page_reads_choices(self):
        page = rhythm.parse_page(page_body(
            "sidebar", "PF=yes SW=yes",
            '<div class="ppt-numwall ppt-numwall--strip"></div>'
            '<div class="ppt-icon ppt-icon--clock"></div>'
            '<div class="ppt-wt--primary"></div>'))
        self.assertEqual(page["layout"], "sidebar")
        self.assertEqual(page["components"], ["PF", "SW"])
        self.assertEqual(page["primitives"], ["ppt-numwall"])
        self.assertEqual(page["decos"], ["ppt-icon"])
        self.assertEqual(page["weight"], ["ppt-wt--primary"])

    def test_first_page_has_no_hint(self):
        self.assertEqual(rhythm.deck_hint([]), "")
        self.assertEqual(rhythm.deck_hint([], window=2), "")

    def test_hint_reports_previous_layout_and_components(self):
        pages = [rhythm.parse_page(page_body("focus", "AG=yes", "<div></div>")),
                 rhythm.parse_page(page_body("sidebar", "ST=yes", "<div></div>"))]
        hint = rhythm.deck_hint(pages)
        self.assertIn("第 3 页", hint)
        self.assertIn("focus → sidebar", hint)
        self.assertIn("AG", hint)
        self.assertIn("ST", hint)
        self.assertNotIn("focus", rhythm.deck_hint(pages, window=1))

    def test_hint_mentions_primitives_and_weight(self):
        pages = [rhythm.parse_page(page_body(
            "focus", "AG=yes",
            '<div class="ppt-numwall ppt-numwall--strip"></div>'
            '<div class="ppt-wt--primary"></div>'))]
        hint = rhythm.deck_hint(pages)
        self.assertIn("ppt-numwall", hint)
        self.assertIn("R07", hint)
        self.assertIn("ppt-wt--primary", hint)

    def test_signature_detects_repeat(self):
        page = rhythm.parse_page(page_body("focus", "AG=yes", "<div></div>"))
        self.assertTrue(rhythm.is_repeat(page, [page]))
        self.assertFalse(rhythm.is_repeat(dict(page, layout="sidebar"), [page]))
        self.assertFalse(rhythm.is_repeat(page, []))


class PipelineRhythmTests(unittest.TestCase):
    def test_history_reaches_user_message(self):
        model = FakeModel(page_body("focus", "AG=yes", skeletons()["AG"]))
        hint = "【跨页节奏】本页是第 2 页，前面已出 1 页。"
        body, record = pipeline.generate_page("比较处理队列的账龄分布。", model,
                                             rounds=1, verbose=False, layout="focus",
                                             history=hint)
        self.assertTrue(record["ok"], record)
        self.assertTrue(record["history"])
        self.assertIn(hint, model.user_messages[0])

    def test_messages_unchanged_without_history(self):
        model = FakeModel(page_body("focus", "AG=yes", skeletons()["AG"]))
        _, record = pipeline.generate_page("素材", model, rounds=1, verbose=False,
                                           layout="focus")
        self.assertFalse(record["history"])
        self.assertEqual(model.user_messages[0], pipeline.build_user_message("素材"))

    def test_loop_flags_identical_pages(self):
        """按 main() 的顺序连跑两页：第二页带提示，且签名重复能被识别。"""
        model = FakeModel(page_body("focus", "AG=yes", skeletons()["AG"]))
        pages, hints = [], []
        for _ in range(2):
            hint = rhythm.deck_hint(pages)
            hints.append(hint)
            body, _ = pipeline.generate_page("素材", model, rounds=1, verbose=False,
                                             layout="focus", history=hint)
            pages.append(rhythm.parse_page(body))
        self.assertEqual(hints[0], "")
        self.assertIn("【跨页节奏】", hints[1])
        self.assertIn("focus", hints[1])
        self.assertTrue(rhythm.is_repeat(pages[1], pages[:1]))

    def test_no_rhythm_flag(self):
        self.assertTrue(pipeline.parse_args([])["rhythm"])
        self.assertFalse(pipeline.parse_args(["--no-rhythm", "inputs/p01.md"])["rhythm"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
