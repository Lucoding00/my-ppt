# -*- coding: utf-8 -*-
"""生成本批 C447–C546 的双版式渲染和自包含评审页。

    python -m tools.generate_batch100
    python -m tools.build_batch100_review
    python -m tools.build_batch100_review --reuse-render  # 改评审模板后复用未过期截图

需要可运行的 Playwright + Chromium，MYPPT_CHROMIUM 可指定浏览器路径。
每张页面先过正式结构检查，再检查 1280×720 渲染及节点/连线遮挡。
截图由浏览器编码为 WebP，最终评审页可离线直接打开。不会修改正式组件。
"""
from __future__ import annotations

import base64
import hashlib
import html
import json
import os
import sys
from collections import Counter
from pathlib import Path

from tools import validate
from tools.candidates import contracts, render
from tools.candidates.render_check import ARGS, PROBE, summarize

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'out/batch100'
REPORT = OUT / 'report.json'
TEMPLATE = ROOT / 'tools/batch100_review.template.html'
GEOMETRY = (ROOT / 'tools/batch100_geometry.js').read_text(encoding='utf-8')
DEST = ROOT / 'docs/site/batch100-components.html'
FIRST, LAST = 447, 546
CONTEXTS = ('focus', 'sidebar')


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def collect():
    wanted = {f'C{i}' for i in range(FIRST, LAST + 1)}
    items = [c for c in contracts.load('components') if c['id'] in wanted]
    if {c['id'] for c in items} != wanted or len(items) != 100:
        raise RuntimeError('本批编号不完整或重复')
    if len({c['name'] for c in items}) != 100 or len({c['root'] for c in items}) != 100:
        raise RuntimeError('本批名称或根类重复')
    if len(Counter(c['family'] for c in items)) != 10:
        raise RuntimeError('本批应有 10 个分类')
    for c in items:
        if c['status'] != 'candidate' or c.get('formal_code'):
            raise RuntimeError(f'{c["id"]} 不应在候选阶段入正式库')
        if c['root'] in validate.COMPONENT_PREFIXES or c['root'] in validate.css_classes():
            raise RuntimeError(f'{c["id"]} 的候选根类已进入正式库')
        if [x['layout'] for x in c['contexts']] != list(CONTEXTS):
            raise RuntimeError(f'{c["id"]} 缺少两个版式')
    return items


def pages_for(items):
    pages = []
    failures = []
    for c in items:
        for page in render.render_component(c):
            pid = f'{c["id"]}-{page["context"]}'
            errors = list(page['report'].errors)
            warnings = list(page['report'].warns)
            if errors or warnings:
                failures.append((pid, errors, warnings))
            path = OUT / 'pages' / f'{pid}.html'
            shot = OUT / 'shots' / f'{pid}.webp'
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(page['page'], encoding='utf-8')
            pages.append({'id': pid, 'file': path, 'shot': shot,
                          'source_hash': digest(page['page'].encode('utf-8'))})
    if failures:
        raise RuntimeError(f'结构检查失败（ERROR/WARN）：{failures}')
    return pages


def render_all(pages):
    from playwright.sync_api import sync_playwright

    OUT.mkdir(parents=True, exist_ok=True)
    results = {}
    launch = {'headless': True, 'args': ARGS}
    if os.environ.get('MYPPT_CHROMIUM'):
        launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
    with sync_playwright() as p:
        browser = p.chromium.launch(**launch)
        try:
            page = browser.new_page(viewport={'width': 1280, 'height': 720}, device_scale_factor=1)
            log = []
            page.on('console', lambda m: log.append(f'{m.type}: {m.text}')
                    if m.type in ('error', 'warning') else None)
            page.on('pageerror', lambda e: log.append(f'pageerror: {e}'))
            for index, item in enumerate(pages, 1):
                log.clear()
                page.goto(item['file'].resolve().as_uri(), wait_until='load')
                page.evaluate('() => document.fonts.ready')
                checked = summarize(page.evaluate(PROBE), list(log))
                geometry = page.evaluate(GEOMETRY)
                if geometry:
                    checked['issues'].extend(geometry)
                    checked['ok'] = False
                png = page.screenshot(type='png')
                data_url = page.evaluate('''async src => {
                  const image=new Image(); image.src=src; await image.decode();
                  const canvas=document.createElement('canvas'); canvas.width=image.width; canvas.height=image.height;
                  canvas.getContext('2d').drawImage(image,0,0);
                  return canvas.toDataURL('image/webp',0.86);
                }''', 'data:image/png;base64,' + base64.b64encode(png).decode('ascii'))
                if not data_url.startswith('data:image/webp;base64,'):
                    raise RuntimeError(f'{item["id"]}: 浏览器无法编码 WebP')
                compressed = base64.b64decode(data_url.split(',', 1)[1])
                item['shot'].parent.mkdir(parents=True, exist_ok=True)
                item['shot'].write_bytes(compressed)
                results[item['id']] = dict(checked, source_hash=item['source_hash'],
                                           shot_hash=digest(compressed), geometry=geometry)
                if index % 20 == 0:
                    print(f'已检查 {index}/{len(pages)} 张页面', flush=True)
        finally:
            browser.close()
    REPORT.write_text(json.dumps({'pages': results}, ensure_ascii=False, indent=2), encoding='utf-8')
    failures = {k: v['issues'] for k, v in results.items() if not v['ok']}
    if failures:
        raise RuntimeError('页面渲染未通过：' + json.dumps(failures, ensure_ascii=False))
    return results


