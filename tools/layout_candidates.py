# -*- coding: utf-8 -*-
"""Build ten candidate page layouts without touching the production layout set.

The pages use only the existing 22 formal components and the documented
primitives.  Candidate layouts are injected into myppt.layouts in memory, so
the gallery is a review artifact, not a change to the shipped library.
"""
from __future__ import annotations

from html import escape
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bs4 import BeautifulSoup

import myppt.layouts as L
from tools.layout_gallery import (AI, COLUMN, GROW, PANEL, div, facts, label,
                                  lines, panel, prose, stats, timeline)
from tools.validate import COMPONENT_MAP, check

DEST = ROOT / "out" / "layout-candidates"

# --------------------------------------------------------------------------
# 候选版式：行 / 列 / 紧凑带。只加在内存里，供评审页使用。
# --------------------------------------------------------------------------
CANDIDATES = {
    "answer-first": (
        "顶部通栏先给结论，中部三栏列证据，底部紧凑写下一步行动",
        ((("answer", 1),),
         (("evidence1", 1), ("evidence2", 1), ("evidence3", 1)),
         (("action", 1),)),
    ),
    "issue-action": (
        "左侧拆问题与成因，右侧纵向列三项举措，底部通栏定责任",
        ((("issue", 2), (("action1", "action2", "action3"), 3)),
         (("owner", 1),)),
    ),
    "option-decision": (
        "顶部通栏列决策标准，下方两案对照，第三栏给出建议",
        ((("criteria", 1),),
         (("optionA", 1), ("optionB", 1), ("recommendation", 1.1))),
    ),
    "case-proof": (
        "左侧案例过程，右侧结果数据，底部通栏写复制条件",
        ((("case", 2), ("results", 1)),
         (("replication", 1),)),
    ),
    "goal-pillars-metrics": (
        "顶部目标，中部三根支柱，底部指标带收束",
        ((("goal", 1),),
         (("pillar1", 1), ("pillar2", 1), ("pillar3", 1)),
         (("metrics", 1),)),
    ),
    "question-answers": (
        "顶部客户问题，下方两行两列逐条回应",
        ((("question", 1),),
         (("a1", 1), ("a2", 1)),
         (("a3", 1), ("a4", 1))),
    ),
    "panorama-zoom": (
        "上方全貌，中部放大一个重点并列出旁证，底部收一句判断",
        ((("panorama", 1),),
         (("zoom", 2), ("signals", 1)),
         (("insight", 1),)),
    ),
    "process-handoff": (
        "上方端到端流程，中部左列角色交接、右列时效指标，底部写风险",
        ((("process", 1),),
         (("roles", 2), ("metrics", 1)),
         (("risk", 1),)),
    ),
    "gap-path": (
        "顶部左右对照现状与目标，下方左列差距、右列路径",
        ((("now", 1), ("target", 1)),
         (("gap", 1), ("actions", 2))),
    ),
    "closing-actions": (
        "顶部结论，中部左列行动、右列责任，底部时间表收束",
        ((("conclusion", 1),),
         (("actions", 2), ("owners", 1)),
         (("timeline", 1),)),
    ),
    "option-three": (
        "顶部列共同标准，中部三案并排，底部给建议",
        ((("criteria", 1),),
         (("optionA", 1), ("optionB", 1), ("optionC", 1)),
         (("recommendation", 1),)),
    ),
    "score-rubric": (
        "顶部结论，中部左列权重、右侧候选得分，底部落决策",
        ((("answer", 1),),
         (("weights", 1), ("scores", 2)),
         (("decision", 1),)),
    ),
    "risk-response": (
        "顶部风险，中部左列影响、右列应对，底部责任与预警",
        ((("risk", 1),),
         (("impact", 1), ("response", 2)),
         (("owner", 1),)),
    ),
    "before-after": (
        "顶部结论，中部左右对照试点前后，底部解释变化来源",
        ((("conclusion", 1),),
         (("before", 1), ("after", 1)),
         (("proof", 1),)),
    ),
    "proof-point": (
        "顶部主张，中部左列客户原话、右列结果，底部写复制条件",
        ((("claim", 1),),
         (("voice", 1), ("results", 2)),
         (("replication", 1),)),
    ),
    "dense-brief": (
        "顶部结论，中部两行三列高密度事实，底部注口径",
        ((("conclusion", 1),),
         (("cell1", 1), ("cell2", 1), ("cell3", 1)),
         (("cell4", 1), ("cell5", 1), ("cell6", 1)),
         (("note", 1),)),
    ),
    "stakeholder-map": (
        "顶部议题，中部相关方与关注点，底部应对原则",
        ((("issue", 1),),
         (("groups", 1), ("concerns", 1)),
         (("response", 1),)),
    ),
    "decision-log": (
        "顶部决策，中部左列依据、右列保留意见，底部复盘节点",
        ((("decision", 1),),
         (("rationale", 2), ("dissent", 1)),
         (("review", 1),)),
    ),
}

