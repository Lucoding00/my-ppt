#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""body 包成完整单页 HTML（注入 base-shell.css + components-v2.css）

    python tools/wrap_page.py out/body-p01.html
    python tools/wrap_page.py out/body-p*.html          # 批量
    python tools/wrap_page.py out/body-p01.html -o 棰勮.html

body 是 "<body>...</body>" 片段，不含 <!DOCTYPE>/<head>/<style>。
页面内禁止用 height / max-height / overflow，min-height 只允许 0。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_SHELL_PATH = ROOT / "assets" / "base-shell.css"
CSS_PATH = ROOT / "assets" / "components-v2.css"


def wrap(body: str, css: str) -> str:
    head = (
        "<!DOCTYPE html>\n"
        '<html lang="zh-CN">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>my-ppt</title>\n"
        "<style>\n" + css + "\n</style>\n"
        "</head>\n"
    )
    return head + body.strip() + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="body 包成单页 HTML")
    ap.add_argument("files", nargs="+", help="out/body-pXX.html")
    ap.add_argument("-o", "--out", help="指定输出路径（仅单文件时）")
    args = ap.parse_args(argv)

    base_shell = BASE_SHELL_PATH.read_text(encoding="utf-8")
    components = CSS_PATH.read_text(encoding="utf-8")
    css = base_shell + "\n" + components

    for raw in args.files:
        src = Path(raw)
        if not src.is_file():
            print(f"[包装] {src} 不存在，跳过", file=sys.stderr)
            continue
        body = src.read_text(encoding="utf-8")
        page = wrap(body, css)
        if args.out and len(args.files) == 1:
            dst = Path(args.out)
        else:
            dst = src.with_name(src.name.replace("body-", "page-", 1))
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(page, encoding="utf-8")
        print(f"{src.name}  ->  {dst}  ({len(page)} 字符)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
