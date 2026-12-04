# -*- coding: utf-8 -*-
"""版式候选共享的正式组件样例和占位图元。

正式组件从 Playbook 读取，不复制或修改组件定义；占位图元只展示区域用途，
不暗示图中的多个独立样例在业务上相互关联。
"""
from __future__ import annotations

from tools import validate
from tools.selection_board import parse_playbook


def primitives() -> dict[str, dict[str, str]]:
    # 延迟导入，避免 blocks 的 fixture 渲染器与本模块循环依赖。
    from tools.candidates.blocks import b_callout, b_deflist, b_facts, b_note, b_numlist, b_quote

    return {
        "$summary": {"name": "结论条", "html": b_callout({
            "mark": "结论", "size": "sm", "text": "一句话说明本页结论（示意）。"})},
        "$action": {"name": "行动条", "html": b_callout({
            "mark": "行动", "size": "sm", "text": "写明下一步、责任人与时间（示意）。"})},
        "$pre": {"name": "前提提示", "html": b_callout({
            "mark": "前提", "size": "sm", "text": "填写必要条件或适用范围（示意）。"})},
        "$follow": {"name": "后续提示", "html": b_callout({
            "mark": "后续", "size": "sm", "text": "填写对应步骤或检查事项（示意）。"})},
        "$note": {"name": "简短注释", "html": b_note({
            "text": "提示：示意排版，内容按素材填写。"})},
        "$facts": {"name": "两项说明", "html": b_facts({
            "title": "补充说明", "rows": [["依据", "填写主图的支持信息。"],
                                              ["边界", "说明范围与使用口径。"]]})},
        "$context": {"name": "背景与对象", "html": b_facts({
            "title": "阅读提示", "rows": [["背景", "交代相关前提。"],
                                              ["对象", "明确讨论的范围。"]]})},
        "$list": {"name": "两条要点", "html": b_numlist({
            "items": [["阅读重点", "概括需要关注的内容。"], ["使用边界", "注明前提或限制。"]]})},
        "$numbers": {"name": "两项指标", "html": b_deflist({
            "size": 22, "rows": [["指标一（示例）", ["02", "项"]],
                                  ["指标二（示例）", ["03", "项"]]]})},
        "$quote": {"name": "引述与来源", "html": b_quote({
            "text": "此处放入可核实的原文。", "by": "来源：待填写", "size": 16})},
    }


def formal_components() -> dict[str, dict[str, str]]:
    sections = parse_playbook()
    if set(sections) != set(validate.ACTIVE):
        raise ValueError("版式样例需要覆盖与正式注册一致的 Playbook 骨架")
    return {code: {"name": item["name"], "html": item["html"]}
            for code, item in sections.items()}


def fixture(ref: str) -> str:
    pool = primitives() if ref.startswith("$") else formal_components()
    if ref not in pool:
        raise ValueError(f"未知版式样例 {ref!r}")
    return pool[ref]["html"]
