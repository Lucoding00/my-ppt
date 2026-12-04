# -*- coding: utf-8 -*-
"""BF / IP / TC 的注册、拓扑、可访问性、两种版式和流水线回归。

    python -m tools.test_causal_components

浏览器回归需要 Playwright 和 Chromium；不调用网络或真实模型。
"""
from __future__ import annotations

import base64
import os
import tempfile
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from bs4 import BeautifulSoup

from tools import validate
from tools.candidates import contracts, render
from tools.test_r36 import body_of, skeletons

ROOT = Path(__file__).resolve().parents[1]
MAPPING = {
    'BF': ('C474', 'ppt-balance-loop'),
    'IP': ('C475', 'ppt-impact-paths'),
    'TC': ('C476', 'ppt-treatment-control'),
}
PAIRS = {
    'IP': {'start-direct': ('start', 'direct'), 'start-mediator': ('start', 'mediator'),
           'direct-combine': ('direct', 'combine'), 'mediator-indirect': ('mediator', 'indirect'),
           'indirect-combine': ('indirect', 'combine'), 'combine-outcome': ('combine', 'outcome')},
    'TC': {'check-treatment': ('check', 'treatment'), 'check-control': ('check', 'control'),
           'treatment-result': ('treatment', 'treated-result'), 'control-result': ('control', 'control-result'),
           'treated-comparison': ('treated-result', 'comparison'),
           'control-comparison': ('control-result', 'comparison')},
}
REPLACEMENTS = {
    'BF': {'积压量': '任务积压数量', '等待压力': '等待压力水平', '增派人手': '临时增派人手', '处理能力': '日常处理能力'},
    'IP': {'政策变化': '服务政策调整', '费用调整': '服务费用变化', '客户行为': '客户使用行为',
           '使用变化': '服务使用变化', '综合影响': '汇总影响情况', '业务结果': '最终业务结果'},
    'TC': {'可比性': '两组基础可比', '干预组': '措施干预组', '对照组': '同期对照组',
           '结果一': '干预组结果', '结果二': '对照组结果', '差异观察': '观察结果差异'},
}


def mutate(code, fn):
    soup = BeautifulSoup(skeletons()[code], 'html.parser')
    fn(soup)
    return str(soup)


def renamed(code):
    def update(soup):
        prefix = MAPPING[code][1]
        stage = soup.select_one('.' + prefix + '__stage')
        for old, new in REPLACEMENTS[code].items():
            title = next(node.b for node in stage.select('.' + prefix + '__node') if node.b.get_text(strip=True) == old)
            title.string = new
            stage['aria-label'] = stage['aria-label'].replace(old, new)
    return mutate(code, update)


def error_rules(html):
    report = validate.check(body_of(html))
    return {item['rule'] for item in report.errors}


