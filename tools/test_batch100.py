# -*- coding: utf-8 -*-
"""100 个待评候选的契约、几何数据、静态评审页和交互回归。

    python -m tools.test_batch100
    MYPPT_CHROMIUM=/path/to/chromium python -m tools.test_batch100

静态检查不依赖 out/；浏览器交互需 Playwright 与 Chromium。无浏览器时会明确跳过。
完整的 200 张页面渲染检查由 python -m tools.build_batch100_review 执行。
"""
from __future__ import annotations

import base64
import json
import os
import re
import threading
import unittest
from collections import Counter
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from bs4 import BeautifulSoup

from tools import validate
from tools.batch100_designs import HISTORY_NEAR
from tools.batch100_specials import SPECIAL_TYPES
from tools.batch100_timelines import TIMELINES
from tools.build_batch100_review import DEST, FIRST, LAST, collect
from tools.candidates import contracts, render
from tools.candidates.render_check import ARGS
from tools.generate_batch100 import all_specs, make_contract, parse_scene, similar_shapes


class ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = collect()
        cls.by_id = {c['id']: c for c in cls.items}
        cls.page = BeautifulSoup(DEST.read_text(encoding='utf-8'), 'html.parser')
        cls.data = json.loads(cls.page.select_one('#review-data').string)
        cls.gallery = {x['id']: x for x in cls.data}

    def test_candidate_count_and_formal_status(self):
        self.assertEqual({c['id'] for c in self.items}, {f'C{i}' for i in range(FIRST, LAST + 1)})
        self.assertEqual(len({c['name'] for c in self.items}), 100)
        self.assertEqual(Counter(c['family'] for c in self.items).most_common(),
                         [(family, 10) for family in dict.fromkeys(c['family'] for c in self.items)])
        self.assertEqual(len(validate.COMPONENT_MAP), 70)
        self.assertTrue({c['root'] for c in self.items}.isdisjoint(validate.COMPONENT_PREFIXES))
        self.assertTrue({c['root'] for c in self.items}.isdisjoint(validate.css_classes()))
        all_items = {c['id']: c for c in contracts.load('components')}
        self.assertEqual(sum(c['status'] == 'candidate' for c in all_items.values()), 115)
        self.assertEqual({c['id']: c['formal_code'] for c in all_items.values() if c['status'] == 'formal'},
                         {'C411': 'DN', 'C430': 'SF', 'C443': 'AG'})
        for id_ in ('C444', 'C445', 'C446'):
            self.assertEqual(all_items[id_]['status'], 'candidate')
            self.assertNotIn('formal_code', all_items[id_])

    def test_generated_contracts_match_designs(self):
        specs = all_specs()
        similar = similar_shapes(specs)
        for offset, (family, spec) in enumerate(specs):
            number = FIRST + offset
            item = dict(self.by_id[f'C{number}'])
            item.pop('path')
            expected = make_contract(number, family, spec, similar.get(f'C{number}', ()))
            with self.subTest(number=number):
                self.assertEqual(item, expected)
                self.assertEqual(item['status'], 'candidate')
                self.assertEqual([c['layout'] for c in item['contexts']], ['focus', 'sidebar'])
                self.assertTrue(item['near'])
                self.assertNotIn(f'C{number}', item['similar_candidates'])
                for other in item['similar_candidates']:
                    self.assertIn(f'C{number}', self.by_id[other]['similar_candidates'])
        self.assertEqual(set(HISTORY_NEAR), {int(c['id'][1:]) for c in self.items if c['history_near']})
        self.assertIn('C448', self.by_id['C447']['similar_candidates'])
        self.assertIn('C474', self.by_id['C473']['similar_candidates'])
        self.assertIn('C478', self.by_id['C477']['similar_candidates'])
        # 这两项节点占位不同，但有向关系骨架同构，不能只按坐标比较。
        self.assertIn('C524', self.by_id['C518']['similar_candidates'])

    def test_all_200_structure_checks(self):
        for c in self.items:
            for page in render.render_component(c):
                with self.subTest(id=c['id'], layout=page['context']):
                    self.assertEqual(page['report'].errors, [])
                    self.assertEqual(page['report'].warns, [])
                    dom = BeautifulSoup(page['body'], 'html.parser')
                    self.assertIsNotNone(dom.select_one('.' + c['root']))
                    self.assertFalse(dom.select('svg'))
                    picture = dom.select_one('[role="img"]')
                    self.assertIsNotNone(picture)
                    self.assertGreater(len(picture.get('aria-label', '')), 10)
        self.assertGreaterEqual(len(SPECIAL_TYPES), 18)
        self.assertEqual(set(TIMELINES), set(range(477, 487)))

    def test_logic_evidence_and_feedback_are_not_just_names(self):
        def inner(id_):
            return BeautifulSoup(self.by_id[id_]['demo']['html'], 'html.parser')
        self.assertIn('AND', inner('C447').get_text())
        self.assertIn('OR', inner('C448').get_text())
        self.assertIn('资料', inner('C447').select_one('[role="img"]')['aria-label'])
        self.assertIn('证据缺口', inner('C462').get_text())
        self.assertIn('面积不代表人数比例', inner('C464').get_text())
        self.assertIn('R', inner('C473').select_one('.ppt-c473__loop-core').get_text())
        self.assertIn('B', inner('C474').select_one('.ppt-c474__loop-core').get_text())
        self.assertIsNotNone(inner('C474').select_one('.ppt-c474__loop-edge--inhibit'))
        nest = inner('C492').select_one('.ppt-c492__nest')
        self.assertEqual(len(nest.select('.ppt-c492__nest-child')), 2)
        self.assertTrue(all(child.select_one('.ppt-c492__nest-action')
                            for child in nest.select('.ppt-c492__nest-child')))
        self.assertIn('AB-**-**', inner('C535').get_text())

    def test_scene_arrows_do_not_invent_causation_or_conditions(self):
        specs = {447 + i: spec for i, (_family, spec) in enumerate(all_specs())}
        def links(number):
            points, edges = parse_scene(specs[number][3], specs[number][4])
            return {(points[a]['name'], points[b]['name'], kind) for a, b, kind in edges}
        self.assertIn(('原因甲', '积压现象', 'conditional'), links(471))
        self.assertIn(('原因乙', '积压现象', 'conditional'), links(471))
        self.assertFalse(any(a == '积压现象' and b.startswith('原因') for a, b, _ in links(471)))
        self.assertFalse(any(a == '原因甲' and b == '原因乙' for a, b, _ in links(471)))
        self.assertIn(('风险标准', '比较标准', 'normal'), links(525))
        self.assertIn(('来源字段', '原始值', 'normal'), links(528))
        self.assertIn(('服务承诺', '兑现核验', 'normal'), links(537))
        self.assertIn('到主服务（故障）的连接被阻断',
                      BeautifulSoup(self.by_id['C521']['demo']['html'], 'html.parser')
                      .select_one('[role="img"]')['aria-label'])

    def test_timeline_geometry_and_arithmetic(self):
        for number, data in TIMELINES.items():
            root = f'ppt-c{number}'
            dom = BeautifulSoup(self.by_id[f'C{number}']['demo']['html'], 'html.parser')
            rows = dom.select(f'.{root}__trow')
            self.assertEqual(len(rows), len(data['rows']))
            for row, (kind, _label, values) in zip(rows, data['rows']):
                if kind == 'track':
                    marks = row.select(f'.{root}__segment')
                    self.assertEqual(len(marks), len(values))
                    for mark, (start, end, text, _style) in zip(marks, values):
                        props = dict(re.findall(r'(--[a-z]+):\s*([\d.]+)%', mark['style']))
                        self.assertEqual(float(props['--start']), start * 10)
                        self.assertEqual(float(props['--span']), (end - start) * 10)
                        self.assertEqual(mark.get_text(), text)
                else:
                    marks = row.select(f'.{root}__point')
                    self.assertEqual(len(marks), len(values))
                    for mark, (time, _text, _style) in zip(marks, values):
                        self.assertIn(f'--x:{time * 10}%', mark['style'])
        rows = TIMELINES[477]['rows']
        a, b, common = rows[0][2][0], rows[1][2][0], rows[2][2][0]
        self.assertEqual((max(a[0], b[0]), min(a[1], b[1])), (common[0], common[1]))
        rows = TIMELINES[478]['rows']
        self.assertEqual((rows[0][2][0][1], rows[1][2][0][0]), (rows[2][2][0][0], rows[2][2][0][1]))
        rows = TIMELINES[481]['rows']
        original_a, original_b, revised_b = [row[2][0] for row in rows]
        self.assertLess(max(original_a[0], original_b[0]), min(original_a[1], original_b[1]))
        self.assertGreaterEqual(revised_b[0], original_a[1])
        self.assertIn('左闭右开', TIMELINES[481]['reading'])
        times = [entry[0] for entry in TIMELINES[483]['rows'][0][2]]
        self.assertEqual([b - a for a, b in zip(times, times[1:])], [1, 2, 4])
        self.assertIn('成功', TIMELINES[483]['rows'][0][2][-1][1])
        self.assertEqual(TIMELINES[484]['rows'][1][2][0][0] - TIMELINES[484]['rows'][0][2][0][0], 3)
        rows = TIMELINES[485]['rows']
        self.assertEqual(max(rows[0][2][0][1], rows[1][2][0][1]), rows[2][2][0][0])

    def test_standalone_gallery_assets_and_source_match(self):
        cards = self.page.select('article.card')
        self.assertEqual(len(cards), 100)
        self.assertEqual({c['id'] for c in cards}, set(self.by_id))
        self.assertEqual(len(self.data), 100)
        self.assertFalse(self.page.select('link[rel="stylesheet"],script[src]'))
        self.assertEqual(len(self.page.select('.card .preview-button img')), 100)
        self.assertEqual(len(self.page.select('.card .pick input')), 100)
        self.assertEqual(len(self.page.select('.chip')), 11)
        for card in cards:
            id_ = card['id']
            c, data = self.by_id[id_], self.gallery[id_]
            self.assertEqual(data['name'], c['name'])
            self.assertEqual(data['html'], c['demo']['html'])
            self.assertEqual(data['css'], c['css'])
            self.assertEqual(data['similar'], c['similar_candidates'])
            self.assertEqual(data['history_near'], c['history_near'])
            for uri in (card.select_one('img')['src'], data['sidebar']):
                self.assertTrue(uri.startswith('data:image/webp;base64,'))
                raw = base64.b64decode(uri.split(',', 1)[1], validate=True)
                self.assertEqual(raw[:4], b'RIFF')
                self.assertEqual(raw[8:12], b'WEBP')
        self.assertIn('100 个候选不代表 100 套已去重的正式骨架', self.page.get_text())


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest('浏览器回归需要 Playwright')
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(DEST.parent)))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.pw = sync_playwright().start()
        launch = {'headless': True, 'args': ARGS}
        if os.environ.get('MYPPT_CHROMIUM'):
            launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
        try:
            cls.browser = cls.pw.chromium.launch(**launch)
        except Exception as exc:
            cls.pw.stop()
            cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
            raise unittest.SkipTest(f'浏览器不可用：{exc}')
        cls.url = f'http://127.0.0.1:{cls.server.server_port}/batch100-components.html'

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()

    def test_selection_filters_preview_copy_export_and_mobile(self):
        context = self.browser.new_context(viewport={'width': 1440, 'height': 900}, accept_downloads=True)
        context.add_init_script("""Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async text=>{window.__copied=text;}}});""")
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(self.url)
        page.evaluate("""() => {
          localStorage.setItem('my-ppt:candidates:selection', JSON.stringify(['C444']));
          localStorage.setItem('my-ppt:candidates:archive-selection', JSON.stringify(['C445']));
        }""")
        self.assertEqual(page.locator('.card').count(), 100)
        self.assertEqual(page.locator('.card:visible').count(), 100)
        page.locator('#C447 .pick input').check()
        self.assertEqual(page.locator('#selectedCount').inner_text(), '1')
        page.locator('.chip[data-family="时序与时效"]').click()
        self.assertEqual(page.locator('.card:visible').count(), 10)
        page.locator('#search').fill('C477')
        page.wait_for_function("document.querySelectorAll('.card:not([hidden])').length === 1")
        self.assertEqual(page.locator('.card:visible').count(), 1)
        page.locator('#C477 .preview-button').click()
        self.assertTrue(page.locator('#preview').evaluate('(d)=>d.open'))
        self.assertIn('交叠窗口', page.locator('#modalName').inner_text())
        page.locator('#viewSidebar').click()
        self.assertIn('sidebar', page.locator('#previewImage').get_attribute('alt'))
        page.locator('#modalPick').check()
        self.assertEqual(page.locator('#selectedCount').inner_text(), '2')
        page.locator('#sourceDetails summary').click()
        self.assertIn('ppt-c477', page.locator('#sourceHtml').inner_text())
        self.assertIn('.ppt-c477', page.locator('#sourceCss').inner_text())
        page.locator('#closePreview').click()
        page.locator('#search').fill('')
        page.locator('.chip[data-family="all"]').click()
        page.locator('.quick summary').click()
        page.locator('#importInput').fill('C545-C546 C999')
        page.locator('#importForm button').click()
        self.assertIn('新增 2 项', page.locator('#importMessage').inner_text())
        self.assertIn('C999', page.locator('#importMessage').inner_text())
        self.assertEqual(page.locator('#picked').input_value(), 'C447、C477、C545、C546')
        page.locator('#copy').click()
        self.assertEqual(page.evaluate('window.__copied'), 'C447、C477、C545、C546')
        with page.expect_download() as download_info:
            page.locator('#export').click()
        download = download_info.value
        text = Path(download.path()).read_text(encoding='utf-8')
        self.assertIn('C447 并联前置门', text)
        self.assertIn('C546 反馈闭环核验', text)
        page.reload()
        self.assertEqual(page.locator('#picked').input_value(), 'C447、C477、C545、C546')
        self.assertEqual(page.evaluate("JSON.parse(localStorage.getItem('my-ppt:candidates:selection'))"), ['C444'])
        self.assertEqual(page.evaluate("JSON.parse(localStorage.getItem('my-ppt:candidates:archive-selection'))"), ['C445'])
        other = context.new_page()
        other.goto(self.url)
        other.locator('#C448 .pick input').check()
        page.wait_for_function("document.querySelector('#selectedCount').textContent === '5'")
        page.locator('#onlySelected').click()
        self.assertEqual(page.locator('.card:visible').count(), 5)
        page.locator('#onlySelected').click()
        page.locator('#similarOnly').click()
        self.assertGreaterEqual(page.locator('.card:visible').count(), 27)
        self.assertTrue(page.locator('#C529').is_visible())  # 历史对照也能筛出来
        page.locator('#similarOnly').click()
        page.locator('#clear').click()
        self.assertEqual(page.locator('#clear').inner_text(), '确认清空')
        self.assertEqual(page.locator('#selectedCount').inner_text(), '5')
        page.locator('#clear').click()
        self.assertEqual(page.locator('#selectedCount').inner_text(), '0')
        self.assertEqual(page.evaluate("JSON.parse(localStorage.getItem('my-ppt:candidates:selection'))"), ['C444'])
        other.close()
        page.set_viewport_size({'width': 320, 'height': 800})
        page.reload()
        self.assertFalse(page.evaluate('document.documentElement.scrollWidth > innerWidth'))
        page.locator('#C483 .preview-button').click()
        page.locator('#actualSize').click()
        self.assertTrue(page.locator('#previewScroll').evaluate('(e)=>e.scrollWidth>e.clientWidth'))
        page.locator('#previewScroll').evaluate('(e)=>e.scrollLeft=300')
        self.assertGreater(page.locator('#previewScroll').evaluate('(e)=>e.scrollLeft'), 0)
        page.locator('#previewScroll').focus()
        before = page.locator('#modalName').inner_text()
        page.keyboard.press('ArrowRight')
        self.assertEqual(page.locator('#modalName').inner_text(), before)
        page.locator('#modalPick').check()
        page.locator('#closePreview').click()
        page.reload()
        self.assertEqual(page.locator('#picked').input_value(), 'C483')
        self.assertFalse(page.evaluate('document.documentElement.scrollWidth > innerWidth'))
        self.assertEqual(errors, [])
        context.close()

    def test_copy_and_storage_failures_have_manual_fallback(self):
        context = self.browser.new_context(viewport={'width': 1280, 'height': 800})
        context.add_init_script("""
          Storage.prototype.getItem=function(){throw new DOMException('blocked','SecurityError')};
          Storage.prototype.setItem=function(){throw new DOMException('blocked','SecurityError')};
          Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async()=>{throw Error('blocked')}}});
          document.execCommand=()=>false;
        """)
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(self.url)
        self.assertIn('本地保存不可用', page.locator('#message').inner_text())
        page.locator('#C447 .pick input').check()
        self.assertEqual(page.locator('#picked').input_value(), 'C447')
        page.locator('#copy').click()
        self.assertIn('手动复制', page.locator('#message').inner_text())
        self.assertIn('本地保存不可用', page.locator('#message').inner_text())
        self.assertEqual(page.locator('#picked').evaluate('(e)=>e.selectionEnd-e.selectionStart'), 4)
        self.assertEqual(errors, [])
        context.close()

    def test_sandboxed_frame_still_allows_selection_and_fallback(self):
        context = self.browser.new_context(viewport={'width': 1280, 'height': 900}, accept_downloads=True)
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        # 无 allow-same-origin / allow-downloads / allow-modals：模拟受限文件预览。
        page.set_content(f'<iframe sandbox="allow-scripts" src="{self.url}" '
                         'style="width:1200px;height:850px;border:0"></iframe>')
        frame = page.frame_locator('iframe')
        self.assertEqual(frame.locator('.card').count(), 100)
        self.assertIn('本地保存不可用', frame.locator('#message').inner_text())
        frame.locator('#C447 .pick input').check()
        self.assertEqual(frame.locator('#picked').input_value(), 'C447')
        frame.locator('#C447 .preview-button').click()
        self.assertTrue(frame.locator('#preview').evaluate('(d)=>d.open'))
        frame.locator('#viewSidebar').click()
        self.assertIn('sidebar', frame.locator('#previewImage').get_attribute('alt'))
        frame.locator('#closePreview').click()
        frame.locator('#copy').click()
        copy_message = frame.locator('#message').inner_text()
        self.assertTrue('手动复制' in copy_message or '已复制编号' in copy_message)
        self.assertEqual(frame.locator('#picked').input_value(), 'C447')
        frame.locator('#export').click()
        export_message = frame.locator('#message').inner_text()
        self.assertTrue('若浏览器拦截' in export_message or '无法导出' in export_message)
        frame.locator('#clear').click()
        frame.locator('#clear').click()
        self.assertEqual(frame.locator('#selectedCount').inner_text(), '0')
        self.assertEqual(errors, [])
        context.close()

    def test_file_can_open_offline_and_show_both_views(self):
        context = self.browser.new_context(viewport={'width': 1280, 'height': 800})
        page = context.new_page()
        external = []
        page.on('request', lambda request: external.append(request.url) if request.url.startswith(('http:', 'https:')) else None)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(DEST.resolve().as_uri())
        self.assertEqual(page.locator('.card').count(), 100)
        page.locator('#C546 .preview-button').click()
        page.locator('#viewSidebar').click()
        page.wait_for_function("document.querySelector('#previewImage').complete && document.querySelector('#previewImage').naturalWidth === 1280")
        self.assertTrue(page.locator('#previewImage').get_attribute('src').startswith('data:image/webp;base64,'))
        self.assertEqual(external, [])
        self.assertEqual(errors, [])
        context.close()


if __name__ == '__main__':
    unittest.main(verbosity=2)
