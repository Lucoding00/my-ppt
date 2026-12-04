# -*- coding: utf-8 -*-
"""结构化内容块 → HTML。

契约里的示例内容不写 HTML，只写「块」：`- callout: {mark: 结论, text: ……}`。
这里把块渲染成正式图元 / 正式组件的 HTML，页面因此始终符合提示词的骨架规则。
行内强调只支持两种记号：**加粗** 与 [[红色加粗]]，其余一律转义。
"""
from __future__ import annotations

import re
from html import escape

RED = "#C00000"
GROW = "flex:1;min-height:0;min-width:0;"
COLUMN = GROW + "display:flex;flex-direction:column;"
PANEL = COLUMN + "padding:24px 28px;gap:14px;"
TIGHT = COLUMN + "padding:18px 22px;gap:10px;"

_STRONG = re.compile(r"\*\*(.+?)\*\*")
_RED = re.compile(r"\[\[(.+?)\]\]")


def div(content: str, cls: str = "", style: str = "") -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    style_attr = f' style="{style}"' if style else ""
    return f"<div{cls_attr}{style_attr}>{content}</div>"


def rich(text) -> str:
    out = escape(str(text))
    out = _STRONG.sub(r"<strong>\1</strong>", out)
    return _RED.sub(r'<strong style="color:#C00000">\1</strong>', out)


def unit_value(value) -> str:
    """deflist 的值：'3.2' 或 ['3.2', '天']。"""
    if isinstance(value, (list, tuple)):
        number, unit = value[0], value[1]
        return f"{escape(str(number))}<span class=\"ppt-deflist__u\">{escape(str(unit))}</span>"
    return escape(str(value))


# --------------------------------------------------------------------- 图元块
def b_callout(p):
    size = p.get("size", "md")
    style = {"lg": "font-size:20px;padding:16px 20px;gap:14px;",
             "md": "font-size:16px;padding:12px 16px;gap:12px;",
             "sm": "font-size:14px;padding:10px 14px;gap:10px;"}[size] + p.get("style", "")
    cls = "ppt-callout" + (" ppt-callout--strong" if p.get("strong") else "")
    mark = f'<span class="ppt-callout__mark">{escape(p["mark"])}</span>' if p.get("mark") else ""
    return div(mark + f"<span>{rich(p['text'])}</span>", cls, style)


def b_headline(p):
    size = p.get("size", 24)
    return div(rich(p["text"]), "text-sm", f"font-size:{size}px;font-weight:700;line-height:1.25;")


def b_label(p):
    return div(escape(p["text"]), "label-primary", "font-size:16px;color:#C00000;")


def b_prose(p):
    size = p.get("size", 17)
    return div(rich(p["text"]), "text-sm", f"font-size:{size}px;line-height:1.55;")


def b_note(p):
    return div(rich(p["text"]), "ppt-note")


def b_facts(p):
    head = div(escape(p["title"]), "ppt-facts__heading") if p.get("title") else ""
    rows = "".join(div(f"<b>{escape(k)}</b><span>{rich(v)}</span>", "ppt-facts__row")
                   for k, v in p["rows"])
    return div(head + rows, "ppt-facts")


def b_lines(p):
    items = []
    for name, detail in p["rows"]:
        items.append(div(div(escape(name), "ppt-numlist__name", "font-size:20px;")
                         + div(rich(detail), "ppt-numlist__desc", "font-size:17px;"),
                         "ppt-numlist__body", "gap:6px;border-top:1px solid #DDD;padding:12px 0;"))
    return div("".join(items), "ppt-numlist", "gap:6px;")


def b_numlist(p):
    rows = []
    for index, (name, desc) in enumerate(p["items"], 1):
        rows.append(div(
            f'<span class="ppt-numlist__no">{index:02d}</span>'
            + div(div(escape(name), "ppt-numlist__name", "font-size:18px;")
                  + div(rich(desc), "ppt-numlist__desc", "font-size:14px;"),
                  "ppt-numlist__body", "gap:6px;"),
            "ppt-numlist__item"))
    return div("".join(rows), "ppt-numlist", p.get("style", ""))


def b_deflist(p):
    rows = "".join(div(div(escape(k), "ppt-deflist__k", "font-size:16px;")
                       + div(unit_value(v), "ppt-deflist__v", f"--def-num:{p.get('size', 26)}px;"),
                       "ppt-deflist__row")
                   for k, v in p["rows"])
    return div(rows, "ppt-deflist")


def b_ring(p):
    dial = div(f'<span class="ppt-metric-ring__label">{escape(p["label"])}</span>'
               f'<span class="ppt-metric-ring__value">{escape(p["value"])}</span>',
               "ppt-metric-ring__dial")
    return div(dial + div(escape(p["caption"]), "ppt-metric-ring__caption"),
               f'ppt-metric-ring ppt-metric-ring--{p.get("direction", "up")}',
               f'--ring-size:{p.get("size", "120pt")};')


