# -*- coding: utf-8 -*-
"""输入驱动生成器：新版正文 Markdown → 合并 HTML；兼容旧结构化输入。

用法：
    python -m tools.gen_from_inputs                # 读 inputs/v2，写 out/composed
    python -m tools.gen_from_inputs --in inputs/v2 --out out/composed
"""
from __future__ import annotations

import argparse
import pathlib
import re

from bs4 import BeautifulSoup

from myppt.layouts import compose
from tools.validate import COMPONENT_MAP, check
from tools.wrap_page import wrap

ROOT = pathlib.Path(".")


# ── 解析输入 ──────────────────────────────────────────────────
def parse_front(text: str) -> tuple[dict, str]:
    meta: dict[str, str] = {}
    if text.startswith("---"):
        _, fm, rest = text.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        return meta, rest
    return meta, text


SECTION_RE = re.compile(r"^##\s+(?P<title>.+?)\s*\[(?P<attrs>[^\]]+)\]\s*$")


def parse_sections(body: str) -> list[dict]:
    sections: list[dict] = []
    cur = None
    for raw in body.splitlines():
        line = raw.rstrip()
        m = SECTION_RE.match(line)
        if m:
            attrs = dict(a.split("=", 1) for a in m.group("attrs").split())
            cur = {"title": m.group("title"), "slot": attrs.get("slot", ""),
                   "comp": attrs.get("comp", "numlist"), "rows": []}
            sections.append(cur)
        elif line.startswith("- ") and cur is not None:
            cells = [c.strip() for c in line[2:].split("|")]
            cur["rows"].append(cells)
    return sections


# ── 组件渲染 ──────────────────────────────────────────────────
def numwall(rows, strip=False):
    items = "".join(
        '<div class="ppt-numwall__item"><div class="ppt-numwall__num">%s'
        '<span class="ppt-numwall__unit">%s</span></div>'
        '<div class="ppt-numwall__label">%s</div></div>'
        % (r[0], r[1] if len(r) > 1 else "", r[2] if len(r) > 2 else "") for r in rows)
    cls = "ppt-numwall ppt-numwall--strip" if strip else "ppt-numwall"
    return '<div class="%s">%s</div>' % (cls, items)


def numlist(rows, rail=False):
    items = "".join(
        '<div class="ppt-numlist__item"><div class="ppt-numlist__no">%02d</div>'
        '<div class="ppt-numlist__body"><div class="ppt-numlist__name">%s</div>'
        '<div class="ppt-numlist__desc">%s</div></div></div>'
        % (i, r[0], r[1] if len(r) > 1 else "") for i, r in enumerate(rows, 1))
    cls = "ppt-numlist ppt-numlist--rail" if rail else "ppt-numlist"
    return '<div class="%s">%s</div>' % (cls, items)


def timeline(rows):
    items = "".join(
        '<div class="ppt-data-timeline__item" style="flex:1 1 auto;min-height:0;">'
        '<span class="ppt-data-timeline__node">%d</span><div class="ppt-data-timeline__body">'
        '<div class="ppt-data-timeline__time">%s</div><div class="ppt-data-timeline__title">%s</div>'
        '<div class="ppt-data-timeline__desc">%s</div></div></div>'
        % (i, r[0], r[1], r[2] if len(r) > 2 else "") for i, r in enumerate(rows, 1))
    return '<div class="ppt-data-timeline" style="flex:1 1 auto;min-height:0;">%s</div>' % items


def hub(rows):
    core, sub = rows[0][0], rows[0][1] if len(rows[0]) > 1 else ""
    nodes = "".join(
        '<div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon %s ppt-icon--ink"></div>'
        '<b>%s</b><small>%s</small><small>%s</small></div>'
        % (r[0], r[1], r[2] if len(r) > 2 else "", r[3] if len(r) > 3 else "") for r in rows[1:])
    return ('<div class="ppt-hub-spokes" style="flex:1 1 auto;min-height:0">'
            '<div class="ppt-hub-spokes__core">%s<small>%s</small></div>%s</div>' % (core, sub, nodes))


def steps(rows):
    body = "".join(
        '<div class="ppt-capability-steps__step" style="display:flex;flex-direction:column">'
        '<span class="ppt-capability-steps__stage">%s · %s</span>'
        '<span class="ppt-capability-steps__gain">%s</span></div>'
        % (r[0], r[1], r[2] if len(r) > 2 else "") for r in rows)
    return ('<div class="ppt-capability-steps" style="flex:1 1 auto;min-height:0;align-items:stretch">'
            '%s</div>' % body)


