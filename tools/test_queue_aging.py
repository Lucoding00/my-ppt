# -*- coding: utf-8 -*-
"""AG 积压账龄分布带的数值与结构回归。

    python -m tools.test_queue_aging

使用正式 Playbook 与 CSS，不需要候选契约或网络。渲染回归另见
`python -m tools.test_queue_aging_render`（需要 Playwright / Chromium）。
"""
from __future__ import annotations

import unittest

from bs4 import BeautifulSoup

from tools import validate
from tools.candidates import render
from tools.test_r36 import skeletons

PREFIX = "ppt-queue-aging"
LABELS = {
    3: ("0–1 天", "2–3 天", "超过 3 天"),
    4: ("0–1 天", "2–3 天", "4–7 天", "超过 7 天"),
    5: ("0–1 天", "2–3 天", "4–7 天", "8–14 天", "超过 14 天"),
}
DATA = {
    3: ((54, 32, 34), (20, 27, 28), (18, 14, 16), (16, 14, 13), (12, 10, 9)),
    4: ((54, 32, 22, 12), (20, 27, 18, 10), (18, 14, 10, 6),
        (16, 14, 8, 5), (12, 10, 6, 3)),
    5: ((48, 30, 18, 14, 10), (20, 20, 17, 10, 8), (18, 12, 9, 5, 4),
        (16, 10, 8, 5, 4), (12, 8, 5, 4, 2)),
}


def make_variant(rows=3, buckets=4, *, no_risk=False, tiny=False, all_zero=False, scale=120):
    """构造数学自洽的 3–5 行 / 3–5 段测试数据；tiny 包括非零细段及全零行。"""
    labels = LABELS[buckets]
    names = "abcde"[:buckets]
    legend = "".join(
        f'<span class="{PREFIX}__legend-item"><i class="{PREFIX}__swatch '
        f'{PREFIX}__swatch--{key}"></i>{label}</span>'
        for key, label in zip(names, labels)
    )
    if not no_risk:
        legend += f'<span class="{PREFIX}__legend-note">超过 3 天计入风险</span>'
    series = []
    for index, original in enumerate(DATA[buckets][:rows]):
        values = list(original)
        if tiny and index == 0:
            # 非零窄段：保持整行总量不变。
            values[1] += values[0] - 1
            values[0] = 1
        if all_zero or (tiny and index == rows - 1):
            values = [0] * buckets
        segments, details = [], []
        for key, label, value in zip(names, labels, values):
            width = f"{value * 100 / scale:.5f}".rstrip("0").rstrip(".")
            if value == 0 or (tiny and index == 0 and key == "a"):
                segments.append(f'<span class="{PREFIX}__segment {PREFIX}__segment--{key} '
                                f'{PREFIX}__segment--tiny" data-value="{value}" style="--w:{width}%"></span>')
                details.append(f'<span class="{PREFIX}__detail-item" data-bucket="{key}">'
                               f'{label}：<b>{value}</b> 件</span>')
            else:
                segments.append(f'<span class="{PREFIX}__segment {PREFIX}__segment--{key}" '
                                f'style="--w:{width}%">{value}</span>')
        total = sum(values)
        risk = sum(values[2:])
        shown_pct = f'{risk * 100 / total:.0f}% 在办量' if total else '—'
        risk_html = (f'<div class="{PREFIX}__risk"><b>{risk} 件</b><span>{shown_pct}</span></div>'
                     if not no_risk else '')
        detail_html = f'<div class="{PREFIX}__detail">{"".join(details)}</div>' if details else ''
        series.append(f'<div class="{PREFIX}__row">'
                      f'<div class="{PREFIX}__queue"><b>队列 {index + 1}</b><span>{total} 件在办</span></div>'
                      f'<div class="{PREFIX}__track">{"".join(segments)}</div>{risk_html}{detail_html}</div>')
    root_class = PREFIX + (f' {PREFIX}--no-risk' if no_risk else '')
    risk_attr = '' if no_risk else ' data-risk-from="c"'
    risk_header = '' if no_risk else '<span>超 3 天</span>'
    tick = lambda n: str(int(n)) if n == int(n) else str(n)
    return (f'<div class="{root_class}" data-scale-max="{scale}"{risk_attr}>'
            f'<div class="{PREFIX}__head"><b>队列账龄</b><span>各队列使用同一刻度</span></div>'
            f'<div class="{PREFIX}__legend"><span>账龄：</span>{legend}</div>'
            f'<div class="{PREFIX}__body"><div class="{PREFIX}__axis"><span>队列 / 总量</span>'
            f'<div class="{PREFIX}__scale"><span>0</span><span>{tick(scale / 2)} 件</span>'
            f'<span>{tick(scale)} 件</span></div>{risk_header}</div>{"".join(series)}</div>'
            f'<div class="{PREFIX}__foot"><b>读数</b><span>比较账龄分布及队列总量。</span></div></div>')


