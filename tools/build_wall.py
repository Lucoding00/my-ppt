# -*- coding: utf-8 -*-
"""正式组件总览墙：把正式库每个组件的一张真实样例拼成一页，可按关系族筛选。

    .venv/bin/python -m tools.build_wall

数据来源：
- `assets/component-playbook.md` —— 代号、名称、说明、HTML 骨架
- `assets/components-v2.css` —— 内联进页面（自包含）
- `tools/selection_board.py` 的 OLD / NEW —— 正式库成员与批次

产物 `examples/component-wall.html`，卡片顺序按编号，族分类取自 playbook 的族表。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import selection_board as board

OUT = ROOT / "examples" / "component-wall.html"
SITE_OUT = ROOT / "docs" / "site" / "lib" / "component-wall.html"
PLAYBOOK = ROOT / "assets" / "component-playbook.md"
BASE = ROOT / "assets" / "base-shell.css"
COMPONENTS = ROOT / "assets" / "components-v2.css"

# 族分类（与总览墙顶部按钮一致）
CATEGORY = {
    "对照与结构": "BQ BR BT BE BI BD BB BC AV AX AY AS AP AL J N P PY QD DC BU ST WT V FW DL GC MT SC",
    "战略分析": "SW PF PE",
    "流程与决策": "I VC FN GT AD GO GS VR GP RD DH LC DF DV PL CH OC TT SY IO AH IL TF RM RH SM PM CO PA PD OO CN PK SF",
    "数据与证据": "A SL QA DN",
    "运营监控": "AG",
    "因果与反馈": "BF IP TC",
    "治理与风险": "RM RH SM PM",
    "协作与执行": "BE AX OC PA IO",
    "辅助说明": "AL AK DS",
}

STAGE_CSS = """
*{box-sizing:border-box} body{margin:0;background:#F3F1EE;color:#1D1D1A;
 font:15px/1.55 "Microsoft YaHei","PingFang SC",sans-serif;padding:22px clamp(12px,3vw,34px) 70px}