CANDIDATE_COMPACT = {
    ("answer-first", 0), ("answer-first", 2),
    ("issue-action", 1),
    ("option-decision", 0),
    ("case-proof", 1),
    ("goal-pillars-metrics", 0), ("goal-pillars-metrics", 2),
    ("question-answers", 0),
    ("panorama-zoom", 0), ("panorama-zoom", 2),
    ("process-handoff", 0), ("process-handoff", 2),
    ("closing-actions", 0), ("closing-actions", 2),
    ("option-three", 0), ("option-three", 2),
    ("score-rubric", 0), ("score-rubric", 2),
    ("risk-response", 0), ("risk-response", 2),
    ("before-after", 0), ("before-after", 2),
    ("proof-point", 0), ("proof-point", 2),
    ("dense-brief", 0), ("dense-brief", 3),
    ("stakeholder-map", 0), ("stakeholder-map", 2),
    ("decision-log", 0), ("decision-log", 2),
}

L.LAYOUTS.update(CANDIDATES)
L.COMPACT_ROWS.update(CANDIDATE_COMPACT)

REGION = {
    "answer": "结论", "evidence1": "证据一", "evidence2": "证据二",
    "evidence3": "证据三", "action": "下一步",
    "issue": "问题诊断", "action1": "举措一", "action2": "举措二",
    "action3": "举措三", "owner": "责任分工",
    "criteria": "决策标准", "optionA": "方案 A", "optionB": "方案 B",
    "recommendation": "建议",
    "case": "案例过程", "results": "试点结果", "replication": "复制条件",
    "goal": "目标", "pillar1": "支柱一", "pillar2": "支柱二",
    "pillar3": "支柱三", "metrics": "指标收束",
    "question": "客户问题", "a1": "回应一", "a2": "回应二",
    "a3": "回应三", "a4": "回应四",
    "panorama": "全貌", "zoom": "聚焦", "signals": "旁证", "insight": "判断",
    "process": "端到端流程", "roles": "角色交接", "metrics": "时效指标", "risk": "风险",
    "now": "现状", "gap": "差距", "actions": "路径", "target": "目标",
    "conclusion": "结论", "owners": "责任", "timeline": "时间表",
    "optionA": "方案 A", "optionB": "方案 B", "optionC": "方案 C",
    "recommendation": "建议", "answer": "结论", "weights": "权重",
    "scores": "候选得分", "decision": "决策", "risk": "风险",
    "impact": "影响", "response": "应对", "owner": "责任与预警",
    "before": "试点前", "after": "试点后", "proof": "变化来源",
    "claim": "主张", "voice": "客户原话", "results": "试点结果",
    "replication": "复制条件", "cell1": "线上替代", "cell2": "名单经营",
    "cell3": "时效治理", "cell4": "数据底座", "cell5": "组织保障",
    "cell6": "风险底线", "note": "口径", "issue": "议题",
    "groups": "相关方", "concerns": "关注点", "rationale": "依据",
    "dissent": "保留意见", "review": "复盘节点",
}


# --------------------------------------------------------------------------
# 只拼图元，不新增组件
# --------------------------------------------------------------------------
def callout(text, mark="结论", strong=True, style=""):
    cls = "ppt-callout" + (" ppt-callout--strong" if strong else "")
    return div(f'<span class="ppt-callout__mark">{escape(mark)}</span><span>{text}</span>',
               cls, style)


def headline(text, style=""):
    return div(escape(text), "ppt-callout", "font-size:18px;padding:12px 14px;" + style)


def ring(label_text, value_text, caption, direction="up", size="112pt"):
    dial = div(f'<span class="ppt-metric-ring__label">{escape(label_text)}</span>'
               f'<span class="ppt-metric-ring__value">{escape(value_text)}</span>',
               "ppt-metric-ring__dial")
    return div(dial + div(escape(caption), "ppt-metric-ring__caption"),
               f"ppt-metric-ring ppt-metric-ring--{direction}",
               f"--ring-size:{size};")


def numlist(items, style=""):
    rows = []
    for index, (name, desc) in enumerate(items, 1):
        rows.append(div(
            f'<span class="ppt-numlist__no">{index:02d}</span>'
            + div(div(escape(name), "ppt-numlist__name", "font-size:18px;")
                  + div(escape(desc), "ppt-numlist__desc", "font-size:14px;"),
                  "ppt-numlist__body", "gap:6px;"),
            "ppt-numlist__item"))
    return div("".join(rows), "ppt-numlist", style)


def deflist(rows):
    items = "".join(
        div(div(escape(key), "ppt-deflist__k") + div(value, "ppt-deflist__v"),
            "ppt-deflist__row")
        for key, value in rows)
    return div(items, "ppt-deflist")


def iceberg(above_title, above_items, below_title, below_items):
    above = div(
        f'<b>{escape(above_title)}</b>'
        + '<div class="ppt-iceberg__items">'
        + "".join(f'<span>{escape(item)}</span>' for item in above_items)
        + "</div>",
        "ppt-iceberg__above")
    below = div(
        f'<b>{escape(below_title)}</b>'
        + '<div class="ppt-iceberg__items">'
        + "".join(f'<span>{escape(item)}</span>' for item in below_items)
        + "</div>",
        "ppt-iceberg__below")
    return div(above + '<div class="ppt-iceberg__water"><span>水面</span></div>' + below,
               "ppt-iceberg")


def swimlane(stages, lanes):
    head = ('<div class="ppt-swimlane__head"><b>环节</b>'
            + "".join(f"<span>{escape(stage)}</span>" for stage in stages)
            + "</div>")
    body = ""
    for lane_name, tasks in lanes:
        cells = ""
        for at, title, detail in tasks:
            cells += (f'<span class="ppt-swimlane__task" style="--at:{at}">'
                      f"{escape(title)}"
                      + (f"<small>{escape(detail)}</small>" if detail else "")
                      + "</span>")
        body += f'<div class="ppt-swimlane__lane"><b>{escape(lane_name)}</b>{cells}</div>'
    return div(head + body, "ppt-swimlane", f"--swim-stages:{len(stages)};")