def arch(rows, label_w="62pt"):
    layers: list[tuple[str, list]] = []
    for r in rows:
        layer, cell, desc = r[0], r[1], (r[2] if len(r) > 2 else "")
        if not layers or layers[-1][0] != layer:
            layers.append((layer, []))
        layers[-1][1].append((cell, desc))
    body = "".join(
        '<div class="ppt-arch__layer"><div class="ppt-arch__label">%s</div><div class="ppt-arch__cells">%s</div></div>'
        % (name, "".join('<div class="ppt-arch__cell"><div class="ppt-arch__name">%s</div>'
                         '<div class="ppt-arch__desc">%s</div></div>' % c for c in cells))
        for name, cells in layers)
    return ('<div class="ppt-arch" style="flex:1 1 auto;min-height:0;--arch-label-w:%s">'
            '<div class="ppt-arch__main">%s</div></div>' % (label_w, body))


def tree(rows):
    root = rows[0][0]
    leaves = []
    for r in rows[1:]:
        name = r[0]
        hi = name.startswith("*")
        leaves.append((name.lstrip("* ").strip(), r[1] if len(r) > 1 else "", hi))
    body = "".join(
        '<div class="ppt-tree__leaf" style="flex:1 1 0;justify-content:flex-start">'
        '<div class="ppt-tree__box%s"><div class="ppt-tree__name">%s</div>'
        '<div class="ppt-tree__desc">%s</div></div></div>'
        % (" ppt-tree__box--hi" if hi else "", n, d) for n, d, hi in leaves)
    return ('<div class="ppt-tree" style="flex:0 0 auto;margin:auto 0">'
            '<div class="ppt-tree__root">%s</div><div class="ppt-tree__stem"></div>'
            '<div class="ppt-tree__branches" style="flex:0 0 auto">%s</div></div>' % (root, body))


def chart_bar(rows, cid: str, title: str):
    """ECharts 横向条形占位图：rows = [(名称, 数值), ...]，@source 行为脚注。"""
    data = [(r[0], float(r[1])) for r in rows if not r[0].startswith("@")]
    source = next((r[1] if len(r) > 1 else r[0].lstrip("@source ").strip()
                   for r in rows if r[0].startswith("@source")), "")
    cats = ", ".join("'%s'" % n for n, _ in data)
    vals = ", ".join("%g" % v for _, v in data)
    names = "、".join(n for n, _ in data)
    bars = "".join(
        '<div style="flex:1 1 auto;min-height:0;display:flex;align-items:center;gap:12px">'
        '<div style="flex:0 0 186px;font-size:13px;color:#1D1D1A">%s</div>'
        '<div style="flex:1 1 auto;min-height:0;background:#F2F2F2">'
        '<div style="width:%d%%;padding:9px 0;background:#C00000"></div></div>'
        '<div style="flex:0 0 56px;font-size:12px;color:#999">序位 %d</div></div>'
        % (n, int(v / max(x for _, x in data) * 100), len(data) + 1 - int(v)) for n, v in data)
    bars = ('<div style="flex:1 1 auto;min-height:0;display:flex;flex-direction:column">%s</div>' % bars)
    html = ('<div class="chart-box" style="flex:1 1 auto;min-height:0">'
            '<div class="chart-dom" id="%s" style="display:flex;flex-direction:column">%s</div>'
            '<div class="text-xs" style="margin-top:6px;color:#999">数据来源：%s</div></div>'
            % (cid, bars, source))
    js = ('<script>window.charts = window.charts || [];(function(){'
          'var el = document.getElementById("%s");if(!el || !window.echarts){return;}'
          'el.innerHTML = "";var c = echarts.init(el);'
          'c.setOption({animation:false,grid:{left:196,right:56,top:10,bottom:10},'
          'xAxis:{type:"value",max:%g,splitLine:{show:false},axisLabel:{show:false},axisLine:{show:false},axisTick:{show:false}},'
          'yAxis:{type:"category",inverse:true,data:[%s],axisTick:{show:false},'
          'axisLine:{lineStyle:{color:"#C2C2C2"}},axisLabel:{color:"#1D1D1A",fontSize:13}},'
          'series:[{type:"bar",data:[%s],barWidth:16,itemStyle:{color:"#C00000"},'
          'label:{show:true,position:"right",color:"#666",fontSize:12,formatter:"序位 {b}"}}]});'
          'window.charts.push(c);})();</script>'
          % (cid, max(v for _, v in data), cats, vals))
    return html, js


def note(rows):
    """口径 / 来源小注，贴到面板底部"""
    text = rows[0][0] if rows else ""
    return ('<div class="text-xs" style="margin-top:auto;padding-top:8px;color:#8a8a8a">%s</div>' % text)


RENDER = {
    "numwall": lambda rows: numwall(rows),
    "numwall:strip": lambda rows: numwall(rows, strip=True),
    "numlist": lambda rows: numlist(rows),
    "numlist:rail": lambda rows: numlist(rows, rail=True),
    "timeline": timeline,
    "hub": hub,
    "steps": steps,
    "tree": tree,
}