def b_stats(p):
    items = []
    for number, unit, caption in p["items"]:
        num = div(escape(number) + f'<span class="ppt-numwall__unit">{escape(unit)}</span>',
                  "ppt-numwall__num")
        items.append(div(num + div(escape(caption), "ppt-numwall__label"), "ppt-numwall__item"))
    return div("".join(items), "ppt-numwall ppt-numwall--strip")


def b_rankbar(p):
    rows = []
    for index, (name, tag, note, width) in enumerate(p["rows"]):
        bar = div(div(escape(tag), "ppt-rankbar__tag", "font-size:15px;"),
                  "ppt-rankbar__bar", f"--w:{width}%;")
        rows.append(div(div(escape(name), "ppt-rankbar__label", "font-size:17px;")
                        + div(bar, "ppt-rankbar__track")
                        + div(escape(note), "ppt-rankbar__note", "font-size:14px;"),
                        "ppt-rankbar__row" + (" ppt-rankbar__row--max" if index == 0 else "")))
    return div("".join(rows), "ppt-rankbar", f'--rank-note:{p.get("note_w", 92)}px;')


def b_quote(p):
    size = p.get("size", 17)
    return div(f'<div class="ppt-quote__text" style="font-size:{size}px;">“{rich(p["text"])}”</div>'
               f'<div class="ppt-quote__by" style="font-size:{max(13, round(size * 0.6))}px;">{escape(p["by"])}</div>',
               "ppt-quote", "padding:10px 16px;background:#FBFBFB;border-left-color:#C00000;")


def b_flow(p):
    nodes = []
    for index, (title, desc) in enumerate(p["steps"], 1):
        nodes.append(div(f'<span class="ppt-flow__step">{index}</span>'
                         f'<div class="ppt-flow__title">{escape(title)}</div>'
                         f'<div class="ppt-flow__desc">{rich(desc)}</div>', "ppt-flow__node"))
    return div("".join(nodes), "ppt-flow", f'--flow-gap:{p.get("gap", "10pt")};')


def b_timeline(p):
    horizontal = p.get("horizontal", True)
    compact = p.get("compact", False)
    if compact:
        sizes, root_style = (15, 17, 13), "flex:0 0 auto;min-height:0;min-width:0;--tl-node:24px;--tl-gap:14px;"
    else:
        sizes, root_style = (18, 22, 16), GROW + "--tl-node:32px;--tl-gap:18px;"
    items = []
    for index, item in enumerate(p["items"], 1):
        time, name, detail = item[0], item[1], item[2]
        state = item[3] if len(item) > 3 else None
        body = div(div(escape(time), "ppt-data-timeline__time", f"font-size:{sizes[0]}px;")
                   + div(escape(name), "ppt-data-timeline__title", f"font-size:{sizes[1]}px;")
                   + div(rich(detail), "ppt-data-timeline__desc", f"font-size:{sizes[2]}px;"),
                   "ppt-data-timeline__body")
        attrs = ' data-state="current"' if state == "current" else (' data-state="todo"' if state == "todo" else "")
        items.append(f'<div class="ppt-data-timeline__item"{attrs} style="flex:1;min-height:0;">'
                     f'<span class="ppt-data-timeline__node">{index}</span>{body}</div>')
    cls = "ppt-data-timeline" + (" ppt-data-timeline--h" if horizontal else "")
    return div("".join(items), cls, root_style)


# ------------------------------------------------------------------ 布局块
def b_panel(p):
    head = div(escape(p["title"]), "text-sm", "font-size:24px;font-weight:700;line-height:1.2;") if p.get("title") else ""
    style = TIGHT if p.get("tight") else PANEL
    if not p.get("grow", True):
        style = style.replace(GROW, "")
    style += {"plain": "", "white": "background:#fff;", "red": "background:#FFF5F3;",
              "gray": "background:#F2F2F2;"}[p.get("tint", "plain")]
    return div(head + render_blocks(p.get("body", [])), "layout-panel", style)


def b_row(p):
    cells = "".join(div(render_blocks([item]), "", "flex:1;min-width:0;min-height:0;"
                           "display:flex;flex-direction:column;gap:12px;")
                   for item in p["items"])
    style = f"display:flex;gap:{p.get('gap', 12)}px;min-width:0;"
    if p.get("grow"):
        style += "flex:1;min-height:0;"
    return div(cells, "", style)


def b_stack(p):
    style = f"display:flex;flex-direction:column;gap:{p.get('gap', 10)}px;min-width:0;"
    if p.get("grow"):
        style += "flex:1;min-height:0;"
    return div(render_blocks(p["items"]), "", style)


