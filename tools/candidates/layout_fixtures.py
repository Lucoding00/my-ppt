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
        "$ops_read": {"name": "流程阅读提示", "html": b_numlist({
            "items": [["顺着流程", "先看受理、审批与交接。"],
                      ["定位问题", "再看状态、责任与风险。"],
                      ["核对口径", "两张示意图需分别核验。"]]})},
        "$ops_next": {"name": "处置复核", "html": b_facts({
            "title": "处置与复核", "rows": [["处置", "逐项明确动作和责任人。"],
                                              ["复核", "约定反馈时点与升级条件。"]]})},
        "$data_read": {"name": "数据阅读提示", "html": b_numlist({
            "items": [["明确来源", "先确认数据的采集边界。"],
                      ["检查加工", "再看清洗、汇总与供数。"],
                      ["核实使用", "分别核对去向和访问权限。"]]})},
        "$data_check": {"name": "数据核验", "html": b_facts({
            "title": "使用前核验", "rows": [["口径", "统一字段定义与统计时点。"],
                                              ["权限", "按对象和用途核对授权。"]]})},
        "$data_check4": {"name": "四项数据核验", "html": b_facts({
            "title": "数据核验清单", "rows": [["来源", "逐项核对数据出处。"],
                                                ["口径", "对齐字段定义和时点。"],
                                                ["权限", "确认对象与使用范围。"],
                                                ["留痕", "记录处理和复核结果。"]]})},
        "$risk_read": {"name": "风险阅读提示", "html": b_numlist({
            "items": [["确认对象", "辨明评估的风险与场景。"],
                      ["查看等级", "对照影响、可能性或优先级。"],
                      ["核实行动", "区分示意排序与实际决策。"]]})},
        "$risk_check": {"name": "风险复核", "html": b_facts({
            "title": "评估边界", "rows": [["风险", "先核对事件与影响范围。"],
                                              ["处置", "明确责任、时点和复核方式。"]]})},
        "$metric_read": {"name": "指标阅读提示", "html": b_numlist({
            "items": [["先看口径", "注明对象、单位和时点。"],
                      ["再看差异", "区分实际值与比较基准。"],
                      ["最后核验", "独立示例不代表同一数据集。"]]})},
        "$metric_check": {"name": "指标口径", "html": b_facts({
            "title": "指标核验", "rows": [["数值", "检查数值、单位与图形刻度。"],
                                              ["来源", "填写资料来源与观察周期。"]]})},
        "$release_read": {"name": "上线阅读提示", "html": b_numlist({
            "items": [["分批发布", "先读每批的比例与观察项。"],
                      ["核对排期", "确认负责人、时点与依赖。"],
                      ["准备回退", "明确停止条件和复核方式。"]]})},
        "$review_read": {"name": "对照阅读提示", "html": b_numlist({
            "items": [["确认前提", "先检查比较对象是否可比。"],
                      ["观察结果", "分别阅读两组的实际变化。"],
                      ["避免推断", "观察到差异不等于已证明因果。"]]})},
        "$impact_read": {"name": "影响路径提示", "html": b_numlist({
            "items": [["界定起点", "明确变化及受影响的对象。"],
                      ["区分路径", "分别核对直接与间接作用。"],
                      ["核验依据", "示例各自独立，关系须有证据。"]]})},
        "$channel_read": {"name": "渠道与路由提示", "html": b_numlist({
            "items": [["区分渠道", "先确认覆盖的对象与环节。"],
                      ["核对条件", "判断分支是否互斥且完整。"],
                      ["检查关联", "两张示例独立，不能直接推导。"]]})},
        "$cause_read": {"name": "归因与改进提示", "html": b_numlist({
            "items": [["明确问题", "界定现象与观察范围。"],
                      ["核实原因", "区分待验证与已证实的因素。"],
                      ["跟进改进", "按循环检查结果并复盘。"]]})},
        "$strategy_check": {"name": "排序边界", "html": b_facts({
            "title": "排序边界", "rows": [["依据", "核对排序维度与判断标准。"],
                                          ["限制", "明确适用范围和复核时间。"]]})},
        "$example_scope": {"name": "独立样例提示", "html": band(
            "示意", "图中组件来自不同样例，数值与口径请分别核验。")},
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