class CausalStructureTests(unittest.TestCase):
    def test_registered_and_contracts_match_formal_assets(self):
        items = {item['id']: item for item in contracts.load('components')}
        self.assertEqual(len(items), 21)
        self.assertEqual({cid for cid in items if 447 <= int(cid[1:]) <= 546},
                         {'C474', 'C475', 'C476'})
        self.assertEqual(sum(x['status'] == 'candidate' for x in items.values()), 15)
        self.assertTrue(all(items[cid]['status'] == 'candidate' for cid in ('C444', 'C445', 'C446')))
        prompt = (ROOT / 'assets/prompt-v2.md').read_bytes()
        self.assertEqual(base64.b64decode((ROOT / 'assets/prompt-v2.md.b64').read_bytes()), prompt)
        css = (ROOT / 'assets/components-v2.css').read_text(encoding='utf-8')
        for code, (cid, root) in MAPPING.items():
            with self.subTest(code=code):
                self.assertEqual(validate.COMPONENT_MAP[code], [root])
                self.assertIn(code, validate.STRUCT_LETTERS)
                self.assertEqual((items[cid]['status'], items[cid]['formal_code'], items[cid]['root']),
                                 ('formal', code, root))
                self.assertEqual(items[cid]['demo']['html'].strip(), skeletons()[code].strip())
                self.assertIn(items[cid]['css'].strip(), css)
                self.assertIn(f'| {code} |'.encode(), prompt)
                self.assertNotIn('similar_candidates', items[cid])
                self.assertEqual(error_rules(skeletons()[code]), set())
                self.assertEqual(error_rules(renamed(code)), set())
        # 已删除批次不能由旧工具意外重建；旧总览是有明确标记的历史快照。
        self.assertFalse((ROOT / 'tools/generate_batch100.py').exists())
        self.assertFalse((ROOT / 'tools/batch100_designs.py').exists())

    def test_missing_or_duplicated_positions_and_edges_fail(self):
        for code, (_, root) in MAPPING.items():
            with self.subTest(code=code, case='node removed'):
                self.assertIn('R43', error_rules(mutate(code, lambda s: s.select_one('.' + root + '__node').decompose())))
            with self.subTest(code=code, case='edge removed'):
                self.assertIn('R43', error_rules(mutate(code, lambda s: s.select_one('.' + root + '__edge').decompose())))
            def duplicate_node_position(s):
                nodes = s.select('.' + root + '__node')
                nodes[1]['class'] = nodes[0]['class'][:]
            with self.subTest(code=code, case='duplicate node'):
                self.assertIn('R43', error_rules(mutate(code, duplicate_node_position)))
            def duplicate_edge_position(s):
                edges = s.select('.' + root + '__edge')
                edges[1]['class'] = edges[0]['class'][:]
            with self.subTest(code=code, case='duplicate edge'):
                self.assertIn('R43', error_rules(mutate(code, duplicate_edge_position)))

    def test_aria_empty_nodes_displaced_nodes_and_style_overrides_fail(self):
        for code, (_, root) in MAPPING.items():
            bad_cases = {
                'role': lambda s: s.select_one('.' + root + '__stage').attrs.pop('role'),
                'stale aria': lambda s: s.select_one('.' + root + '__node b').__setattr__('string', '新名称'),
                'empty text': lambda s: s.select_one('.' + root + '__node span').__setattr__('string', ''),
                'inline style': lambda s: s.select_one('.' + root + '__node').__setitem__('style', 'left:0'),
                'wrong parent': lambda s: s.select_one('.' + root + '__head').append(s.select_one('.' + root + '__node')),
                'edge visible to screenreader': lambda s: s.select_one('.' + root + '__edge').attrs.pop('aria-hidden'),
            }
            for name, fn in bad_cases.items():
                with self.subTest(code=code, case=name):
                    self.assertIn('R43', error_rules(mutate(code, fn)))

    def test_balance_inhibition_and_orphan_children_are_enforced(self):
        root = MAPPING['BF'][1]
        def no_inhibition(soup):
            edge = soup.select_one('.' + root + '__edge--left')
            edge['class'].remove(root + '__edge--inhibit')
        def wrong_core(soup):
            soup.select_one('.' + root + '__core b').string = 'R'
        def no_sign(soup):
            soup.select_one('.' + root + '__sign').decompose()
        for name, fn in (('inhibition', no_inhibition), ('core', wrong_core), ('sign', no_sign)):
            with self.subTest(name=name):
                self.assertIn('R43', error_rules(mutate('BF', fn)))
        source = skeletons()['BF'] + '<span class="ppt-balance-loop__sign">－ 抑制</span>'
        self.assertIn('R43', error_rules(source))

    def test_limits_are_documented_without_claiming_to_verify_causality(self):
        prompt = (ROOT / 'assets/prompt-v2.md').read_text(encoding='utf-8')
        self.assertIn('R43 只检查拓扑和标签', prompt)
        self.assertIn('组间可比及观察差异本身均不证明因果', prompt)
        report = validate.check(body_of(mutate('IP', lambda s: setattr(
            s.select_one('.ppt-impact-paths__node--start b'), 'string', '超过建议长度的节点名称'))))
        self.assertIn('R43', {item['rule'] for item in report.warns})


