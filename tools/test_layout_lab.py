# -*- coding: utf-8 -*-
"""版式候选、单槽兼容矩阵和交互评审页的回归。

    python -m tools.build_layout_lab       # 契约 / CSS 变化后先重新生成
    python -m tools.test_layout_lab

需要 review 依赖和 Playwright Chromium；可通过 MYPPT_CHROMIUM 指定可执行文件。
这些检查不保证任意组件组合和任意业务素材的语义正确。
"""
from __future__ import annotations

import base64
import copy
import hashlib
import json
import os
import re
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

from myppt import layouts as L
from tools import validate
from tools.build_layout_lab import (
    MANIFEST, OUTPUT, extra_geometry, slot_defaults, source_fingerprint,
)
from tools.candidates import contracts, render
from tools.candidates.layout_fixtures import formal_components, primitives
from tools.candidates.layout_fit import SAMPLE_FIT
from tools.candidates.render_check import ARGS, PROBE, summarize
from tools.formal_layout_samples import SAMPLES as APPROVED_SAMPLES

ROOT = Path(__file__).resolve().parents[1]
FORMAL_LAYOUTS = {
    'layer-cutaway', 'exchange-brief', 'scope-atlas', 'dependency-review',
    'focus', 'compare', 'sidebar', 'overview', 'briefing', 'triptych',
    'quadrants', 'feature', 'panorama', 'evidence', 'hub', 'bands', 'sixup',
}
# 2026-12-06 补齐的 8 类新骨架（L44–L63 代号已被候选占用，只用正式 key）。
SKELETON_LAYOUTS = {
    'split-contrast', 'timeline-rail', 'data-table', 'axis-matrix',
    'radial-fan', 'bleed-editorial', 'five-step', 'long-list',
}


def bare_body(layout: str) -> str:
    names = L.slot_names(L.LAYOUTS[layout][1])
    slots = ''.join(f'<div data-slot="{name}"><p>{name}</p></div>' for name in names)
    return f'<body><div id="slideContent"><div class="row-main" data-layout="{layout}">{slots}</div></div></body>'


def preview_frame(page, selector: str):
    """Wait for a specific component in the newly assigned srcdoc."""
    page.frame_locator('#mainFrame iframe').locator(selector).wait_for()
    return page.locator('#mainFrame iframe').element_handle().content_frame()


def body_comments(frame) -> list[str]:
    return frame.evaluate("""() => [...document.body.childNodes]
      .filter(node => node.nodeType === Node.COMMENT_NODE).map(node => node.data.trim())""")


class LayoutContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = contracts.load('layouts')
        cls.book = formal_components()
        cls.auxiliary = primitives()
        cls.manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
        html = OUTPUT.read_text(encoding='utf-8')
        cls.payload = json.loads(html.split('const DATA=', 1)[1].split(';\nconst $=', 1)[0])

    def test_approved_layouts_are_registered_candidates_separate_and_legacy_unchanged(self):
        self.assertEqual([item['id'] for item in self.items], [f'L{i}' for i in range(32, 64)])
        approved, candidates = self.items[:12], self.items[12:]
        self.assertTrue(all(item['status'] == 'formal' for item in approved))
        self.assertTrue(all(item['status'] == 'candidate' for item in candidates))
        self.assertEqual(len({item['key'] for item in self.items}), 32)
        self.assertEqual(set(L.LAYOUTS), FORMAL_LAYOUTS | SKELETON_LAYOUTS | {item['key'] for item in approved})
        self.assertTrue(all(item['key'] not in L.LAYOUTS for item in candidates))
        old = {key: L.LAYOUTS[key] for key in sorted(FORMAL_LAYOUTS)}
        digest = hashlib.sha256(json.dumps(old, ensure_ascii=False, sort_keys=True,
                                           separators=(',', ':')).encode()).hexdigest()
        self.assertEqual(digest, 'bfdae1161b5fdc96bef0accca74dc41e77adb9ac0fd5127058a4c2a0ad531e10')
        from myppt.pipeline import parse_args
        for item in approved:
            with self.subTest(layout=item['id']):
                self.assertEqual(L.resolve_layout(item['id']), item['key'])
                self.assertEqual(L.resolve_layout(item['id'].lower()), item['key'])
                self.assertEqual(parse_args(['inputs/p01.md', '--layout', item['id']])['layout'], item['key'])
                self.assertEqual(parse_args(['--layout=' + item['id'].lower()])['layout'], item['key'])
                self.assertEqual(L.LAYOUTS[item['key']][1], item['rows'])
                self.assertEqual(L.LAYOUT_ROW_WEIGHTS[item['key']], item['row_weights'])
                normal, _ = L.compose(bare_body(item['key']), item['key'])
                alias, chosen = L.compose(bare_body(item['key']).replace(
                    'data-layout="' + item['key'] + '"', 'data-layout="' + item['id'] + '"'), item['id'])
                self.assertEqual(chosen, item['key'])
                self.assertEqual(alias, normal)
                self.assertIn(item['key'], L.layout_contract(item['id']))
        with self.assertRaises(ValueError):
            parse_args(['--layout', 'L44'])
        # 不同结构和行权重的组合应覆盖多种实际版式，而非只换文案。
        shapes = {(tuple(tuple((len(cell), width) for cell, width in row) for row in item['rows']),
                   item['row_weights']) for item in candidates}
        self.assertGreaterEqual(len(shapes), 18)
        self.assertEqual(set(L.MAIN_COMPONENTS), {
            'layer-cutaway', 'exchange-brief', 'scope-atlas', 'dependency-review',
        })
        self.assertEqual(L.MAIN_COMPONENTS['dependency-review'][1], 'ppt-dependency-map')
        with self.assertRaises(ValueError):
            L.compose(bare_body('dependency-review'), 'dependency-review')
        with self.assertRaises(ValueError):
            L.compose(bare_body('briefing'), 'briefing')

    def test_legacy_composition_matches_pre_expansion(self):
        outputs = {}
        for key in sorted(FORMAL_LAYOUTS):
            mandatory = {}
            if key in L.MAIN_COMPONENTS:
                name, root, _ = L.MAIN_COMPONENTS[key]
                mandatory[name] = root
            if key == 'briefing':
                mandatory['metrics'] = 'ppt-numwall ppt-numwall--strip'
            names = L.slot_names(L.LAYOUTS[key][1])
            slots = ''.join(f'<div data-slot="{name}"><div class="{mandatory.get(name, "test-slot")}">'
                            f'<p>{name}</p></div></div>' for name in names)
            body = (f'<body><div id="slideContent"><div class="row-main" data-layout="{key}">'
                    f'{slots}</div></div></body>')
            outputs[key], _ = L.compose(body, key)
        digest = hashlib.sha256(json.dumps(outputs, ensure_ascii=False, sort_keys=True,
                                           separators=(',', ':')).encode()).hexdigest()
        self.assertEqual(digest, '62078d5322ed0ad544960a2fee61a8b160b2e18bc0fe216e2f9726e3a54e288e')

    def test_row_weights_are_opt_in_and_cannot_override_compact(self):
        original = bare_body('quadrants')
        plain, _ = L.compose(original, 'quadrants')
        weighted, _ = L.compose(original, 'quadrants', row_weights=(1, 3))
        plain_rows = BeautifulSoup(plain, 'html.parser').select('.row-main > .row')
        rows = BeautifulSoup(weighted, 'html.parser').select('.row-main > .row')
        self.assertEqual(len(rows), 2)
        self.assertEqual(plain_rows[0]['style'], plain_rows[1]['style'])
        self.assertIn('flex: 1;', rows[0]['style'])
        self.assertIn('flex: 3;', rows[1]['style'])
        compact, _ = L.compose(bare_body('evidence'), 'evidence')
        compact_rows = BeautifulSoup(compact, 'html.parser').select('.row-main > .row')
        self.assertEqual(compact_rows[1]['style'], 'flex: 0 0 auto;')
        with self.assertRaises(ValueError):
            L.compose(bare_body('evidence'), 'evidence', row_weights=(1, 2))
        for weights in [(1,), (0, 2), (-1, 2), (float('nan'), 2), (float('inf'), 2),
                        ('bad', 2), (True, 2), '12']:
            with self.subTest(weights=weights), self.assertRaises(ValueError):
                L.compose(original, 'quadrants', row_weights=weights)

    def test_contract_rejects_invalid_keys_rows_and_weights_without_mutating_formal(self):
        path = Path('test.yaml')
        original = copy.deepcopy(self.items[0])
        for bad_rows in [None, [], 'bad', [[]], [[['bad name', 1]]], [[[None, 1]]],
                         [[['ok', 0]]], [[['ok', float('nan')]]], [[['ok', 'bad']]]]:
            with self.subTest(rows=bad_rows), self.assertRaises(contracts.ContractError):
                contracts._rows(path, bad_rows)
        for weights in [[1], [1, 0, 1], [1, float('inf'), 1], [1, True, 1], '123']:
            bad = dict(original, row_weights=weights)
            with self.subTest(weights=weights), self.assertRaises(contracts.ContractError):
                contracts._check_layout(path, bad)
        duplicate = copy.deepcopy(original)
        duplicate['rows'] = ((('answer', 1), ('answer', 1)),)
        with self.assertRaises(contracts.ContractError):
            contracts._check_layout(path, duplicate)
        collision = dict(original, key='focus')
        with self.assertRaises(contracts.ContractError):
            contracts._check_layout(path, collision)
        snapshot = copy.deepcopy(L.LAYOUTS)
        with self.assertRaises(ValueError):
            render.render_layout(collision)
        self.assertEqual(L.LAYOUTS, snapshot)
        broken = copy.deepcopy(original)
        broken['sample']['slots']['main'][0]['fixture']['ref'] = 'NOT_A_COMPONENT'
        with self.assertRaises(ValueError):
            render.render_layout(broken)
        self.assertEqual(L.LAYOUTS, snapshot)
        compact_snapshot = copy.deepcopy(L.COMPACT_ROWS)
        broken_candidate = copy.deepcopy(self.items[12])
        broken_candidate['sample']['slots']['flow'][0]['fixture']['ref'] = 'NOT_A_COMPONENT'
        with self.assertRaises(ValueError):
            render.render_layout(broken_candidate)
        self.assertEqual(L.LAYOUTS, snapshot)
        self.assertEqual(L.COMPACT_ROWS, compact_snapshot)
        candidate = copy.deepcopy(self.items[12])
        for update in ({'key': original['key']}, {'id': original['id']},
                       {'formal_code': candidate['key']}, {'status': 'formal'}, {'status': 'unknown'}):
            with self.subTest(update=update), self.assertRaises(contracts.ContractError):
                contracts._check_layout(path, dict(candidate, **update))
        for update in ({'formal_code': 'focus'}, {'row_weights': [1, 1, 1]}, {'status': 'candidate'}):
            with self.subTest(update=update), self.assertRaises(contracts.ContractError):
                contracts._check_layout(path, dict(original, **update))

    def test_all_default_bodies_use_unchanged_components_and_validate(self):
        self.assertEqual(len(self.book), 73)
        self.assertEqual(set(self.book), set(validate.ACTIVE))
        for code, item in self.book.items():
            fragment = BeautifulSoup(item['html'], 'html.parser')
            self.assertFalse(fragment.select('script, [id]'), code)
        for item in self.items:
            with self.subTest(id=item['id']):
                defaults = slot_defaults(item)
                result = render.render_layout(item)
                self.assertFalse(result['report'].errors, result['report'].errors)
                self.assertFalse(result['report'].warns, result['report'].warns)
                chosen = [ref for ref in defaults.values() if not ref.startswith('$')]
                self.assertGreaterEqual(len(chosen), 2 if item['status'] == 'candidate' else 1)
                self.assertLessEqual(len(chosen), validate.MAX_TOTAL)
                self.assertLessEqual(len(set(chosen) & validate.STRUCT_LETTERS), 2)
                self.assertEqual(len(set(chosen)), len(chosen))
                self.assertEqual(render.used_components(result['body']), sorted(chosen))
                body = BeautifulSoup(result['body'], 'html.parser')
                for slot, ref in defaults.items():
                    expected = self.auxiliary[ref]['html'] if ref.startswith('$') else self.book[ref]['html']
                    actual = body.select_one(f'[data-slot="{slot}"]')
                    self.assertEqual(actual.decode_contents(), str(BeautifulSoup(expected, 'html.parser')))
        self.assertEqual(set(L.LAYOUTS), FORMAL_LAYOUTS | set(L.APPROVED_LAYOUT_IDS.values()))

    def test_approved_aliases_generate_through_pipeline_without_network(self):
        from myppt import pipeline

        class FakeModel:
            model, thinking, _session_usage = 'fixture', False, {}
            def __init__(self, html, key):
                self.html, self.key = html, key
            def chat(self, messages, max_tokens):
                assert self.key in messages[0]['content']
                return self.html

        for item in self.items[:12]:
            with self.subTest(id=item['id']):
                # 模拟模型输出未经组装的槽位，流水线负责装配、验证和规范化 key。
                doc = BeautifulSoup(render.render_layout(item)['body'], 'html.parser')
                main = doc.select_one('.row-main')
                slots = [node.extract() for node in main.select('[data-slot]')]
                main.clear()
                main['data-layout'] = item['id']
                for slot in slots:
                    main.append(slot)
                fake = FakeModel(str(doc.body) + '</html>', item['key'])
                body, report = pipeline.generate_page('示例素材。', fake, layout=item['id'], rounds=1, verbose=False)
                self.assertTrue(report['ok'], report)
                self.assertEqual(report['layout'], item['key'])
                self.assertFalse(validate.check(body).errors)
                self.assertEqual(BeautifulSoup(body, 'html.parser').select_one('.row-main')['data-layout'], item['key'])

    def test_formal_gallery_and_approved_sample_snapshots(self):
        from tools import layout_gallery
        approved = [item for item in self.items if item['status'] == 'formal']
        self.assertEqual(len(APPROVED_SAMPLES), len(approved))
        for saved, contract in zip(APPROVED_SAMPLES, approved):
            for key in ('id', 'key', 'name', 'family', 'use', 'regions'):
                self.assertEqual(saved[key], contract[key], (contract['id'], key))
            self.assertEqual(saved['topic'], contract['sample']['topic'])
            self.assertEqual(saved['title'], contract['sample']['title'])
            self.assertEqual(saved['refs'], slot_defaults(contract))
        # 正式选型册可在不安装 PyYAML 的基础环境构建；候选契约只用于此回归比对。
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            with patch.object(layout_gallery, 'DEST', dest), patch.object(layout_gallery, 'build_component_reuse'):
                layout_gallery.build()
            page = (dest / 'index.html').read_text(encoding='utf8')
            entries = json.loads(re.search(r'const layouts=(.*?);\n', page).group(1))
            self.assertEqual({entry['key'] for entry in entries}, set(L.LAYOUTS))
            for item in approved:
                doc = BeautifulSoup((dest / (item['key'] + '.html')).read_text(encoding='utf8'), 'html.parser')
                main = doc.select_one('[data-layout]')
                self.assertEqual(main['data-layout'], item['key'])
                self.assertEqual({el['data-slot'] for el in main.select('[data-slot]')},
                                 set(slot_defaults(item)))
                expected = sorted(ref for ref in slot_defaults(item).values() if not ref.startswith('$'))
                self.assertEqual(render.used_components(str(doc.body)), expected)
                self.assertFalse(validate.check(str(doc.body) + '</html>').errors)
                self.assertFalse(doc.select('link[rel=stylesheet]'))

    def test_sample_numeric_rules_and_raci_are_internally_consistent(self):
        def doc(code):
            return BeautifulSoup(self.book[code]['html'], 'html.parser')

        goal = doc('GO')
        self.assertIn('达成率', goal.select_one('.ppt-goal-attain__head').get_text())
        for row in goal.select('.ppt-goal-attain__item'):
            actual = Decimal(re.search(r'--w:\s*([\d.]+)%', row.select_one('i')['style']).group(1))
            target = Decimal(re.search(r'--t:\s*([\d.]+)%', row.select_one('em')['style']).group(1))
            ratio = Decimal(row.select_one('.ppt-goal-attain__v').get_text(strip=True).rstrip('%'))
            detail = row.select_one('.ppt-goal-attain__m').get_text(strip=True)
            parsed = re.fullmatch(r'([\d.]+)%\s*/\s*([\d.]+)%\s*·\s*差([\d.]+)pt', detail)
            self.assertIsNotNone(parsed, detail)
            self.assertEqual((Decimal(parsed[1]), Decimal(parsed[2])), (actual, target))
            self.assertEqual(Decimal(parsed[3]), target - actual)
            self.assertEqual(ratio, (actual / target * 100).quantize(Decimal('1')))

        split = doc('GS')
        amount = lambda text: int(re.search(r'([\d,]+)\s*件', text).group(1).replace(',', ''))
        total = amount(split.select_one('.ppt-goal-split__root').get_text())
        self.assertEqual(total, sum(amount(el.get_text()) for el in split.select('.ppt-goal-split__v')))
        for row in split.select('.ppt-goal-split__item'):
            self.assertIn('实际', row.select_one('.ppt-goal-split__d').get_text())
            self.assertLessEqual(amount(row.select_one('.ppt-goal-split__d').get_text()),
                                 amount(row.select_one('.ppt-goal-split__v').get_text()))

        matrix = doc('RM')
        roles = [el.get_text(strip=True) for el in matrix.select('.ppt-raci-matrix__col')]
        chain = doc('OC').select('.ppt-owner-chain__step')
        rows = matrix.select('.ppt-raci-matrix__row:not(.ppt-raci-matrix__row--head)')
        self.assertEqual(len(rows), len(chain))
        for row, step in zip(rows, chain):
            cells = [cell.get_text(strip=True) for cell in row.select('.ppt-raci-matrix__cell')]
            self.assertEqual(cells.count('A'), 1)
            self.assertEqual(cells.count('R'), 1)
            self.assertEqual(roles[cells.index('R')], step.select_one('.ppt-owner-chain__role').get_text(strip=True))
            self.assertEqual(row.select_one('.ppt-raci-matrix__name').get_text(strip=True), step.find('b').get_text(strip=True))

        for row in doc('PM').select('.ppt-priority-matrix__row:not(.ppt-priority-matrix__row--head)'):
            cover, impact, effort, priority = [cell.get_text(strip=True)
                                               for cell in row.select('.ppt-priority-matrix__cell')]
            if priority == 'P0':
                self.assertEqual((cover, impact), ('高', '高'))
                self.assertNotEqual(effort, '高')
            if cover == impact == '高' and effort != '高':
                self.assertEqual(priority, 'P0')
            if effort == '高':
                self.assertNotEqual(priority, 'P0')

        for row in doc('DN').select('.ppt-delta-note__row'):
            left, right = [Decimal(item.find('b').get_text(strip=True).rstrip('%'))
                           for item in row.select('.ppt-delta-note__item')]
            gap = row.select_one('.ppt-delta-note__gap b').get_text(strip=True).replace('−', '-').rstrip('pt')
            self.assertEqual(right - left, Decimal(gap))

        for row in doc('RD').select('.ppt-range-dist__item'):
            points = [Decimal(re.search(r'--x:([\d.]+)', el['style']).group(1))
                      for el in row.select('.ppt-range-dist__pt')]
            median = Decimal(re.search(r'--x:([\d.]+)', row.select_one('.ppt-range-dist__med')['style']).group(1))
            style = row.select_one('.ppt-range-dist__box')['style']
            lower = Decimal(re.search(r'--l:([\d.]+)', style).group(1))
            upper = lower + Decimal(re.search(r'--w:([\d.]+)', style).group(1))
            note = row.select_one('.ppt-range-dist__m').get_text(strip=True)
            minimum, maximum, sample = re.fullmatch(r'([\d.]+)–([\d.]+)%\s*·\s*样本\s*(\d+)', note).groups()
            self.assertEqual(points, [Decimal(minimum), Decimal(maximum)])
            self.assertTrue(points[0] <= lower <= median <= upper <= points[1])
            self.assertEqual(median, Decimal(row.select_one('.ppt-range-dist__v').get_text(strip=True).rstrip('%')))
            self.assertGreater(int(sample), 0)

        channel = doc('CH')
        columns = [col.get_text(strip=True) for col in channel.select('.ppt-channel-partner__col')]
        expected_stage = {'产品浏览': '获客', '线上签约': '签约', '电子签约': '签约',
                          '账单提醒': '服务', '账户查询': '服务', '客户回访': '留存'}
        for row in channel.select('.ppt-channel-partner__row:not(.ppt-channel-partner__row--head)'):
            for stage, cell in zip(columns, row.select('.ppt-channel-partner__stage')):
                value = cell.get_text(strip=True)
                if 'ppt-channel-partner__stage--on' in cell['class']:
                    self.assertEqual(expected_stage[value], stage)
                else:
                    self.assertEqual(value, '—')
        self.assertIn('示意', doc('LC').select_one('.ppt-lifecycle-card__foot').get_text())
        self.assertEqual([node.get_text(strip=True) for node in doc('DF').select('.ppt-data-flow__item > b')],
                         ['客户经营', '营销分析', '效果评估', '权限审计'])
        catalog = BeautifulSoup((ROOT / 'examples/component-catalog.html').read_text(encoding='utf8'), 'html.parser')
        for code in ('GO', 'GS', 'RM', 'PM', 'DN', 'RD', 'CH', 'DF', 'LC'):
            root = validate.COMPONENT_MAP[code][0]
            self.assertEqual(str(catalog.select_one(f'#{code} .{root}')), str(doc(code).select_one('.' + root)))
        archived = next(item for item in contracts.load('components') if item['id'] == 'C411')
        self.assertEqual(str(BeautifulSoup(archived['demo']['html'], 'html.parser').select_one('.ppt-delta-note')),
                         str(doc('DN').select_one('.ppt-delta-note')))

    def test_manifest_and_page_match_current_sources(self):
        manifest, payload = self.manifest, self.payload
        self.assertEqual(manifest['source_fingerprint'], source_fingerprint(), '请先重新生成实验室')
        self.assertEqual(payload['summary']['source_fingerprint'], manifest['source_fingerprint'])
        self.assertEqual(manifest['viewport'], [1280, 720])
        self.assertTrue(manifest['environment']['browser'].startswith('Chromium '))
        self.assertEqual(payload['summary']['environment'], manifest['environment'])
        self.assertEqual(manifest['layouts'], 32)
        self.assertEqual(manifest['approved_layouts'], 12)
        self.assertEqual(manifest['candidate_layouts'], 20)
        self.assertEqual(manifest['formal_components'], 73)
        self.assertEqual(payload['summary']['candidate_layouts'], 20)
        self.assertEqual(payload['rules']['maxTypes'], validate.MAX_TOTAL)
        self.assertEqual(payload['rules']['maxStructure'], 2)
        self.assertEqual(set(payload['rules']['structural']), validate.STRUCT_LETTERS & set(self.book))
        self.assertEqual(set(manifest['covered_components']), set(self.book))
        self.assertEqual(manifest['unplaced_components'], [])
        self.assertEqual([item['id'] for item in payload['layouts']], [item['id'] for item in self.items])
        all_refs = set(self.book) | set(self.auxiliary)
        slot_count = 0
        passed = 0
        for contract, page_item in zip(self.items, payload['layouts']):
            matrix = manifest['slots'][contract['id']]
            self.assertEqual(page_item['status'], contract['status'])
            self.assertEqual(page_item['formalCode'], contract.get('formal_code'))
            defaults = slot_defaults(contract)
            self.assertEqual(set(matrix), set(defaults))
            self.assertEqual({s['name'] for s in page_item['slots']}, set(defaults))
            self.assertTrue(any(sum(ref in self.book for ref in slot['allowed']) >= 2
                                for slot in matrix.values()), contract['id'])
            for slot in page_item['slots']:
                slot_count += 1
                saved = matrix[slot['name']]
                self.assertEqual(slot['allowed'], saved['allowed'])
                self.assertEqual(slot['size'], saved['size'])
                self.assertEqual(slot['default'], defaults[slot['name']])
                self.assertIn(slot['default'], slot['allowed'])
                self.assertGreaterEqual(len(slot['allowed']), 2)
                self.assertEqual(len(set(slot['allowed'])), len(slot['allowed']))
                self.assertTrue(set(slot['allowed']) <= all_refs)
                self.assertEqual(len(slot['allowed']) + saved['excluded'], len(all_refs))
                passed += len(slot['allowed'])
            image = page_item['image']
            self.assertTrue(image.startswith('data:image/png;base64,'))
            self.assertEqual(base64.b64decode(image.split(',', 1)[1])[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(manifest['tested_single_slots'], slot_count * len(all_refs))
        self.assertEqual(manifest['passed_single_slots'], passed)
        # 一字换行、贴边数量和绝对定位标签碰撞，不应被当作本次窄槽适配。
        for code in ('AS', 'AG', 'SF', 'BF'):
            self.assertNotIn(code, manifest['slots']['L40']['first']['allowed'])
        for code in ('BB', 'AX', 'AS', 'DC'):
            self.assertIn(code, manifest['slots']['L33']['main']['allowed'])
        # 槽位过短时矩阵格子可能仍有高度，但行文字会互相挤压。
        self.assertNotIn('RH', manifest['slots']['L39']['proof2']['allowed'])
        self.assertNotIn('SM', manifest['slots']['L36']['risk']['allowed'])
        self.assertIn('RH', manifest['slots']['L36']['risk']['allowed'])
        self.assertIn('SM', manifest['slots']['L35']['main2']['allowed'])


class LayoutBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        launch = {'headless': True, 'args': ARGS}
        if os.environ.get('MYPPT_CHROMIUM'):
            launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
        cls.browser = cls.playwright.chromium.launch(**launch)
        cls.book = formal_components()
        cls.items = contracts.load('layouts')

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context(viewport={'width': 1280, 'height': 900})
        self.page = self.context.new_page()
        self.errors = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))

    def tearDown(self):
        self.context.close()
        self.assertFalse(self.errors, self.errors)

    def assert_render_ok(self, frame, codes=()):
        result = summarize(frame.evaluate(PROBE), [])
        issues = result['issues'] + frame.evaluate(SAMPLE_FIT)
        for code in codes:
            issues += extra_geometry(frame, code)
        self.assertFalse(issues, issues)

    def test_probe_distinguishes_decorations_overflow_and_clipping(self):
        self.page.set_content('''<!doctype html><style>
          #slideContainer{width:1280px;height:720px}#slideContent{width:1100px;height:600px;padding:30px}
          .label{position:relative;width:80px;height:30px;font:16px Arial;white-space:nowrap}
          .label:after{content:"";position:absolute;left:100%;top:0;width:90px;height:3px;background:red}
        </style><div id="slideContainer"><div id="slideContent"><div class="label">OK</div></div></div>''')
        dimensions = self.page.locator('.label').evaluate('(el)=>[el.scrollWidth,el.clientWidth]')
        self.assertGreater(dimensions[0], dimensions[1], '伪元素应造成 scrollWidth 变化')
        result = self.page.evaluate(PROBE)
        self.assertFalse(result['text'], result['text'])
        self.assertFalse(summarize(result, [])['issues'])
        self.page.locator('.label').evaluate("el => el.textContent='This is a truly overflowing line of text'")
        result = self.page.evaluate(PROBE)
        self.assertTrue(result['text'], '真实文字溢出必须被发现')
        self.page.locator('.label').evaluate("el => el.style.overflow='hidden'")
        result = self.page.evaluate(PROBE)
        self.assertTrue(result['clipped'], '被裁切的真实文字必须被发现')

    def test_all_defaults_and_known_narrow_collisions(self):
        for item in self.items:
            with self.subTest(layout=item['id']):
                rendered = render.render_layout(item)
                self.page.set_viewport_size({'width': 1280, 'height': 720})
                self.page.set_content(rendered['page'], wait_until='load')
                self.page.evaluate('() => document.fonts.ready')
                formal = [ref for ref in slot_defaults(item).values() if not ref.startswith('$')]
                self.assert_render_ok(self.page, formal)
        item = next(item for item in self.items if item['id'] == 'L40')
        page = render.render_layout(item)['page']
        for code, expected in [('AS', '逐字换行'), ('AG', '色段数值过窄'),
                               ('SF', '状态卡重叠'), ('BF', '过于接近')]:
            with self.subTest(narrow=code):
                self.page.set_content(page, wait_until='load')
                self.page.locator('[data-slot="first"]').evaluate(
                    '(el,html) => el.innerHTML=html', self.book[code]['html'])
                self.assertTrue(any(expected in issue for issue in self.page.evaluate(SAMPLE_FIT)))
        for cid, slot, code in [('L39', 'proof2', 'RH'), ('L36', 'risk', 'SM')]:
            with self.subTest(layout=cid, matrix=code):
                item = next(item for item in self.items if item['id'] == cid)
                self.page.set_content(render.render_layout(item)['page'], wait_until='load')
                self.page.locator(f'[data-slot="{slot}"]').evaluate(
                    '(el,html) => el.innerHTML=html', self.book[code]['html'])
                self.assertTrue(any('矩阵行文字顶出格子' in issue
                                    for issue in self.page.evaluate(SAMPLE_FIT)))

    def test_formal_gallery_previews_are_renderable(self):
        from tools import layout_gallery
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            with patch.object(layout_gallery, 'DEST', dest), patch.object(layout_gallery, 'build_component_reuse'):
                layout_gallery.build()
            self.page.set_viewport_size({'width': 1280, 'height': 720})
            for item in self.items[:12]:
                with self.subTest(layout=item['id']):
                    self.page.goto((dest / (item['key'] + '.html')).as_uri(), wait_until='load')
                    self.page.evaluate('() => document.fonts.ready')
                    codes = [ref for ref in slot_defaults(item).values() if not ref.startswith('$')]
                    self.assert_render_ok(self.page, codes)

    def test_support_density_and_compact_bands(self):
        # 这些是用于展示的占位内容，不以填满每个像素为目标；较高的支持区
        # 至少应有多条可辨信息，不能退回到一个孤零零的短句。
        cases = {
            'L32': {'basis': 4},
            'L33': {'context': 3, 'criteria': 3},
            'L35': {'note1': 4, 'note2': 4},
            'L36': {'detail': 3, 'risk': 3},
            'L37': {'left1': 3, 'left2': 3, 'right1': 3, 'right2': 3},
            'L38': {'aside': 4},
            'L40': {'third': 4},
            'L41': {'third': 3},
            'L44': {'guide': 3},
            'L47': {'guide': 3},
            'L50': {'guide': 3, 'check': 4},
            'L53': {'guide': 3},
            'L57': {'guide': 3},
            'L59': {'guide': 3},
            'L62': {'guide': 3},
        }
        for item in self.items:
            if item['id'] not in cases and item['id'] != 'L42':
                continue
            self.page.set_viewport_size({'width': 1280, 'height': 720})
            self.page.set_content(render.render_layout(item)['page'], wait_until='load')
            for slot, minimum in cases.get(item['id'], {}).items():
                with self.subTest(layout=item['id'], slot=slot):
                    metrics = self.page.locator(f'[data-slot="{slot}"]').evaluate('''el => {
                      const rows = [...el.querySelectorAll(
                        ':scope > .ppt-numlist > .ppt-numlist__item, '
                        + ':scope > .ppt-numlist > .ppt-numlist__body, '
                        + ':scope > .ppt-facts > .ppt-facts__row')];
                      const bounds = rows.map(row => row.getBoundingClientRect());
                      const height = el.getBoundingClientRect().height;
                      return {count: rows.length, span: bounds.length ?
                        (Math.max(...bounds.map(r => r.bottom)) - Math.min(...bounds.map(r => r.top))) / height : 0};
                    }''')
                    self.assertGreaterEqual(metrics['count'], minimum)
                    self.assertGreater(metrics['span'], .6, metrics)
            if item['id'] == 'L42':
                texts = [self.page.locator(f'[data-slot="{name}"]').inner_text()
                         for name in ('pre1', 'pre2', 'post1', 'post2', 'post3')]
                self.assertEqual(len(set(texts)), 5, '前提和后续不能全部重复同一句')
                sizes = self.page.locator('[data-slot]').evaluate_all(
                    'els => Object.fromEntries(els.map(el => [el.dataset.slot, el.getBoundingClientRect().height]))')
                self.assertGreater(sizes['main'], sizes['pre1'] * 3)
                self.assertGreater(sizes['main'], sizes['post1'] * 3)
        self.assertIn('非真实引文', primitives()['$quote']['html'])

    def test_dense_layouts_remain_replaceable(self):
        self.page.goto(OUTPUT.resolve().as_uri())
        self.page.get_by_role('button', name='已入库', exact=True).click()
        self.page.locator('article[data-id="L37"] button.card-open').click()
        self.assertEqual(self.page.locator('#slot-main').input_value(), 'PM')
        self.page.locator('#slot-main').select_option('BF')
        self.page.locator('#slot-left1').select_option('A')
        frame = preview_frame(self.page, '.ppt-balance-loop')
        frame.locator('.ppt-metric-ring').wait_for()
        self.assertEqual(body_comments(frame), ['components: A=yes BF=yes'])
        self.assert_render_ok(frame, ('BF',))

        self.page.locator('article[data-id="L42"] button.card-open').click()
        self.assertEqual(self.page.locator('#slot-main').input_value(), 'DF')
        self.page.locator('#slot-main').select_option('GO')
        frame = preview_frame(self.page, '.ppt-goal-attain')
        self.assertEqual(body_comments(frame), ['components: GO=yes'])
        self.assertEqual(frame.locator('[data-slot]').count(), 6)
        self.assert_render_ok(frame)

    def test_interactive_swaps_export_and_selection(self):
        self.page.goto(OUTPUT.resolve().as_uri())
        self.page.evaluate('localStorage.clear()')
        self.page.reload()
        self.assertEqual(self.page.locator('.layout-card').count(), 20)
        self.assertEqual(self.page.locator('#candidateCount').inner_text(), '20')
        self.assertEqual(self.page.locator('#layoutCount').inner_text(), '32')
        self.assertEqual(self.page.locator('#componentCount').inner_text(), '73')
        self.assertEqual(self.page.locator('#activeId').inner_text(), 'L44')
        self.assertIn('新候选', self.page.locator('#activeStatus').inner_text())
        self.assertEqual(self.page.locator('article[data-id="L44"] .card-status').inner_text(), '待评')
        self.page.get_by_role('button', name='全部', exact=True).click()
        self.assertEqual(self.page.locator('.layout-card').count(), 32)
        self.page.get_by_role('button', name='已入库', exact=True).click()
        self.assertEqual(self.page.locator('.layout-card').count(), 12)
        self.assertEqual(self.page.locator('article[data-id="L32"] .card-status').inner_text(), '已入库')
        self.page.locator('article[data-id="L32"] button.card-open').click()
        self.assertIn('已入库', self.page.locator('#activeStatus').inner_text())
        self.assertEqual(self.page.locator('#slot-main').input_value(), 'BF')
        self.page.locator('#slot-main').select_option('IP')
        self.page.locator('#slot-basis').select_option('A')
        frame = preview_frame(self.page, '.ppt-impact-paths')
        frame.locator('.ppt-metric-ring').wait_for()
        self.assertEqual(body_comments(frame), ['components: A=yes IP=yes'])
        self.assertEqual(self.page.locator('#currentRefs').inner_text(), '当前组件：IP / A')
        self.assertTrue(self.page.locator('#slot-main option[value="A"]').is_disabled())
        self.assertFalse(self.page.locator('#slot-basis option[value="A"]').is_disabled())
        self.assert_render_ok(frame, ('IP',))
        self.page.locator('#wireMode').click()
        wire = preview_frame(self.page, 'html.wire .ppt-impact-paths')
        self.assertTrue(wire.locator('html').evaluate("el => el.classList.contains('wire')"))
        self.page.locator('#enlarge').click()
        self.assertTrue(self.page.locator('#viewer').evaluate('el => el.open'))
        self.page.frame_locator('#largeFrame').locator('html.wire .ppt-impact-paths').wait_for()
        self.page.locator('#closeViewer').click()
        self.assertFalse(self.page.locator('#viewer').evaluate('el => el.open'))
        self.page.locator('#contentMode').click()
        self.page.locator('#source summary').click()
        self.page.wait_for_function("document.querySelector('#htmlOutput').value.length>1000")
        export = self.page.locator('#htmlOutput').input_value()
        soup = BeautifulSoup(export, 'html.parser')
        self.assertFalse(soup.select('script, link[rel="stylesheet"]'))
        self.assertEqual(render.used_components(str(soup.body)), ['A', 'IP'])
        self.assertFalse(validate.check(str(soup.body) + '</html>').errors)
        export_page = self.context.new_page()
        export_page.set_viewport_size({'width': 1280, 'height': 720})
        export_page.set_content(export, wait_until='load')
        self.assert_render_ok(export_page, ('IP',))
        export_page.close()

        self.page.locator('article[data-id="L33"] input').check()
        self.assertEqual(self.page.locator('#picked').input_value(), 'L33')
        self.page.reload()
        self.assertEqual(self.page.locator('#picked').input_value(), 'L33')
        self.page.get_by_role('button', name='仅看已选').click()
        self.assertEqual(self.page.locator('.layout-card').count(), 1)
        self.page.locator('article[data-id="L33"] button.card-open').click()
        self.assertEqual(self.page.locator('#activeId').inner_text(), 'L33')
        self.page.locator('#slot-main').select_option('AS')
        self.page.locator('#slot-context').select_option('DC')
        frame = preview_frame(self.page, '.ppt-dependency-map')
        frame.locator('.ppt-decision-tree').wait_for()
        self.assertEqual(body_comments(frame), ['components: AS=yes DC=yes'])
        self.assert_render_ok(frame)
        self.assertTrue(self.page.locator('#slot-main option[value="DC"]').is_disabled())
        self.assertTrue(self.page.locator('#slot-criteria option[value="A"]').is_disabled())
        self.page.locator('#search').fill('并行依赖')
        self.assertEqual(self.page.locator('#slot-main').input_value(), 'AS')
        self.page.locator('#search').fill('')
        self.page.locator('#reset').click()
        self.assertEqual(self.page.locator('#slot-main').input_value(), 'BE')
        self.assertEqual(self.page.locator('#slot-context').input_value(), '$scope3')
        self.assertTrue(self.page.locator('#slot-main option[value="$note"]').is_disabled())
        self.page.locator('#clearPicked').click()
        self.assertEqual(self.page.locator('#picked').input_value(), '')
        self.assertEqual(self.page.locator('.layout-card').count(), 0)

    def test_each_new_candidate_opens_with_full_default_combination(self):
        self.page.goto(OUTPUT.resolve().as_uri())
        self.assertEqual(self.page.locator('.layout-card').count(), 20)
        for item in self.items[12:]:
            with self.subTest(layout=item['id']):
                self.page.locator(f'article[data-id="{item["id"]}"] button.card-open').evaluate('el => el.click()')
                self.assertEqual(self.page.locator('#activeId').inner_text(), item['id'])
                self.assertIn('待评', self.page.locator('#activeStatus').inner_text())
                for name, ref in slot_defaults(item).items():
                    self.assertEqual(self.page.locator(f'#slot-{name}').input_value(), ref)
                frame = preview_frame(self.page, f'[data-layout="{item["key"]}"]')
                chosen = [ref for ref in slot_defaults(item).values() if not ref.startswith('$')]
                self.assertGreaterEqual(len(chosen), 2)
                self.assertEqual(body_comments(frame), ['components: ' + ' '.join(ref + '=yes' for ref in sorted(chosen))])

    def test_new_candidates_swap_three_component_cap_and_export(self):
        self.page.goto(OUTPUT.resolve().as_uri())
        self.page.locator('article[data-id="L50"] button.card-open').click()
        self.assertEqual(self.page.locator('#slot-process').input_value(), 'PL')
        self.assertEqual(self.page.locator('#slot-flow').input_value(), 'DF')
        # 两种主结构已经占满：第三个主结构禁用，但 DN 表达组件可作为第三类。
        self.assertTrue(self.page.locator('#slot-guide option[value="A"]').is_disabled())
        self.assertFalse(self.page.locator('#slot-guide option[value="DN"]').is_disabled())
        self.page.locator('#slot-guide').select_option('DN')
        preview_frame(self.page, '.ppt-delta-note')
        self.assertTrue(self.page.locator('#slot-check option[value="A"]').is_disabled())
        self.assertTrue(self.page.locator('#slot-check option[value="DN"]').is_disabled())
        # 替换掉一个主结构后，另一槽的主结构选项恢复；整体仍是三种。
        self.page.locator('#slot-process').select_option('$note')
        self.assertFalse(self.page.locator('#slot-check option[value="A"]').is_disabled())
        self.page.locator('#slot-check').select_option('A')
        frame = preview_frame(self.page, '.ppt-metric-ring')
        frame.locator('.ppt-data-flow').wait_for()
        frame.locator('.ppt-delta-note').wait_for()
        self.assertEqual(body_comments(frame), ['components: A=yes DF=yes DN=yes'])
        self.assert_render_ok(frame)
        self.page.locator('#source summary').click()
        self.page.wait_for_function("document.querySelector('#htmlOutput').value.length>1000")
        exported = BeautifulSoup(self.page.locator('#htmlOutput').input_value(), 'html.parser')
        self.assertEqual(render.used_components(str(exported.body)), ['A', 'DF', 'DN'])
        self.assertFalse(validate.check(str(exported.body) + '</html>').errors)
        self.assertFalse(exported.select('script, link[rel=stylesheet]'))
        self.page.locator('#reset').click()
        self.assertEqual(self.page.locator('#slot-process').input_value(), 'PL')
        self.assertEqual(self.page.locator('#slot-guide').input_value(), '$data_read')

    def test_htmlpreview_style_script_replay(self):
        # HTMLPreview adds a base element, makes inline scripts inert during document.write,
        # then appends them again. Reproduce that locally without a network dependency.
        self.page.goto('about:blank')
        self.page.evaluate(r'''html => {
          html = html.replace(/<head([^>]*)>/i, '<head$1><base href="https://example.invalid/layout.html">')
            .replace(/<script(\s*src=["'][^"']*["'])?(\s*type=["'](text|application)\/javascript["'])?/gi,
                     '<script type="text/htmlpreview"$1');
          document.open(); document.write(html); document.close();
          for (const node of document.querySelectorAll('script[type="text/htmlpreview"]')) {
            const script=document.createElement('script'); script.innerHTML=node.innerHTML;
            document.body.appendChild(script);
          }
        }''', OUTPUT.read_text(encoding='utf-8'))
        self.assertEqual(self.page.locator('.layout-card').count(), 20)
        self.page.locator('#slot-flow').select_option('DN')
        preview_frame(self.page, '.ppt-delta-note')
        self.assertEqual(self.page.locator('#currentRefs').inner_text(), '当前组件：DN / IL')

    def test_mobile_and_sandboxed_fallback(self):
        self.page.set_viewport_size({'width': 320, 'height': 800})
        self.page.goto(OUTPUT.resolve().as_uri())
        self.assertEqual(self.page.evaluate('document.documentElement.scrollWidth'), 320)
        self.page.locator('#enlarge').click()
        self.assertTrue(self.page.locator('#viewer').evaluate('el => el.open'))
        self.page.locator('#closeViewer').click()

        self.page.set_content('<iframe id="restricted" sandbox="allow-scripts"></iframe>')
        self.page.locator('#restricted').evaluate('(el,html) => el.srcdoc=html', OUTPUT.read_text(encoding='utf-8'))
        lab = self.page.locator('#restricted').element_handle().content_frame()
        lab.locator('.layout-card').first.wait_for()
        self.assertEqual(lab.locator('.layout-card').count(), 20)
        self.assertIn('无法保存', lab.locator('#storageStatus').inner_text())
        lab.locator('#slot-flow').select_option('DN')
        lab.frame_locator('#mainFrame iframe').locator('.ppt-delta-note').wait_for()
        lab.locator('article[data-id="L45"] input').check()
        self.assertEqual(lab.locator('#picked').input_value(), 'L45')
        lab.locator('#enlarge').click()
        self.assertTrue(lab.locator('#viewer').evaluate('el => el.open'))
        lab.locator('#closeViewer').click()
        lab.locator('#download').click()
        lab.wait_for_function("document.querySelector('#htmlOutput').value.length>1000")
        self.assertTrue(lab.locator('#source').evaluate('el => el.open'))
        self.assertIn('手动保存', lab.locator('#htmlStatus').inner_text())


if __name__ == '__main__':
    unittest.main(verbosity=2)