def head(title: str, color: str = "#C00000") -> str:
    return ('<div class="text-sm" style="flex:0 0 auto;margin-bottom:10px;font-weight:700;'
            'font-size:16px;letter-spacing:.04em;color:%s">%s</div>' % (color, title))


HEAD_COMPS = {"numlist": "#C00000", "numlist:rail": "#C00000", "hub": "#C00000",
              "steps": "#C00000", "tree": "#1D1D1A", "arch": "#1D1D1A", "chart:bar": "#1D1D1A"}


def panel(inner: str, pad: str = "18px 20px") -> str:
    return ('<div class="layout-panel" style="flex:1 1 auto;min-height:0;display:flex;'
            'flex-direction:column;padding:%s">%s</div>' % (pad, inner))


def build_page(md_text: str) -> tuple[str, str, dict]:
    meta, body = parse_front(md_text)
    sections = parse_sections(body)
    scripts: list[str] = []
    cid = "chart" + meta.get("page", "0").zfill(2)
    for s in sections:
        if s["comp"] == "arch":
            s["html"] = arch(s["rows"], meta.get("arch_label", "62pt"))
        elif s["comp"] == "chart:bar":
            s["html"], js = chart_bar(s["rows"], cid, s["title"])
            scripts.append(js)
        elif s["comp"] == "note":
            s["html"] = note(s["rows"])
        else:
            s["html"] = RENDER[s["comp"]](s["rows"])
        if s["comp"] in HEAD_COMPS and s["title"]:
            s["html"] = head(s["title"], HEAD_COMPS[s["comp"]]) + s["html"]

    slots: dict[str, list[str]] = {}
    for s in sections:
        slots.setdefault(s["slot"], []).append(s["html"])

    inner = ""
    for name, parts in slots.items():
        pad = "10px 4px" if any("ppt-numwall" in p and "strip" in p for p in parts) else "16px 18px"
        inner += '<div data-slot="%s">%s</div>' % (name, panel("".join(parts), pad))

    summary = meta.get("summary", "")
    lede = ('<div class="text-sm" style="color:#666;margin-top:4px;font-size:14px;line-height:1.4">%s</div>'
            % summary) if summary else ""
    layout = meta["layout"]
    header = ('<div class="slide-header"><div class="slide-kicker">%s</div>'
            '<div class="main-title">%s</div>%s</div>' % (meta.get("kicker", ""), meta.get("title", ""), lede))
    page = ('<body><div id="slideContainer" class="slide-container">'
            '<div id="slideContent" class="content-wrapper">%s'
            '<div class="row row-main" data-layout="%s">%s</div>%s</div></div></body>'
            % (header, layout, inner, "".join(scripts)))
    return page, layout, meta


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="indir", default="inputs/v2")
    ap.add_argument("--out", dest="outdir", default="out/composed")
    args = ap.parse_args()

    indir, outdir = pathlib.Path(args.indir), pathlib.Path(args.outdir)
    sources = sorted(indir.glob("p[0-9][0-9].md"))
    if sources and all(f.read_text(encoding="utf-8-sig").lstrip().startswith("## ") for f in sources):
        from tools.gen_plain_deck import generate_deck
        generate_deck(indir, outdir)
        return

    outdir.mkdir(parents=True, exist_ok=True)
    css = ""
    try:
        css = ((ROOT / "assets/base-shell.css").read_text(encoding="utf-8-sig")
               + (ROOT / "assets/components-v2.css").read_text(encoding="utf-8-sig"))
    except Exception:
        pass

    ok, bad = [], []
    for f in sorted(indir.glob("p*.md")):
        try:
            page, layout, meta = build_page(f.read_text(encoding="utf-8"))
        except Exception as exc:
            bad.append((f.stem, "parse: %s" % exc))
            continue
        soup = BeautifulSoup(page, "html.parser")
        used = sorted(code for code, roots in COMPONENT_MAP.items()
                      if any(soup.select_one("." + r) for r in roots))
        decl = " ".join(c + "=yes" for c in used) or "none"
        page = page.replace("<body>", "<body><!-- components: %s -->" % decl, 1)
        rows = meta.get("rows")
        weights = tuple(float(x) for x in rows.split(",")) if rows else None
        try:
            composed, chosen = compose(page, layout, row_weights=weights)
        except Exception as exc:
            bad.append((f.stem, "compose: %s" % exc))
            continue
        errors = check(composed).errors
        if errors:
            bad.append((f.stem, errors))
            continue
        (outdir / ("body-%s.html" % f.stem)).write_text(composed, encoding="utf-8")
        (outdir / ("page-%s.html" % f.stem)).write_text(wrap(composed, css), encoding="utf-8")
        ok.append((f.stem, chosen, decl))

    print("OK", len(ok))
    for row in ok:
        print("  ", row)
    print("BAD", len(bad))
    for row in bad:
        print("  ", row[0], row[1] if isinstance(row[1], str) else row[1][:4])


if __name__ == "__main__":
    main()