def paired_bars(rows, scale="统一刻度 0–100%"):
    html = div(escape(scale), "ppt-paired-bars__scale")
    for name, before, after in rows:
        html += div(
            f"<b>{escape(name)}</b>"
            '<div class="ppt-paired-bars__series">'
            f'<div class="ppt-paired-bars__value" data-value="{before}"><span>试点前</span></div>'
            f'<div class="ppt-paired-bars__value" data-value="{after}"><span>试点后</span></div>'
            "</div>",
            "ppt-paired-bars__row")
    return div(html, "ppt-paired-bars")


def question(text, by):
    return div(
        f'<div class="ppt-quote__text">“{escape(text)}”</div>'
        f'<div class="ppt-quote__by">{escape(by)}</div>',
        "ppt-quote",
        "padding:10px 16px;background:#FBFBFB;border-left-color:#C00000;")


def answer_panel(ref, title, body, basis):
    return div(
        label(ref)
        + headline(title)
        + div(escape(body), "text-sm", "font-size:16px;line-height:1.6;")
        + div(escape("依据：" + basis), "ppt-note"),
        "layout-panel", PANEL)


def flow(steps):
    nodes = []
    for index, (title, desc) in enumerate(steps, 1):
        nodes.append(div(
            f'<span class="ppt-flow__step">{index}</span>'
            f'<div class="ppt-flow__title">{escape(title)}</div>'
            f'<div class="ppt-flow__desc">{escape(desc)}</div>',
            "ppt-flow__node"))
    return div("".join(nodes), "ppt-flow", "--flow-gap: 10pt;")


def tight_panel(title, content):
    return div(
        div(escape(title), "text-sm", "font-size:24px;font-weight:700;line-height:1.2;")
        + content,
        "layout-panel",
        "flex:1;min-height:0;min-width:0;display:flex;flex-direction:column;"
        "padding:18px 22px;gap:10px;")


def compact_timeline(entries):
    items = []
    for index, (time, name, detail) in enumerate(entries, 1):
        items.append(div(
            f'<span class="ppt-data-timeline__node">{index}</span>'
            + div(div(escape(time), "ppt-data-timeline__time", "font-size:15px;")
                  + div(escape(name), "ppt-data-timeline__title", "font-size:17px;")
                  + div(escape(detail), "ppt-data-timeline__desc", "font-size:13px;"),
                  "ppt-data-timeline__body"),
            "ppt-data-timeline__item", "flex:1;min-height:0;"))
    return div("".join(items),
               "ppt-data-timeline ppt-data-timeline--h",
               "flex:0 0 auto;min-height:0;min-width:0;--tl-node:24px;--tl-gap:14px;")


# --------------------------------------------------------------------------
# 十个示例页
# --------------------------------------------------------------------------
def sample_answer_first():
    evidence1 = div(
        label("核心读数")
        + div(ring("对公客户", "1,560", "较上年末增加 60 万户", size="120pt"),
              style="display:flex;flex-direction:column;align-items:center;")
        + div("对公客户连续保持净增", "ppt-callout")
        + div("数据来源：2026 年半年度报告", "ppt-note"),
        "layout-panel", PANEL)
    evidence2 = div(
        facts("增量结构", [
            ("大型企业", "围绕产业链核心企业拓展上下游客户。"),
            ("中小微", "普惠金融事业部统筹，线上线下结合获客。"),
            ("机构客户", "财政、社保、同业等机构客户协同经营。"),
        ])
        + div("按客群拆分，增量结构保持稳定。", "ppt-note"),
        "layout-panel", PANEL)
    evidence3 = div(
        label("经营动作")
        + numlist([
            ("名单制经营", "重点客群建立名单，按周跟进转化。"),
            ("线上化获客", "开户、授信与签约环节线上化。"),
            ("综合服务", "结算、融资与现金管理组合服务。"),
        ])
        + div("按季跟踪清单转化率。", "ppt-note"),
        "layout-panel", PANEL)
    return {
        "answer": callout(
            "对公客户达到 <strong style=\"color:#C00000;font-size:26px;\">1,560 万户</strong>，"
            "半年净增 60 万户，增量主要来自普惠与制造业。",
            "结论", style="font-size:20px;padding:16px 20px;gap:14px;"),
        "evidence1": evidence1,
        "evidence2": evidence2,
        "evidence3": evidence3,
        "action": callout("把名单制经营复制到重点分行，按季复盘客户净增与综合贡献。", "下一步"),
    }