h1{margin:0 0 4px;font-size:26px} .lead{margin:0 0 16px;color:#5F5954;font-size:14px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 18px}
.chips button{height:30px;padding:0 10px;border:1px solid #D2C4C1;background:#fff;font:13px/1 inherit;cursor:pointer}
.chips button.on{background:#A71922;border-color:#A71922;color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(560px,100%),1fr));gap:16px}
.c{background:#fff;border:1px solid #DDD6D1;padding:12px 12px 10px;min-width:0;scroll-margin-top:70px}
.c header{display:flex;align-items:baseline;gap:9px;flex-wrap:wrap}
.code{display:inline-grid;place-items:center;min-width:42px;height:24px;padding:0 7px;background:#A71922;color:#fff;font:700 13px/1 Arial}
.c b{font-size:16px} .cat{margin-left:auto;color:#8C857E;font-size:12px}
.d{margin:5px 0 8px;color:#5F5954;font-size:12.5px;min-height:18px}
.sample { display: grid; padding: 10px 0 4px; min-width: 0; overflow-x: auto; height: 300px;
  grid-template-rows: 1fr; align-items: stretch; border: 1px solid #F3EFEC; }
.sample > * { min-width: 0; width: 100%; justify-self: stretch; }
.sample > :is(.ppt-metric-ring, .ppt-cycle) { min-width: 0; justify-self: center; }
.sample > .ppt-enclosure { min-height: 260px; max-width: 650px; }
.sample > .ppt-quadrant { min-height: 260px; }
.sample--flow > * { min-height: 0; }
/* AG 含图例、刻度和三行，不能硬塞进 300px 高的预览框。 */
.sample--aging { height:auto; min-height:340px; }
.sample--aging .ppt-queue-aging__head b, .sample--aging .ppt-queue-aging__foot b { font-size:14px; }
.sample--aging .ppt-queue-aging__queue b { font-size:13px; }
.sample--aging .ppt-queue-aging__risk b { font-size:15px; }
/* 关系图在窄屏保留最低绘图区宽度，可在预览框内横向滚动。 */
.sample--causal { height:auto; min-height:340px; }
.sample--causal > * { min-width:460px; }
"""


def parse_playbook() -> dict[str, tuple[str, str, str]]:
    """代号 → (名称, 说明, HTML 骨架)。"""
    text = PLAYBOOK.read_text(encoding="utf-8")
    out = {}
    for block in re.split(r"(?m)^## ", text)[1:]:
        head, _, rest = block.partition("\n")
        m = re.match(r"([A-Z0-9]+)\s+(.+)", head.strip())
        if not m:
            continue
        code, name = m.group(1), m.group(2).strip()
        html = re.search(r"```html\n(.*?)\n```", rest, re.S)
        if not html:
            continue
        desc = rest.split("```html")[0].strip().replace("\n", " ")
        out[code] = (name, desc, html.group(1).strip())
    return out


def build() -> str:
    book = parse_playbook()
    codes = board.formal_codes()
    missing = [c for c in codes if c not in book]
    if missing:
        raise SystemExit(f"playbook 缺少组件：{missing}")

    cat_of = {}
    for cat, members in CATEGORY.items():
        for c in members.split():
            cat_of.setdefault(c, cat)

    cards = []
    for code in codes:
        name, desc, html = book[code]
        cat = cat_of.get(code, "辅助说明")
        flow = ' sample--flow' if code in ("OC", "TT", "SY", "IO", "AH", "IL", "TF", "CN",
                                            "CO", "PA", "PD", "OO", "AK", "DS", "PK", "SF", "AG") else ""
        if code == "AG":
            flow += ' sample--aging'
        if code in ("BF", "IP", "TC"):
            flow += ' sample--causal'
        cards.append(f'''<article class="c" id="{code}" data-cat="{cat}">
      <header><span class="code">{code}</span><b>{name}</b><span class="cat">{cat}</span></header>
      <p class="d">{desc}</p><div class="shot"><div class="sample{flow}">{html}</div></div>
    </article>''')

    base_css = BASE.read_text(encoding="utf-8-sig")
    comp_css = COMPONENTS.read_text(encoding="utf-8-sig")
    count = len(codes)
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>正式组件 {count} 个 · 总览墙</title>
<style>{base_css}</style>
<style>{comp_css}</style>
<style>{STAGE_CSS}</style></head><body>
<h1>正式组件 {count} 个 · 总览墙</h1>
<p class="lead">{len(board.OLD)} 个原有 + {len(board.NEW)} 个后续入库组件，包括 SWOT、波特五力、PEST 和多主体对标。部分变体写在说明里（ST 份额条 / RD 波动区间带）；点上方关系族按钮可按族筛选。示例数据仅用于展示结构，不代表实际业务事实。</p>
<div class="chips" id="chips"></div>
<div class="grid">
{chr(10).join(cards)}
</div>
<script>
const cats = ['全部', ...new Set([...document.querySelectorAll('.c')].map(c => c.dataset.cat))];
const chips = document.getElementById('chips');
cats.forEach((name, i) => {{
  const b = document.createElement('button');
  b.textContent = name;
  if (!i) b.className = 'on';
  b.onclick = () => {{
    [...chips.children].forEach(x => x.classList.remove('on'));
    b.classList.add('on');
    document.querySelectorAll('.c').forEach(c => {{
      c.style.display = (name === '全部' || c.dataset.cat === name) ? '' : 'none';
    }});
  }};
  chips.appendChild(b);
}});
</script>
</body></html>'''


def main() -> int:
    page = build()
    for dest in (OUT, SITE_OUT):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    n = len(re.findall(r'<article class="c"', page))
    print(f"{n} 张卡 → {OUT.relative_to(ROOT)} 和 {SITE_OUT.relative_to(ROOT)} ({len(page) / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
