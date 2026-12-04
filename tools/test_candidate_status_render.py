# -*- coding: utf-8 -*-
"""候选总览与评审册的入库状态、选择和跨页面同步浏览器回归。

    MYPPT_CHROMIUM=/path/to/chromium python -m tools.test_candidate_status_render

需要 Playwright 与 Chromium；使用临时文件、模拟缩略图和本地临时 HTTP 服务，不访问模型。
"""
from __future__ import annotations

import os
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

from playwright.sync_api import sync_playwright

from tools.candidates import build, contracts, gallery, overview
from tools.candidates.render_check import ARGS


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def sample_entries():
    """只替换浏览器测试用的图片；状态和条目都从真实契约与生成器取得。"""
    entries = []
    image = ('data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs=')
    for kind in ('components', 'layouts'):
        for item in contracts.load(kind):
            view = {'label': '示意视图', 'page': 'about:blank', 'shot': image,
                    'report': SimpleNamespace(errors=[], warns=[]), 'render': {'ok': True}}
            entries.append(build._entry(item, kind, [view]))
    return entries


def run():
    with tempfile.TemporaryDirectory(prefix='myppt-candidate-status-') as tmp:
        root = Path(tmp)
        overview.write_overview(root / 'overview.html', links=False)
        gallery.write_gallery(sample_entries(), root)
        archive = Path(__file__).resolve().parents[1] / 'examples/candidates/components-overview.html'
        (root / 'archive.html').write_text(archive.read_text(encoding='utf-8'), encoding='utf-8')
        server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(root)))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as p:
                launch = {'headless': True, 'args': ARGS}
                if os.environ.get('MYPPT_CHROMIUM'):
                    launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
                browser = p.chromium.launch(**launch)
                try:
                    page = browser.new_page(viewport={'width': 1280, 'height': 800})
                    errors = []
                    page.on('pageerror', lambda e: errors.append(str(e)))
                    base = f'http://127.0.0.1:{server.server_port}'
                    page.goto(base + '/index.html')
                    # 旧选择里的已入库项必须清除，待评项仍保留。
                    page.evaluate("localStorage.setItem('my-ppt:candidates:selection', JSON.stringify(['C443','C444','C474','C447']))")
                    page.reload()
                    assert '15 待评，6 已入库' in page.locator('#summary').inner_text()
                    assert page.locator('article.card').count() == 21
                    for code, formal in (('C411', 'DN'), ('C430', 'SF'), ('C443', 'AG'),
                                         ('C474', 'BF'), ('C475', 'IP'), ('C476', 'TC')):
                        card = page.locator(f'article.card:has(a[href="#{code}"])')
                        assert f'已入库 · {formal}' in card.inner_text()
                        assert card.locator('input[type=checkbox]').count() == 0
                    for code in ('C444', 'C445', 'C446'):
                        card = page.locator(f'article.card:has(a[href="#{code}"])')
                        assert '候选待评' in card.inner_text()
                        assert card.locator('input[type=checkbox]').count() == 1
                    assert page.locator('#picked').input_value() == 'C444'
                    page.locator('#selectVisible').click()
                    selected = page.locator('#picked').input_value().split('、')
                    assert len(selected) == 15 and {'C444', 'C445', 'C446'} <= set(selected)
                    assert not {'C411', 'C430', 'C443', 'C474', 'C475', 'C476', 'C447', 'C546'} & set(selected)
                    page.locator('#clear').click()
                    page.locator('#byCode').fill('C443 C444')
                    page.locator('#byCodeForm button[type=submit]').click()
                    assert page.locator('#picked').input_value() == 'C444'
                    assert 'C443' in page.locator('#pickMsg').inner_text()

                    # 另一张页面读取同一存储，保留候选但不重选已入库的契约。
                    page.goto(base + '/overview.html')
                    assert '15 个候选待评，6 个已入库' in page.locator('.ov-head p').inner_text()
                    assert page.locator('.ov-cand').count() == 21
                    assert page.locator('#C443 .ov-pickbox').count() == 0
                    assert page.locator('#C444 .ov-pickbox').is_checked()
                    assert page.locator('.ov-pickbox').count() == 15
                    page.locator('#ovPickAll').click()
                    selected = page.locator('#ovPicked').input_value().split('、')
                    assert len(selected) == 15 and {'C444', 'C445', 'C446'} <= set(selected)
                    assert not {'C411', 'C430', 'C443', 'C474', 'C475', 'C476', 'C447', 'C546'} & set(selected)
                    page.locator('#ovPickClear').click()
                    page.locator('#ovPickInput').fill('C443 C445')
                    page.locator('#ovPickForm button').click()
                    assert page.locator('#ovPicked').input_value() == 'C445'
                    assert 'C443' in page.locator('#ovPickMsg').inner_text()
                    # 旧 14 项快照不得覆盖当前已选的 C445。
                    page.goto(base + '/archive.html')
                    page.locator('#ovPickAll').click()
                    page.goto(base + '/index.html')
                    assert page.locator('#picked').input_value() == 'C445'
                    # 已认可的 L32–L43 留档但不可重复勾选，新增 L44–L63 仍待评。
                    assert '32 份版式契约（20 待评，12 已入库留档）' in page.locator('#summary').inner_text()
                    page.locator('[data-kind="layouts"]').click()
                    assert page.locator('#count').inner_text() == '32 份版式契约'
                    assert page.locator('article.card').count() == 32
                    formal_card = page.locator('article.card:has(a[href="#L32"])')
                    assert '已入库 · answer-visual-action' in formal_card.inner_text()
                    assert formal_card.locator('input[type=checkbox]').count() == 0
                    candidate_card = page.locator('article.card:has(a[href="#L44"])')
                    assert '候选待评' in candidate_card.inner_text()
                    assert candidate_card.locator('input[type=checkbox]').count() == 1
                    page.locator('#selectVisible').click()
                    selected = set(page.locator('#picked').input_value().split('、'))
                    assert {'C445', *('L' + str(i) for i in range(44, 64))} == selected
                    assert not {'L' + str(i) for i in range(32, 44)} & selected
                    page.set_viewport_size({'width': 320, 'height': 800})
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    page.goto(base + '/overview.html')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    assert not errors, errors
                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
    print('候选总览及评审册：6 项已入库、15 项待评；选择、跨页同步及 320px 布局通过')
    return 0


if __name__ == '__main__':
    raise SystemExit(run())