def sample_issue_action():
    actions = {
        "action1": div(
            label("举措一")
            + div("统一材料清单", "text-sm", "font-size:20px;font-weight:700;line-height:1.35;")
            + div("按客户类型固化必备材料，线上预检缺件，做到一次告知、一次补齐。",
                  "text-sm", "font-size:15px;line-height:1.55;")
            + div("目标：材料问题在受理前解决。", "ppt-note"),
            style="flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;"
                  "padding:16px 20px;background:#FBFBFB;border-left:3px solid #C00000;"),
        "action2": div(
            label("举措二")
            + div("高峰弹性排班", "text-sm", "font-size:20px;font-weight:700;line-height:1.35;")
            + div("按申请量调度审批岗，设置当日清零目标，避免节点排队。",
                  "text-sm", "font-size:15px;line-height:1.55;")
            + div("目标：高峰时段审批不过夜。", "ppt-note"),
            style="flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;"
                  "padding:16px 20px;background:#FBFBFB;border-left:3px solid #C00000;"),
        "action3": div(
            label("举措三")
            + div("状态同步与交接", "text-sm", "font-size:20px;font-weight:700;line-height:1.35;")
            + div("系统推送节点状态，跨组交接限时，超时自动提醒。",
                  "text-sm", "font-size:15px;line-height:1.55;")
            + div("目标：堵点能被看见、被催办。", "ppt-note"),
            style="flex:1;min-height:0;display:flex;flex-direction:column;gap:9px;"
                  "padding:16px 20px;background:#FBFBFB;border-left:3px solid #C00000;"),
    }
    issue = label("问题诊断") + iceberg(
        "水面之上 · 看得见",
        ["审批周期 5.8 天", "退回率 18%", "客户反复补件"],
        "水面之下 · 看不见",
        ["材料标准不统一", "高峰人手不足", "系统状态不同步", "跨组交接超时"])
    result = {"issue": issue, **actions,
              "owner": callout("运营管理部牵头，科技部与各分行配合；"
                               "三季度前完成清单上线，按月复盘审批时效。", "责任")}
    return result


def sample_option_decision():
    option_a = div(
        label("方案 A")
        + div("集中改造", "text-sm", "font-size:24px;font-weight:700;line-height:1.25;")
        + deflist([("投入规模", "大"), ("上线周期", "短"),
                   ("实施风险", "高"), ("客户影响", "集中")])
        + div("适合客流稳定、可短期停业的网点。", "ppt-note"),
        "layout-panel", PANEL)
    option_b = div(
        label("方案 B")
        + div("分批推进", "text-sm", "font-size:24px;font-weight:700;line-height:1.25;")
        + deflist([("投入规模", "中"), ("上线周期", "长"),
                   ("实施风险", "低"), ("客户影响", "可控")])
        + div("适合客流连续、不能长期停业的网点。", "ppt-note"),
        "layout-panel", PANEL)
    recommendation = div(
        label("建议")
        + callout("分批推进", "首选", style="font-size:22px;padding:14px 18px;")
        + numlist([
            ("先试点后推广", "先改试点网点，验证客流与产能。"),
            ("按季度释放预算", "降低一次性投入压力。"),
            ("保留就近服务", "改造期间引导至周边网点。"),
        ])
        + div("判断依据：2025 年固定资产投资预算中，渠道建设为次大项。", "ppt-note"),
        "layout-panel", PANEL + "background:#FFF5F3;")
    return {
        "criteria": callout("投入产出　·　上线周期　·　实施风险　·　客户体验", "决策标准"),
        "optionA": option_a,
        "optionB": option_b,
        "recommendation": recommendation,
    }


def sample_case_proof():
    case = label("案例过程") + swimlane(
        ["受理", "预审", "审批", "放款"],
        [("业务团队", [(1, "提交申请", "线上表单 + 材料清单"),
                       (2, "补充材料", ""),
                       (4, "确认放款", "")]),
         ("审批部门", [(2, "合规复核", ""),
                       (3, "额度审批", "")]),
         ("科技团队", [(3, "系统校验", ""),
                       (4, "放款记账", "")])])
    results = div(
        label("试点结果")
        + deflist([
            ("审批周期", '3.2<span class="ppt-deflist__u">天</span>'),
            ("按时办结率", '84<span class="ppt-deflist__u">%</span>'),
            ("一次通过率", '88<span class="ppt-deflist__u">%</span>'),
            ("退回率", '9<span class="ppt-deflist__u">%</span>'),
        ])
        + div("试点前：审批周期 5.8 天，按时办结率 62%，一次通过率 71%，退回率 18%。",
              "ppt-note"),
        "layout-panel", PANEL)
    replication = div(
        callout("明确准入名单", "条件一", strong=False,
                style="flex:1;min-height:0;font-size:14px;")
        + callout("完成系统改造", "条件二", strong=False,
                  style="flex:1;min-height:0;font-size:14px;")
        + callout("培训审批人员", "条件三", strong=False,
                  style="flex:1;min-height:0;font-size:14px;"),
        style="display:flex;gap:12px;")
    return {"case": case, "results": results, "replication": replication}


def sample_goal_pillars_metrics():
    pillar1 = panel("算力底座", label("支柱一") + lines(
        ("千卡算力云", "自主可控 AI 算力云，支撑训练与推理。"),
        ("多地多中心", "算力按需调度，保障业务连续性。")))
    pillar2 = panel("数据基础", label("支柱二") + lines(
        ("数据中台", "企业级数据中台统一供给。"),
        ("大数据平台", "多地多中心架构，数据 T+1 日内供给。")))
    pillar3 = panel("模型体系", label("支柱三") + lines(
        ("十余个大模型", "覆盖不同业务场景。"),
        ("千亿金融大模型", "推进企业级金融大模型建设。")))
    return {
        "goal": callout("未来三年，把大模型能力嵌入 20 余个业务领域、200 余个场景，"
                        "形成统一的企业级模型底座。", "目标"),
        "pillar1": pillar1,
        "pillar2": pillar2,
        "pillar3": pillar3,
        "metrics": stats([("20+", "个", "覆盖业务领域"),
                          ("200+", "个", "赋能场景"),
                          ("10+", "亿次", "累计调用量"),
                          ("3.6", "万人", "金融科技人员")]),
    }


