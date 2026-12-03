# -*- coding: utf-8 -*-
"""评审册：把候选条目写进模板，生成 out/candidates/index.html。"""
from __future__ import annotations

import json
from pathlib import Path

TEMPLATE = Path(__file__).with_name("gallery.template.html")


def write_gallery(entries: list[dict], out_dir: Path) -> Path:
    page = TEMPLATE.read_text(encoding="utf-8").replace(
        "/*DATA*/[]", json.dumps(entries, ensure_ascii=False))
    path = out_dir / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    return path
