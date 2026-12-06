# -*- coding: utf-8 -*-
"""Contract and regression tests for the prose-to-single-file deck compiler."""
import copy
import re
import unittest
from pathlib import Path

from bs4 import BeautifulSoup
from myppt.layouts import LAYOUTS
from tools.gen_plain_deck import (ROOT, build_body, merge_deck, page_css, parse_input,
                                  vendor_script)
from tools.validate import check


class PlainDeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs=[parse_input(p.read_text(encoding='utf-8-sig'),p.name)
                  for p in sorted((ROOT/'inputs/v2').glob('p[0-9][0-9].md'))]
        cls.pages=[]
        for d in cls.docs:
            body,meta=build_body(d)
            cls.pages.append((d,body,meta))
        cls.deck=merge_deck(cls.pages,page_css(),vendor_script())
        cls.soup=BeautifulSoup(cls.deck,'html.parser')

    def test_complete_ten_page_prose_input(self):
        self.assertEqual([d.page for d in self.docs],list(range(1,11)))
        self.assertTrue(all(d.total==10 for d in self.docs))
        self.assertTrue(all(not d.raw.startswith('---') for d in self.docs))

    def test_all_pages_pass_real_validator(self):
        for d,body,meta in self.pages:
            with self.subTest(page=d.filename):
                self.assertEqual(check(body).errors,[])
                self.assertIn(meta['layout'],LAYOUTS)
                self.assertEqual(set(d.bullets),set(meta['consumed_bullets']))

    def test_unknown_content_is_not_silently_dropped(self):
        d=copy.deepcopy(self.docs[0])
        d.bullets['新增重要要点']='必须显式处理这条内容'
        with self.assertRaisesRegex(ValueError,'unrepresented bullets'):
            build_body(d)

    def test_duplicate_bullet_is_rejected(self):
        raw=self.docs[0].raw.replace('- 定位：','- 成立：',1)
        with self.assertRaisesRegex(ValueError,'duplicate'):
            parse_input(raw)

    def test_missing_chart_data_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_input(self.docs[0].raw.replace('【本页图表数据】',''))

    def test_text_is_html_escaped(self):
        d=copy.deepcopy(self.docs[0])
        d.summary='<script>alert("unsafe")</script>'
        body,_=build_body(d)
        self.assertIn('&lt;script&gt;',body)
        self.assertNotIn('<script>alert',body)

    def test_complete_customer_dates_and_qualifiers_retained(self):
        text=BeautifulSoup(self.pages[0][1],'html.parser').get_text(' ',strip=True)
        for token in ['1984 年 1 月 1 日','2005 年 10 月 28 日','2006 年 10 月 27 日','601398','1,560','1,500','60','约7.8']:
            self.assertIn(token,text)

    def test_budget_is_qualitative_echarts_not_fake_numeric_bars(self):
        body=self.pages[3][1]
        self.assertIn('echarts.init',body)
        self.assertIn('window.charts.push',body)
        self.assertIn('graphic:graphics',body)
        self.assertNotIn('type:"bar"',body)
        self.assertNotIn('type:"pie"',body)
        self.assertIn('不表示金额或比例',body)

    def test_merged_deck_has_ten_slides_and_unique_ids(self):
        self.assertEqual(len(self.soup.select('.slide-container')),10)
        ids=[t['id'] for t in self.soup.select('[id]')]
        self.assertEqual(len(ids),len(set(ids)))

    def test_original_page_text_is_preserved_in_source_panels(self):
        source_panels=self.soup.select('.deck-source pre')
        self.assertEqual(len(source_panels),10)
        self.assertEqual([p.get_text() for p in source_panels],[d.raw for d in self.docs])

    def test_offline_assets_no_external_requests_or_iframes(self):
        self.assertEqual(self.soup.select('script[src],link[href],iframe,img[src^="http"]'),[])
        self.assertIn('Apache',self.deck)
        self.assertIn('window.deckReady=true',self.deck)

    def test_registered_components_and_chart_in_expected_pages(self):
        self.assertEqual(self.pages[0][2]['components'],['B'])
        self.assertEqual(self.pages[5][2]['components'],['BQ'])
        self.assertEqual(self.pages[6][2]['components'],['AP'])
        self.assertEqual(self.pages[8][2]['components'],['N'])
        self.assertEqual(self.pages[9][2]['components'],['I','J'])
        self.assertEqual(sum(m['chart_count'] for _,_,m in self.pages),1)


if __name__=='__main__':
    unittest.main()