def sample_question_answers():
    return {
        "question": question("数据放在你们平台上，安全责任怎么划分？",
                             "客户访谈 · 2026 年 8 月"),
        "a1": answer_panel("A1", "数据所有权归客户",
                           "客户数据及派生数据归客户所有，平台仅在授权范围内处理，"
                           "不用于未经约定的用途。",
                           "数据安全条款与客户协议。"),
        "a2": answer_panel("A2", "传输与存储加密",
                           "传输走加密通道，存储按敏感级别分区，关键字段做完整性校验。",
                           "平台安全设计与测评报告。"),
        "a3": answer_panel("A3", "权限最小化与审计",
                           "按角色授权，操作全程留痕；异常访问实时告警并触发复核。",
                           "权限管理制度与审计记录。"),
        "a4": answer_panel("A4", "退出与迁移",
                           "合同终止后按约定导出并删除数据，提供迁移配合与删除证明。",
                           "退出机制与数据处置流程。"),
    }


def sample_panorama_zoom():
    zoom = div(
        label("聚焦：模型体系")
        + div(ring("累计调用", "10+", "较上年增加 2 亿次", direction="up", size="84pt"),
              style="display:flex;padding:4px 0 2px;")
        + prose("十余个大模型覆盖不同业务场景。"),
        "layout-panel", PANEL)
    return {
        "panorama": panel("全貌：三步演进", timeline(AI, True)),
        "zoom": zoom,
        "signals": panel("旁证", lines(
            ("场景覆盖", "20 余个业务领域、200 余个场景。"),
            ("算力底座", "千卡规模自主可控 AI 算力云。"))),
        "insight": callout("先看全貌，再把资源压到模型应用和场景落地上。", "判断"),
    }


def sample_process_handoff():
    process = panel("端到端流程", flow([
        ("受理", "线上表单 + 材料清单"),
        ("预审", "缺件一次告知"),
        ("审批", "合规复核 + 额度审批"),
        ("放款", "系统校验 + 记账"),
    ]))
    roles = tight_panel("四个交接点", lines(
        ("业务团队", "受理、补件与客户确认。"),
        ("审批部门", "合规复核与额度审批。"),
        ("科技团队", "系统校验、放款与记账。")))
    metrics = tight_panel("时效读数", lines(
        ("审批周期", "3.2 天"),
        ("按时办结率", "84%"),
        ("一次通过率", "88%")))
    risk = callout("最大风险是跨组交接超时；用状态推送和限时提醒兜底。",
                   "风险", strong=False)
    return {"process": process, "roles": roles, "metrics": metrics, "risk": risk}


def sample_gap_path():
    now = tight_panel("现状", lines(
        ("到店办理", "80% 常规业务需到店。"),
        ("审批周期", "5.8 天。"),
        ("退回率", "18%。")))
    gap = panel("要跨过的差距", numlist([
        ("客户习惯", "老年客户与复杂业务仍依赖柜面。"),
        ("系统改造", "线上链路与核心系统尚未直连。"),
        ("人员能力", "柜面人员需要转向线上运营。"),
    ]))
    actions = panel("三步路径", numlist([
        ("流程线上化", "把高频业务搬到手机银行与网银。"),
        ("数据直连", "打通客户、交易与风险数据。"),
        ("客户分层运营", "按客群配置触达与服务策略。"),
    ]))
    target = tight_panel("目标", lines(
        ("线上替代率", "80% 常规业务线上办理。"),
        ("单笔成本", "较现在下降 40%。"),
        ("审批周期", "压缩到 3.2 天。")))
    return {"now": now, "gap": gap, "actions": actions, "target": target}


def sample_closing_actions():
    conclusion = callout("名单制经营已验证有效，下一步复制到重点分行。", "结论")
    actions = panel("下一步", numlist([
        ("圈定名单", "按行业、规模与贡献度筛选重点客户。"),
        ("按周跟进", "客户经理每周更新转化状态。"),
        ("按季复盘", "复盘净增、综合贡献与流失原因。"),
    ]))
    owners = panel("责任", lines(
        ("总行", "提供名单模板与复盘口径。"),
        ("分行", "组织客户经理执行与反馈。"),
        ("科技", "打通名单与客户视图。 ")))
    timeline_slot = div(
        label("时间表") + compact_timeline([
            ("2026 Q4", "试点", "两家分行先行"),
            ("2027 Q1", "推广", "覆盖重点分行"),
            ("2027 Q2", "复盘", "固化打法"),
        ]),
        "layout-panel",
        "flex:0 0 auto;padding:12px 20px;gap:6px;")
    return {"conclusion": conclusion, "actions": actions,
            "owners": owners, "timeline": timeline_slot}


