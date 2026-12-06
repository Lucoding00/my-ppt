# -*- coding: utf-8 -*-
"""Regression tests for the number-first metric ring and its right-side arrow."""
import re
import unittest

from bs4 import BeautifulSoup
from tools.gen_plain_deck import ROOT, build_body, parse_input
from tools.validate import check


class MetricRingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css=(ROOT/'assets/components-v2.css').read_text(encoding='utf-8-sig')

    def rules(self, selector):
        return '\n'.join(re.findall(re.escape(selector)+r'\s*\{([^}]*)\}',self.css))

    def test_dial_only_draws_the_ring_background(self):
        rule=self.rules('.ppt-metric-ring__dial')
        self.assertIn('var(--ring-base)',rule)
        self.assertNotIn('var(--ring-arrow)',rule)
        self.assertNotIn('var(--metric-trend-icon)',rule)

    def test_value_and_arrow_share_one_row_with_a_gap(self):
        value=self.rules('.ppt-metric-ring__value')
        self.assertIn('display: inline-flex',value)
        self.assertIn('align-items: center',value)
        self.assertIn('gap: 0.16em',value)
        self.assertIn('color: #C00000',value)
        self.assertIn('width: max-content',value)
        arrow=self.rules('.ppt-metric-ring__value::after')
        self.assertIn('var(--metric-trend-icon)',arrow)
        self.assertIn('flex: 0 0 0.42em',arrow)
        self.assertIn('scaleY(var(--metric-trend-direction))',arrow)

    def test_only_arrow_changes_direction(self):
        self.assertIn('--metric-trend-direction: 1',self.rules('.ppt-metric-ring'))
        down=self.rules('.ppt-metric-ring--down')
        self.assertIn('--metric-trend-direction: -1',down)
        self.assertNotIn('transform:',down)
        self.assertNotIn('rotate',down)

    def test_label_stays_below_the_number(self):
        value=self.rules('.ppt-metric-ring__value')
        label=self.rules('.ppt-metric-ring__label')
        top_value=float(re.search(r'top:\s*([\d.]+)%',value).group(1))
        top_label=float(re.search(r'top:\s*([\d.]+)%',label).group(1))
        self.assertGreater(top_label,top_value)
        self.assertIn('color: #1D1D1A',label)

    def test_old_four_line_markup_remains_valid(self):
        d=parse_input((ROOT/'inputs/v2/p03.md').read_text(encoding='utf-8-sig'),'p03.md')
        body,_=build_body(d)
        self.assertEqual(check(body).errors,[])
        ring=BeautifulSoup(body,'html.parser').select_one('.ppt-metric-ring')
        self.assertEqual([e.get('class') for e in ring.select_one('.ppt-metric-ring__dial').find_all(recursive=False)],
                         [['ppt-metric-ring__label'],['ppt-metric-ring__value']])
        self.assertEqual(ring.select_one('.ppt-metric-ring__value').get_text(),'约1.3%')
        self.assertIsNone(ring.find(['svg','img','i']))

    def test_both_directions_still_pass_the_ring_validator(self):
        for direction,caption in [('up','较上期上升'),('down','较上期下降')]:
            fixture=('<body><!-- components: A=yes -->'
                     '<div class="main-title">指标方向测试</div>'
                     f'<div class="ppt-metric-ring ppt-metric-ring--{direction}">'
                     '<div class="ppt-metric-ring__dial">'
                     '<span class="ppt-metric-ring__label">测试指标</span>'
                     '<span class="ppt-metric-ring__value">30%</span></div>'
                     f'<div class="ppt-metric-ring__caption">{caption}</div></div>'
                     '<div class="text-xs">数据来源：回归测试样例</div></body></html>')
            with self.subTest(direction=direction):
                self.assertEqual([r for r in check(fixture).errors if r['rule']=='R25'],[])


if __name__=='__main__':
    unittest.main()
