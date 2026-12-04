# -*- coding: utf-8 -*-
"""从已检查的候选截图生成信息展示评审页（C443 已入库，其余待评）。

    python -m tools.candidates.build C443 C444 C445 C446
    python -m tools.build_information_review

第一步需 PyYAML、Playwright 和 Chromium；截图及报告存放在被忽略的 out/ 下。
"""
from __future__ import annotations
import base64
import html
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import validate
from tools.candidates import contracts

IDS = {"C443", "C444", "C445", "C446"}
SHOTS = ROOT / "out" / "candidates" / "shots"
DEST = ROOT / "docs" / "site" / "information-components.html"
REPORT = json.loads((ROOT / "out" / "candidates" / "report.json").read_text(encoding="utf-8"))

cards, nav, seen = [], [], set()
for c in contracts.load("components"):
    if c["id"] not in IDS:
        continue
    seen.add(c["id"])
    if c['id'] == 'C443' and not (c.get('status') == 'formal' and c.get('formal_code') == 'AG'
                                   and c['root'] in validate.COMPONENT_MAP.get('AG', [])):
        raise RuntimeError('C443 的正式状态、代号或注册不一致')
    if c['id'] != 'C443' and c['status'] != 'candidate':
        raise RuntimeError(f'{c["id"]} 的状态已变，请同步修改评审页')
    safe_name = html.escape(c["name"], quote=True)
    nav.append(f'<a href="#{c["id"]}">{c["id"]} {safe_name}</a>')
    shots = []
    for layout in ("focus", "sidebar"):
        key = f'{c["id"]}-{c["key"]}-{layout}'
        path = SHOTS / f"{key}.png"
        page_report = REPORT["pages"][key]
        errors = [x for x in page_report["structure"] if x["level"] in ("ERROR", "WARN")]
        result = page_report["render"]
        if errors or not result or not result["ok"]:
            raise RuntimeError(f"checks failed for {key}: {errors} {result}")
        data = base64.b64encode(path.read_bytes()).decode("ascii")
        shots.append(
            f'<figure class="sample"><figcaption><span>{layout} 布局 · 1280 × 720</span><span>点击放大</span></figcaption>'
            f'<button type="button" class="zoom" aria-label="放大 {safe_name} {layout} 预览">'
            f'<img src="data:image/png;base64,{data}" alt="{safe_name} · {layout} 实际渲染"></button></figure>'
        )
    control = ('<a class="promoted" href="lib/component-catalog.html#AG">已入正式库 · AG</a>'
               if c['id'] == 'C443' else
               f'<span class="pending">候选待评</span><label class="pick"><input type="checkbox" value="{c["id"]} {safe_name}" aria-label="选择 {c["id"]}">选择</label>')
    source_summary = "查看入库 HTML 与 CSS（候选契约对照）" if c['id'] == 'C443' else "查看候选 HTML 与 CSS"
    cards.append(f'''<article class="card" id="{c['id']}">
  <div class="card-head"><span class="code">{c['id']}</span><h2>{safe_name}</h2>
    <span class="family">{html.escape(c['family'])}</span>
    {control}</div>
  <p class="relation">{html.escape(c['relationship'])}</p>
  <div class="meta"><div><b>适用：</b>{html.escape(c['use'])}</div>
    <div><b>不适用：</b>{html.escape(c['not_for'])}</div></div>
  <div class="checks"><span>结构 ERROR 0</span><span>focus / sidebar 渲染通过</span><span>无溢出、无控制台错误</span><span>字号 ≥ 12px</span></div>
  <div class="duo">{''.join(shots)}</div>
  <details class="source"><summary>{source_summary}</summary>
    <h3>HTML 结构</h3><pre><code>{html.escape(c['demo']['html'])}</code></pre>
    <h3>CSS</h3><pre><code>{html.escape(c['css'])}</code></pre>
  </details>
</article>''')

if seen != IDS:
    raise RuntimeError(f"missing candidate contracts: {IDS - seen}")

page = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>信息展示组件 · C443 已入库，3 个待评</title>
<style>
*{box-sizing:border-box}
body{margin:0;padding:28px clamp(14px,4vw,48px) 128px;background:#efedeb;color:#242329;font:14px/1.55 "PingFang SC","Microsoft YaHei",sans-serif}
.wrap{max-width:1380px;margin:0 auto}
h1{margin:0 0 8px;font-size:30px;line-height:1.25}
.lead{margin:0;color:#625c57;font-size:14px}
.status{margin:14px 0 0;padding:12px 15px;background:#fff;border-left:4px solid #a71922;color:#4d484b;font-size:14px}
.status b{color:#a71922}
.nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.nav a{padding:6px 10px;border:1px solid #d9b3ae;background:#fff8f6;color:#8f2029;text-decoration:none;font-weight:700;font-size:13px}
.nav a:hover,.nav a:focus-visible{background:#a71922;color:#fff}
.grid{display:grid;grid-template-columns:minmax(0,1fr);gap:18px;margin-top:18px}
.card{min-width:0;padding:16px 18px 18px;background:#fff;border-left:4px solid #a71922;scroll-margin-top:12px}
.card-head{display:flex;align-items:center;gap:9px;flex-wrap:wrap}
.code{padding:2px 8px;background:#a71922;color:#fff;font:700 13px/1.5 Consolas,monospace}
.card-head h2{margin:0;font-size:20px;line-height:1.35}
.family{padding:1px 8px;border:1px solid #c2c2c2;color:#5a544e;font-size:12px}
.promoted,.pending{padding:2px 8px;border:1px solid #aac9b0;background:#f2f7f3;color:#24552e;font-size:12px;font-weight:700;text-decoration:none}
.promoted{margin-left:auto}.pending{border-color:#d9b3ae;background:#fff8f6;color:#8f2029}
.pick{display:inline-flex;align-items:center;gap:6px;margin-left:auto;color:#625c57;font-size:13px;cursor:pointer}
.pick input{width:16px;height:16px;accent-color:#a71922}
.relation{margin:9px 0 6px;font-size:14px;font-weight:700;color:#242329}
.meta{display:grid;grid-template-columns:1fr 1fr;gap:8px 18px;color:#68615c;font-size:13px}
.meta b{color:#9b2026}
.checks{display:flex;flex-wrap:wrap;gap:7px;margin-top:10px}
.checks span{padding:3px 8px;border:1px solid #c8d7ca;background:#f2f7f3;color:#24552e;font-size:12px;white-space:nowrap}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.sample{margin:0;min-width:0;padding:8px;background:#fcfbfa;border:1px solid #e3ded8}
.sample figcaption{display:flex;justify-content:space-between;gap:8px;margin:0 0 7px;color:#a71922;font-size:12px;font-weight:700}
.zoom{display:block;width:100%;padding:0;border:0;background:transparent;cursor:zoom-in}
.zoom:focus-visible{outline:3px solid #a71922;outline-offset:3px}
.zoom img{display:block;width:100%;height:auto;border:1px solid #e2ddd7;background:#fff}
.source{margin-top:12px;color:#625c57;font-size:13px}
.source summary{color:#8f2029;cursor:pointer;font-weight:700}
.source h3{margin:12px 0 5px;font-size:13px}
.source pre{max-width:100%;max-height:260px;overflow:auto;margin:0;padding:12px;background:#f7f5f3;border:1px solid #e3ded8;font:12px/1.5 Consolas,monospace;white-space:pre}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:9;display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:11px clamp(14px,4vw,48px);background:#242329;color:#fff}
.btn{padding:8px 14px;border:0;background:#a71922;color:#fff;font:700 14px/1.2 "PingFang SC","Microsoft YaHei",sans-serif;cursor:pointer}
.btn--ghost{border:1px solid #6c6560;background:transparent;color:#ddd}
.picked{flex:1;min-width:220px;max-height:5em;overflow:auto;overflow-wrap:anywhere;color:#ddd;font:13px/1.4 Consolas,monospace}
.foot{margin:18px 0 0;color:#716b65;font-size:13px}
dialog{width:min(1320px,96vw);max-width:none;max-height:95vh;overflow:hidden;padding:12px;border:0;background:#fff;box-shadow:0 8px 48px #0006}
dialog::backdrop{background:#151317d9}
.dialog-head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 12px;margin-bottom:8px;color:#242329;font-weight:700}
.dialog-hint{display:none;color:#716b65;font-size:12px;font-weight:400}
.dialog-content{max-height:calc(95vh - 86px);overflow:auto;overscroll-behavior:contain}
.dialog-close{padding:6px 10px;border:1px solid #c2c2c2;background:#fff;cursor:pointer;color:#242329}
dialog img{display:block;width:100%;max-width:none;height:auto;border:1px solid #e2ddd7}
@media(max-width:900px){.duo,.meta{grid-template-columns:1fr}}
@media(max-width:600px){body{padding-bottom:210px}.picked{flex-basis:100%}.dialog-hint{display:inline}dialog img{width:1280px}}
</style></head><body><main class="wrap">
<h1>信息展示组件 · C443 已入库，3 个待评</h1>
<p class="lead">按选定的四个方向制作：每个组件表达一种信息关系，示例数据仅用于演示结构。</p>
<div class="status"><b>当前状态：</b>C443 积压账龄分布带已入正式库，代号 <b>AG</b>；C444、C445、C446 仍是待评候选。四个方向均完成 focus / sidebar 两种 1280×720 实际渲染检查。<br><a href="batch100-components.html">查看新一批 100 个组件候选 →</a></div>
<nav class="nav" aria-label="信息组件目录">NAV</nav>
<div class="grid">
CARDS
</div>
<p class="foot">点击图片可放大；展开卡片可查看 HTML 与 CSS。可勾选并复制三个待评候选；是否入库需另行确认。AG 的正式用法见组件选型册与 Playbook。</p>
</main>
<div class="bar"><span id="picked" class="picked" aria-live="polite">还没勾选候选</span><button class="btn" id="copy" type="button">复制清单</button><button class="btn btn--ghost" id="clear" type="button">清空</button></div>
<dialog id="preview" aria-label="候选示例放大预览"><div class="dialog-head"><span id="preview-title"></span><span class="dialog-hint">滑动查看原尺寸</span><button class="dialog-close" id="close-preview" type="button">关闭</button></div><div class="dialog-content"><img id="preview-image" alt=""></div></dialog>
<script>
const boxes=[...document.querySelectorAll('.pick input')];
const picked=document.getElementById('picked');
function sync(){const on=boxes.filter(b=>b.checked);
  picked.textContent=on.length?on.length+' 个：'+on.map(b=>b.value).join(' | '):'还没勾选候选';}
boxes.forEach(b=>b.addEventListener('change',sync));
document.getElementById('clear').onclick=()=>{boxes.forEach(b=>b.checked=false);sync();};
document.getElementById('copy').onclick=async()=>{
  const on=boxes.filter(b=>b.checked).map(b=>b.value);if(!on.length)return;
  const text=on.join('\\n');let success=false;
  try{if(!navigator.clipboard)throw new Error('clipboard unavailable');await navigator.clipboard.writeText(text);success=true;}
  catch{const ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();
    try{success=document.execCommand('copy');}catch{}ta.remove();}
  picked.textContent=(success?'已复制：':'复制未成功，请手动复制：')+on.join(' | ');
};
const dialog=document.getElementById('preview');
document.querySelectorAll('.zoom').forEach(button=>button.addEventListener('click',()=>{
  const source=button.querySelector('img');document.getElementById('preview-image').src=source.src;
  document.getElementById('preview-image').alt=source.alt;document.getElementById('preview-title').textContent=source.alt;
  dialog.showModal();
}));
document.getElementById('close-preview').onclick=()=>dialog.close();
dialog.addEventListener('click',event=>{if(event.target===dialog)dialog.close();});
sync();
</script></body></html>'''.replace("NAV", "".join(nav)).replace("CARDS", "\n".join(cards))
DEST.parent.mkdir(parents=True, exist_ok=True)
DEST.write_text(page, encoding="utf-8")
print(f"wrote {DEST.relative_to(ROOT)} ({DEST.stat().st_size:,} bytes, {len(cards)} directions, {page.count('data:image/png;base64,')} embedded previews)")
