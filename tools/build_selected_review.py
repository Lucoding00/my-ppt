# -*- coding: utf-8 -*-
"""把本批已入库的三个组件生成自包含结果页。

    python -m tools.build_selected_review

每次使用当前正式 CSS / Playbook 重新渲染 focus 与 sidebar，结构或浏览器检查
失败时不写结果页。需要 PyYAML、Playwright 和 Chromium；不访问模型或网络。
"""
from __future__ import annotations

import base64
import html
import tempfile
from pathlib import Path

from tools import selection_board, validate
from tools.candidates import contracts, render
from tools.candidates.render_check import check_pages

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'docs/site/batch100-components.html'
SELECTED = {'C474': 'BF', 'C475': 'IP', 'C476': 'TC'}


def build() -> str:
    items = {item['id']: item for item in contracts.load('components') if item['id'] in SELECTED}
    if set(items) != set(SELECTED):
        raise RuntimeError('缺少已入库的契约')
    book = selection_board.parse_playbook()
    with tempfile.TemporaryDirectory(prefix='myppt-selected-') as tmp:
        root = Path(tmp)
        jobs = []
        for cid, code in SELECTED.items():
            item = items[cid]
            if item['status'] != 'formal' or item['formal_code'] != code:
                raise RuntimeError(f'{cid} 正式状态不一致')
            if item['demo']['html'].strip() != book[code]['html'].strip():
                raise RuntimeError(f'{cid} 的骨架与正式 Playbook 不一致')
            for page in render.render_component(item):
                rep = validate.check(page['body'])  # 不临时放行候选 CSS 类名
                if rep.errors or rep.warns:
                    raise RuntimeError(f'{cid}/{page["context"]} 结构检查失败：{rep.errors} {rep.warns}')
                key = f'{cid}-{page["context"]}'
                target = root / f'{key}.html'
                target.write_text(render.shell(page['body'], key, render.BASE_CSS), encoding='utf-8')
                jobs.append({'id': key, 'file': target, 'shot': root / f'{key}.png'})
        results = check_pages(jobs)
        failures = [(key, result['issues']) for key, result in results.items() if not result['ok']]
        if len(results) != 6 or failures:
            raise RuntimeError(f'六张页面渲染检查未通过：{failures}')
        pictures = {job['id']: 'data:image/png;base64,' + base64.b64encode(job['shot'].read_bytes()).decode('ascii')
                    for job in jobs}

    cards = []
    for cid, code in SELECTED.items():
        item = items[cid]
        name = html.escape(item['name'])
        views = ''.join(
            f'<figure><figcaption>{layout} · 1280 × 720</figcaption>'
            f'<button class="zoom" type="button" aria-label="放大 {cid} {layout} 预览">'
            f'<img src="{pictures[f"{cid}-{layout}"]}" alt="{name}，{layout} 版式实际渲染"></button></figure>'
            for layout in ('focus', 'sidebar'))
        cards.append(f'''<article class="card" id="{cid}">
  <div class="title"><span class="code">{cid} → {code}</span><h2>{name}</h2>
    <a class="status" href="lib/component-catalog.html">已入正式库 · {code}</a></div>
  <p class="relation">{html.escape(item['relationship'])}</p>
  <p class="meta"><b>适用：</b>{html.escape(item['use'])}<br><b>不适用：</b>{html.escape(item['not_for'])}</p>
  <div class="views">{views}</div>
  <details><summary>查看正式 HTML 骨架</summary><pre><code>{html.escape(item['demo']['html'])}</code></pre></details>
</article>''')
    return '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>本批组件选择结果 · C474—C476 已入库</title>
<style>
*{box-sizing:border-box}body{margin:0;padding:28px clamp(14px,4vw,48px) 64px;background:#efedeb;color:#242329;font:14px/1.6 "PingFang SC","Microsoft YaHei",sans-serif}
.wrap{max-width:1380px;margin:auto}h1{margin:0 0 8px;font-size:29px;line-height:1.3}.lead{margin:0;color:#625c57}
.notice{margin:15px 0;padding:12px 15px;background:#fff;border-left:4px solid #a71922}.notice b{color:#a71922}.notice a{color:#8f2029}
.grid{display:grid;gap:18px;margin-top:18px}.card{min-width:0;padding:16px 18px 18px;background:#fff;border-left:4px solid #a71922;scroll-margin-top:12px}
.title{display:flex;align-items:center;gap:9px;flex-wrap:wrap}.title h2{margin:0;font-size:20px}.code{padding:2px 8px;background:#a71922;color:#fff;font-weight:700}
.status{margin-left:auto;padding:3px 9px;border:1px solid #aac9b0;background:#f2f7f3;color:#24552e;text-decoration:none;font-size:12px;font-weight:700}
.relation{margin:9px 0 4px;font-weight:700}.meta{color:#68615c;margin:0}.meta b{color:#9b2026}
.views{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}figure{margin:0;min-width:0;padding:8px;background:#fcfbfa;border:1px solid #e3ded8}
figcaption{margin-bottom:7px;color:#a71922;font-size:12px;font-weight:700}.zoom{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in}
.zoom:focus-visible{outline:3px solid #a71922;outline-offset:3px}.zoom img{display:block;width:100%;height:auto;border:1px solid #e2ddd7}
details{margin-top:12px;color:#625c57}summary{color:#8f2029;font-weight:700;cursor:pointer}pre{max-height:260px;overflow:auto;padding:12px;background:#f7f5f3;font:12px/1.5 Consolas,monospace}
dialog{width:min(96vw,1320px);max-width:none;max-height:94vh;border:0;padding:12px;background:#fff}dialog::backdrop{background:rgba(0,0,0,.8)}
.viewer-bar{display:flex;align-items:center;gap:10px;margin-bottom:8px;color:#625c57;font-size:12px}.viewer-viewport{max-height:76vh;overflow:auto}
dialog img{display:block;width:100%;min-width:720px;height:auto}dialog .close{display:block;margin-left:auto;padding:7px 13px;border:0;background:#a71922;color:white;font-weight:700;cursor:pointer}
@media(max-width:700px){.views{grid-template-columns:1fr}.status{margin-left:0}h1{font-size:24px}}
</style></head><body><main class="wrap">
<h1>本批选择结果：3 个组件已入库</h1>
<p class="lead">以下为正式组件在 focus / sidebar 两种版式中的实际渲染；点击图片可放大。示例情境均为虚构。</p>
<div class="notice"><b>C474 → BF、C475 → IP、C476 → TC 已入库。</b>本批其余 97 项已删除；既有正式组件及上一批待评项保持不变。最新正式组件以选型册为准。<br><a href="lib/component-catalog.html">查看完整正式组件选型册 →</a></div>
<div class="grid">''' + '\n'.join(cards) + '''</div>
<dialog id="viewer" aria-label="组件预览大图"><div class="viewer-bar"><span>可左右滑动查看大图</span><button class="close" type="button">关闭</button></div><div class="viewer-viewport"><img alt=""></div></dialog>
</main><script>
const viewer=document.querySelector('#viewer');
viewer.querySelector('.close').addEventListener('click',()=>viewer.close());
for(const button of document.querySelectorAll('.zoom'))button.addEventListener('click',()=>{
  const source=button.querySelector('img'),target=viewer.querySelector('img');
  target.src=source.src;target.alt=source.alt;viewer.showModal();
});
</script></body></html>'''


def main():
    page = build()
    DEST.write_text(page, encoding='utf-8')
    print(f'3 个正式组件 / 6 张实渲图 → {DEST.relative_to(ROOT)} ({len(page) // 1024} KB)')


if __name__ == '__main__':
    main()
