# -*- coding: utf-8 -*-
"""契约 → 1280×720 页面（body 片段 + 可直接打开的整页 HTML）。

版式候选沿用现有候选页的外壳（tools/layout_gallery.py 的那套字号与留白），
组件候选额外注入自己的 CSS，并在两个正式版式里各落一次地。
"""
from __future__ import annotations

import re
import sys
from html import escape
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import myppt.layouts as L
from tools import validate
from tools.candidates.blocks import b_callout, b_facts, b_note, b_panel, div, render_blocks

BASE_CSS = "\n".join((ROOT / "assets" / name).read_text(encoding="utf-8-sig")
                     for name in ("base-shell.css", "components-v2.css"))

SHELL_CSS = """
body{margin:0;padding:0;background:white}
.slide-container{flex:none}
.content-wrapper{padding:36px 44px;gap:24px}
.slide-header{gap:5px}
.slide-kicker{font-size:15px}
.main-title{font-size:33px}
.wire [data-slot]{position:relative;isolation:isolate}
.wire [data-slot]::after{content:attr(data-region);position:absolute;inset:0;
display:flex;align-items:center;justify-content:center;background:#f9e4df;
border:2px dashed #bb6355;color:#723329;font:600 24px "Microsoft YaHei",sans-serif}
.wire .row-main>.row:nth-child(even) [data-slot]::after,
.wire [data-slot]:nth-child(even)::after{background:#eeeae3;border-color:#9b8b78;color:#625744}
"""

WIRE_SCRIPT = ('<script>function showStructure(){document.documentElement.classList.toggle("wire",'
               'location.hash==="#structure")}showStructure();'
               'addEventListener("hashchange",showStructure)</script>')


def used_components(html: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    return sorted(code for code, roots in validate.COMPONENT_MAP.items()
                  if any(soup.select_one("." + root) for root in roots))


def css_classes_from_text(text: str) -> set:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"url\([^)]*\)", "", text)
    return set(re.findall(r"\.([A-Za-z][\w-]*)", text))


def validate_body(body: str, extra_css: str = ""):
    """跑正式校验器；组件候选把自己的类名临时并入白名单（只在内存里）。"""
    base = validate.css_classes()
    validate._CSS_CLASSES = base | css_classes_from_text(extra_css)
    try:
        return validate.check(body)
    finally:
        validate._CSS_CLASSES = base


def build_body(layout: str, slots: dict, regions: dict, topic: str, title: str,
               after: str = "", *, row_weights: tuple[float, ...] | None = None) -> str:
    names = L.slot_names(L.LAYOUTS[layout][1])
    if set(slots) != set(names):
        raise ValueError(f"{layout} 需要槽位 {names}，实际 {sorted(slots)}")
    slots_html = "".join(
        f'<div data-slot="{name}" data-region="{escape(regions.get(name, name))}">{slots[name]}</div>'
        for name in names)
    used = used_components(slots_html)
    decl = " ".join(code + "=yes" for code in used) or "none"
    header = div(div(escape(topic), "slide-kicker") + div(escape(title), "main-title"), "slide-header")
    main = f'<div class="row row-main" data-layout="{layout}">{slots_html}</div>'
    body = (f'<body><!-- components: {decl} -->'
            '<div id="slideContainer" class="slide-container">'
            f'<div id="slideContent" class="content-wrapper">{header}{main}{after}</div></div>'
            "</body></html>")
    return L.compose(body, layout, row_weights=row_weights)[0]


def shell(body: str, title: str, css: str) -> str:
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f"<title>{escape(title)}</title><style>{css}</style><style>{SHELL_CSS}</style>"
            + WIRE_SCRIPT + "</head>") + body


def render_layout(contract: dict) -> dict:
    # 已确认的契约复用正式注册；未确认候选只做临时注册，不得覆盖正式 key。
    from tools.candidates.contracts import _check_layout
    contract = _check_layout(contract.get("path", Path("<memory>")), contract)
    key = contract["key"]
    temporary = contract["status"] == "candidate"
    if temporary:
        L.LAYOUTS[key] = (f'{contract["narrative"]}。{contract["use"]}', contract["rows"])
        L.COMPACT_ROWS.update((key, index) for index in contract["compact"])
    try:
        slots = {name: render_blocks(blocks)
                 for name, blocks in contract["sample"]["slots"].items()}
        body = build_body(key, slots, contract["regions"],
                          contract["sample"]["topic"], contract["sample"]["title"],
                          row_weights=contract.get("row_weights") if temporary else None)
    finally:
        if temporary:
            L.LAYOUTS.pop(key, None)
            L.COMPACT_ROWS.difference_update((key, index) for index in contract["compact"])
    report = validate_body(body)
    page = shell(body, f'{contract["name"]} · {contract["sample"]["title"]}', BASE_CSS)
    return {"body": body, "page": page, "report": report}


def meta_panel(contract: dict) -> str:
    """组件候选没写对照栏时，用契约摘要占位，评审时顺带看到契约。"""
    return b_panel({
        "title": contract["name"],
        "tint": "white",
        "body": [
            {"facts": {"title": "候选契约", "rows": [
                ["关系", contract["relationship"]],
                ["内容形状", contract["content_shape"]],
            ]}},
            {"note": {"text": "不适用：" + contract["not_for"]}},
        ],
    })


def render_component(contract: dict) -> list[dict]:
    demo = contract["demo"]
    css = BASE_CSS + "\n" + contract["css"]
    pages = []
    for ctx in contract["contexts"]:
        layout, slot = ctx["layout"], ctx["slot"]
        names = L.slot_names(L.LAYOUTS[layout][1])
        slots = {}
        for name in names:
            if name == slot:
                content = demo["html"].strip()
                if demo.get("note"):
                    content += b_note({"text": demo["note"]})
            else:
                companion = (demo.get("companion") or {}).get(name)
                content = render_blocks(companion) if companion else meta_panel(contract)
            slots[name] = content
        regions = {name: ("组件" if name == slot else "对照栏") for name in names}
        after = b_callout({"mark": "结论", "size": "md",
                           "text": demo.get("takeaway") or contract["relationship"]})
        body = build_body(layout, slots, regions, demo["topic"], demo["title"], after)
        report = validate_body(body, contract["css"])
        page = shell(body, f'{contract["name"]} · {layout}', css)
        pages.append({"context": layout, "slot": slot, "body": body, "page": page, "report": report})
    return pages
