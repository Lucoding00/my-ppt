# -*- coding: utf-8 -*-
"""组件候选总览：把每个候选的整页渲染结果内联进一张自包含的 HTML。

产物 out/candidates/components-overview.html 不依赖任何外部文件，可以直接发给别人打开。
每页仍是 1280×720 的真实渲染（与 out/candidates/components/ 下的单页一致），
只是按容器宽度等比缩小；展开「HTML 骨架与 CSS」可以看到契约里的结构与样式。
"""
from __future__ import annotations

import html
import re
from pathlib import Path

from tools.candidates import contracts, render

TEMPLATE = Path(__file__).with_name("overview.template.html")
_ID_RE = re.compile(r'\sid="slide(?:Container|Content)"')
_BODY_RE = re.compile(r"^<body>(.*)</body></html>\s*$", re.S)


def slide_html(body: str) -> str:
    """整页 body 片段 → 可内联的幻灯片（去掉会重复的 id）。"""
    inner = _BODY_RE.match(body.strip())
    return _ID_RE.sub("", inner.group(1) if inner else body)


def write_overview(path: Path, links: bool = True) -> Path:
    """links=False 时不写「原尺寸打开」（用于提交到仓库的单文件副本，它旁边没有单页文件）。"""
    items = contracts.load("components")
    nav, sections, css = [], [], []
    for c in items:
        pages = render.render_component(c)
        css.append(f'/* {c["id"]} {c["name"]} */\n{c["css"].strip()}')
        nav.append(f'<a href="#{c["id"]}">{c["id"]} {html.escape(c["name"])}</a>')
        views = "".join(
            f'<figure class="ov-view"><div class="ov-stage">{slide_html(p["body"])}</div>'
            f'<figcaption class="ov-cap"><span>{html.escape(p["context"])} 版式 · 1280×720</span>'
            + (f'<a href="components/{c["id"]}-{c["key"]}-{p["context"]}.html" target="_blank" '
               f'rel="noopener">原尺寸打开</a>' if links else "")
            + '</figcaption></figure>'
            for p in pages)
        status = c["status"]
        status_label = (f'已入库 · {html.escape(c["formal_code"])}' if status == "formal" else "候选待评")
        sections.append(
            f'<section class="ov-cand" id="{c["id"]}" data-status="{status}">\n'
            f'  <div class="ov-title"><span class="ov-id">{c["id"]}</span>'
            f'<h2>{html.escape(c["name"])}</h2>'
            f'<span class="ov-status ov-status--{status}">{status_label}</span></div>\n'
            f'  <p class="ov-rel">{html.escape(c["relationship"])}</p>\n'
            f'  <p class="ov-meta">关系族：{html.escape(c["family"])}　·　'
            f'适用：{html.escape(c.get("use", ""))}　·　'
            f'不适用：{html.escape(c["not_for"])}</p>\n'
            f'  <div class="ov-views">{views}</div>\n'
            f'  <details class="ov-code"><summary>HTML 骨架与 CSS</summary>\n'
            f'    <h3>HTML</h3><pre><code>{html.escape(c["demo"]["html"].strip())}</code></pre>\n'
            f'    <h3>CSS</h3><pre><code>{html.escape(c["css"].strip())}</code></pre>\n'
            f'  </details>\n</section>')
    page = (TEMPLATE.read_text(encoding="utf-8")
            .replace("/*BASE_CSS*/", render.BASE_CSS)
            .replace("/*SHELL_CSS*/", render.SHELL_CSS)
            .replace("/*COMPONENT_CSS*/", "\n".join(css))
            .replace("__COUNT__", str(len(items)))
            .replace("__FORMAL__", str(sum(c["status"] == "formal" for c in items)))
            .replace("__PENDING__", str(sum(c["status"] == "candidate" for c in items)))
            .replace("<!--NAV-->", "".join(nav))
            .replace("<!--SECTIONS-->", "\n".join(sections)))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    return path