GEOMETRY = r"""({root, pairs, loop}) => {
  const problems = [], stage = document.querySelector('.' + root + '__stage');
  if (!stage) return ['缺少舞台'];
  const s = stage.getBoundingClientRect();
  const nodes = [...stage.querySelectorAll('.' + root + '__node')];
  const core = stage.querySelector('.' + root + '__core');
  const all = core ? [...nodes, core] : nodes;
  const overlap = (a, b) => Math.min(a.right,b.right)-Math.max(a.left,b.left)>2 &&
                               Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>2;
  for (let i=0; i<all.length; i++) {
    const a=all[i].getBoundingClientRect();
    if (a.left<s.left-2 || a.top<s.top-2 || a.right>s.right+2 || a.bottom>s.bottom+2)
      problems.push('节点越出舞台：' + all[i].innerText);
    for(let j=i+1;j<all.length;j++) if(overlap(a,all[j].getBoundingClientRect()))
      problems.push('节点重叠：' + all[i].innerText + ' / ' + all[j].innerText);
  }
  if(loop) {
    const inhibit=stage.querySelector('.'+root+'__edge--left');
    const mark=getComputedStyle(inhibit,'::after');
    if(!inhibit.classList.contains(root+'__edge--inhibit') || parseFloat(mark.borderTopWidth)<2 ||
       mark.borderTopColor!=='rgb(192, 0, 0)') problems.push('抑制端标记缺失');
    for (const side of ['top','right','bottom']) {
      const edge=stage.querySelector('.'+root+'__edge--'+side);
      if(getComputedStyle(edge,'::before').content !== '"+"') problems.push('正向标记缺失：'+side);
    }
  } else {
    const center = (node) => { const r=node.getBoundingClientRect(); return [(r.left+r.right)/2,(r.top+r.bottom)/2]; };
    const crosses = (x,y,x2,y2,r) => {
      let low=0, high=1, dx=x2-x, dy=y2-y;
      for(const [p,q] of [[-dx,x-r.left-1],[dx,r.right-1-x],[-dy,y-r.top-1],[dy,r.bottom-1-y]]) {
        if(Math.abs(p)<1e-8){if(q<0)return false;} else {const t=q/p;if(p<0)low=Math.max(low,t);else high=Math.min(high,t);if(low>high)return false;}
      } return high>0.02 && low<0.98;
    };
    for(const [edgeName,[from,to]] of Object.entries(pairs)) {
      const edge=stage.querySelector('.'+root+'__edge--'+edgeName);
      const start=stage.querySelector('.'+root+'__node--'+from);
      const end=stage.querySelector('.'+root+'__node--'+to);
      if(!edge || !start || !end){problems.push('缺少连线或节点：'+edgeName);continue;}
      const cs=getComputedStyle(edge), m=new DOMMatrixReadOnly(cs.transform), length=parseFloat(cs.width);
      const x=s.left+stage.clientLeft+parseFloat(cs.left), y=s.top+stage.clientTop+parseFloat(cs.top);
      const x2=x+length*m.a, y2=y+length*m.b;
      const a=center(start), b=center(end);
      if(Math.hypot(x-a[0],y-a[1])>3 || Math.hypot(x2-b[0],y2-b[1])>3)
        problems.push('连线端点不对应节点：'+edgeName);
      const arrow=getComputedStyle(edge,'::after');
      if(parseFloat(arrow.borderLeftWidth)<4) problems.push('缺少方向箭头：'+edgeName);
      for(const node of nodes) {
        const r=node.getBoundingClientRect(), mx=(x+x2)/2, my=(y+y2)/2;
        if(node!==start && node!==end && crosses(x,y,x2,y2,r)) problems.push('连线穿过无关节点：'+edgeName);
        if(mx>r.left+1 && mx<r.right-1 && my>r.top+1 && my<r.bottom-1)
          problems.push('方向箭头被节点遮挡：'+edgeName);
      }
    }
  }
  return problems;
}"""