def sample_option_three():
    criteria = facts("三案共同标准", [
        ("投入上限", "不超过 1,500 万。"),
        ("见效周期", "12 个月内。"),
        ("底线", "可回退，体验不降。")])
    optionA = panel("方案 A · 集中改造", facts("判断", [
        ("投入", "高，一次性投入。"),
        ("周期", "约 18 个月。"),
        ("风险", "切换期可能中断。")]))
    optionB = panel("方案 B · 分批推进", facts("判断", [
        ("投入", "中，按阶段投入。"),
        ("周期", "约 12 个月。"),
        ("风险", "可控，可回退。")]))
    optionC = panel("方案 C · 只做线上", facts("判断", [
        ("投入", "低，改造面小。"),
        ("周期", "约 6 个月。"),
        ("风险", "柜面能力被削弱。")]))
    return {
        "criteria": criteria,
        "optionA": optionA, "optionB": optionB, "optionC": optionC,
        "recommendation": callout("建议选 B：先做两家分行试点，再按季复制，保留回退空间。", "建议"),
    }


def sample_score_rubric():
    weights = panel("权重", lines(
        ("覆盖缺口", "40%"),
        ("复用性", "25%"),
        ("可读性", "20%"),
        ("实现成本", "15%")))
    scores = panel("候选得分", facts("5 分制", [
        ("A 集中改造", "2.8 / 5"),
        ("B 分批推进", "3.8 / 5"),
        ("C 只做线上", "3.3 / 5"),
    ]) + div("B 在覆盖缺口和可回退两项得分最高。", "ppt-note"))
    return {
        "answer": callout("建议选 B：综合得分 3.8，高于 A 的 2.8 和 C 的 3.3。", "结论"),
        "weights": weights,
        "scores": scores,
        "decision": callout("先按 B 推进；若试点不达标，回退到 C 的轻量方案。", "决策"),
    }


def sample_risk_response():
    impact = panel("影响", lines(
        ("客户", "等待时间变长，投诉上升。"),
        ("分行", "按时办结率下降。"),
        ("监管", "超时记录增加。")))
    response = panel("应对", numlist([
        ("状态推送", "每个交接点自动提醒，超时升级。"),
        ("限时办结", "按环节设时限，按周看超时。"),
        ("回退预案", "系统异常时切回人工队列。"),
    ]))
    return {
        "risk": callout("最大风险：跨组交接超时，导致审批时效反弹。", "风险"),
        "impact": impact, "response": response,
        "owner": callout("运营部牵头；超时率超过 10% 触发复盘，按周看交接时长。", "责任与预警"),
    }


def sample_before_after():
    before = panel("试点前", stats([
        ("5.8", "天", "审批周期"), ("18", "%", "退回率"), ("72", "%", "按时办结率"),
    ]) + div("材料反复补交，复核节点排队。", "ppt-note"))
    after = panel("试点后", stats([
        ("3.2", "天", "审批周期"), ("9", "%", "退回率"), ("84", "%", "按时办结率"),
    ]) + div("一次告知、并行审批、状态同步。", "ppt-note"))
    proof = facts("变化来源", [
        ("材料", "一次告知，缺件率下降。"),
        ("流程", "并行审批，节点从 6 个减到 4 个。"),
        ("系统", "状态同步，超时自动提醒。")])
    return {
        "conclusion": callout("试点后审批周期从 5.8 天降到 3.2 天，客户等待明显缩短。", "结论"),
        "before": before, "after": after, "proof": proof,
    }


def sample_proof_point():
    voice = panel("客户原话", question("以前要跑两趟，现在手机上就能补材料。", "试点客户 · 分行营业部"))
    results = panel("试点结果", stats([
        ("45", "%", "审批周期压缩"), ("84", "%", "按时办结率"), ("0", "起", "时效投诉"),
    ]) + div("数据来源：2026 年 10 月试点复盘。", "ppt-note"))
    replication = facts("复制条件", [
        ("名单", "客户名单可用、可更新。"),
        ("系统", "状态可同步、可提醒。"),
        ("人员", "分行愿意按周复盘。")])
    return {
        "claim": callout("两家试点分行验证：审批周期压缩 45%，客户满意度不降。", "结论"),
        "voice": voice, "results": results, "replication": replication,
    }


def sample_dense_brief():
    return {
        "conclusion": callout("三条主线同时推进：线上替代、名单经营、时效治理。", "结论"),
        "cell1": panel("线上替代", lines(("目标", "80% 常规业务线上化。"), ("动作", "手机银行优先，柜面兜底。"))),
        "cell2": panel("名单经营", lines(("对象", "重点客户 1,200 户。"), ("节奏", "按周跟进、按季复盘。"))),
        "cell3": panel("时效治理", lines(("目标", "审批周期 3.2 天。"), ("动作", "超时提醒、限时办结。"))),
        "cell4": panel("数据底座", lines(("视图", "客户视图统一。"), ("口径", "指标口径一致。"))),
        "cell5": panel("组织保障", lines(("总行", "统筹名单与工具。"), ("分行", "组织执行与反馈。"))),
        "cell6": panel("风险底线", lines(("兜底", "柜面保留复杂业务。"), ("留痕", "关键节点全程留痕。"))),
        "note": div("口径：2026 年试点分行数据；完整指标见附录。", "ppt-note"),
    }


def sample_stakeholder_map():
    groups = panel("相关方", lines(
        ("客户", "要更快、更省事。"),
        ("分行", "要产能、要工具。"),
        ("柜面人员", "担心岗位调整。"),
        ("科技", "要控制改造投入。")))
    concerns = panel("各自关注", lines(
        ("客户", "体验与安全。"),
        ("分行", "名单与转化。"),
        ("柜面", "转岗与培训。"),
        ("科技", "接口与运维。")))
    return {
        "issue": callout("线上化会改变客户、分行、柜面、科技和监管五方的日常。", "议题"),
        "groups": groups, "concerns": concerns,
        "response": callout("先把承压方的过渡方案讲清楚，再谈推进节奏。", "原则"),
    }


