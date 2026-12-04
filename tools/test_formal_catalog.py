# -*- coding: utf-8 -*-
"""正式库注册、生成产物及静态副本的一致性回归。

    python -m tools.test_formal_catalog
"""
from __future__ import annotations

import base64
import json
import re
import tempfile
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

from tools import build_wall, selection_board, sync_site_catalog, validate
from tools.candidates import build as candidate_build, contracts, gallery, overview
from tools.test_r36 import skeletons

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def parse(path):
    return BeautifulSoup(read(path), 'html.parser')


class FormalCatalogTests(unittest.TestCase):
    def test_registry_and_batch_membership(self):
        active = set(validate.COMPONENT_MAP)
        self.assertEqual(len(active), 70)
        self.assertEqual(len(selection_board.OLD), 36)
        self.assertEqual(len(selection_board.NEW), 34)
        self.assertEqual(set(selection_board.OLD + selection_board.NEW), active)
        self.assertIn('AG', active)
        # C444–C446 尚未获准入库，不能出现在正式注册或样式里。
        candidate_roots = {'ppt-maturity-cashflow', 'ppt-event-metric-lag', 'ppt-source-reconcile'}
        self.assertTrue(candidate_roots.isdisjoint(validate.COMPONENT_PREFIXES))
        self.assertTrue(candidate_roots.isdisjoint(validate.css_classes()))

    def test_prompt_encoding_and_formal_skeleton(self):
        prompt = (ROOT / 'assets/prompt-v2.md').read_bytes()
        encoded = (ROOT / 'assets/prompt-v2.md.b64').read_bytes()
        self.assertEqual(base64.b64decode(encoded), prompt)
        self.assertEqual(prompt.decode().count('| AG | 积压账龄分布带 |'), 1)
        book = BeautifulSoup(skeletons()['AG'], 'html.parser').select_one('.ppt-queue-aging')
        self.assertEqual(book['data-scale-max'], '120')
        for path in ('examples/component-catalog.html', 'docs/site/lib/component-catalog.html'):
            catalog = parse(path)
            self.assertEqual({node['id'] for node in catalog.select('.entry')}, set(validate.ACTIVE))
            sample = catalog.select_one('#AG .ppt-queue-aging')
            self.assertEqual(str(sample), str(book))
            self.assertEqual(catalog.select_one('#AG')['data-category'], '运营监控')

    def test_generated_boards_are_up_to_date(self):
        board = selection_board.build()
        wall = build_wall.build()
        self.assertEqual(board, read('examples/component-collection.html'))
        self.assertEqual(board, read('docs/site/lib/component-collection.html'))
        self.assertEqual(wall, read('examples/component-wall.html'))
        self.assertEqual(wall, read('docs/site/lib/component-wall.html'))
        board_soup = BeautifulSoup(board, 'html.parser')
        wall_soup = BeautifulSoup(wall, 'html.parser')
        self.assertEqual({node['data-code'] for node in board_soup.select('article.card')}, set(validate.ACTIVE))
        self.assertEqual({node['id'] for node in wall_soup.select('article.c')}, set(validate.ACTIVE))
        self.assertEqual(len(board_soup.select('section.fam')), 23)
        self.assertEqual(board_soup.select_one('#c-AG')['data-batch'], 'new')
        self.assertEqual(board_soup.select_one('#c-CN')['data-batch'], 'new')
        self.assertEqual(wall_soup.select_one('#AG')['data-cat'], '运营监控')
        self.assertIsNotNone(wall_soup.select_one('#AG .sample--aging'))

    def test_static_catalog_is_self_contained_and_synchronized(self):
        expected = sync_site_catalog.build()
        self.assertEqual(expected, read('docs/site/lib/component-catalog.html'))
        doc = BeautifulSoup(expected, 'html.parser')
        self.assertFalse(doc.select('link[rel=stylesheet]'))
        self.assertFalse(doc.select('script[src]'))
        self.assertFalse([a for a in doc.select('a[href]') if a['href'].startswith('../out/')])
        self.assertIn('.ppt-queue-aging {', doc.style.string)

    def test_candidate_status_and_generated_overview(self):
        items = contracts.load('components')
        by_id = {item['id']: item for item in items}
        formal = {item['id']: item['formal_code'] for item in items if item['status'] == 'formal'}
        self.assertEqual(formal, {'C411': 'DN', 'C430': 'SF', 'C443': 'AG'})
        self.assertEqual(sum(item['status'] == 'candidate' for item in items), 115)
        for code in ('C444', 'C445', 'C446'):
            self.assertEqual(by_id[code]['status'], 'candidate')
            self.assertNotIn('formal_code', by_id[code])
        for update in ({'formal_code': 'SF'}, {'status': 'candidate'}, {'status': 'unknown'}):
            with self.subTest(update=update), self.assertRaises(contracts.ContractError):
                contracts._check_component(Path('bad.yaml'), dict(by_id['C443'], **update), contracts._layout_slots())

        with tempfile.TemporaryDirectory() as tmp:
            path = overview.write_overview(Path(tmp) / 'overview.html', links=False)
            doc = BeautifulSoup(path.read_text(encoding='utf-8'), 'html.parser')
        self.assertIn('115 个候选待评，3 个已入库', doc.select_one('.ov-head p').get_text())
        self.assertEqual(len(doc.select('.ov-cand')), 118)
        self.assertEqual(doc.select_one('#C443')['data-status'], 'formal')
        self.assertIn('已入库 · AG', doc.select_one('#C443 .ov-status').get_text())
        for code in ('C444', 'C445', 'C446'):
            self.assertEqual(doc.select_one(f'#{code}')['data-status'], 'candidate')
            self.assertIn('待评', doc.select_one(f'#{code} .ov-status').get_text())
        archive = parse('examples/candidates/components-overview.html')
        self.assertIn('历史快照', archive.select_one('.ov-head h1').get_text())
        self.assertIn('C443 已入库为 AG', archive.select_one('.ov-head p').get_text())

    def test_candidate_gallery_status_survives_partial_rebuild(self):
        items = contracts.load('components')
        current = {item['id']: item for item in items}
        stale = [{'id': 'C443', 'status': 'candidate', 'ok': True},
                 {'id': 'C444', 'status': 'formal', 'formal_code': 'AG', 'ok': False},
                 {'id': 'C999', 'ok': True}]
        refreshed = candidate_build._retain_current_entries(stale, current)
        self.assertEqual(set(refreshed), {'C443', 'C444'})
        self.assertEqual((refreshed['C443']['status'], refreshed['C443']['formal_code']), ('formal', 'AG'))
        self.assertEqual((refreshed['C444']['status'], refreshed['C444']['formal_code']), ('candidate', None))
        self.assertTrue(refreshed['C443']['ok'])
        entries = [candidate_build._entry(item, 'components', []) for item in items]
        with tempfile.TemporaryDirectory() as tmp:
            path = gallery.write_gallery(entries, Path(tmp))
            page = path.read_text(encoding='utf-8')
        data = json.loads(re.search(r'const DATA=(.*);', page).group(1))
        self.assertEqual({item['id']: item['formal_code'] for item in data if item['status'] == 'formal'},
                         {'C411': 'DN', 'C430': 'SF', 'C443': 'AG'})
        self.assertEqual({item['id'] for item in data if item['status'] == 'candidate'},
                         set(current) - {'C411', 'C430', 'C443'})

    def test_review_status_and_site_entry(self):
        doc = parse('docs/site/information-components.html')
        self.assertIsNotNone(doc.select_one('a[href="batch100-components.html"]'))
        self.assertEqual(len(doc.select('article.card')), 4)
        self.assertEqual(len(doc.select('.zoom img')), 8)
        self.assertEqual(len(doc.select('#C443 .pick input')), 0)
        self.assertEqual(doc.select_one('#C443 .promoted')['href'], 'lib/component-catalog.html#AG')
        reference = BeautifulSoup(doc.select_one('#C443 .source pre code').get_text(), 'html.parser')
        formal = BeautifulSoup(skeletons()['AG'], 'html.parser')
        self.assertEqual(str(reference.select_one('.ppt-queue-aging')),
                         str(formal.select_one('.ppt-queue-aging')))
        contract = read('examples/candidates/components/C443-queue-aging.yaml')
        self.assertIn('\nstatus: formal\nformal_code: AG\n', contract)
        for candidate in ('C444', 'C445', 'C446'):
            self.assertEqual(len(doc.select(f'#{candidate} .pick input')), 1)
            self.assertIn('待评', doc.select_one(f'#{candidate} .pending').get_text())
        index = parse('docs/site/index.html')
        self.assertIsNotNone(index.select_one('a[href="information-components.html"]'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