def reuse_all(pages):
    if not REPORT.exists():
        raise RuntimeError('没有渲染报告，请去掉 --reuse-render 重新渲染')
    results = json.loads(REPORT.read_text(encoding='utf-8'))['pages']
    for item in pages:
        old = results.get(item['id'])
        if (not old or not old['ok'] or old['source_hash'] != item['source_hash'] or
                not item['shot'].exists() or digest(item['shot'].read_bytes()) != old['shot_hash']):
            raise RuntimeError(f'{item["id"]} 的渲染报告或截图已过期，请重新渲染')
    return results


def data_uri(path):
    return 'data:image/webp;base64,' + base64.b64encode(path.read_bytes()).decode('ascii')


def make_gallery(items, results):
    esc = html.escape
    families = Counter(c['family'] for c in items)
    chips = ['<button type="button" class="chip" data-family="all" aria-pressed="true">全部 · 100</button>']
    for family, count in families.items():
        chips.append(f'<button type="button" class="chip" data-family="{esc(family, quote=True)}" aria-pressed="false">{esc(family)} · {count}</button>')
    cards, data = [], []
    for c in items:
        id_, name = c['id'], c['name']
        for layout in CONTEXTS:
            key = f'{id_}-{layout}'
            if key not in results or not results[key]['ok']:
                raise RuntimeError(f'{key} 没有通过渲染检查')
        similar = c.get('similar_candidates') or []
        search = ' '.join([id_, name, c['family'], c['relationship'], c.get('near', ''),
                           c.get('visual_type', ''), c.get('history_near', ''), ' '.join(similar)]).lower()
        badge = ('<span class="near-pill">有同批近形</span>' if similar else '')
        if c.get('history_near'):
            badge += '<span class="near-pill">有历史对照</span>'
        historical = (f'<p class="neighbor"><b>历史对照：</b>{esc(c["history_near"])}</p>'
                      if c.get('history_near') else '')
        focus = data_uri(OUT / 'shots' / f'{id_}-focus.webp')
        cards.append(f'''<article class="card" id="{id_}" data-id="{id_}" data-search="{esc(search, quote=True)}" data-selected="false">
<div class="card-image"><button class="preview-button" type="button" data-preview aria-label="查看 {id_} {esc(name, quote=True)} 的两种版式"><img src="{focus}" width="1280" height="720" alt="{id_} {esc(name, quote=True)}，focus 版式预览" loading="lazy" decoding="async"></button><span class="card-code">{id_}</span></div>
<div class="card-body"><div class="card-meta"><span>{esc(c['family'])}</span><span>·</span><span>{esc(c.get('visual_type', '关系示意'))}</span>{badge}</div><h3>{esc(name)}</h3><p class="relation">{esc(c['relationship'])}</p><p class="neighbor"><b>相近参考：</b>{esc(c.get('near', '请与正式库对照'))}</p>{historical}<div class="card-actions"><button class="open-detail" type="button" data-preview>查看两种版式 →</button><label class="pick"><input type="checkbox" aria-label="选择 {id_} {esc(name, quote=True)}">选择</label></div></div></article>''')
        data.append({'id': id_, 'name': name, 'family': c['family'], 'relationship': c['relationship'],
                     'near': c.get('near', '请与正式库对照'), 'history_near': c.get('history_near', ''), 'similar': similar,
                     'use': c['use'], 'not_for': c['not_for'], 'html': c['demo']['html'], 'css': c['css'],
                     'sidebar': data_uri(OUT / 'shots' / f'{id_}-sidebar.webp')})
    # JSON 不能包含 </script>，也不能意外终止 HTML 元素。
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    page = (TEMPLATE.read_text(encoding='utf-8').replace('<!--CHIPS-->', ''.join(chips))
            .replace('<!--CARDS-->', '\n'.join(cards)).replace('__DATA__', payload))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(page, encoding='utf-8')
    print(f'评审页：{DEST.relative_to(ROOT)} · {len(cards)} 项 · 200 张内嵌实渲图 · {DEST.stat().st_size:,} 字节')


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    unknown = set(argv) - {'--reuse-render'}
    if unknown:
        raise SystemExit(f'未知参数：{unknown}')
    items = collect()
    pages = pages_for(items)
    print(f'结构检查通过：{len(pages)} 张页面 ERROR 0 / WARN 0', flush=True)
    results = reuse_all(pages) if '--reuse-render' in argv else render_all(pages)
    print(f'渲染与几何检查通过：{len(results)} / {len(pages)}', flush=True)
    make_gallery(items, results)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