def sample_decision_log():
    rationale = panel("依据", numlist([
        ("试点验证", "两家分行审批周期压缩到 3.2 天。"),
        ("客户反馈", "线上补件减少到店次数。"),
        ("风险可控", "保留柜面兜底和人工复核。"),
    ]))
    dissent = panel("保留意见", lines(
        ("科技", "改造窗口紧，建议再压一个季度。"),
        ("风险", "并行审批要保留人工复核。")))
    review = panel("复盘节点", lines(
        ("2027 Q1", "看覆盖与时效。"),
        ("2027 Q2", "看贡献与流失。")))
    return {
        "decision": callout("决定按 B 方案分批推进，2027 Q1 前完成重点分行覆盖。", "决策"),
        "rationale": rationale, "dissent": dissent, "review": review,
    }


SAMPLES = [
    dict(key="answer-first", name="结论先行", group="结论与目标",
         use="先给结论，再用三条证据支撑，最后落到下一步动作。",
         topic="客户经营", title="对公客户半年净增 60 万户",
         contents=sample_answer_first),
    dict(key="issue-action", name="问题—举措", group="问题与决策",
         use="适合问题诊断：左边拆成因，右边列举措，底部定责任。",
         topic="运营管理", title="审批周期偏长，根因在标准与协同",
         contents=sample_issue_action),
    dict(key="option-decision", name="方案决策", group="问题与决策",
         use="适合方案取舍：顶部列标准，两案对照后给建议。",
         topic="渠道建设", title="网点改造：集中投入还是分批推进",
         contents=sample_option_decision),
    dict(key="case-proof", name="案例证明", group="证据与回应",
         use="适合案例页：过程、结果、复制条件三段齐全。",
         topic="普惠金融", title="试点分行审批周期压缩到 3.2 天",
         contents=sample_case_proof),
    dict(key="goal-pillars-metrics", name="目标—支柱—指标", group="结论与目标",
         use="适合战略页：目标、三根支柱、底部指标收束。",
         topic="金融科技", title="以企业级大模型支撑全行业务",
         contents=sample_goal_pillars_metrics),
    dict(key="question-answers", name="问答回应", group="证据与回应",
         use="适合客户问答：一个主问题，四个回应逐条展开。",
         topic="客户沟通", title="客户最关心的四个数据安全问题",
         contents=sample_question_answers),
    dict(key="panorama-zoom", name="全景—聚焦", group="全景与细节",
         use="先看全貌，再放大一个重点，用旁证和判断收束。",
         topic="金融科技", title="从三步演进看大模型落地重点",
         contents=sample_panorama_zoom),
    dict(key="process-handoff", name="流程—交接", group="流程与协作",
         use="端到端流程、角色交接和时效指标放在同一页。",
         topic="普惠金融", title="四个交接点，决定审批能不能当天清零",
         contents=sample_process_handoff),
    dict(key="gap-path", name="差距—路径", group="问题与决策",
         use="先写现状，再拆差距与路径，最后落到目标。",
         topic="渠道转型", title="从柜面为主到线上为主，先补三块短板",
         contents=sample_gap_path),
    dict(key="closing-actions", name="结论—行动", group="收尾与行动",
         use="适合收尾页：结论、行动、责任和时间表一页落地。",
         topic="客户经营", title="把名单制经营复制到重点分行",
         contents=sample_closing_actions),
    dict(key="option-three", name="三案选一", group="问题与决策",
         use="三个方案并排对照，共同标准在上，建议在下。",
         topic="渠道建设", title="网点改造：集中、分批还是只做线上",
         contents=sample_option_three),
    dict(key="score-rubric", name="评分取舍", group="问题与决策",
         use="权重、得分、决策三段，适合可量化的方案取舍。",
         topic="渠道建设", title="按四项标准给三个方案打分",
         contents=sample_score_rubric),
    dict(key="risk-response", name="风险—应对", group="问题与决策",
         use="一个主要风险，左边讲影响，右边给应对，底部定责任。",
         topic="运营管理", title="跨组交接超时，是审批反弹的最大风险",
         contents=sample_risk_response),
    dict(key="before-after", name="前后对照", group="证据与回应",
         use="同一组指标的前后对照，底部解释变化来源。",
         topic="普惠金融", title="审批周期从 5.8 天降到 3.2 天",
         contents=sample_before_after),
    dict(key="proof-point", name="证言—结果", group="证据与回应",
         use="客户原话配结果数据，再写清复制条件。",
         topic="普惠金融", title="客户说：以前跑两趟，现在手机上就能补",
         contents=sample_proof_point),
    dict(key="dense-brief", name="高密度简报", group="全景与细节",
         use="两行三列六格，适合一页讲清多条并行主线。",
         topic="年度经营", title="三条主线、六个抓手，一页讲清年度打法",
         contents=sample_dense_brief),
    dict(key="stakeholder-map", name="相关方地图", group="证据与回应",
         use="先列相关方和关注点，再给一条应对原则。",
         topic="渠道转型", title="线上化会改变五方的日常",
         contents=sample_stakeholder_map),
    dict(key="decision-log", name="决策记录", group="问题与决策",
         use="决策、依据、保留意见、复盘节点四段齐全。",
         topic="渠道建设", title="按 B 方案分批推进，Q1 前完成覆盖",
         contents=sample_decision_log),
]


