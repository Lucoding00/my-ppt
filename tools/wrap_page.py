#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""body 包成完整单页 HTML（注入 base-shell.css + components-v2.css）

    python tools/wrap_page.py out/body-p01.html
    python tools/wrap_page.py out/body-p*.html          # 批量，每页独立 HTML
    python tools/wrap_page.py out/body-p01.html -o preview.html
    python tools/wrap_page.py out/body-p*.html --multi  # 多页拼成一个可滚动 HTML

body 是 "<body>...</body>" 片段，不含 <!DOCTYPE>/<head>/<style>。
页面内禁止用 height / max-height / overflow，min-height 只允许 0。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_SHELL_PATH = ROOT / "assets" / "base-shell.css"
CSS_PATH = ROOT / "assets" / "components-v2.css"


def bar_script():
    js = (ROOT / "assets/bar-trends.js").read_text(encoding="utf-8-sig")
    return "<script>" + js + "</script>"


def wrap(body: str, css: str) -> str:
    head = (
        "<!DOCTYPE html>\n"
        '<html lang="zh-CN">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>my-ppt</title>\n"
        "<style>\n" + css + "\n</style>\n"
        + bar_script() + "</head>\n"
    )
    return head + body.strip() + "\n"


def _extract_inner(body: str) -> str:
    """从 body 片段中剥掉 <body> / </body></html> 外壳，保留内容。"""
    body = body.strip()
    body = re.sub(r"(?i)^<body[^>]*>", "", body)
    body = re.sub(r"(?i)</body>\s*</html>\s*$", "", body)
    return body.strip()


MULTI_CSS = """
/* ---- 多页总览外壳 ---- */
body {
  background: #EDEDED;
  display: block;
  padding: 40px 0;
}
.slide-wrapper {
  position: relative;
  width: 1280px;
  margin: 0 auto 40px;
}
.slide-label {
  font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
  font-size: 12px;
  color: #999;
  margin-bottom: 6px;
  letter-spacing: .5px;
}
"""


def wrap_multi(bodies: list[tuple[str, str]], css: str) -> str:
    """把多个 body 片段拼成一个可滚动的总览 HTML。

    每页用 .slide-wrapper 包裹并显示页码标签，页间 40px 间距。
    slide-container 本身保持 1280x720，居中展示。
    """
    parts = [
        "<!DOCTYPE html>\n"
        '<html lang="zh-CN">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>my-ppt 多页总览</title>\n"
        "<style>\n" + css + MULTI_CSS + "\n</style>\n"
        + bar_script() + "</head>\n"
        "<body>\n"
    ]
    for label, body in bodies:
        inner = _extract_inner(body)
        parts.append(
            f'<div class="slide-wrapper">\n'
            f'  <div class="slide-label">{label}</div>\n'
            f'  {inner}\n'
            f'</div>\n'
        )
    parts.append("</body>\n</html>\n")
    return "".join(parts)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    ap = argparse.ArgumentParser(description="body 包成单页或多页总览 HTML")
    ap.add_argument("files", nargs="+", help="out/body-pXX.html")
    ap.add_argument("-o", "--out", help="指定输出路径（单文件时）或多页总览路径（--multi 时）")
    ap.add_argument("--multi", action="store_true", help="把所有输入页拼成一个可滚动 HTML")
    args = ap.parse_args(argv)

    base_shell = BASE_SHELL_PATH.read_text(encoding="utf-8")
    components = CSS_PATH.read_text(encoding="utf-8")
    css = base_shell + "\n" + components

    srcs = [Path(f) for f in args.files if Path(f).is_file()]
    for f in args.files:
        if not Path(f).is_file():
            print(f"[包装] {f} 不存在，跳过", file=sys.stderr)

    if not srcs:
        print("没有可用的输入文件", file=sys.stderr)
        return 2

    if args.multi:
        bodies = []
        for src in sorted(srcs):
            label = src.stem.replace("body-", "")
            bodies.append((label, src.read_text(encoding="utf-8")))
        dst = Path(args.out) if args.out else srcs[0].parent / "pages-all.html"
        dst.parent.mkdir(parents=True, exist_ok=True)
        html = wrap_multi(bodies, css)
        dst.write_text(html, encoding="utf-8")
        print(f"{len(srcs)} 页  ->  {dst}  ({len(html)} 字符)")
        return 0

    # 单页模式（原有行为）
    for src in srcs:
        body = src.read_text(encoding="utf-8")
        page = wrap(body, css)
        if args.out and len(srcs) == 1:
            dst = Path(args.out)
        else:
            dst = src.with_name(src.name.replace("body-", "page-", 1))
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(page, encoding="utf-8")
        print(f"{src.name}  ->  {dst}  ({len(page)} 字符)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