def b_html(p):
    return p["markup"]


def b_fixture(p):
    """候选版式复用正式 Playbook 骨架或共享占位图元。"""
    from tools.candidates.layout_fixtures import fixture
    return fixture(p["ref"])


# ------------------------------------------------------------- 正式组件块
def c_waterfall(p):
    cols = []
    for col in p["cols"]:
        bar = div(f'<b>{escape(col["value"])}</b><span>{escape(col["name"])}</span>',
                  f'ppt-waterfall__bar ppt-waterfall__bar--{col.get("kind", "edge")}',
                  f'--top:{col["top"]};--h:{col["h"]}')
        cols.append(div(bar, "ppt-waterfall__col"))
    note = div(escape(p["note"]), "ppt-waterfall__note") if p.get("note") else ""
    return div(div("".join(cols), "ppt-waterfall__plot") + note, "ppt-waterfall")


def c_tree(p):
    leaves = []
    for leaf in p["leaves"]:
        box = div(div(escape(leaf["name"]), "ppt-tree__name")
                  + (div(escape(leaf["desc"]), "ppt-tree__desc") if leaf.get("desc") else ""),
                  "ppt-tree__box" + (" ppt-tree__box--hi" if leaf.get("hi") else ""))
        leaves.append(div(box, "ppt-tree__leaf"))
    return div(div(escape(p["root"]), "ppt-tree__root") + '<div class="ppt-tree__stem"></div>'
               + div("".join(leaves), "ppt-tree__branches"), "ppt-tree")


def c_arch(p):
    layers = []
    for layer in p["layers"]:
        cells = "".join(div(div(escape(c["name"]), "ppt-arch__name")
                            + (div(escape(c["desc"]), "ppt-arch__desc") if c.get("desc") else ""),
                            "ppt-arch__cell" + (" ppt-arch__cell--hi" if c.get("hi") else ""))
                        for c in layer["cells"])
        label_cls = "ppt-arch__label" + (" ppt-arch__label--soft" if layer.get("soft") else "")
        layers.append(div(div(escape(layer["name"]), label_cls) + div(cells, "ppt-arch__cells"),
                          "ppt-arch__layer"))
    rail = div(escape(p["rail"]), "ppt-arch__rail") if p.get("rail") else ""
    return div(div("".join(layers), "ppt-arch__main") + rail, "ppt-arch", p.get("style", ""))


def c_qa(p):
    items = "".join(div(div("<b>Q</b>" + f"<span>{rich(q)}</span>", "ppt-qa__q")
                        + div("<b>A</b>" + f"<span>{rich(a)}</span>", "ppt-qa__a"), "ppt-qa__item")
                    for q, a in p["items"])
    return div(items, "ppt-qa")


def c_swimlane(p):
    stages = p["stages"]
    head = ('<div class="ppt-swimlane__head"><b>环节</b>'
            + "".join(f"<span>{escape(s)}</span>" for s in stages) + "</div>")
    body = ""
    for lane in p["lanes"]:
        cells = ""
        for task in lane["tasks"]:
            cells += (f'<span class="ppt-swimlane__task" style="--at:{task["at"]}">{escape(task["title"])}'
                      + (f'<small>{escape(task["detail"])}</small>' if task.get("detail") else "") + "</span>")
        body += f'<div class="ppt-swimlane__lane"><b>{escape(lane["name"])}</b>{cells}</div>'
    return div(head + body, "ppt-swimlane", f"--swim-stages:{len(stages)};")


def c_fishbone(p):
    causes = "".join(f'<div><b>{escape(c["name"])}</b><small>{escape(c["detail"])}</small></div>'
                     for c in p["causes"])
    return div(causes + f'<strong>{escape(p["effect"])}</strong>', "ppt-fishbone", p.get("style", ""))


def c_iceberg(p):
    def part(name, title, items):
        return div(f"<b>{escape(title)}</b>" + '<div class="ppt-iceberg__items">'
                   + "".join(f"<span>{escape(i)}</span>" for i in items) + "</div>",
                   f"ppt-iceberg__{name}")
    return div(part("above", p["above_title"], p["above"])
               + '<div class="ppt-iceberg__water"><span>水面</span></div>'
               + part("below", p["below_title"], p["below"]), "ppt-iceberg")


def c_paired_bars(p):
    html = div(escape(p.get("scale", "统一刻度 0–100%")), "ppt-paired-bars__scale")
    for row in p["rows"]:
        html += div(f"<b>{escape(row['name'])}</b>"
                    '<div class="ppt-paired-bars__series">'
                    f'<div class="ppt-paired-bars__value" data-value="{row["before"]}">'
                    f'<span>{escape(row.get("before_label", "试点前"))}</span></div>'
                    f'<div class="ppt-paired-bars__value" data-value="{row["after"]}">'
                    f'<span>{escape(row.get("after_label", "试点后"))}</span></div>'
                    "</div>", "ppt-paired-bars__row")
    return div(html, "ppt-paired-bars")