# --------------------------------------------------------------------------
# 生成页面与评审册
# --------------------------------------------------------------------------
def build_page(spec, standalone_css):
    key = spec["key"]
    names = L.slot_names(L.LAYOUTS[key][1])
    contents = spec["contents"]()
    if set(contents) != set(names):
        raise ValueError(f"{key}: 槽位 {names} 与内容 {list(contents)} 不一致")
    slots = "".join(
        f'<div data-slot="{name}" data-region="{REGION[name]}">{contents[name]}</div>'
        for name in names)
    blocks = BeautifulSoup(slots, "html.parser")
    used = sorted(code for code, roots in COMPONENT_MAP.items()
                  if any(blocks.select_one("." + root) for root in roots))
    decl = " ".join(code + "=yes" for code in used) or "none"
    header = div(div(spec["topic"], "slide-kicker")
                 + div(spec["title"], "main-title", "font-size:33px;"), "slide-header")
    main = f'<div class="row row-main" data-layout="{key}">{slots}</div>'
    body = (f'<body><!-- components: {decl} -->'
            '<div id="slideContainer" class="slide-container">'
            f'<div id="slideContent" class="content-wrapper">{header}{main}</div></div>'
            "</body></html>")
    body, _ = L.compose(body, key)
    errors = check(body).errors
    if errors:
        raise ValueError(f"{key}: {errors}")
    head = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<title>{spec["name"]} · {spec["title"]}</title>'
            f"<style>{standalone_css}</style>"
            '<style>body{margin:0;padding:0;background:white}.slide-container{flex:none}'
            '.content-wrapper{padding:36px 44px;gap:24px}.slide-header{gap:5px}'
            '.slide-kicker{font-size:15px}'
            '.wire [data-slot]{position:relative;isolation:isolate}'
            '.wire [data-slot]::after{content:attr(data-region);position:absolute;inset:0;'
            'display:flex;align-items:center;justify-content:center;background:#f9e4df;'
            'border:2px dashed #bb6355;color:#723329;font:600 24px "Microsoft YaHei",sans-serif}'
            '.wire .row-main>.row:nth-child(even) [data-slot]::after,'
            '.wire [data-slot]:nth-child(even)::after'
            '{background:#eeeae3;border-color:#9b8b78;color:#625744}</style></head>')
    wire_script = ('<script>function showStructure(){document.documentElement.classList.toggle("wire",'
                   'location.hash==="#structure")}showStructure();'
                   'addEventListener("hashchange",showStructure)</script>')
    page = head.replace("</head>", wire_script + "</head>") + body
    (DEST / f"{key}.html").write_text(page, encoding="utf-8")
    return dict(key=key, name=spec["name"], group=spec["group"],
                use=spec["use"], title=spec["title"], recent=True)


def build():
    DEST.mkdir(parents=True, exist_ok=True)
    standalone_css = "\n".join(
        (ROOT / "assets" / name).read_text(encoding="utf-8-sig")
        for name in ("base-shell.css", "components-v2.css"))
    entries = [build_page(spec, standalone_css) for spec in SAMPLES]

    template = (ROOT / "tools" / "layout-gallery.template.html").read_text(encoding="utf-8")
    template = template.replace("<title>幻灯片版式选型册</title>",
                                "<title>版式候选 · 18 种新板式</title>")
    template = template.replace("<h1>幻灯片版式选型册</h1>",
                                "<h1>版式候选 · 18 种新板式</h1>")
    template = template.replace(
        '<p id="summary"></p>',
        '<p id="summary"></p>'
        '<p class="lead">全部用现有 23 个组件与图元拼成，不改组件库。'
        '勾选想保留的版式，再把代号发我。</p>'
        '<div class="rule">这 18 种版式补的是“页怎么读”的结构：结论先行、问题—举措、'
        '方案决策、案例证明、目标—支柱—指标、问答回应、全景—聚焦、流程—交接、'
        '差距—路径、结论—行动，以及三案选一、评分取舍、风险—应对、前后对照、'
        '证言—结果、高密度简报、相关方地图、决策记录。和生产版式一样，'
        '主区仍由程序按槽位拼装。</div>')
    template = template.replace(
        "</style>\n</head>",
        ".lead{margin:10px 0 0;color:#5f5a54;font-size:15px;line-height:1.65}\n"
        ".rule{margin-top:14px;padding:10px 14px;background:#fff;border-left:3px solid var(--red);"
        "color:#4d484b;font-size:14px;line-height:1.6}\n"
        "</style>\n</head>")
    template = template.replace('["全部","本批新增","仅看已选"', '["全部","仅看已选"')
    template = template.replace('"my-ppt:layout-gallery:selection"',
                                '"my-ppt:layout-candidates:selection"')
    page = template.replace("/*LAYOUTS*/[]", json.dumps(entries, ensure_ascii=False))
    (DEST / "index.html").write_text(page, encoding="utf-8")
    print(f"{len(entries)} candidate layouts -> {DEST}")
    for entry in entries:
        print(f"  {entry['key']:<22} {entry['name']}  ({entry['group']})")


if __name__ == "__main__":
    build()