class CausalRenderTests(unittest.TestCase):
    def test_focus_and_sidebar_formal_css_with_geometry(self):
        try:
            from playwright.sync_api import sync_playwright
            from tools.candidates.render_check import ARGS, check_pages
        except ImportError:
            self.skipTest('需要 Playwright 与 Chromium')
        items = {item['id']: item for item in contracts.load('components')}
        with tempfile.TemporaryDirectory(prefix='myppt-causal-render-') as temp:
            tmp = Path(temp)
            jobs = []
            for code, (cid, root) in MAPPING.items():
                for variation in ('playbook', 'alternate'):
                    source = dict(items[cid])
                    source['demo'] = dict(source['demo'], html=(skeletons()[code] if variation == 'playbook' else renamed(code)))
                    for page in render.render_component(source):
                        report = validate.check(page['body'])
                        self.assertEqual(report.errors, [], (code, variation, page['context'], report.errors))
                        self.assertEqual(report.warns, [], (code, variation, page['context'], report.warns))
                        key = f'{code}-{variation}-{page["context"]}'
                        path = tmp / f'{key}.html'
                        path.write_text(render.shell(page['body'], key, render.BASE_CSS), encoding='utf-8')
                        jobs.append({'id': key, 'file': path, 'shot': tmp / f'{key}.png', 'code': code, 'root': root})
            try:
                results = check_pages(jobs)
            except Exception as exc:
                self.fail(f'浏览器渲染不可用或失败：{exc}')
            self.assertEqual(len(results), 12)
            for key, result in results.items():
                self.assertTrue(result['ok'], (key, result['issues']))
            with sync_playwright() as p:
                launch = {'headless': True, 'args': ARGS}
                if os.environ.get('MYPPT_CHROMIUM'):
                    launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
                browser = p.chromium.launch(**launch)
                try:
                    page = browser.new_page(viewport={'width': 1280, 'height': 720})
                    for job in jobs:
                        page.goto(job['file'].resolve().as_uri())
                        issues = page.evaluate(GEOMETRY, {'root': job['root'], 'pairs': PAIRS.get(job['code'], {}),
                                                          'loop': job['code'] == 'BF'})
                        self.assertEqual(issues, [], (job['id'], issues))
                finally:
                    browser.close()


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class CausalReviewBrowserTests(unittest.TestCase):
    def test_result_modal_offline_mobile_and_sandbox(self):
        from playwright.sync_api import sync_playwright
        from tools.candidates.render_check import ARGS
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(ROOT)))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as p:
                launch = {'headless': True, 'args': ARGS}
                if os.environ.get('MYPPT_CHROMIUM'):
                    launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
                browser = p.chromium.launch(**launch)
                try:
                    page = browser.new_page(viewport={'width': 1440, 'height': 900})
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.goto((ROOT / 'docs/site/batch100-components.html').resolve().as_uri())
                    self.assertEqual(page.locator('article.card').count(), 3)
                    self.assertEqual(page.locator('.zoom img').count(), 6)
                    self.assertTrue(page.locator('.zoom img').evaluate_all(
                        '(imgs) => imgs.every(img => img.complete && img.naturalWidth === 1280)'))
                    page.locator('#C475 .zoom').first.click()
                    self.assertTrue(page.locator('#viewer').evaluate('(dialog) => dialog.open'))
                    self.assertIn('直接与间接影响', page.locator('#viewer img').get_attribute('alt'))
                    page.locator('#viewer .close').click()
                    self.assertFalse(page.locator('#viewer').evaluate('(dialog) => dialog.open'))
                    page.set_viewport_size({'width': 320, 'height': 800})
                    self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                    page.locator('#C474 .zoom').first.click()
                    self.assertTrue(page.locator('#viewer').evaluate('(dialog) => dialog.open'))
                    self.assertTrue(page.locator('.viewer-viewport').evaluate('(el) => el.scrollWidth > el.clientWidth'))
                    page.locator('#viewer .close').click()

                    # 与常见预览器相同的 opaque-origin iframe，不开放同源或下载权限。
                    url = f'http://127.0.0.1:{server.server_port}/docs/site/batch100-components.html'
                    page.set_content(f'<iframe sandbox="allow-scripts" src="{url}" width="320" height="800"></iframe>')
                    frame = page.frame_locator('iframe')
                    self.assertEqual(frame.locator('article.card').count(), 3)
                    frame.locator('#C476 .zoom').first.click()
                    self.assertTrue(frame.locator('#viewer').evaluate('(dialog) => dialog.open'))
                    frame.locator('#viewer .close').click()
                    self.assertFalse(frame.locator('#viewer').evaluate('(dialog) => dialog.open'))
                    self.assertEqual(errors, [])
                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_formal_catalog_and_wall_filter_new_components(self):
        from playwright.sync_api import sync_playwright
        from tools.candidates.render_check import ARGS
        with sync_playwright() as p:
            launch = {'headless': True, 'args': ARGS}
            if os.environ.get('MYPPT_CHROMIUM'):
                launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
            browser = p.chromium.launch(**launch)
            try:
                page = browser.new_page(viewport={'width': 1280, 'height': 900})
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.goto((ROOT / 'docs/site/lib/component-catalog.html').resolve().as_uri())
                self.assertEqual(page.locator('.entry').count(), 73)
                page.locator('#category').select_option(label='因果与反馈')
                self.assertEqual(page.locator('.entry:visible').count(), 3)
                page.locator('#BF input[type=checkbox]').check()
                self.assertIn('BF', page.locator('#selection').input_value())
                page.goto((ROOT / 'docs/site/lib/component-wall.html').resolve().as_uri())
                page.get_by_role('button', name='因果与反馈', exact=True).click()
                self.assertEqual(page.locator('article.c:visible').count(), 3)
                page.set_viewport_size({'width': 320, 'height': 800})
                self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
                self.assertEqual(errors, [])
            finally:
                browser.close()