def report(html):
    body = render.build_body('focus', {'main': html}, {'main': '队列'}, '运营时效', '比较各队列的积压账龄')
    return validate.check(body)


def edit(html, fn):
    soup = BeautifulSoup(html, 'html.parser')
    fn(soup)
    return str(soup)


class QueueAgingTests(unittest.TestCase):
    def assertValid(self, html):
        rep = report(html)
        self.assertEqual(rep.errors, [], rep.errors)
        self.assertEqual(rep.warns, [], rep.warns)

    def assertRule(self, html, rule='R42'):
        rep = report(html)
        self.assertIn(rule, [item['rule'] for item in rep.errors], rep.errors)

    def test_formal_registration_and_playbook(self):
        self.assertEqual(validate.COMPONENT_MAP['AG'], [PREFIX])
        self.assertIn('AG', validate.STRUCT_LETTERS)
        self.assertIn(PREFIX, validate.FLOW_SKELETON)
        self.assertEqual(len(validate.COMPONENT_MAP), 73)
        html = skeletons()['AG']
        self.assertValid(html)
        body = render.build_body('focus', {'main': html}, {'main': '队列'}, '运营时效', '比较积压账龄')
        self.assertIn('components: AG=yes', body)
        self.assertIn('R06', [i['rule'] for i in validate.check(body.replace('AG=yes', 'none')).errors])

    def test_all_supported_sizes(self):
        for rows in range(3, 6):
            for buckets in range(3, 6):
                with self.subTest(rows=rows, buckets=buckets):
                    self.assertValid(make_variant(rows, buckets))
                    self.assertValid(make_variant(rows, buckets, no_risk=True))

    def test_tiny_nonzero_and_all_zero_with_and_without_risk(self):
        for no_risk in (False, True):
            self.assertValid(make_variant(5, 5, tiny=True, no_risk=no_risk))
            self.assertValid(make_variant(5, 5, all_zero=True, no_risk=no_risk))

    def test_extremely_small_percentages_need_enough_precision(self):
        html = make_variant(scale=1_000_000)
        self.assertValid(html)
        # 54 / 1,000,000 = 0.0054%，0.01% 看似只差 0.0046 个百分点却近乎翻倍。
        self.assertRule(edit(html, lambda s: s.select_one('.ppt-queue-aging__segment').__setitem__(
            'style', '--w:0.01%')))

    def test_main_structure_limit_includes_ag_and_sf(self):
        html = make_variant() + '<div class="ppt-flow"></div><div class="ppt-state-machine"></div>'
        self.assertRule(html, 'R07')

    def test_structural_errors(self):
        html = make_variant()
        mutations = {
            '少一行': lambda s: s.select('.ppt-queue-aging__row')[-1].decompose(),
            '每行不足三段': lambda s: [node.decompose() for node in s.select('.ppt-queue-aging__row')[0].select('.ppt-queue-aging__segment')[:2]],
            '缺头': lambda s: s.select_one('.ppt-queue-aging__head').decompose(),
            '缺图例': lambda s: s.select_one('.ppt-queue-aging__legend').decompose(),
            '缺队列': lambda s: s.select_one('.ppt-queue-aging__queue').decompose(),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                self.assertRule(edit(html, mutate), 'R36')

    def test_numeric_scale_and_label_errors(self):
        html = make_variant()
        mutations = {
            '缺刻度上限': lambda s: s.select_one('.ppt-queue-aging').attrs.pop('data-scale-max'),
            '零刻度上限': lambda s: s.select_one('.ppt-queue-aging').__setitem__('data-scale-max', '0'),
            '刻度末值不对': lambda s: setattr(s.select('.ppt-queue-aging__scale span')[-1], 'string', '100 件'),
            '刻度缺单位': lambda s: setattr(s.select('.ppt-queue-aging__scale span')[-1], 'string', '120'),
            '一行比图例少一段': lambda s: s.select_one('.ppt-queue-aging__segment').decompose(),
            '色段长度失真': lambda s: s.select_one('.ppt-queue-aging__segment').__setitem__('style', '--w:100%'),
            '覆盖色段宽度': lambda s: s.select_one('.ppt-queue-aging__segment').__setitem__('style', '--w:45%;min-width:40px'),
            '覆盖轨道宽度': lambda s: s.select_one('.ppt-queue-aging__track').__setitem__('style', 'width:50%'),
            '队列总量不等于分段之和': lambda s: setattr(s.select_one('.ppt-queue-aging__queue span'), 'string', '119 件在办'),
            '负数量': lambda s: setattr(s.select_one('.ppt-queue-aging__segment'), 'string', '-54'),
            '非整数数量': lambda s: setattr(s.select_one('.ppt-queue-aging__segment'), 'string', '54.5'),
            '小数占比精度错误': lambda s: setattr(s.select_one('.ppt-queue-aging__risk span'), 'string', '28.0% 在办量'),
            '风险件数错误': lambda s: setattr(s.select_one('.ppt-queue-aging__risk b'), 'string', '35 件'),
            '风险百分比错误': lambda s: setattr(s.select_one('.ppt-queue-aging__risk span'), 'string', '30% 在办量'),
            '无超时起始段': lambda s: s.select_one('.ppt-queue-aging').attrs.pop('data-risk-from'),
            '起始段超出图例': lambda s: s.select_one('.ppt-queue-aging').__setitem__('data-risk-from', 'e'),
            '缺阈值说明': lambda s: s.select_one('.ppt-queue-aging__legend-note').decompose(),
            '色段顺序错误': lambda s: s.select_one('.ppt-queue-aging__segment').__setitem__('class',
                              ['ppt-queue-aging__segment', 'ppt-queue-aging__segment--b']),
            '图例颜色错误': lambda s: s.select_one('.ppt-queue-aging__swatch').__setitem__('class',
                              ['ppt-queue-aging__swatch', 'ppt-queue-aging__swatch--b']),
            '图例名称为空': lambda s: s.select_one('.ppt-queue-aging__legend-item').contents[-1].replace_with(''),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                self.assertRule(edit(html, mutate))

    def test_incorrect_tiny_details_and_zero_total(self):
        html = make_variant(tiny=True)
        mutations = {
            '缺明细': lambda s: s.select_one('.ppt-queue-aging__detail').decompose(),
            '明细数值不对': lambda s: setattr(s.select_one('.ppt-queue-aging__detail-item b'), 'string', '99'),
            '明细账龄不对': lambda s: s.select_one('.ppt-queue-aging__detail-item').__setitem__('data-bucket', 'b'),
            '零总量不能写百分比': lambda s: setattr(s.select('.ppt-queue-aging__risk span')[-1], 'string', '0%'),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                self.assertRule(edit(html, mutate))

    def test_no_risk_must_not_invent_a_threshold_or_risk(self):
        html = make_variant(no_risk=True)
        self.assertRule(edit(html, lambda s: s.select_one('.ppt-queue-aging').__setitem__('data-risk-from', 'c')))
        self.assertRule(edit(html, lambda s: s.select_one('.ppt-queue-aging__row').append(
            BeautifulSoup('<div class="ppt-queue-aging__risk"><b>0 件</b><span>0%</span></div>', 'html.parser'))))

    def test_different_scale_across_instances(self):
        self.assertValid(make_variant() + make_variant())
        rep = report(make_variant() + make_variant(scale=240))
        self.assertTrue(any(i['rule'] == 'R42' and '同一页' in i['msg'] for i in rep.errors), rep.errors)

    def test_no_orphan_subclasses(self):
        self.assertRule(make_variant() + '<span class="ppt-queue-aging__segment">1</span>')


if __name__ == '__main__':
    unittest.main(verbosity=2)
