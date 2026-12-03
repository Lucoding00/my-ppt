# -*- coding: utf-8 -*-
"""不调用网络或模型，回归 AG 经实际生成流水线的组装、校验和返修。

    python -m tools.test_pipeline_queue_aging

使用项目 pyproject.toml 中的依赖；模拟模型先输出错误风险，再返回正确骨架。
"""
from __future__ import annotations

import unittest
from pathlib import Path

from myppt import pipeline
from tools import validate, wrap_page
from tools.test_r36 import skeletons

ROOT = Path(__file__).resolve().parents[1]


def uncomposed(layout, html):
    aside = ('<div data-slot="aside"><div class="ppt-note">统计口径按月末在办件数。</div></div>'
             if layout == 'sidebar' else '')
    return (f'<body><!-- components: AG=yes --><div class="slide-container" id="slideContainer">'
            f'<div class="content-wrapper" id="slideContent">'
            f'<div class="slide-header"><div class="slide-kicker">运营时效</div>'
            f'<div class="main-title">跨系统核验超时占比最高</div></div>'
            f'<div class="row row-main" data-layout="{layout}">'
            f'<div data-slot="main">{html}</div>{aside}</div></div></div></body></html>')


class FakeModel:
    model = 'fixture'
    thinking = False
    _session_usage = {}

    def __init__(self, layout):
        self.layout = layout
        self.calls = []
        self.html = skeletons()['AG']

    def chat(self, messages, max_tokens):
        self.calls.append(messages[-1]['content'])
        assert '| AG | 积压账龄分布带 |' in messages[0]['content']
        assert '## AG 积压账龄分布带' in messages[0]['content']
        assert '多队列账龄分布 AG 宜放 focus 或 sidebar 的主宽区' in messages[0]['content']
        html = self.html.replace('<b>34 件</b>', '<b>35 件</b>', 1) if len(self.calls) == 1 else self.html
        return uncomposed(self.layout, html)


class PipelineQueueAgingTests(unittest.TestCase):
    def test_retry_and_wrap_in_both_layouts(self):
        for layout in ('focus', 'sidebar'):
            with self.subTest(layout=layout):
                model = FakeModel(layout)
                body, record = pipeline.generate_page('比较处理队列的账龄分布。', model,
                                                      rounds=2, verbose=False, layout=layout)
                self.assertTrue(record['ok'], record)
                self.assertEqual(record['layout'], layout)
                self.assertEqual(len(record['rounds']), 2)
                self.assertGreater(record['rounds'][0]['errors'], 0)
                self.assertTrue(any('[R42]' in text and '风险件数' in text
                                    for text in record['rounds'][0]['error_items']))
                self.assertIn('[R42]', model.calls[1])
                self.assertEqual(record['rounds'][1]['errors'], 0)
                self.assertFalse(validate.check(body).errors)
                self.assertIn('components: AG=yes', body)
                css = (ROOT / 'assets/base-shell.css').read_text(encoding='utf-8') + '\n' + \
                      (ROOT / 'assets/components-v2.css').read_text(encoding='utf-8')
                page = wrap_page.wrap(body, css)
                self.assertIn('.ppt-queue-aging {', page)
                self.assertIn('data-risk-from="c"', page)


if __name__ == '__main__':
    unittest.main(verbosity=2)