def uncomposed(layout, code, html):
    aside = ('<div data-slot="aside"><div class="ppt-note">关系依据按素材复核。</div></div>'
             if layout == 'sidebar' else '')
    return (f'<body><!-- components: {code}=yes --><div class="slide-container" id="slideContainer">'
            '<div class="content-wrapper" id="slideContent"><div class="slide-header">'
            '<div class="slide-kicker">因果关系</div><div class="main-title">展示关系与使用边界</div></div>'
            f'<div class="row row-main" data-layout="{layout}"><div data-slot="main">{html}</div>{aside}'
            '</div></div></div></body></html>')


class FakeModel:
    model = 'fixture'
    thinking = False
    _session_usage = {}

    def __init__(self, code, layout):
        self.code, self.layout, self.calls = code, layout, []

    def chat(self, messages, max_tokens):
        self.calls.append(messages[-1]['content'])
        assert f'| {self.code} |' in messages[0]['content']
        assert f'## {self.code} ' in messages[0]['content']
        source = skeletons()[self.code]
        # 首轮故意漏掉无障碍 role，第二轮按 R43 信息修复。
        if len(self.calls) == 1:
            source = source.replace(' role="img"', '', 1)
        return uncomposed(self.layout, self.code, source)


class CausalPipelineTests(unittest.TestCase):
    def test_retry_on_r43_in_both_layouts(self):
        from myppt import pipeline
        for code in MAPPING:
            for layout in ('focus', 'sidebar'):
                with self.subTest(code=code, layout=layout):
                    model = FakeModel(code, layout)
                    body, record = pipeline.generate_page('说明材料中的关系与证据。', model,
                                                          rounds=2, verbose=False, layout=layout)
                    self.assertTrue(record['ok'], record)
                    self.assertEqual(len(record['rounds']), 2)
                    self.assertTrue(any('[R43]' in text for text in record['rounds'][0]['error_items']))
                    self.assertIn('[R43]', model.calls[1])
                    self.assertFalse(validate.check(body).errors)
                    self.assertIn(f'components: {code}=yes', body)


if __name__ == '__main__':
    unittest.main(verbosity=2)
