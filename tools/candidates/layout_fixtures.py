# -*- coding: utf-8 -*-
"""版式候选共享的正式组件样例和占位图元。

正式组件从 Playbook 读取，不复制或修改组件定义。辅助图元提供不同内容密度，
只说明各区域可以承载什么；多个独立示例不暗示业务关联或真实业务事实。
"""
from __future__ import annotations

from tools import validate
from tools.selection_board import parse_playbook


def primitives() -> dict[str, dict[str, str]]:
    # 延迟导入，避免 blocks 的 fixture 渲染器与本模块循环依赖。
    from tools.candidates.blocks import (
        b_callout, b_deflist, b_facts, b_lines, b_note, b_numlist, b_quote,
    )

    def band(mark: str, text: str) -> str:
        # 短带使用正常行高和内边距，而不是拉伸正式组件填满槽位。
        return b_callout({"mark": mark, "size": "md", "text": text,
                          "style": "font-size:17px;padding:15px 16px;"})

    return {
        "$summary": {"name": "结论条", "html": band(
            "结论", "用一句话概括核心判断，并注明适用范围。")},
        "$action": {"name": "行动条", "html": band(
            "行动", "明确下一步、责任人与时间，并约定复核方式。")},
        "$pre": {"name": "前提提示", "html": b_callout({
            "mark": "前提", "size": "sm", "text": "填写必要条件或适用范围（示意）。"})},
        "$follow": {"name": "后续提示", "html": b_callout({
            "mark": "后续", "size": "sm", "text": "填写对应步骤或检查事项（示意）。"})},
        "$pre_scope": {"name": "前提 · 对象范围", "html": band(
            "对象", "先明确讨论对象与适用范围。")},
        "$pre_basis": {"name": "前提 · 资料口径", "html": band(
            "口径", "先对齐资料来源与观察周期。")},
        "$follow_verify": {"name": "后续 · 复核", "html": band(
            "复核", "核对前提与内容是否一致。")},
        "$follow_owners": {"name": "后续 · 分工", "html": band(
            "分工", "列出责任人及协作接口。")},
        "$follow_track": {"name": "后续 · 跟进", "html": band(
            "跟进", "约定时点并记录处理结果。")},
        "$note": {"name": "简短注释", "html": b_note({
            "text": "提示：示意排版，内容按素材填写。"})},
        "$context": {"name": "两项背景", "html": b_facts({
            "title": "阅读背景", "rows": [["背景", "交代问题与分析目的。"],
                                              ["对象", "明确对象及适用范围。"]]})},
        "$facts": {"name": "两项依据", "html": b_facts({
            "title": "依据与口径", "rows": [["依据", "标明来源与主要假设。"],
                                              ["边界", "注明统计范围与限制。"]]})},
        "$context3": {"name": "三项背景", "html": b_facts({
            "title": "背景与范围", "rows": [["背景", "交代问题与目的"],
                                              ["对象", "明确对象和范围"],
                                              ["焦点", "列出关注的问题"]]})},
        "$facts3": {"name": "三项依据", "html": b_facts({
            "title": "依据与边界", "rows": [["来源", "标注资料来源"],
                                              ["口径", "对齐定义和时点"],
                                              ["限制", "说明假设与边界"]]})},
        "$context4": {"name": "四项背景", "html": b_facts({
            "title": "背景与对象", "rows": [["背景", "说明问题的来由与目的"],
                                              ["对象", "明确本次讨论涉及的范围"],
                                              ["目标", "指出需要回答的关键问题"],
                                              ["时点", "标明观察周期与比较起点"]]})},
        "$facts4": {"name": "四项依据", "html": b_facts({
            "title": "依据与边界", "rows": [["依据", "保留可追溯的材料来源"],
                                              ["口径", "统一指标定义与观察时点"],
                                              ["范围", "说明样本和适用对象"],
                                              ["限制", "列出假设及待验证事项"]]})},
        "$scope3": {"name": "背景三行", "html": b_lines({
            "rows": [["讨论背景", "交代问题与目的。"],
                     ["覆盖范围", "明确对象和场景。"],
                     ["关注重点", "提出待回答的问题。"]]})},
        "$evidence3": {"name": "依据三行", "html": b_lines({
            "rows": [["判断依据", "标明材料出处。"],
                     ["资料口径", "对齐范围与时点。"],
                     ["使用边界", "列出假设与限制。"]]})},
        "$list": {"name": "两条要点", "html": b_numlist({
            "items": [["阅读重点", "概括判断与关键关系。"],
                      ["使用边界", "注明前提和限制条件。"]]})},
        "$reading3": {"name": "三步阅读", "html": b_numlist({
            "items": [["识别对象", "先明确对象与分析范围。"],
                      ["梳理关系", "区分节点与作用方向。"],
                      ["核对依据", "检查来源、时点与口径。"]]})},
        "$boundary3": {"name": "三项核验", "html": b_numlist({
            "items": [["明确前提", "列出判断成立的条件。"],
                      ["对齐口径", "检查定义、范围与时点。"],
                      ["说明限制", "标记暂未覆盖的部分。"]]})},
        "$actions3": {"name": "三步跟进", "html": b_numlist({
            "items": [["明确动作", "列出需要推进的事项。"],
                      ["落实分工", "逐项标注责任与接口。"],
                      ["跟进结果", "约定时点并记录反馈。"]]})},
        "$review4": {"name": "四步检查", "html": b_numlist({
            "items": [["界定对象", "确认分析对象与适用范围。"],
                      ["梳理关系", "区分主要节点和作用方向。"],
                      ["核对依据", "保留来源、时点与统计口径。"],
                      ["明确行动", "注明责任、时点与复核方式。"]]})},
        "$status": {"name": "资料状态示意", "html": b_deflist({
            "size": 22, "rows": [["资料来源", "待填写"], ["统计口径", "待核对"]]})},
        "$numbers": {"name": "两项指标示例", "html": b_deflist({
            "size": 22, "rows": [["指标一（示例）", ["02", "项"]],
                                  ["指标二（示例）", ["03", "项"]]]})},
        "$quote": {"name": "引述与来源", "html": b_quote({
            "text": "正式表述需要可追溯的依据并注明适用范围，不应将示意内容直接作为结论。",
            "by": "示意文字 · 非真实引文，使用时请替换", "size": 16})},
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
