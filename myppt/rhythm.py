#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""跨页节奏：把前几页用过的版式与组件变成下一页的提示语。

流水线对每一页都重新构造 messages（见 pipeline.generate_page），模型看不到
上一页做了什么选择，连续十页容易稳定收敛到 focus / sidebar + B / I / P。
本模块只做三件事：解析一页的实际选择、算视觉签名、拼一段提示语。

不调用模型、不读网络、不改校验规则：提示语只表达版式与选型上的偏好，
结构、色板与数量能不能过，仍由 R01~R43 判定。
"""
from __future__ import annotations

import re

# 页面首部的 `<!-- components: PF=yes SW=yes -->`，字母序，只统计 =yes。
_DECLARED = re.compile(r"<!--\s*components:(.*?)-->", re.S)
_DECLARED_YES = re.compile(r"([A-Z]{2})\s*=\s*yes", re.I)
_LAYOUT = re.compile(r'data-layout="([a-z0-9-]+)"')

# 图元与装饰件不占 R07 的组件名额，是换视觉成本最低的一层。
PRIMITIVES = ("ppt-numwall", "ppt-rankbar", "ppt-numlist", "ppt-deflist",
              "ppt-callout", "ppt-note", "ppt-quote")
DECOS = ("ppt-icon", "ppt-mask", "ppt-fold")
WEIGHTS = ("ppt-wt--primary", "ppt-wt--secondary", "ppt-wt--tertiary")

MAX_NAMES = 6


def _has_class(text: str, name: str) -> bool:
    """类名整词匹配，避免 ppt-numlist 命中 ppt-numlist-x。"""
    return re.search(r'class="[^"]*(?<![\w-])' + name + r'(?![\w-])', text) is not None


def parse_page(body: str) -> dict:
    """取出一页实际使用的版式、组件、图元、装饰件与视觉权重档。"""
    text = body or ""
    declared = _DECLARED.search(text)
    components = (
        sorted({m.group(1).upper() for m in _DECLARED_YES.finditer(declared.group(1))})
        if declared else []
    )
    layout = _LAYOUT.search(text)
    return {
        "layout": layout.group(1) if layout else "",
        "components": components,
        "primitives": [name for name in PRIMITIVES if _has_class(text, name)],
        "decos": [name for name in DECOS if _has_class(text, name)],
        "weight": [name for name in WEIGHTS if name in text],
    }


def signature(page: dict) -> tuple[str, tuple[str, ...], tuple[str, ...]]:
    """视觉签名：版式 + 组件集合 + 图元集合。两页签名相同就是雷同稿。"""
    return (page.get("layout", ""),
            tuple(page.get("components", ())),
            tuple(page.get("primitives", ())))


def is_repeat(page: dict, pages: list[dict]) -> bool:
    """本页是否与前面某一页签名完全一致。"""
    mine = signature(page)
    return any(signature(p) == mine for p in pages)


def _names(items: list[str], limit: int = MAX_NAMES) -> str:
    unique = list(dict.fromkeys(items))
    if len(unique) > limit:
        return "、".join(unique[:limit]) + " 等"
    return "、".join(unique)


def deck_hint(pages: list[dict], *, window: int = 2) -> str:
    """下一页的跨页提示语。还没有前页时返回空串，首页不受任何约束。"""
    if not pages or window <= 0:
        return ""
    recent = pages[-window:]
    last = recent[-1]
    lines = [
        "【跨页节奏】本页是第 %d 页，前面已出 %d 页。" % (len(pages) + 1, len(pages)),
        "下面几条只影响版式与选型偏好；结构、色板与组件数量仍按 §2、§3 与 R01~R43 执行。",
    ]

    layouts = [p.get("layout") or "未标注" for p in recent]
    lines.append(
        "- 版式：最近 %d 页依次用了 %s。本页优先换一个版式；若素材确实只适合 %s，"
        "至少换掉主结构组件，不要整页沿用同一种搭建。" % (len(layouts), " → ".join(layouts), layouts[-1])
    )

    components = [c for p in recent for c in p.get("components", [])]
    if components:
        lines.append(
            "- 组件：最近 %d 页用过 %s。本页与上一页重复的组件不超过 1 类，其余从正式库另选。"
            % (len(recent), _names(components))
        )

    prims = [x for p in recent for x in p.get("primitives", [])]
    decos = [x for p in recent for x in p.get("decos", [])]
    if prims or decos:
        lines.append(
            "- 图元与装饰：最近几页用了 %s。换一组承载同样的信息（两者不占 R07 的组件名额）。"
            % _names(prims + decos)
        )

    weight = last.get("weight") or []
    if weight:
        lines.append(
            "- 视觉权重：上一页用了 %s。本页把主块换到另一个分区，或改用别的档位。"
            % _names(weight)
        )

    return "\n".join(lines)