def c_stackbar(p):
    segs = "".join(div(escape(s["label"]), f'ppt-stackbar__seg ppt-stackbar__seg--{i}', f'--w:{s["w"]}%')
                   for i, s in enumerate(p["segs"], 1))
    legend = "".join(f"<span>{escape(s['name'])} {s['w']}%</span>" for s in p["segs"])
    note = div(escape(p["note"]), "ppt-stackbar__note") if p.get("note") else ""
    return div(div(f'<b>{escape(p["title"])}</b><span>{escape(p.get("sub", ""))}</span>', "ppt-stackbar__head")
               + div(segs, "ppt-stackbar__bar") + div(legend, "ppt-stackbar__legend") + note, "ppt-stackbar")


def c_scale(p):
    zones = "".join(div(f'<b>{escape(z["name"])}</b>'
                        + (f'<small>{escape(z["desc"])}</small>' if z.get("desc") else ""),
                        "ppt-scale__zone" + (" ppt-scale__zone--on" if z.get("on") else ""))
                    for z in p["zones"])
    note = div(escape(p["note"]), "ppt-scale__note") if p.get("note") else ""
    return div(div(f'<b>{escape(p["title"])}</b><span>{escape(p.get("sub", ""))}</span>', "ppt-scale__head")
               + div(zones, "ppt-scale__zones")
               + div(f'<b>{escape(p["marker"])}</b>', "ppt-scale__marker", f'--x:{p["x"]}')
               + note, "ppt-scale")


COMPONENTS = {
    "WT": c_waterfall, "N": c_tree, "J": c_arch, "QA": c_qa, "BE": c_swimlane,
    "BI": c_fishbone, "BR": c_iceberg, "BC": c_paired_bars, "ST": c_stackbar, "SL": c_scale,
}


def b_component(p):
    code = p["code"].upper()
    if code not in COMPONENTS:
        raise ValueError(f"component 块暂不支持 {code}，可用：{' '.join(COMPONENTS)}；"
                         "其他组件先用 html 块写骨架")
    return COMPONENTS[code](p)



def b_wt(p):
    """S1 视觉权重三档：同一份内容按主 / 次 / 辅三档画出不同的视觉重量。

    {"wt": {"tier": "primary|secondary|tertiary", "kicker": "核心",
            "title": "公司金融", "value": "1,560 万", "meta": "对公客户"}}
    """
    tier = p.get("tier", "primary")
    parts = []
    if p.get("kicker"):
        parts.append(div(escape(p["kicker"]), "ppt-wt__kicker"))
    if p.get("title"):
        parts.append(div(escape(p["title"]), "", f"font-size:{p.get('title_size', 21)}px;"
                                                 "font-weight:700;line-height:1.25;"))
    if p.get("value"):
        parts.append(div(escape(p["value"]), "ppt-wt__value",
                         f"font-size:{p.get('size', 26)}px;line-height:1.15;"))
    if p.get("meta"):
        parts.append(div(escape(p["meta"]), "ppt-wt__meta", "font-size:14px;line-height:1.45;"))
    if p.get("lines"):
        parts.append(div("".join(div(rich(x), "", "font-size:14px;line-height:1.6;") for x in p["lines"]),
                         "", "display:flex;flex-direction:column;gap:4px;"))
    return div("".join(parts), f"ppt-wt ppt-wt--{tier}", p.get("style", ""))

BLOCKS = {
    "callout": b_callout, "headline": b_headline, "label": b_label, "prose": b_prose,
    "note": b_note, "facts": b_facts, "lines": b_lines, "numlist": b_numlist,
    "deflist": b_deflist, "ring": b_ring, "stats": b_stats, "rankbar": b_rankbar,
    "quote": b_quote, "flow": b_flow, "timeline": b_timeline, "panel": b_panel,
    "row": b_row, "stack": b_stack, "component": b_component, "html": b_html,
    "fixture": b_fixture, "wt": b_wt,
}


def render_block(block: dict) -> str:
    if not isinstance(block, dict) or len(block) != 1:
        raise ValueError(f"块必须是只有一个键的映射：{block!r}")
    kind, params = next(iter(block.items()))
    if kind not in BLOCKS:
        raise ValueError(f"未知块类型 {kind!r}，可用：{' '.join(BLOCKS)}")
    return BLOCKS[kind](params or {})


def render_blocks(blocks) -> str:
    return "".join(render_block(block) for block in (blocks or []))
