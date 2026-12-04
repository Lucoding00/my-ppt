# -*- coding: utf-8 -*-
"""无头浏览器渲染检查：按 1280×720 打开页面，查溢出、裁切、出界、小字号和控制台报错。

    pip install playwright && playwright install chromium
    python -m tools.candidates.render_check out/candidates/layouts/*.html

沙箱里没有 Playwright 自带的浏览器时，用环境变量指到别的 Chromium：
    MYPPT_CHROMIUM=/path/to/chromium
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ARGS = ["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
        "--hide-scrollbars", "--font-render-hinting=none"]
MIN_FONT_PX = 12          # 9pt
TOLERANCE = 2             # 允许的亚像素误差

PROBE = r"""() => {
  const slide = document.querySelector('#slideContainer');
  if (!slide) return {fatal: '页面里没有 #slideContainer'};
  const sr = slide.getBoundingClientRect();
  const cw = document.querySelector('#slideContent');
  const out = {
    size: [Math.round(sr.width), Math.round(sr.height)],
    page: [cw.scrollWidth - cw.clientWidth, cw.scrollHeight - cw.clientHeight],
    clipped: [], spill: [], text: [], oob: [], tiny: [],
  };
  const desc = el => {
    const parts = []; let n = el;
    while (n && n.nodeType === 1 && parts.length < 4) {
      let s = n.tagName.toLowerCase();
      if (n.id) s += '#' + n.id;
      else if (n.classList.length) s += '.' + [...n.classList].slice(0, 2).join('.');
      parts.unshift(s); n = n.parentElement;
    }
    return parts.join('>');
  };
  const clippedBy = el => {
    let n = el.parentElement;
    while (n && n !== slide) {
      const o = getComputedStyle(n);
      if (o.overflowX !== 'visible' || o.overflowY !== 'visible') return true;
      n = n.parentElement;
    }
    return false;
  };
  for (const el of slide.querySelectorAll('*')) {
    if (el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (!r.width && !r.height) continue;
    const hidden = cs.overflowX !== 'visible' || cs.overflowY !== 'visible';
    // 1. 自身 overflow 把内容切掉
    if (cs.overflowX !== 'visible' && el.scrollWidth - el.clientWidth > 2)
      out.clipped.push([desc(el), el.scrollWidth - el.clientWidth, 0]);
    if (cs.overflowY !== 'visible' && el.scrollHeight - el.clientHeight > 2)
      out.clipped.push([desc(el), 0, el.scrollHeight - el.clientHeight]);
    // 2. 在流子元素顶出父级内容框（绝对定位的装饰件不算）
    if (cs.display !== 'inline') {
      const padLeft = r.left + parseFloat(cs.borderLeftWidth);
      const padTop = r.top + parseFloat(cs.borderTopWidth);
      const padRight = padLeft + el.clientWidth, padBottom = padTop + el.clientHeight;
      let sx = 0, sy = 0;
      for (const child of el.children) {
        const ccs = getComputedStyle(child);
        if (ccs.position === 'absolute' || ccs.position === 'fixed' || ccs.display === 'none') continue;
        const cr = child.getBoundingClientRect();
        sx = Math.max(sx, cr.right - padRight, padLeft - cr.left);
        sy = Math.max(sy, cr.bottom - padBottom, padTop - cr.top);
      }
      if (sx > 2 || sy > 2) out.spill.push([desc(el), Math.round(sx), Math.round(sy)]);
    }
    // 3. 文字比自己的框宽 / 高（行高小于字号的正常溢出不算）
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (hasText) {
      const fs = parseFloat(cs.fontSize);
      if (fs < 12) out.tiny.push([desc(el), cs.fontSize]);
      if (!hidden) {
        // scrollWidth/Height 包含 ::before / ::after（连线、虚线圈等装饰）；
        // 它们合法地伸出自身时不能误报文字溢出。只量真实文本节点的字形行框。
        const left = r.left + parseFloat(cs.borderLeftWidth), top = r.top + parseFloat(cs.borderTopWidth);
        const right = left + (el.clientWidth || r.width), bottom = top + (el.clientHeight || r.height);
        let tx = 0, ty = 0;
        for (const node of el.childNodes) {
          if (node.nodeType !== Node.TEXT_NODE || !node.textContent.trim()) continue;
          const range = document.createRange(); range.selectNodeContents(node);
          for (const line of range.getClientRects()) {
            tx = Math.max(tx, left - line.left, line.right - right);
            ty = Math.max(ty, top - line.top, line.bottom - bottom);
          }
          range.detach();
        }
        if (tx > 2) out.text.push([desc(el), Math.round(tx), 0]);
        if (ty > Math.max(6, fs * 0.25)) out.text.push([desc(el), 0, Math.round(ty)]);
      }
    }
    // 4. 超出画布
    if (!clippedBy(el)) {
      const over = Math.max(sr.left - r.left, sr.top - r.top, r.right - sr.right, r.bottom - sr.bottom);
      if (over > 1) out.oob.push([desc(el), Math.round(over)]);
    }
  }
  return out;
}"""


def summarize(data: dict, console: list[str]) -> dict:
    issues = []
    if data.get("fatal"):
        return {"ok": False, "issues": [data["fatal"]], "console": console}
    if data["size"] != [1280, 720]:
        issues.append(f"画布尺寸 {data['size'][0]}×{data['size'][1]}，应为 1280×720")
    dx, dy = data["page"]
    if dx > TOLERANCE or dy > TOLERANCE:
        issues.append(f"内容区溢出 {dx}×{dy}px")
    labels = {"clipped": "内容被裁切", "spill": "子块顶出容器", "text": "文字溢出"}
    for key, label in labels.items():
        for el, dx, dy in data[key][:8]:
            issues.append(f"{label} {el}（{dx}×{dy}px）")
    for el, over in data["oob"][:8]:
        issues.append(f"超出画布 {el}（{over}px）")
    for el, size in data["tiny"][:8]:
        issues.append(f"字号过小 {el}（{size}）")
    issues += [f"控制台 {msg}" for msg in console]
    return {"ok": not issues, "issues": issues, "console": console}


def check_pages(pages: list[dict], *, chromium: str | None = None) -> dict:
    """pages: [{"id": str, "file": Path, "shot": Path | None}] → {id: 结果}"""
    from playwright.sync_api import sync_playwright

    exe = chromium or os.environ.get("MYPPT_CHROMIUM")
    launch = {"headless": True, "args": ARGS}
    if exe:
        launch["executable_path"] = exe
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(**launch)
        for item in pages:
            page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
            console = []
            page.on("console", lambda m: console.append(f"{m.type}: {m.text}")
                    if m.type in ("error", "warning") else None)
            page.on("pageerror", lambda e: console.append(f"pageerror: {e}"))
            page.goto(item["file"].resolve().as_uri())
            page.evaluate("() => document.fonts.ready")
            data = page.evaluate(PROBE)
            if item.get("shot"):
                item["shot"].parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(item["shot"]))
            page.close()
            results[item["id"]] = summarize(data, console)
        browser.close()
    return results


def main(argv: list[str]) -> int:
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    results = check_pages([{"id": f.stem, "file": f, "shot": None} for f in files])
    for name, res in results.items():
        print(f"{'通过' if res['ok'] else '不通过'}  {name}")
        for issue in res["issues"]:
            print(f"    ✗ {issue}")
    return 0 if all(r["ok"] for r in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
