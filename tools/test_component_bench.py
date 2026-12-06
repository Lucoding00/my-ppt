# -*- coding: utf-8 -*-
"""SC 多主体对标表的 R44 正负回归（不调用网络、不调用模型）。

    python -m tools.test_component_bench
"""
import unittest
from pathlib import Path

from tools import validate

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples" / "body-sc.html"


def page(bench_html: str) -> str:
    return ('<body><!-- components: SC=yes -->'
            '<div class="slide-container" id="slideContainer">'
            '<div class="content-wrapper" id="slideContent">'
            '<div class="slide-header"><div class="slide-kicker">同业对标</div>'
            '<div class="main-title">对标之后：目录与实时缺口最明确</div></div>'
            '<div class="row row-main" data-layout="focus" style="flex: 1; min-height: 0; gap: 14px;">'
            '<div class="col" data-slot="main" style="flex: 1; min-height: 0; min-width: 0; gap: 12px;">'
            + bench_html +
            '</div></div></div></div></body></html>')


def bench(rows: int, cols: int, best=(), style=None) -> str:
    head_style = style if style is not None else 'style="--cols:%d"' % cols
    out = ['<div class="ppt-bench" %s>' % head_style, '<div class="ppt-bench__h"></div>']
    out += ['<div class="ppt-bench__h">主体%d</div>' % i for i in range(1, cols + 1)]
    for r in range(1, rows + 1):
        out.append('<div class="ppt-bench__k">维度%d</div>' % r)
        for c in range(1, cols + 1):
            cls = "ppt-bench__v" + (" ppt-bench__v--best" if (r, c) in best else "")
            out.append('<div class="%s">%d%%</div>' % (cls, 70 + r + c))
    out.append('</div>')
    return "".join(out)


def r44(body: str):
    return [item for item in validate.check(body).errors if item["rule"] == "R44"]


class BenchTests(unittest.TestCase):
    def test_sample_page_passes(self):
        self.assertEqual(validate.check(SAMPLE.read_text(encoding="utf-8")).errors, [])

    def test_valid_inline(self):
        self.assertEqual(r44(page(bench(3, 3, {(1, 1), (2, 2), (3, 3)}))), [])

    def test_cols_out_of_range(self):
        self.assertTrue(r44(page(bench(3, 6))))

    def test_cols_missing(self):
        self.assertTrue(r44(page(bench(3, 3, style=""))))

    def test_too_few_rows(self):
        self.assertTrue(r44(page(bench(2, 3))))

    def test_too_many_rows(self):
        self.assertTrue(r44(page(bench(6, 3))))

    def test_two_best_in_same_row(self):
        self.assertTrue(r44(page(bench(3, 3, {(1, 1), (1, 2)}))))

    def test_cell_count_mismatch(self):
        html = bench(3, 3)
        idx = html.rfind('<div class="ppt-bench__v"')
        html = html[:idx] + html[html.index("</div>", idx) + len("</div>"):]
        self.assertTrue(r44(page(html)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
