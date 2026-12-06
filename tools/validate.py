#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate.py —— prompt-v2 合规校验器

用法：
    python3 validate.py 页面.html
    python3 validate.py 页面.html --json        # 机器可读输出，接评测管线
    cat 输出.html | python3 validate.py -        # 从 stdin 读
    python3 validate.py 页面.html --quiet        # 只显示 WARN / ERROR

只有 ERROR 会让退出码为 1；WARN 仅提示。
"""
import sys
import re
import json
import math
from collections import Counter
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("需要 beautifulsoup4：pip install beautifulsoup4")

# ================================================================ 组件定义

STRUCT_LETTERS = set("BIJNPV") | {
                                  "B","I","J","N","P","V","AD","AG","AH","AK","AP","AS","AV","AX","AY",
                                  "BB","BD","BE","BF","BQ","BR","BT","BU","CH","CN","CO","DC","DF","DH",
                                  "DL","DS","DV","FN","FW","GC","GO","GP","GS","GT","IL","IO","LC",
                                  "IP","MT","OC","OO","PA","PD","PK","PL","PM","PY","QD","RD","RH","RM",
                                  "SF","SM","ST","SY","TC","TF","TT","VC","VR",
                                  "A","AL","BC","BI","QA","SL","WT",
                                  "SW","PF","PE",
                                  "SW","PF","PE","SC",
                                  }
DATA_LETTERS = {"A","BC","SL","WT"}
AUX_LETTERS = {"AL","QA"}
MAX_TOTAL = 3
COMPONENT_MAP = {
    "BI": ["ppt-fishbone"],
    "BD": ["ppt-overlap"],
    "BE": ["ppt-swimlane"],
    "BQ": ["ppt-house"],
    "BR": ["ppt-iceberg"],
    "BT": ["ppt-canvas"],
    "BB": ["ppt-hub-spokes"],
    "BC": ["ppt-paired-bars"],
    "AV": ["ppt-cutaway"],
    "AX": ["ppt-exchange"],
    "AY": ["ppt-enclosure"],
    "AS": ["ppt-dependency-map"],
    "AP": ["ppt-capability-steps"],
    "AL": ["ppt-figure-notes"],
    "A": ["ppt-metric-ring"],
    "B": ["ppt-data-timeline"],
    "I": ["ppt-flow"],
    "J": ["ppt-arch"],
    "N": ["ppt-tree"],
    "P": ["ppt-compare"],
    "V": ["ppt-cycle"],
    "AD": ["ppt-diagnosis"],
    "FW": ["ppt-flywheel"],
    "PY": ["ppt-pyramid"],
    "BU": ["ppt-buildbar"],
    "DC": ["ppt-decision-tree"],
    "ST": ["ppt-stackbar"],
    "SL": ["ppt-scale"],
    "WT": ["ppt-waterfall"],
    "QA": ["ppt-qa"],
    "FN": ["ppt-funnel"],
    "GC": ["ppt-golden-circle"],
    "GT": ["ppt-gantt"],
    "VC": ["ppt-valuechain"],
    "QD": ["ppt-quadrant"],
    "DL": ["ppt-dual-loop"],
    # —— 流程与决策组件（C82–C181；2026-12-03 按选拔结果保留 19 个）
    "OC": ["ppt-owner-chain"],
    "TT": ["ppt-takt-time"],
    "SY": ["ppt-system-touchpoints"],
    "IO": ["ppt-io-chain"],
    "AH": ["ppt-approval-chain"],
    "IL": ["ppt-issue-list"],
    "TF": ["ppt-ticket-flow"],
    "RM": ["ppt-raci-matrix"],
    "RH": ["ppt-risk-heat"],
    "SM": ["ppt-score-matrix"],
    "PM": ["ppt-priority-matrix"],
    "CO": ["ppt-conditional-route"],
    "PA": ["ppt-parallel-approval"],
    "CN": ["ppt-canary-release"],
    "PD": ["ppt-pdca"],
    "OO": ["ppt-ooda"],
    "AK": ["ppt-assumption-check"],
    "DS": ["ppt-decision-sla"],
    "PK": ["ppt-process-kpi"],
    # —— 数据与结构组件（C192 等 12 个，2026-12-03 入库）
    "GO": ["ppt-goal-attain"],
    "GS": ["ppt-goal-split"],
    "VR": ["ppt-value-rank"],
    "GP": ["ppt-gap-bar"],
    "RD": ["ppt-range-dist"],
    "MT": ["ppt-mix-tree"],
    "DH": ["ppt-delta-heat"],
    "LC": ["ppt-lifecycle-card"],
    "DF": ["ppt-data-flow"],
    "DV": ["ppt-data-converge"],
    "PL": ["ppt-data-pipeline"],
    "CH": ["ppt-channel-partner"],
    # —— 页面表达与视觉（2026-12-03 入库：C411 → DN）
    "DN": ["ppt-delta-note"],
    # —— 结构组件（2026-12-03 入库：C430 → SF）
    "SF": ["ppt-state-machine"],
    # —— 信息展示组件（2026-12-03 入库：C443 → AG）
    "AG": ["ppt-queue-aging"],
    # —— 因果关系组件（用户选择 C474–C476）
    "BF": ["ppt-balance-loop"],
    "IP": ["ppt-impact-paths"],
    "TC": ["ppt-treatment-control"],
    # —— 2026-12-06 扩充批次（战略分析 3；可视化 / 旅程 / 组织 / 对照 11 项经评估未入正式库）
    "SW": ["ppt-swot"],
    "PF": ["ppt-five-forces"],
    "PE": ["ppt-pest"],
    "SC": ["ppt-bench"],
}

ACTIVE = sorted(COMPONENT_MAP)

# 固定语义拓扑：每种节点与连线修饰类各出现一次，CSS 负责方向和位置。
# 自然语言中的因果、可比性和抑制关系仍须根据素材人工核验。
CAUSAL_TOPOLOGIES = {
    "ppt-balance-loop": {
        "nodes": ("tl", "tr", "br", "bl"),
        "edges": ("top", "right", "bottom", "left"),
        "loop": True,
    },
    "ppt-impact-paths": {
        "nodes": ("start", "direct", "mediator", "indirect", "combine", "outcome"),
        "edges": ("start-direct", "start-mediator", "direct-combine", "mediator-indirect",
                  "indirect-combine", "combine-outcome"),
    },
    "ppt-treatment-control": {
        "nodes": ("check", "treatment", "control", "treated-result", "control-result", "comparison"),
        "edges": ("check-treatment", "check-control", "treatment-result", "control-result",
                  "treated-comparison", "control-comparison"),
    },
}

FLOW_SKELETON = {
    # 流程与决策组件骨架：main = 根节点下 __head 与 __foot 之间的块（顺序固定）；
    # unit = 可重复单元 (类名后缀, 最少, 最多)；最多为 None 表示可以继续加。
    # once / counts / each / same / link / multiple / mods / matrix / atmost 见 R36。
    "ppt-owner-chain": {"main": ['row'], "unit": ('step', 3, None)},
    "ppt-takt-time": {"main": ['row'], "unit": ('step', 3, None)},
    "ppt-system-touchpoints": {"main": ['row'], "unit": ('step', 3, None)},
    "ppt-io-chain": {"main": ['row'], "unit": ('step', 3, None), "link": ('out', -1)},
    "ppt-approval-chain": {"main": ['list'], "unit": ('item', 3, None)},
    "ppt-issue-list": {"main": ['list'], "unit": ('item', 3, None)},
    "ppt-ticket-flow": {"main": ['list'], "unit": ('item', 3, None)},
    "ppt-raci-matrix": {"main": ['grid'], "unit": ('row', 4, None), "matrix": True},
    "ppt-risk-heat": {"main": ['grid'], "unit": ('row', 4, None), "matrix": True},
    "ppt-score-matrix": {"main": ['grid'], "unit": ('row', 4, None), "matrix": True, "atmost": {'row--total': 1}},
    "ppt-priority-matrix": {"main": ['grid'], "unit": ('row', 4, None), "matrix": True},
    "ppt-conditional-route": {"main": ['body'], "unit": ('route', 2, None), "once": ['check', 'routes']},
    "ppt-parallel-approval": {"main": ['body'], "unit": ('lane', 2, None), "once": ['start', 'lanes', 'end']},
    "ppt-canary-release": {"main": ['row'], "unit": ('step', 3, None)},
    "ppt-pdca": {"main": ['grid'], "unit": ('q', 4, 4), "mods": [('q', ['tl', 'tr', 'bl', 'br'], None)]},
    "ppt-ooda": {"main": ['row', 'back'], "unit": ('step', 4, 4)},
    "ppt-assumption-check": {"main": ['list'], "unit": ('item', 3, None)},
    "ppt-decision-sla": {"main": ['list'], "unit": ('item', 3, None)},
    "ppt-process-kpi": {"main": ['list'], "unit": ('item', 3, None)},
    # —— 第四批（C192 等 12 个，2026-12-03 入库）
    "ppt-goal-attain": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-goal-split": {"main": ['main'], "unit": ('item', 3, 5), "once": ['root']},
    "ppt-value-rank": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-gap-bar": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-range-dist": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-mix-tree": {"main": ['main'], "unit": ('item', 3, 5), "once": ['root']},
    "ppt-delta-heat": {"main": ['main'], "unit": ('row', 5, 9), "matrix": True},
    "ppt-lifecycle-card": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-data-flow": {"main": ['main'], "unit": ('item', 3, 5), "once": ['src']},
    "ppt-data-converge": {"main": ['main'], "unit": ('item', 3, 5), "once": ['src']},
    "ppt-data-pipeline": {"main": ['main'], "unit": ('item', 3, 5)},
    "ppt-channel-partner": {"main": ['main'], "unit": ('row', 4, 6), "matrix": True,
                            "cell": 'stage', "name": 'lane'},
    # —— 页面表达与视觉（2026-12-03）
    "ppt-delta-note": {"main": ['rows'], "unit": ('row', 2, 3), "each": (('row', 'item', 2, 2),),
                      "counts": {'foot': (1, 1)}},
    # —— 结构组件（2026-12-03：C430 → SF 状态机）
    # 主区是 __stage，里面状态与箭头成对出现（n 个状态就有 n-1 个箭头），
    # 回退带 1–2 条。两两配对由 R41 单独判，R36 只管数量与头尾。
    "ppt-state-machine": {"main": ['stage'], "unit": ('node', 3, 5),
                          "counts": {'arrow': (2, 4), 'back': (1, 2)}, "once": ['stage']},
    # —— 信息展示组件（C443 → AG）：比例、风险及逐行配对交给 R42。
    "ppt-queue-aging": {"main": ['legend', 'body'], "unit": ('row', 3, 5),
                        "once": ['legend', 'body', 'axis', 'scale'],
                        "counts": {'legend-item': (3, 5)},
                        "each": (('row', 'queue', 1, 1), ('row', 'track', 1, 1),
                                 ('row', 'segment', 3, 5))},
    # 三张因果关系图均为固定拓扑；R43 进一步检查位置配对和无障碍说明。
    **{root: {"main": ['stage'], "unit": ('node', len(spec['nodes']), len(spec['nodes'])),
              "once": ['stage'], "counts": {'edge': (len(spec['edges']), len(spec['edges']))},
              "mods": [('node', spec['nodes'], 'stage'), ('edge', spec['edges'], 'stage')]}
       for root, spec in CAUSAL_TOPOLOGIES.items()},
}
FLOW_CODE = {root: code for code, roots in COMPONENT_MAP.items()
             for root in roots if root in FLOW_SKELETON}

# 已下线：出现即 ERROR。按类名前缀匹配，最长前缀优先。
DEPRECATED = {
    # —— 第一批：旧 A / C 类名及 D~H（A、C 字母已重定义，B 已恢复）
    "ppt-data-arpu-ring": "旧 ARPU 专用圆环 → A ppt-metric-ring 固定骨架；无涨跌依据则用文字 / §5 环形图",
    "ppt-card-strip": "卡内分类标签条 → 等宽分栏 + 二级小标题，或 K ppt-matrix",
    "ppt-kpi-row": "KPI 胶囊组 → 数字写进结论，或 §5 图表",
    "ppt-kpi-unit": "KPI 胶囊组 → 数字写进结论，或 §5 图表",
    "ppt-kpi-year": "KPI 胶囊组 → 数字写进结论，或 §5 图表",
    "ppt-kpi-pill": "KPI 胶囊组 → 数字写进结论，或 §5 图表",
    "ppt-kpi-arc": "增长弧线 → 已下线，改用 §5 折线图",
    "ppt-seq": "序号条目 → 改用 I ppt-flow--v + __step 徽标",
    "ppt-seq-item": "序号条目 → 改用 I ppt-flow--v + __step 徽标",
    "ppt-arrow": "独立箭头 → ppt-flow 自带箭头，不另画",
    "ppt-arrow-band": "流程条 → 已下线，改用 I ppt-flow",
    "ppt-divider": "分隔条 → 改用 section-title + gap",
    "ppt-title-bar": "红底小节标题 → 改用 section-title",
    "ppt-svg": "旧 SVG 组件 → 已下线",
    # —— 第二批：L / O / Q / R / S / U（已删除）
    "ppt-table": "对照表（L）→ 改用 §5 分组柱状图，或拆页；不做表格",
    "ppt-stat": "指标卡组（O）→ 数字写进 main-title / T 结论条，或 §5 柱状图",
    "ppt-progress": "进度条（Q）→ §5 条形图",
    "ppt-tags": "标签簇（R）→ 用 list-item 逐条列出",
    "ppt-case": "案例 / 引述块（S）→ 卡内两级结构：section-title + text-sm",
    "ppt-footnote": "页眉脚注件（U）→ 主内容末行 text-xs「数据来源：……」",
    # —— 第三批：M（已下线）
    # —— 2026-12-03 按组件库选拔结果删除的 81 个流程与决策组件
    "ppt-status-chain": "SC 未入选，改用同族的正式组件",
    "ppt-trigger-chain": "TG 未入选，改用同族的正式组件",
    "ppt-qc-chain": "QC 未入选，改用同族的正式组件",
    "ppt-evidence-chain": "EV 未入选，改用同族的正式组件",
    "ppt-automation-coverage": "AU 未入选，改用同族的正式组件",
    "ppt-touchpoint-journey": "TJ 未入选，改用同族的正式组件",
    "ppt-escalation-ladder": "EL 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-decision-log": "DG 未入选，改用同族的正式组件",
    "ppt-action-items": "AI 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-change-request": "CR 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-remediation-ledger": "RL 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-backlog": "BL 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-risk-register": "RR 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-delegation-matrix": "DM 未入选，改用同族的正式组件",
    "ppt-comms-matrix": "CM 未入选，改用同族的正式组件",
    "ppt-decision-rights": "DR 未入选，改用同族的正式组件",
    "ppt-skill-matrix": "SK 未入选，改用同族的正式组件",
    "ppt-change-impact": "CI 未入选，改用同族的正式组件",
    "ppt-vendor-scorecard": "VS 未入选，改用同族的正式组件",
    "ppt-decision-gate": "GA 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-exception-handling": "EX 未入选，改用同族的正式组件",
    "ppt-triage": "TR 未入选，改用同族的正式组件",
    "ppt-dispatch-rules": "DP 未入选，改用同族的正式组件",
    "ppt-rollback-path": "RB 未入选，改用同族的正式组件",
    "ppt-failover": "FO 未入选，改用同族的正式组件",
    "ppt-decision-fork": "FK 未入选，改用同族的正式组件",
    "ppt-meeting-cadence": "MC 未入选，改用同族的正式组件",
    "ppt-release-calendar": "RC 未入选，改用同族的正式组件",
    "ppt-change-window": "CW 未入选，改用同族的正式组件",
    "ppt-oncall-rotation": "OR 未入选，改用同族的正式组件",
    "ppt-rollout-waves": "RW 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-pilot-plan": "PP 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-training-schedule": "TS 未入选，改用同族的正式组件",
    "ppt-audit-plan": "AT 未入选，改用同族的正式组件",
    "ppt-budget-cycle": "BG 未入选，改用同族的正式组件",
    "ppt-performance-cycle": "PC 未入选，改用同族的正式组件",
    "ppt-feedback-loop": "FB 未入选，改用同族的正式组件",
    "ppt-incident-review": "IR 未入选，改用同族的正式组件",
    "ppt-kaizen-steps": "KZ 未入选，改用同族的正式组件",
    "ppt-sprint-cycle": "SP 未入选，改用同族的正式组件",
    "ppt-decision-request": "RQ 未入选，改用同族的正式组件",
    "ppt-option-tradeoff": "OT 未入选，改用同族的正式组件",
    "ppt-decision-review": "RV 未入选，改用同族的正式组件",
    "ppt-consensus-bar": "CB 未入选，改用同族的正式组件",
    "ppt-decision-info": "DI 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-dispute-ruling": "DU 未入选，改用同族的正式组件",
    "ppt-hypothesis-test": "HT 未入选，改用同族的正式组件",
    "ppt-decision-queue": "DQ 未入选，改用同族的正式组件",
    "ppt-sop-steps": "SO 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-bottleneck": "BN 未入选，改用同族的正式组件",
    "ppt-wait-reasons": "WR 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-time-breakdown": "TB 未入选，改用同族的正式组件",
    "ppt-control-points": "CP 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-record-trail": "RT 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-process-version": "PV 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-process-tailoring": "TL 未入选，改用同族的正式组件",
    "ppt-sla-card": "SV 未入选，改用同族的正式组件",
    "ppt-migration-plan": "MP 未入选，改用同族的正式组件",
    "ppt-capacity-load": "CL 未入选，改用同族的正式组件",
    "ppt-scenario-playbook": "SB 未入选，改用同族的正式组件",
    "ppt-working-agreement": "WA 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-policy-waiver": "PW 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-process-tier": "PT 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-regulatory-tracker": "RG 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-committee-charter": "CC 未入选，改用同族的正式组件",
    "ppt-temp-delegation": "TD 未入选，改用同族的正式组件",
    "ppt-approval-threshold": "TH 未入选，改用同族的正式组件",
    "ppt-process-scope": "PS 未入选，改用同族的正式组件",
    "ppt-form-list": "FL 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-interface-list": "IF 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-process-acceptance": "AC 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-cost-cards": "CS 未入选，改用同族的正式组件",
    "ppt-process-docs": "DO 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-conflict-points": "CF 未入选，改用同族的正式组件",
    "ppt-external-dependency": "ED 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-stakeholder-needs": "SN 未入选，改用同族的正式组件",
    "ppt-lessons-learned": "LL 未入选，改用同族的正式组件",
    "ppt-common-errors": "CE 未入选，改用同族的正式组件",
    "ppt-resource-needs": "RN 未入选，改用 AH / IL / PK 一类的清单组件",
    "ppt-sensitivity": "SE 未入选，改用同族的正式组件",
    "ppt-key-role-backup": "KB 未入选，改用 AH / IL / PK 一类的清单组件",
    # ppt-funnel 已恢复为正式组件 FN（2–5 层），不再列入下线名单
}

BASE_CLASSES = {
    "slide-container", "content-wrapper", "slide-header", "row", "row-main", "col",
    "card", "flex-1", "main-title", "section-title", "text-sm", "text-xs",
    "metric-num", "label-primary", "list-item", "slide-kicker", "slide-subtitle",
    "chart-box", "chart-dom",
}

COMPONENT_PREFIXES = tuple(root for roots in COMPONENT_MAP.values() for root in roots)

# 图元层：不占组件名额，用来填组件之外的信息
PRIMITIVE_PREFIXES = (
    "ppt-facts", "ppt-numwall", "ppt-rankbar", "ppt-numlist", "ppt-deflist",
    "ppt-callout", "ppt-note", "ppt-quote",
)

# 装饰件：不占组件名额，必须靠图形类名出图；遮罩 / 折角只能放在 .card 内
DECO_PREFIXES = ("ppt-icon", "ppt-mask", "ppt-fold")

RING_PREFIX = "ppt-metric-ring"
RING_CLASSES = {RING_PREFIX, *(RING_PREFIX + "--" + x for x in ("up", "down")),
                *(RING_PREFIX + "__" + x for x in
                  ("dial", "label", "value", "caption"))}
# A 的圆环（双层雾晕 + 内环）/ 箭头已以 SVG data URI 内嵌在 components-v2.css，页面不写图形；
# 环只表示"当前值 + 方向"，不存在占比弧，--ratio / --ring-progress 已下线

def match_deprecated(tok):
    """返回命中的已下线前缀（最长优先），未命中返回 None。"""
    for dep in sorted(DEPRECATED, key=len, reverse=True):
        if tok == dep or tok.startswith(dep + "__") or tok.startswith(dep + "--") \
           or tok.startswith(dep + "-"):
            return dep
    return None

def _read_css_classes(path) -> set:
    """从一份 CSS 里解析真实类名；先去掉注释与 url(...) 数据，避免误抓。"""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return set()
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"url\([^)]*\)", "", text)
    return set(re.findall(r"\.([A-Za-z][\w-]*)", text))

_CSS_CLASSES = None

def css_classes() -> set:
    """assets/base-shell.css + components-v2.css 里实际定义的类名集合。

    只有这里存在的类名才放行；CSS 读不到时退回前缀规则，避免校验器整体失效。
    """
    global _CSS_CLASSES
    if _CSS_CLASSES is None:
        root = Path(__file__).resolve().parent.parent
        names = set()
        for name in ("base-shell.css", "components-v2.css"):
            names |= _read_css_classes(root / "assets" / name)
        _CSS_CLASSES = names
    return _CSS_CLASSES

def is_allowed_class(token: str) -> bool:
    real = css_classes()
    if real:                        # 以 CSS 为准：拼错的子类直接判死
        return token in real
    # ---- 以下为 CSS 缺失时的兜底（旧行为） ----
    if token.startswith(RING_PREFIX):
        return token in RING_CLASSES
    if token in BASE_CLASSES:
        return True
    for p in COMPONENT_PREFIXES + PRIMITIVE_PREFIXES:
        if token == p or token.startswith(p + "__") or token.startswith(p + "--"):
            return True
    return False

class Report:
    def __init__(self):
        self.items = []

    def add(self, level, rule, msg, detail=None):
        self.items.append({"level": level, "rule": rule, "msg": msg, "detail": detail})

    def ok(self, rule, msg):
        self.add("PASS", rule, msg)

    def warn(self, rule, msg, detail=None):
        self.add("WARN", rule, msg, detail)

    def err(self, rule, msg, detail=None):
        self.add("ERROR", rule, msg, detail)

    @property
    def errors(self):
        return [i for i in self.items if i["level"] == "ERROR"]

    @property
    def warns(self):
        return [i for i in self.items if i["level"] == "WARN"]

def check_queue_aging(scope, r):
    """R42: AG 的逐行结构、共同刻度、数量和超时比例。

    R36 检查根部骨架及数量；本规则验证数据与实际用于绘制的 --w 一致。
    账龄边界是否完整、SLA 是否来自原始资料仍须人工核对，无法从自由文本推断。
    """
    prefix = "ppt-queue-aging"
    cls = lambda suffix: prefix + "__" + suffix

    def children(node):
        return node.find_all(recursive=False) if node else []

    def direct(node, name):
        return [child for child in children(node) if name in (child.get("class") or [])]

    def count(text, label=False):
        # 每段是非负整数；汇总允许在数字后写「件在办」等说明。
        pattern = r"\s*(\d+(?:,\d{3})*)\s*([^\d.,+\-%]*)\s*" if label else r"\s*(\d+(?:,\d{3})*)\s*"
        match = re.fullmatch(pattern, text or "")
        if not match:
            return None
        try:
            return int(match.group(1).replace(",", ""))
        except ValueError:  # 例如超过 Python 整数位数上限的异常生成结果
            return None

    def number_label(text):
        match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([^\d.,+\-%]*)\s*", text or "")
        if not match:
            return None, ""
        value = float(match.group(1))
        return (value, match.group(2).strip()) if math.isfinite(value) else (None, "")

    def color(node, part):
        start = cls(part) + "--"
        return [token[len(start):] for token in (node.get("class") or [])
                if token.startswith(start) and token[len(start):] in "abcde"
                and len(token[len(start):]) == 1]

    roots = scope.select("." + prefix)
    orphans = [el for el in scope.find_all(True)
               if any(token.startswith(prefix + "__") for token in (el.get("class") or []))
               and not el.find_parent(class_=prefix)]
    if orphans:
        r.err("R42", f"AG 有 {len(orphans)} 个子元素不在 .{prefix} 根节点内")

    scales = []
    for index, root in enumerate(roots, 1):
        bad = []
        if root.find_parent(class_=prefix):
            bad.append("AG 根节点不可嵌套")
        # 不让内联 CSS 改写色段实际长度；唯一开放 __segment 的 --w。
        for el in [root, *root.find_all(True)]:
            if el.get("style") and cls("segment") not in (el.get("class") or []):
                bad.append("AG 内除色段 --w 外不得写内联样式")
                break

        raw_scale = root.get("data-scale-max", "")
        if not re.fullmatch(r"\d+(?:\.\d+)?", raw_scale):
            scale = None
        else:
            scale = float(raw_scale)
            if not math.isfinite(scale) or scale <= 0:
                scale = None
        if scale is None:
            bad.append("根节点 data-scale-max 须为大于 0 的共同刻度上限")
        else:
            scales.append(scale)
        no_risk = prefix + "--no-risk" in (root.get("class") or [])
        risk_from = root.get("data-risk-from")
        if no_risk and risk_from is not None:
            bad.append("--no-risk 不应同时声明 data-risk-from")
        if not no_risk and risk_from not in tuple("abcde"):
            bad.append("已知 SLA 时 data-risk-from 须指向首个超时段 a–e")

        legends = direct(root, cls("legend"))
        bodies = direct(root, cls("body"))
        if len(legends) != 1 or len(bodies) != 1:
            bad.append("需要一个直接子元素 __legend 和一个 __body")
        legend = legends[0] if len(legends) == 1 else None
        body = bodies[0] if len(bodies) == 1 else None
        items = direct(legend, cls("legend-item"))
        letters = list("abcde"[:len(items)])
        labels = {}
        if not 3 <= len(items) <= 5:
            bad.append("图例需要 3–5 个直接子元素 __legend-item")
        if legend and len(legend.select("." + cls("legend-item"))) != len(items):
            bad.append("图例条目必须直接放在 __legend 中")
        for letter, item in zip(letters, items):
            swatches = direct(item, cls("swatch"))
            label = item.get_text(" ", strip=True)
            if len(swatches) != 1 or color(swatches[0], "swatch") != [letter]:
                bad.append(f"图例第 {letter} 段须有且只有一个对应 --{letter} 的色块")
            if not label:
                bad.append(f"图例第 {letter} 段须写账龄区间")
            labels[letter] = re.sub(r"\s+", "", label)
        notes = direct(legend, cls("legend-note"))
        if no_risk:
            if notes:
                bad.append("--no-risk 应省略风险说明")
        elif len(notes) != 1 or not notes[0].get_text(strip=True):
            bad.append("已知 SLA 时图例需写明超时阈值 __legend-note")
        if risk_from and risk_from not in letters:
            bad.append("data-risk-from 必须指向已有图例中的账龄段")

        axes = direct(body, cls("axis"))
        rows = direct(body, cls("row"))
        body_kids = children(body)
        if (len(axes) != 1 or body_kids != (axes + rows)
                or not 3 <= len(rows) <= 5):
            bad.append("__body 须依次包含一个 __axis 和 3–5 个 __row")
        if axes:
            axis_kids = children(axes[0])
            need = 2 if no_risk else 3
            if (len(axis_kids) != need or len(axis_kids) < 2
                    or cls("scale") not in (axis_kids[1].get("class") or [])
                    or not axis_kids[0].get_text(strip=True)
                    or (not no_risk and not axis_kids[-1].get_text(strip=True))):
                bad.append("__axis 须依次包含队列标题、__scale，以及有 SLA 时的风险标题")
            else:
                ticks = children(axis_kids[1])
                if len(ticks) != 3:
                    bad.append("__scale 须依次写 0、上限一半、上限三个刻度")
                else:
                    parsed = [number_label(t.get_text(" ", strip=True)) for t in ticks]
                    if (any(value is None for value, _ in parsed) or not parsed[-1][1]
                            or (scale is not None and any(
                                not math.isclose(value, expected, rel_tol=1e-10, abs_tol=1e-8)
                                for (value, _), expected in zip(parsed, (0, scale / 2, scale))))):
                        bad.append("刻度应为 0、上限一半、上限，末刻度须写单位")

        for row_index, row in enumerate(rows, 1):
            where = f"第 {row_index} 行"
            queues = direct(row, cls("queue"))
            tracks = direct(row, cls("track"))
            risks = direct(row, cls("risk"))
            details = direct(row, cls("detail"))
            expected_kids = queues + tracks + ([] if no_risk else risks) + details
            if (len(queues) != 1 or len(tracks) != 1 or len(risks) != (0 if no_risk else 1)
                    or len(details) > 1 or children(row) != expected_kids):
                bad.append(where + "须依次含 __queue、__track、可选 __risk、可选 __detail")
            queue_total = None
            if queues:
                qkids = children(queues[0])
                if (len(qkids) != 2 or qkids[0].name != "b" or qkids[1].name != "span"
                        or not qkids[0].get_text(strip=True)):
                    bad.append(where + "的 __queue 须写队列名和总件数")
                else:
                    queue_total = count(qkids[1].get_text(" ", strip=True), label=True)
                    if queue_total is None:
                        bad.append(where + "队列总量须为非负整数")

            segments = direct(tracks[0], cls("segment")) if tracks else []
            if tracks and (children(tracks[0]) != segments or len(segments) != len(items)):
                bad.append(where + "的 __segment 数量须与图例一致且均为 __track 直接子元素")
            values, tiny_values = [], {}
            for pos, segment in enumerate(segments):
                letter = "abcde"[pos] if pos < 5 else None
                if letter is None or color(segment, "segment") != [letter]:
                    bad.append(where + "色段须按图例顺序逐个使用 --a 至 --e")
                is_tiny = cls("segment--tiny") in (segment.get("class") or [])
                text = segment.get_text(" ", strip=True)
                if is_tiny:
                    value = count(segment.get("data-value", ""))
                    if text or segment.find(True) or value is None:
                        bad.append(where + "的 --tiny 须留空并在 data-value 写非负整数")
                    if letter is not None:
                        tiny_values[letter] = value
                else:
                    value = count(text)
                    if value is None or segment.find(True) or segment.has_attr("data-value"):
                        bad.append(where + "的色段须只写非负整数；过窄时使用 --tiny 和 data-value")
                    if value == 0:
                        bad.append(where + "的零值色段须使用 --tiny 和 __detail")
                values.append(value)
                style = segment.get("style", "") or ""
                match = re.fullmatch(r"\s*--w\s*:\s*((?:\d+(?:\.\d+)?|\.\d+))%\s*;?\s*", style)
                width = float(match.group(1)) if match else None
                if width is None or not math.isfinite(width) or not 0 <= width <= 100:
                    bad.append(where + "色段只允许内联 --w:0–100%")
                elif value is not None and scale is not None:
                    if value > scale:
                        bad.append(where + "色段件数不得超过共同刻度上限")
                    else:
                        target = value / scale * 100
                        precision = len(match.group(1).partition(".")[2])
                        # 普通值按至少两位小数四舍五入，极小非零段不得因舍入严重失真。
                        tolerance = min(0.0051, 0.5 * 10 ** (-precision) + 1e-9,
                                        target * 0.01 + 1e-9)
                        if (value > 0 and width == 0) or not math.isclose(
                                width, target, rel_tol=0, abs_tol=tolerance):
                            bad.append(where + "色段 --w 必须等于件数 ÷ 共同上限 × 100%（极小值保留更多位）")

            detail_items = direct(details[0], cls("detail-item")) if details else []
            seen = set()
            for item in detail_items:
                letter = item.get("data-bucket", "")
                b = item.find_all("b", recursive=False)
                actual = count(b[0].get_text(strip=True)) if len(b) == 1 else None
                text = re.sub(r"\s+", "", item.get_text(" ", strip=True))
                if (letter in seen or letter not in tiny_values or actual is None
                        or actual != tiny_values.get(letter)
                        or not labels.get(letter) or labels[letter] not in text):
                    bad.append(where + "的 __detail-item 须唯一对应过窄段，并写图例区间和正确件数")
                seen.add(letter)
            if (seen != set(tiny_values) or (details and children(details[0]) != detail_items)
                    or bool(details) != bool(tiny_values)):
                bad.append(where + "的每个 --tiny 色段须在 __detail 中各有一个明细")

            valid_values = len(values) == len(items) and all(value is not None for value in values)
            if valid_values:
                total = sum(values)
                if queue_total is not None and total != queue_total:
                    bad.append(where + "的队列总量须等于各账龄段件数之和")
                if scale is not None and total > scale:
                    bad.append(where + "的队列总量不得超过共同刻度上限")
                if risks and risk_from in letters:
                    risk = risks[0]
                    risk_kids = children(risk)
                    if len(risk_kids) != 2 or risk_kids[0].name != "b" or risk_kids[1].name != "span":
                        bad.append(where + "的 __risk 须包含件数 b 和占比 span")
                    else:
                        risk_value = count(risk_kids[0].get_text(" ", strip=True), label=True)
                        actual_risk = sum(values[letters.index(risk_from):])
                        if risk_value != actual_risk:
                            bad.append(where + "风险件数须等于首个超时段及之后各段之和")
                        shown = risk_kids[1].get_text(" ", strip=True)
                        if total == 0:
                            if not re.fullmatch(r"[—–-](?:\s*在办量)?", shown):
                                bad.append(where + "总量为 0 时风险占比应写 —")
                        else:
                            pct = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*%\s*([^\d%]*)\s*", shown)
                            if pct:
                                precision = len(pct.group(1).partition(".")[2])
                                tolerance = 0.5 * 10 ** (-precision) + 1e-8
                                valid_pct = math.isclose(float(pct.group(1)), actual_risk / total * 100,
                                                         rel_tol=0, abs_tol=tolerance)
                            else:
                                valid_pct = False
                            if not valid_pct:
                                bad.append(where + "风险占比须等于超时件数 ÷ 队列总量，按显示精度四舍五入")

        if bad:
            r.err("R42", f"AG 第 {index} 个实例不合规：" + "；".join(bad[:4]), bad)
        else:
            r.ok("R42", f"AG 第 {index} 个实例：{len(rows)} 个队列 / {len(items)} 个账龄段，刻度与风险口径一致")

    if len(scales) > 1 and any(not math.isclose(value, scales[0], rel_tol=1e-10, abs_tol=1e-8)
                               for value in scales[1:]):
        r.err("R42", "同一页的 AG 必须使用同一 data-scale-max，避免误导横向比较")
    if not roots and not orphans:
        r.ok("R42", "未使用积压账龄分布带，跳过")


def check_bench(scope, r):
    """R44: SC 多主体对标表的列数、行数、单元数与最优格数量。"""
    instances = scope.select(".ppt-bench")
    if not instances:
        r.ok("R44", "未使用多主体对标表，跳过")
        return
    for index, root in enumerate(instances, 1):
        bad = []
        style = root.get("style") or ""
        match = re.search(r"--cols\s*:\s*(\d+)", style)
        cols = None
        if not match:
            bad.append("根节点缺少 --cols（3–5 个主体）")
        else:
            cols = int(match.group(1))
            if not 3 <= cols <= 5:
                bad.append(f"--cols={cols} 超出 3–5")
        kids = [el for el in root.find_all(recursive=False) if getattr(el, "name", None)]
        heads = [el for el in kids if "ppt-bench__h" in (el.get("class") or [])]
        keys = [el for el in kids if "ppt-bench__k" in (el.get("class") or [])]
        vals = [el for el in kids if "ppt-bench__v" in (el.get("class") or [])]
        rest = [el for el in kids if el not in heads + keys + vals]
        if rest:
            bad.append(f"{len(rest)} 个子元素不是 __h / __k / __v")
        if cols is not None and len(heads) != cols + 1:
            bad.append(f"表头应为 {cols + 1} 个（1 个空格 + {cols} 个主体），实际 {len(heads)}")
        if not 3 <= len(keys) <= 5:
            bad.append(f"维度应为 3–5 行，实际 {len(keys)} 行")
        if cols is not None and len(vals) != len(keys) * cols:
            bad.append(f"数据单元应为 {len(keys) * cols} 个，实际 {len(vals)}")
        best = [el for el in vals if "ppt-bench__v--best" in (el.get("class") or [])]
        if len(best) > len(keys):
            bad.append(f"最优格 {len(best)} 个，超过维度数 {len(keys)}")
        if cols:
            crowded = []
            for row in range(len(keys)):
                hits = [el for el in vals[row * cols:(row + 1) * cols]
                        if "ppt-bench__v--best" in (el.get("class") or [])]
                if len(hits) > 1:
                    crowded.append(str(row + 1))
            if crowded:
                bad.append("第 " + "、".join(crowded) + " 行出现多个最优格")
        if bad:
            r.err("R44", f"SC 第 {index} 个实例不合规：" + "；".join(bad[:4]), bad)
        else:
            r.ok("R44", f"SC 第 {index} 个实例：{len(keys)} 个维度 × {cols} 个主体")
def check_causal_components(scope, r):
    """R43: 固定拓扑、节点归属、抑制标记和无障碍描述。

    CSS 固定三种关系的连线，禁止组件内部内联样式覆盖几何。此规则只能
    检查结构和标签一致性，不能证明因果、可比性、关系方向或数据真实。
    """
    seen = False
    for prefix, spec in CAUSAL_TOPOLOGIES.items():
        roots = scope.select('.' + prefix)
        orphans = [tag for tag in scope.find_all(True)
                   if any(cls.startswith(prefix + '__') for cls in tag.get('class', []))
                   and not tag.find_parent(class_=prefix)]
        if orphans:
            seen = True
            r.err('R43', f'{prefix} 有 {len(orphans)} 个子元素不在组件根节点内')
        for index, component in enumerate(roots, 1):
            seen = True
            code = FLOW_CODE[prefix]
            bad = []
            if component.find_parent(class_=prefix):
                bad.append('根节点不可互相嵌套')
            if any((tag.get('style') or '').strip() for tag in [component] + component.find_all(True)):
                bad.append('组件内部不得用内联样式覆盖固定拓扑')
            stages = [tag for tag in component.find_all(recursive=False)
                      if prefix + '__stage' in tag.get('class', [])]
            if len(stages) != 1:
                bad.append('根节点需要一个直接子节点 __stage')
                stage = None
            else:
                stage = stages[0]
            aria = (stage.get('aria-label') or '').strip() if stage else ''
            if stage and (stage.get('role') != 'img' or not aria):
                bad.append('__stage 需要 role=img 及描述节点和方向的 aria-label')

            for kind in ('node', 'edge'):
                base = prefix + '__' + kind
                members = component.select('.' + base)
                expected = spec[kind + 's']
                if len(members) != len(expected):
                    bad.append(f'需要 {len(expected)} 个 __{kind}（当前 {len(members)} 个）')
                modifiers = []
                for member in members:
                    if member.parent is not stage:
                        bad.append(f'__{kind} 必须是 __stage 的直接子节点')
                    attrs = member.get('class', [])
                    choices = [c[len(base) + 2:] for c in attrs if c.startswith(base + '--')]
                    inhibit = kind == 'edge' and spec.get('loop') and 'inhibit' in choices
                    if inhibit:
                        choices.remove('inhibit')
                    if len(choices) != 1 or choices[0] not in expected:
                        bad.append(f'每个 __{kind} 必须且只能有一个有效的位置修饰类')
                        continue
                    pos = choices[0]
                    modifiers.append(pos)
                    if kind == 'node':
                        children = member.find_all(recursive=False)
                        if [child.name for child in children] != ['b', 'span'] or any(
                                child.find(True) or not child.get_text(strip=True) for child in children):
                            bad.append('每个节点需要非空的 b 名称和 span 说明')
                        else:
                            title, description = (child.get_text(strip=True) for child in children)
                            if aria and title not in aria:
                                bad.append(f'aria-label 未包含节点「{title}」')
                            if len(title) > 8 or len(description) > 10:
                                r.warn('R43', f'{code} 节点「{title[:12]}」文字较长，请检查渲染并保留完整原文')
                    else:
                        if member.name != 'i' or member.get('aria-hidden') != 'true' or member.get_text(strip=True) or member.find(True):
                            bad.append('连线需用空的 i 并加 aria-hidden=true')
                        if spec.get('loop') and bool(inhibit) != (pos == 'left'):
                            bad.append('BF 仅左侧连线需要 --inhibit 抑制标记')
                if Counter(modifiers) != Counter(expected):
                    bad.append(f'__{kind} 位置应各出现一次')

            if stage:
                bases = {prefix + '__node', prefix + '__edge'}
                if spec.get('loop'):
                    bases |= {prefix + '__core', prefix + '__sign'}
                for child in stage.find_all(recursive=False):
                    if len(bases.intersection(child.get('class', []))) != 1:
                        bad.append('__stage 只允许规定的节点、连线与回路标记')
                        break
            if spec.get('loop'):
                cores = component.select('.' + prefix + '__core')
                signs = component.select('.' + prefix + '__sign')
                if (len(cores) != 1 or cores[0].parent is not stage
                        or not cores[0].find('b', recursive=False)
                        or cores[0].find('b', recursive=False).get_text(strip=True) != 'B'
                        or not cores[0].find('span', recursive=False)
                        or cores[0].find('span', recursive=False).get_text(strip=True) != '平衡回路'):
                    bad.append('BF 需要一个 B / 平衡回路中心标记')
                if (len(signs) != 1 or signs[0].parent is not stage
                        or signs[0].get_text(strip=True) != '－ 抑制'):
                    bad.append('BF 需要一个「－ 抑制」标记')
            if bad:
                r.err('R43', f'{code} 第 {index} 个实例不合规：' + '；'.join(bad[:4]), bad)
            else:
                r.ok('R43', f'{code} 第 {index} 个实例的拓扑与标签通过；关系本身仍须核验')
    if not seen:
        r.ok('R43', '未使用因果关系组件，跳过')


def check(html: str) -> Report:
    r = Report()
    soup = BeautifulSoup(html, "html.parser")
    body = soup.body
    scope = body if body else soup
    raw_body = str(body) if body else html

    classes_all = []
    for tag in scope.find_all(True):
        classes_all.extend(tag.get("class", []) or [])

    def present(letter):
        for pre in COMPONENT_MAP[letter]:
            for tok in classes_all:
                if tok == pre or tok.startswith(pre + "__") or tok.startswith(pre + "--") \
                   or tok.startswith(pre + "-"):
                    return True
        return False

    # ------------------------------------------------ R01 grid
    grid_hits = [t.name for t in scope.find_all(True)
                 if re.search(r"(^|[;\s])grid(-[a-z]+){0,3}\s*:", t.get("style", "") or "")]
    if grid_hits:
        r.err("R01", f"出现 grid 属性（{len(grid_hits)} 处）", grid_hits[:5])
    else:
        r.ok("R01", "无 grid 属性")

    # ------------------------------------------------ R02 inline 尺寸
    bad_inline = []
    for tag in scope.find_all(True):
        st = tag.get("style", "") or ""
        cls = " ".join(tag.get("class", []))
        for prop in ("height", "max-height", "overflow"):
            if re.search(rf"(^|[;\s]){prop}\s*:", st):
                bad_inline.append(f'<{tag.name} class="{cls}"> {prop}')
        mh = re.search(r"(^|[;\s])min-height\s*:\s*([^;]+)", st)
        if mh and mh.group(2).strip() not in ("0", "0px", "0pt"):
            bad_inline.append(f'<{tag.name}> min-height:{mh.group(2).strip()}（只允许 0）')
    if bad_inline:
        r.err("R02", f"inline style 出现禁用的尺寸/溢出属性（{len(bad_inline)} 处）", bad_inline[:6])
    else:
        r.ok("R02", "inline style 无 height / max-height / overflow，min-height 均为 0")

    # ------------------------------------------------ R03 flex:1 必带 min-height:0
    missing = []
    for tag in scope.find_all(True):
        st = tag.get("style", "") or ""
        if re.search(r"flex\s*:\s*[0-9.]+\s*(;|$)", st) and "min-height" not in st:
            missing.append(f'<{tag.name} class="{" ".join(tag.get("class", []))}">')
    if missing:
        r.err("R03", f"{len(missing)} 个 flex:1 容器缺少 min-height: 0", missing[:6])
    else:
        r.ok("R03", "所有 flex:1 容器均带 min-height: 0")

    # ------------------------------------------------ R04 声明注释
    m = re.search(r"<!--\s*components\s*:([^>]*?)-->", raw_body)
    declared = set()
    decl_ok = False
    if not m:
        r.err("R04", "未找到 <!-- components: ... --> 声明注释（<body> 后第一个元素）")
    else:
        seg = raw_body[: m.start()]
        if re.search(r"<\s*(div|section|svg|p|span|script|table)\b", seg):
            r.err("R04b", "声明注释不是 <body> 后的第一个元素")
        else:
            r.ok("R04b", "声明注释位置正确（<body> 后第一个元素）")

        raw = m.group(1).strip()
        if raw.lower() == "none":
            r.ok("R04", "声明为 none（无组件）")
            decl_ok = True
        else:
            pairs = re.findall(r"([A-Za-z]+)\s*=\s*(yes|no)", raw)
            bad_no = [k for k, v in pairs if v == "no"]
            outside = [k for k, v in pairs if k.upper() not in ACTIVE]
            letters = [k.upper() for k, v in pairs if v == "yes" and k.upper() in ACTIVE]
            if bad_no:
                r.err("R04", f"声明注释只允许列 yes，出现了 no：{','.join(bad_no)}")
            elif outside:
                r.err("R04", f"声明注释出现已下线或未知字母：{','.join(outside)}"
                             f"（现行组件仅 {' '.join(ACTIVE)}，见 §4.0.1）")
            elif not letters:
                r.err("R04", "声明注释为空，应写 `none` 或列出用到的组件")
            elif letters != sorted(letters):
                r.warn("R04", f"声明注释未按字母升序：{''.join(letters)}")
                declared = set(letters)
                decl_ok = True
            else:
                declared = set(letters)
                decl_ok = True
                r.ok("R04", f"声明注释正确（{len(declared)} 项：{''.join(sorted(declared))}）")

    # ------------------------------------------------ R05/R06 声明一致性
    actual = {letter for letter in ACTIVE if present(letter)}
    if m and decl_ok:
        ghost = sorted(declared - actual)
        undecl = sorted(actual - declared)
        if ghost:
            r.err("R05", f"声明了但组件未出现：{','.join(ghost)}")
        else:
            r.ok("R05", "所有声明的组件都出现了")
        if undecl:
            r.err("R06", f"组件出现但未声明：{','.join(undecl)}")
        else:
            r.ok("R06", "出现的组件均已声明")

        # ------------------------------------------------ R07 数量上限
        if len(actual) > MAX_TOTAL:
            r.err("R07", f"组件 {len(actual)} 类，超过上限 {MAX_TOTAL}（数据 / 结构 / 视觉 / 辅助合计）："
                         f"{''.join(sorted(actual))}")
        elif not actual:
            pass  # 由 R30 统一裁决（组件 / 图元至少要有一样）
        else:
            n_struct = len(actual & STRUCT_LETTERS)
            if n_struct > 2:
                r.err("R07", f"主结构组件 {n_struct} 类（上限 2）："
                             f"{''.join(sorted(actual & STRUCT_LETTERS))}")
            else:
                r.ok("R07", f"组件 {len(actual)} 类（数据 {len(actual & DATA_LETTERS)} / "
                             f"结构 {n_struct} / 视觉及辅助 {len(actual & AUX_LETTERS)}）")

    # ------------------------------------------------ R30 组件或图元（禁止纯文本页）
    prim_used = sorted({t.split("__")[0].split("--")[0] for t in classes_all
                        if t.split("__")[0].split("--")[0] in PRIMITIVE_PREFIXES})
    if actual and prim_used:
        r.ok("R30", f"{len(actual)} 个组件 + {len(prim_used)} 类图元")
    elif actual:
        r.ok("R30", f"{len(actual)} 个组件（未用图元）")
    elif len(prim_used) >= 2:
        r.ok("R30", f"无组件，但用了 {len(prim_used)} 类图元：{'、'.join(prim_used)}")
    elif len(prim_used) == 1:
        r.warn("R30", f"只有 1 类图元（{prim_used[0]}）且无组件：画面容易变成文字块")
    else:
        r.err("R30", "既没有组件也没有图元：整页是纯文字块（至少上 1 个组件，或 2 类图元）")

    # ------------------------------------------------ R40 视觉权重三档（S1）
    wts = scope.select("[class*='ppt-wt--']")
    tiers = {"primary": 0, "secondary": 0, "tertiary": 0}
    bad_tier = []
    for node in wts:
        hit = [c for c in (node.get("class") or [])
               if c in ("ppt-wt--primary", "ppt-wt--secondary", "ppt-wt--tertiary")]
        if len(hit) != 1:
            bad_tier.append(("、".join(hit) or "（无档位）", node.get_text(strip=True)[:12]))
            continue
        tiers[hit[0].split("--")[1]] += 1
    if bad_tier:
        r.err("R40", f"{len(bad_tier)} 个 ppt-wt 块的档位不合法：每个块只能有一个 --primary / --secondary / --tertiary",
              "; ".join(f"{a}（{b}）" for a, b in bad_tier[:3]))
    elif tiers["primary"] > 1:
        r.err("R40", f"主块（--primary）出现 {tiers['primary']} 个：一页最多 1 个，多了就没有主次")
    if not bad_tier and tiers["primary"] <= 1 and wts:
        parts = [f"主 {tiers['primary']}"]
        if tiers["secondary"]:
            parts.append(f"次 {tiers['secondary']}")
        if tiers["tertiary"]:
            parts.append(f"辅 {tiers['tertiary']}")
        r.ok("R40", "视觉权重分档：" + " / ".join(parts))
    elif not wts:
        r.ok("R40", "未使用权重三档，跳过")

    # ------------------------------------------------ R41 状态机配对（SF）
    for machine in scope.select(".ppt-state-machine"):
        nodes = machine.select(".ppt-state-machine__node")
        arrows = machine.select(".ppt-state-machine__arrow")
        backs = machine.select(".ppt-state-machine__back")
        bad = []
        if not nodes:
            bad.append("没有 __node 状态框")
        if len(arrows) != max(len(nodes) - 1, 0):
            bad.append(f"{len(nodes)} 个状态需要 {max(len(nodes) - 1, 0)} 个 __arrow（当前 {len(arrows)} 个）")
        cols = []
        for node in nodes:
            m = re.search(r"--c\s*:\s*(\d+)", node.get("style", "") or "")
            if not m:
                bad.append(f"状态「{node.get_text(strip=True)[:8]}」缺 --c 列号")
            else:
                cols.append(int(m.group(1)))
        if cols and cols != sorted(cols):
            bad.append(f"状态没按 --c 从左到右排：{cols}")
        if len(set(cols)) != len(cols):
            bad.append(f"状态 --c 列号重复：{cols}")
        if any(c % 2 == 0 for c in cols):
            bad.append(f"状态应落在奇数列（1/3/5/7/9），当前 {cols}")
        for back in backs:
            m = re.search(r"--c\s*:\s*(\d+)\s*/\s*(\d+)", back.get("style", "") or "")
            if not m:
                bad.append("__back 需要 --c:起点/终点")
                continue
            start, end = int(m.group(1)), int(m.group(2))
            if start >= end:
                bad.append(f"__back 的 --c 起点应小于终点（当前 {start}/{end}）")
            span = [c for c in cols if start <= c <= end]
            if len(span) < 2:
                bad.append(f"__back 跨的列 {start}–{end} 里不足两个状态，回退无处可指")
            if not back.find("span"):
                bad.append("__back 需要 span 写回退条件")
        if bad:
            r.err("R41", f"状态机结构不合规（{len(bad)} 处）", "；".join(bad[:4]))
        else:
            r.ok("R41", f"状态机：{len(nodes)} 个状态 / {len(arrows)} 条正向箭头 / {len(backs)} 条回退")

    # ------------------------------------------------ R42 积压账龄分布（AG）
    check_queue_aging(scope, r)

    # ------------------------------------------------ R43 因果关系组件拓扑（BF / IP / TC）
    check_causal_components(scope, r)
    check_bench(scope, r)

    # ------------------------------------------------ R31 等大卡片堆
    cards = scope.select(".card")
    same = [c for c in cards if c.find_parent(class_="card") is None]
    if len(same) >= 4:
        r.warn("R31", f"顶层卡片 {len(same)} 张：4 张以上等大卡容易排成\"墓碑阵\"，"
                      f"考虑改用 ppt-numlist / ppt-numwall / 组件")
    else:
        r.ok("R31", f"顶层卡片 {len(same)} 张（≤3）")

    # ------------------------------------------------ R21 已下线组件
    hits = Counter()
    for tok in classes_all:
        d = match_deprecated(tok)
        if d:
            hits[d] += 1
    if hits:
        detail = [f"{k} → {DEPRECATED[k]}" for k in hits]
        r.err("R21", f"使用了已下线组件（{len(hits)} 种）", detail)
    else:
        r.ok("R21", "未使用已下线组件")

    # ------------------------------------------------ R22 原生表格
    tables = scope.find_all("table")
    if tables:
        r.err("R22", f"出现原生 <table>（{len(tables)} 处）：定性多维对照用 SM 评分矩阵或 P 双侧对比，可量化对照用 §5 图表")
    else:
        r.ok("R22", "无原生 <table>")

    # ------------------------------------------------ R09 类名白名单
    unknown = Counter(t for t in classes_all
                      if not is_allowed_class(t) and match_deprecated(t) is None)
    if unknown:
        r.err("R09", f"出现白名单外的类名：{dict(unknown)}")
    else:
        r.ok("R09", "类名全部在白名单内")

    # ------------------------------------------------ R10 货币 $
    scripts = "\n".join(s.string or "" for s in scope.find_all("script"))
    if re.search(r"\$['\"]", scripts):
        r.err("R10", "ECharts 中 $ 后直接跟引号（会炸转换器）")
    else:
        r.ok("R10", "货币 $ 写法安全（或无图表）")

    # ------------------------------------------------ R11 center
    if re.search(r"justify-content\s*:\s*center", str(scope)):
        r.err("R11", "出现 justify-content: center（必然留白）")
    else:
        r.ok("R11", "无 justify-content: center")

    hi = len(scope.select(".ppt-flow__node--accent"))
    if hi > 1:
        r.warn("R12", f"强调块共 {hi} 处（--hi / --accent），建议 ≤1")

    # ------------------------------------------------ R13 标题
    title = scope.select_one(".main-title")
    if title:
        t = title.get_text(strip=True)
        if len(t) > 22:
            r.err("R13", f"主标题 {len(t)} 字（≤22）：{t}")
        elif re.match(r"^.{2,8}(分析|概述|介绍|汇报|说明)$", t):
            r.warn("R13", f"主标题像目录式标题，建议改结论句：{t}")
        else:
            r.ok("R13", f"主标题 {len(t)} 字")
    elif body:
        r.err("R13", "缺少 .main-title")

    # ------------------------------------------------ R15 图表
    charts = scope.select(".chart-dom")
    if charts:
        for c in charts:
            cid = c.get("id", "")
            if not re.match(r"^[a-z][a-zA-Z0-9]*$", cid):
                r.err("R15", f"chart-dom id 不合规（需语义化驼峰）：'{cid}'")
        pushed = scripts.count("window.charts.push")
        if pushed < len(charts):
            r.err("R15", f"{len(charts)} 个图表但仅 {pushed} 次 window.charts.push()")
        else:
            r.ok("R15", "图表均已登记到 window.charts")
        # R23：有图表必须有数据来源（§4.5）
        if not re.search(r"数据来源", scope.get_text()):
            r.warn("R23", "有图表但未找到「数据来源」文字（§4.5：主内容末行 text-xs）")

    # ------------------------------------------------ R16 密度
    thin = []
    for c in scope.select(".card"):
        txt = c.get_text(" ", strip=True)
        if len(txt) < 30:
            thin.append(txt[:24])
    if thin:
        r.warn("R16", f"{len(thin)} 个卡片文字过少（<30 字），可能内容不足", thin[:4])

    # ------------------------------------------------ R24 row-main 纵向陷阱（WARN）
    for rm in scope.select(".row-main"):
        blocks = [c for c in rm.find_all(recursive=False)
                  if getattr(c, "name", None) == "div" and "row" not in (c.get("class") or [])]
        if len(blocks) >= 2:
            r.warn("R24", f".row-main 直接放了 {len(blocks)} 个区块：主区是纵向的，"
                          "要横排请在里面套一层 class=\"row\"（§3.4）；若本意就是上下排列可忽略")
            break

    # ------------------------------------------------ R27 时间轴（B）
    timelines = scope.select(".ppt-data-timeline")
    if timelines:
        for idx, tl in enumerate(timelines, 1):
            cls = tl.get("class") or []
            items = tl.select(".ppt-data-timeline__item")
            n_cur = len([i for i in items if i.get("data-state") == "current"])
            if n_cur > 1:
                r.err("R27", f"第 {idx} 条时间轴有 {n_cur} 个 data-state=\"current\"（最多 1 个）")

            if "ppt-data-timeline--curve" in cls:
                rows = tl.select(".ppt-data-timeline__row")
                mcols = re.search(r"--tl-cols\s*:\s*(\d+)", tl.get("style", "") or "")
                cols = int(mcols.group(1)) if mcols else None
                if cols is None:
                    r.warn("R27", f"第 {idx} 条弯曲时间轴未写 --tl-cols，按 4 列校验")
                    cols = 4
                elif not 3 <= cols <= 5:
                    r.err("R27", f"第 {idx} 条弯曲时间轴 --tl-cols={cols}（只允许 3~5）")
                if not 2 <= len(rows) <= 3:
                    r.err("R27", f"第 {idx} 条弯曲时间轴有 {len(rows)} 行（应为 2~3 行 __row）")
                for ri, row in enumerate(rows):
                    rcls = row.get("class") or []
                    ritems = row.select(".ppt-data-timeline__item")
                    if len(ritems) > cols:
                        r.err("R27", f"第 {idx} 条弯曲线第 {ri+1} 行 {len(ritems)} 个节点，超过 --tl-cols={cols}")
                    elif ri < len(rows) - 1 and len(ritems) != cols:
                        r.err("R27", f"第 {idx} 条弯曲线第 {ri+1} 行未写满（{len(ritems)}/{cols}），非末行必须写满")
                    should_rev = (ri % 2 == 1)
                    has_rev = "ppt-data-timeline__row--reverse" in rcls
                    if should_rev and not has_rev:
                        r.err("R27", f"第 {idx} 条弯曲线第 {ri+1} 行缺少 __row--reverse（偶数行必须反向）")
                    if (not should_rev) and has_rev:
                        r.err("R27", f"第 {idx} 条弯曲线第 {ri+1} 行不应加 __row--reverse（奇数行左→右）")
            elif "ppt-data-timeline--h" in cls:
                if len(items) > 6:
                    r.warn("R27", f"第 {idx} 条横向时间轴有 {len(items)} 个节点（建议 ≤6，超出改用 --curve）")

        if not any(i["rule"] == "R27" and i["level"] in ("WARN", "ERROR") for i in r.items):
            r.ok("R27", f"{len(timelines)} 条时间轴的节点数与状态合规")
    else:
        r.ok("R27", "无时间轴，跳过")

    # ------------------------------------------------ R25 指标趋势环（A）
    rings = scope.select(".ppt-metric-ring")
    if len(rings) > 2:
        r.err("R25", f"指标趋势环 {len(rings)} 个实例（每页最多 2 个，两个时横排）")
    if any(t.startswith(RING_PREFIX) for t in classes_all) and not rings:
        r.err("R25", "有趋势环子类 / 修饰类，但缺少 ppt-metric-ring 根节点")

    for idx, ring in enumerate(rings, 1):
        prefix = f"第 {idx} 个趋势环："
        cl = set(ring.get("class") or [])
        directions = cl & {RING_PREFIX + "--up", RING_PREFIX + "--down"}
        direction = next(iter(directions)).split("--")[-1] if len(directions) == 1 else None
        if direction is None:
            r.err("R25", prefix + "--up / --down 必须且只能选一个")
        if ring.name != "div":
            r.err("R25", prefix + "根节点必须为 div")
        if ring.find_parent(class_=RING_PREFIX):
            r.err("R25", prefix + "不得嵌套指标趋势环")

        # 根节点只开放变量和边距，SVG 及子元素不许覆盖组件 CSS。
        styles = {}
        for part in (ring.get("style", "") or "").split(";"):
            if not part.strip():
                continue
            if ":" not in part:
                r.err("R25", prefix + "style 声明不完整")
                continue
            k, v = (x.strip() for x in part.split(":", 1))
            if k in styles:
                r.err("R25", prefix + f"重复 style 属性 {k}")
            styles[k] = v
        allowed_styles = {"--ring-size", "margin", "margin-top",
                          "margin-right", "margin-bottom", "margin-left"}
        for k in styles.keys() - allowed_styles:
            if k == "--ring-progress":   # 由下方专门报「已下线」，避免重复
                continue
            r.err("R25", prefix + f"不允许覆盖 {k}，尺寸与方向使用组件变量 / 修饰类")
        if "--ring-size" in styles:
            msize = re.fullmatch(r"(\d+(?:\.\d+)?)(pt|px)", styles["--ring-size"])
            size_px = (float(msize.group(1)) * (4 / 3 if msize.group(2) == "pt" else 1)
                       if msize else 0)
            if not 112 <= size_px <= 192:
                r.err("R25", prefix + "--ring-size 应为 84pt~144pt（或 112px~192px）")

        dial = ring.select_one(".ppt-metric-ring__dial")
        caption = ring.select_one(".ppt-metric-ring__caption")
        label = ring.select_one(".ppt-metric-ring__label")
        value = ring.select_one(".ppt-metric-ring__value")
        label_text = label.get_text(strip=True) if label else ""
        value_text = value.get_text(strip=True) if value else ""
        caption_text = caption.get_text(strip=True) if caption else ""
        if not all((label_text, value_text, caption_text)):
            r.err("R25", prefix + "指标名、当前值、比较说明不可为空")
        if len(label_text) > 10 or sum(1 if ord(c) > 127 else .6 for c in label_text) > 6.1:
            r.warn("R25", prefix + "标签可能过长（建议 ≤6 个汉字 / ≤10 个拉丁字符），勿靠缩字解决")
        if len(value_text) > 8:
            r.warn("R25", prefix + "中心值可能挤出圆环；保留原文单位，太长时改普通文字")

        up = r"上升|提升|增长|增加|提高"
        down = r"下降|降低|减少|下滑|下跌"
        expected = up if direction == "up" else down
        opposite = down if direction == "up" else up
        if direction and not re.search(expected, caption_text):
            r.err("R25", prefix + "比较说明必须明写与箭头一致的上升 / 下降方向")
        # 环不表示占比：源图里没有进度弧，任何 --ratio / --ring-progress 都是臆造
        if RING_PREFIX + "--ratio" in cl:
            r.err("R25", prefix + "--ratio 已下线：环只画『当前值 + 方向』，不画占比 / 达成率弧")
        if "--ring-progress" in styles:
            r.err("R25", prefix + "--ring-progress 已下线：环内弧线不存在，删掉此变量")

        # 锁定 4 行骨架：__dial(__label + __value) + __caption；图形由 CSS 生成。
        children = ring.find_all(recursive=False)
        if ([t.get("class") for t in children]
                != [[RING_PREFIX + "__dial"], [RING_PREFIX + "__caption"]]
                or [t.name for t in children] != ["div", "div"]):
            r.err("R25", prefix + "根节点只能依次含 div.__dial 与 div.__caption")
        if ring.find(["svg", "circle", "path", "img", "i"]):
            r.err("R25", prefix + "图形已内嵌在 CSS，内部禁止手写 svg / circle / path / 图标")
        if dial:
            parts = dial.find_all(recursive=False)
            if ([(t.name, t.get("class")) for t in parts]
                    != [("span", [RING_PREFIX + "__label"]), ("span", [RING_PREFIX + "__value"])]):
                r.err("R25", prefix + "__dial 内只能依次放 span.__label 与 span.__value")
            if dial.get("style"):
                r.err("R25", prefix + "__dial 不得写内联样式（大小用 --ring-size）")
            for t in parts:
                if t.get("style") or t.find(True):
                    r.err("R25", prefix + "__label / __value 只放纯文本，不加样式或嵌套标签")
                    break

    if rings and not re.search("数据来源", scope.get_text()):
        r.warn("R25", "有指标趋势环但未找到「数据来源」文字（不得编造来源）")
    if not any(i["rule"] == "R25" and i["level"] in ("WARN", "ERROR") for i in r.items):
        r.ok("R25", f"{len(rings)} 个指标趋势环的方向与 4 行骨架合规" if rings else "无指标趋势环，跳过")

    def direct(el, cls_name):
        """直接子元素中带指定类名（整词）的节点。"""
        return [c for c in el.find_all(recursive=False)
                if cls_name in (c.get("class") or [])]

    def has(el, cls_name):
        return cls_name in (el.get("class") or [])

    def style_var(el, name):
        m = re.search(rf"{re.escape(name)}\s*:\s*([^;]+)", el.get("style", "") or "")
        return m.group(1).strip() if m else None

    r32_bad, r32_warn = [], []

    cycles = scope.select(".ppt-cycle")
    for idx, cy in enumerate(cycles, 1):
        nodes = direct(cy, "ppt-cycle__node")
        if len(nodes) != 4:
            r32_bad.append(f"第 {idx} 个闭环图有 {len(nodes)} 个 __node（必须 4 个）")
        dirs = Counter()
        for n in nodes:
            for d in ("top", "right", "bottom", "left"):
                if has(n, f"ppt-cycle__node--{d}"):
                    dirs[d] += 1
        missing = [d for d in ("top", "right", "bottom", "left") if dirs[d] == 0]
        dup = [d for d in dirs if dirs[d] > 1]
        if missing:
            r32_bad.append(f"第 {idx} 个闭环图缺少方位修饰类：{'、'.join('--' + d for d in missing)}")
        if dup:
            r32_bad.append(f"第 {idx} 个闭环图方位重复：{'、'.join('--' + d for d in dup)}")
        if len(direct(cy, "ppt-cycle__hub")) > 1:
            r32_bad.append(f"第 {idx} 个闭环图 __hub 超过 1 个")
        arrows = direct(cy, "ppt-cycle__arrow")
        if arrows and len(arrows) != 4:
            r32_bad.append(f"第 {idx} 个闭环图 __arrow 有 {len(arrows)} 个（应为 0 或 4 个）")

    if r32_bad:
        r.err("R32", f"新结构组件骨架不合规（{len(r32_bad)} 处）", r32_bad[:6])
    for w in r32_warn[:4]:
        r.warn("R32", w)
    if not r32_bad and not r32_warn:
        r.ok("R32", "闭环结构校验通过")
    # ------------------------------------------------ R33 装饰件（icon / mask / fold）
    icon_variants = {"appgrid", "datastore", "console", "clock", "verified", "return", "blocked", "catalog", "share", "policy", "quality", "realtime", "resource", "device", "tune",
                     "analysis", "monitor", "scan"}
    r33_bad, r33_warn = [], []

    icons = scope.select(".ppt-icon")
    for idx, ic in enumerate(icons, 1):
        picked = {v for v in icon_variants if f"ppt-icon--{v}" in (ic.get("class") or [])}
        if len(picked) != 1:
            r33_bad.append(f"第 {idx} 个 ppt-icon 有 {len(picked)} 个图标变体（必须且只能 1 个）")
    if len(icons) > 4:
        r33_warn.append(f"本页有 {len(icons)} 个图标（建议 ≤4 个）")

    masks = scope.select(".ppt-mask")
    for idx, mk in enumerate(masks, 1):
        parent = mk.parent
        if not has(parent, "card"):
            r33_bad.append(f"第 {idx} 个 ppt-mask 的父元素不是 .card（需要 .card 的定位与裁切）")
        elif len(direct(parent, "ppt-mask")) > 1:
            r33_bad.append(f"第 {idx} 个 ppt-mask 所在的 .card 里遮罩超过 1 个")

    folds = scope.select(".ppt-fold")
    fold_by_parent = {}
    for fld in folds:
        parent = fld.parent
        if not has(parent, "card"):
            r33_bad.append("ppt-fold 的父元素不是 .card（需要 .card 的定位与裁切）")
        fold_by_parent.setdefault(id(parent), []).append(fld)
    for group in fold_by_parent.values():
        if len(group) > 2:
            r33_bad.append(f"同一张 .card 里有 {len(group)} 个折角（至多 2 个）")
        if sum(1 for f in group if has(f, "ppt-fold--bl")) > 1:
            r33_bad.append("同一张 .card 里有 2 个左下折角（--bl 至多 1 个）")

    kinds = sum(1 for pre in DECO_PREFIXES if scope.select(f".{pre}"))
    if kinds > 2:
        r33_warn.append(f"本页用了 {kinds} 类装饰件（建议 ≤2 类）")

    if r33_bad:
        r.err("R33", f"装饰件用法不合规（{len(r33_bad)} 处）", r33_bad[:6])
    for w in r33_warn[:4]:
        r.warn("R33", w)
    if not r33_bad and not r33_warn:
        used_deco = [n for n, e in (("图标", icons), ("遮罩", masks), ("折角", folds)) if e]
        r.ok("R33", f"装饰件合规：{'、'.join(used_deco)}" if used_deco else "无装饰件，跳过")

    # ------------------------------------------------ R29 页面禁止手写 z-index（§3.9）
    zi_hits = []
    for tag in scope.find_all(True):
        st = tag.get("style", "") or ""
        if re.search(r"(^|[;\s])z-index\s*:", st):
            zi_hits.append(" ".join(tag.get("class", [])) or tag.name)
    if zi_hits:
        r.err("R29", f"页面手写 z-index（{len(zi_hits)} 处）：层级由组件 CSS 管理", zi_hits[:4])
    else:
        r.ok("R29", "页面无手写 z-index")

    # ------------------------------------------------ R26 页面禁止 SVG
    svgs = scope.find_all("svg")
    if svgs:
        r.err("R26", f"页面出现 {len(svgs)} 个 <svg>：图形一律由组件 CSS 生成"
                     "（图形样式由 components-v2.css 提供），页面不手写 SVG")
    else:
        r.ok("R26", "页面无手写 SVG")

    # 内网参考组件以语义区而非修饰类区分，每个区需要有实际内容。
    for root, parts in {
        "ppt-hub-spokes": ("core",),
        "ppt-paired-bars": ("scale",),
        "ppt-exchange": ("left", "outbound", "inbound", "right"),
        "ppt-diagnosis": ("inputs", "engine", "action"),
    }.items():
        for component in scope.select("." + root):
            for part in parts:
                children = direct(component, root + "__" + part)
                if len(children) != 1 or not children[0].get_text(strip=True):
                    r.err("R34", f"{root} 需要一个有内容的直接子区 __{part}")

    for root, item, low, high in (
        ("ppt-hub-spokes", "node", 4, 4), ("ppt-paired-bars", "row", 2, 4),
    ):
        for chart in scope.select("." + root):
            items = direct(chart, root + "__" + item)
            if not low <= len(items) <= high or any(not entry.get_text(strip=True) for entry in items):
                r.err("R34", f"{root} 需要 {low}–{high} 个非空的直接子项 __{item}")
    for row in scope.select(".ppt-paired-bars__row"):
        values = row.select(".ppt-paired-bars__series > .ppt-paired-bars__value")
        if len(values) != 2 or any(
            not re.fullmatch(r"(?:[0-9]{1,2}|100)(?:\.[0-9]+)?", str(value.get("data-value", "")))
            or float(value["data-value"]) > 100
            or not value.get_text(strip=True)
            for value in values
        ):
            r.err("R34", "BC 每行需要两个带期间标签的百分比，范围为 0–100")

    for cutaway in scope.select(".ppt-cutaway"):
        tiers = direct(cutaway, "ppt-cutaway__tier")
        if not 2 <= len(tiers) <= 4 or any(
            not tier.find("b", recursive=False) or not tier.find("span", recursive=False)
            or not all(node.get_text(strip=True) for node in tier.find_all(["b", "span"], recursive=False))
            for tier in tiers
        ):
            r.err("R34", "AV 需要 2–4 个 __tier，每层包含有内容的 b 层名和 span 说明")
    for flywheel in scope.select(".ppt-flywheel"):
        rings = direct(flywheel, "ppt-flywheel__ring")
        centers = direct(flywheel, "ppt-flywheel__center")
        nodes = direct(flywheel, "ppt-flywheel__node")
        if len(rings) != 1 or len(centers) != 1:
            r.err("R34", "FW 需要且只需要 1 个 __ring 和 1 个 __center")
        if len(nodes) != 5:
            r.err("R34", f"FW 需要 5 个 __node（当前 {len(nodes)} 个）")
        positions = Counter()
        for node in nodes:
            for index in range(1, 6):
                if has(node, f"ppt-flywheel__node--{index}"):
                    positions[index] += 1
            if not (node.find("b", recursive=False) and node.find("span", recursive=False)):
                r.err("R34", "FW 每个节点需要 b 标题和 span 说明")
        if sorted(positions) != [1, 2, 3, 4, 5] or any(count != 1 for count in positions.values()):
            r.err("R34", "FW 五个节点需要 --1 至 --5 各一个方位修饰类")
        if len(centers) == 1 and not (
                centers[0].find("b", recursive=False) and centers[0].find("span", recursive=False)):
            r.err("R34", "FW 中心需要 b 主题和 span 一句解释")

    for shell in scope.select(".ppt-enclosure"):
        depth, branch = 0, shell
        while len(rings := direct(branch, "ppt-enclosure__ring")) == 1:
            branch = rings[0]
            depth += 1
            if not any(t.get_text(strip=True) for t in branch.find_all("b", recursive=False)):
                r.err("R34", "AY 每层需要直接子元素 b 标明范围")
        if not 2 <= depth <= 4 or len(shell.select(".ppt-enclosure__ring")) != depth:
            r.err("R34", "AY 需要 2–4 层逐级嵌套的 __ring")

    for parent, child in (("ppt-diagnosis__engine", "ppt-diagnosis__library"),
                          ("ppt-ingress__proxy", "ppt-ingress__gateway")):
        for node in scope.select("." + parent):
            parts = direct(node, child)
            if len(parts) != 1 or not parts[0].get_text(strip=True):
                r.err("R34", f"{parent} 需要一个有内容的 {child}")

    for figure in scope.select(".ppt-figure-notes"):
        diagrams = direct(figure, "ppt-figure-notes__diagram")
        lists = direct(figure, "ppt-figure-notes__list")
        if len(diagrams) != 1 or len(lists) != 1:
            r.err("R34", "图文标注需要各一个图区和解读区")
            continue
        marks = diagrams[0].select(".ppt-figure-notes__mark")
        notes = direct(lists[0], "ppt-figure-notes__note")
        mark_refs = [mark.get("data-ref", "") for mark in marks]
        note_refs = [note.get("data-ref", "") for note in notes]
        expected = [str(i) for i in range(1, len(notes) + 1)]
        if not 1 <= len(notes) <= 4 or note_refs != expected or sorted(mark_refs) != expected:
            r.err("R34", "图文标注需要 1 至 4 组连续编号，图中标记和解读必须一一对应")
        if any(mark.get_text(strip=True) != ref for mark, ref in zip(marks, mark_refs)):
            r.err("R34", "图中标记显示的编号必须与 data-ref 一致")
        if any(not note.get_text(strip=True) for note in notes):
            r.err("R34", "图文标注的每条解读都需要正文")

    for staircase in scope.select(".ppt-capability-steps"):
        steps = direct(staircase, "ppt-capability-steps__step")
        if not 3 <= len(steps) <= 4:
            r.err("R34", "能力阶梯需要 3 至 4 个有序阶段")
        for step in steps:
            for part in ("stage", "gain"):
                nodes = direct(step, "ppt-capability-steps__" + part)
                if len(nodes) != 1 or not nodes[0].get_text(strip=True):
                    r.err("R34", "能力阶梯的每一阶需要一个阶段名和一项能力变化")

    def content_nodes(parent, cls, count):
        nodes = direct(parent, cls)
        return len(nodes) == count and all(node.get_text(strip=True) for node in nodes)

    for dependency in scope.select(".ppt-dependency-map"):
        tracks = direct(dependency, "ppt-dependency-map__tracks")
        if len(tracks) != 1 or not all(content_nodes(dependency, "ppt-dependency-map__" + part, 1)
                                      for part in ("start", "gate")):
            r.err("R34", "并行依赖图需要一个起点、一个分支区和一个合流门槛")
            continue
        routes = direct(tracks[0], "ppt-dependency-map__branch")
        if not 2 <= len(routes) <= 3:
            r.err("R34", "并行依赖图需要 2 至 3 条分支")
        for route in routes:
            steps = direct(route, "ppt-dependency-map__step")
            if not 1 <= len(steps) <= 2 or any(not step.get_text(strip=True) for step in steps):
                r.err("R34", "每条依赖分支需要 1 至 2 个有内容的步骤")

    for swim in scope.select(".ppt-swimlane"):
        raw_stages = style_var(swim, "--swim-stages")
        stages = int(raw_stages) if raw_stages and raw_stages.isdigit() else 0
        if not 2 <= stages <= 6:
            r.err("R34", "BE 根节点需要 --swim-stages（2–6）声明环节列数")
        lanes = direct(swim, "ppt-swimlane__lane")
        if not 2 <= len(lanes) <= 4:
            r.err("R34", "BE 需要 2–4 条泳道")
        heads = direct(swim, "ppt-swimlane__head")
        if len(heads) > 1:
            r.err("R34", "BE 最多一个 __head 表头")
        elif heads:
            labels = [cell for cell in heads[0].find_all(recursive=False) if cell.name == "span"]
            if stages and len(labels) != stages:
                r.err("R34", f"BE 表头需要 {stages} 个 span（与 --swim-stages 一致）")
        for lane in lanes:
            label = lane.find("b", recursive=False)
            if not label or not label.get_text(strip=True):
                r.err("R34", "BE 每条泳道需要一个 b 标明团队")
            tasks = direct(lane, "ppt-swimlane__task")
            if not 1 <= len(tasks) <= 4:
                r.err("R34", "BE 每条泳道需要 1–4 个任务块")
            used = []
            for task in tasks:
                at = style_var(task, "--at")
                if not at or not at.isdigit() or not stages or not 1 <= int(at) <= stages:
                    r.err("R34", f"BE 任务需要 --at 指定列（1–{stages or 'N'}）")
                else:
                    used.append(at)
                if not task.get_text(strip=True):
                    r.err("R34", "BE 任务块不能为空")
            if len(used) != len(set(used)):
                r.err("R34", "BE 同一泳道的任务不能占用同一列")

    for house in scope.select(".ppt-house"):
        roofs = direct(house, "ppt-house__roof")
        if len(roofs) != 1 or not roofs[0].get_text(strip=True):
            r.err("R34", "BQ 需要一个有内容的 __roof 屋顶")
        pillar_boxes = direct(house, "ppt-house__pillars")
        if len(pillar_boxes) != 1:
            r.err("R34", "BQ 需要一个 __pillars 容器")
            pillars = []
        else:
            pillars = direct(pillar_boxes[0], "ppt-house__pillar")
        if not 2 <= len(pillars) <= 4:
            r.err("R34", "BQ 需要 2–4 根 __pillar 支柱")
        for pillar in pillars:
            head = pillar.find("b", recursive=False)
            items = [c for c in pillar.find_all(recursive=False) if c.name == "span"]
            if not head or not head.get_text(strip=True):
                r.err("R34", "BQ 每根支柱需要一个 b 标题")
            if not 1 <= len(items) <= 4 or any(not item.get_text(strip=True) for item in items):
                r.err("R34", "BQ 每根支柱需要 1–4 条有内容的 span 举措")
        bases = direct(house, "ppt-house__base")
        if len(bases) != 1:
            r.err("R34", "BQ 需要一个 __base 底座")
        else:
            head = bases[0].find("b", recursive=False)
            items = [c for c in bases[0].find_all(recursive=False) if c.name == "span"]
            if not head or not head.get_text(strip=True):
                r.err("R34", "BQ 底座需要一个 b 标题")
            if not 1 <= len(items) <= 3 or any(not item.get_text(strip=True) for item in items):
                r.err("R34", "BQ 底座需要 1–3 条有内容的 span 支撑项")

    for iceberg in scope.select(".ppt-iceberg"):
        parts = {name: direct(iceberg, "ppt-iceberg__" + name) for name in ("above", "water", "below")}
        if any(len(nodes) != 1 for nodes in parts.values()):
            r.err("R34", "BR 需要各一个 __above、__water、__below")
            continue
        order = [next((name for name in ("above", "water", "below")
                       if has(child, "ppt-iceberg__" + name)), None)
                 for child in iceberg.find_all(recursive=False)]
        if [name for name in order if name] != ["above", "water", "below"]:
            r.err("R34", "BR 结构顺序应为 __above → __water → __below")
        if not parts["water"][0].get_text(strip=True):
            r.err("R34", "BR __water 需要标明水面")
        for name, low, high in (("above", 2, 4), ("below", 2, 6)):
            block = parts[name][0]
            if not block.find("b", recursive=False):
                r.err("R34", f"BR __{name} 需要一个 b 说明可见性")
            boxes = direct(block, "ppt-iceberg__items")
            if len(boxes) != 1:
                r.err("R34", f"BR __{name} 需要一个 __items 容器")
                continue
            items = [c for c in boxes[0].find_all(recursive=False) if c.name == "span"]
            if not low <= len(items) <= high or any(not item.get_text(strip=True) for item in items):
                r.err("R34", f"BR __{name} 需要 {low}–{high} 条有内容的 span")

    canvas_names = ("partners", "activities", "resources", "value", "relations",
                    "channels", "segments", "cost", "revenue")
    for canvas in scope.select(".ppt-canvas"):
        cells = direct(canvas, "ppt-canvas__cell")
        if len(cells) != 9:
            r.err("R34", f"BT 需要正好 9 个 __cell（当前 {len(cells)} 个）")
        for name in canvas_names:
            if len(direct(canvas, "ppt-canvas__cell--" + name)) != 1:
                r.err("R34", f"BT 需要且只能有一个 __cell--{name}")
        for cell in cells:
            heads = cell.find_all("b", recursive=False)
            items = [c for c in cell.find_all(recursive=False) if c.name == "span"]
            if len(heads) != 1 or not heads[0].get_text(strip=True):
                r.err("R34", "BT 每个画布格需要一个 b 标题")
            if not 1 <= len(items) <= 4 or any(not item.get_text(strip=True) for item in items):
                r.err("R34", "BT 每个画布格需要 1–4 条有内容的 span")

    # ------------------------------------------------ R35 新增结构组件骨架
    for pyramid in scope.select(".ppt-pyramid"):
        levels = direct(pyramid, "ppt-pyramid__level")
        if not 3 <= len(levels) <= 4:
            r.err("R35", f"PY 需要 3–4 个 __level（当前 {len(levels)} 个）")
        mods = []
        for level in levels:
            if not (level.find("b", recursive=False) and level.find("span", recursive=False)):
                r.err("R35", "PY 每个 __level 需要 b 层名和 span 说明")
            for idx in range(1, 5):
                if has(level, f"ppt-pyramid__level--{idx}"):
                    mods.append(idx)
        if mods and sorted(mods) != list(range(1, len(levels) + 1)):
            r.err("R35", "PY 层级修饰 --1 至 --n 需由窄到宽各出现一次")

    for buildbar in scope.select(".ppt-buildbar"):
        heads = direct(buildbar, "ppt-buildbar__head")
        rows = direct(buildbar, "ppt-buildbar__row")
        if len(heads) != 1 or len(rows) != 1:
            r.err("R35", "BU 需要各一个 __head 与 __row")
            continue
        blocks = direct(rows[0], "ppt-buildbar__block")
        if not 2 <= len(blocks) <= 5:
            r.err("R35", f"BU 需要 2–5 个 __block（当前 {len(blocks)} 个）")
        if sum(1 for block in blocks if has(block, "ppt-buildbar__block--gap")) > 1:
            r.err("R35", "BU 缺口块 --gap 最多 1 个")
        for block in blocks:
            if not (block.find("b", recursive=False) and block.find("span", recursive=False)):
                r.err("R35", "BU 每个 __block 需要 b 名称和 span 数值")

    for tree in scope.select(".ppt-decision-tree"):
        root = direct(tree, "ppt-decision-tree__root")
        wrappers = direct(tree, "ppt-decision-tree__branches")
        if len(root) != 1 or not root[0].get_text(strip=True):
            r.err("R35", "DC 需要一个有内容的 __root 判断")
        if len(wrappers) != 1:
            r.err("R35", "DC 需要一个 __branches 容器")
            continue
        branches = direct(wrappers[0], "ppt-decision-tree__branch")
        if not 2 <= len(branches) <= 4:
            r.err("R35", f"DC 需要 2–4 条 __branch（当前 {len(branches)} 条）")
        for branch in branches:
            conds = direct(branch, "ppt-decision-tree__cond")
            outcomes = direct(branch, "ppt-decision-tree__outcome")
            if len(conds) != 1 or not conds[0].get_text(strip=True):
                r.err("R35", "DC 每条分支需要一个有内容的 __cond 条件")
            if len(outcomes) != 1 or not (
                    outcomes[0].find("b", recursive=False) and outcomes[0].find("span", recursive=False)):
                r.err("R35", "DC 每条分支的 __outcome 需要 b 动作和 span 说明")

    for stack in scope.select(".ppt-stackbar"):
        heads = direct(stack, "ppt-stackbar__head")
        bars = direct(stack, "ppt-stackbar__bar")
        legends = direct(stack, "ppt-stackbar__legend")
        if len(heads) != 1 or len(bars) != 1 or len(legends) != 1:
            r.err("R35", "ST 需要各一个 __head、__bar 与 __legend")
            continue
        segs = direct(bars[0], "ppt-stackbar__seg")
        if not 3 <= len(segs) <= 5:
            r.err("R35", f"ST __bar 需要 3–5 个 __seg（当前 {len(segs)} 个）")
        total = 0.0
        for seg in segs:
            raw = style_var(seg, "--w") or ""
            m = re.fullmatch(r"(\d+(?:\.\d+)?)%", raw)
            if not m or not seg.get_text(strip=True):
                r.err("R35", "ST 每个 __seg 需要 --w 百分比与文字")
            else:
                total += float(m.group(1))
        if segs and abs(total - 100) > 1:
            r.err("R35", f"ST 各段 --w 合计应为 100%（当前 {total:g}%）")
        items = [c for c in legends[0].find_all(recursive=False) if c.name == "span"]
        if len(items) != len(segs) or any(not item.get_text(strip=True) for item in items):
            r.err("R35", "ST 图例条目数需与色段数一致，且不能为空")

    for scale in scope.select(".ppt-scale"):
        head = direct(scale, "ppt-scale__head")
        boxes = direct(scale, "ppt-scale__zones")
        markers = direct(scale, "ppt-scale__marker")
        if len(head) != 1 or len(boxes) != 1 or len(markers) != 1:
            r.err("R35", "SL 需要各一个 __head、__zones 与 __marker")
            continue
        zones = direct(boxes[0], "ppt-scale__zone")
        if not 3 <= len(zones) <= 5:
            r.err("R35", f"SL __zones 需要 3–5 个 __zone（当前 {len(zones)} 个）")
        if sum(1 for zone in zones if has(zone, "ppt-scale__zone--on")) != 1:
            r.err("R35", "SL 需要且只能有 1 个 __zone--on 标当前等级")
        for zone in zones:
            if not zone.find("b", recursive=False):
                r.err("R35", "SL 每个 __zone 需要 b 等级名")
        if not style_var(markers[0], "--x") or not markers[0].find("b", recursive=False):
            r.err("R35", "SL __marker 需要 --x 位置变量与 b 当前等级")

    for fall in scope.select(".ppt-waterfall"):
        plots = direct(fall, "ppt-waterfall__plot")
        if len(plots) != 1:
            r.err("R35", "WT 需要一个 __plot 画布")
            continue
        cols = direct(plots[0], "ppt-waterfall__col")
        if not 3 <= len(cols) <= 7:
            r.err("R35", f"WT __plot 需要 3–7 个 __col（当前 {len(cols)} 个）")
        for index, col in enumerate(cols):
            bars = direct(col, "ppt-waterfall__bar")
            if len(bars) != 1:
                r.err("R35", "WT 每列需要一根 __bar")
                continue
            bar = bars[0]
            if not (style_var(bar, "--top") and style_var(bar, "--h")):
                r.err("R35", "WT 每根 __bar 需要 --top 与 --h")
            if not (bar.find("b", recursive=False) and bar.find("span", recursive=False)):
                r.err("R35", "WT 每根 __bar 需要 b 数值与 span 项名")
            edge = has(bar, "ppt-waterfall__bar--edge")
            if index in (0, len(cols) - 1) and not edge:
                r.err("R35", "WT 首尾两列必须是 --edge 起止值")
            if index not in (0, len(cols) - 1):
                if edge:
                    r.err("R35", "WT 中间列不能用 --edge，应按增减写 --up 或 --down")
                elif not (has(bar, "ppt-waterfall__bar--up") or has(bar, "ppt-waterfall__bar--down")):
                    r.err("R35", "WT 中间列需要 --up 或 --down")

    for qa in scope.select(".ppt-qa"):
        items = direct(qa, "ppt-qa__item")
        if not 1 <= len(items) <= 4:
            r.err("R35", f"QA 问答卡需要 1–4 个 __item（当前 {len(items)} 个）")
        for item in items:
            for part in ("q", "a"):
                nodes = direct(item, "ppt-qa__" + part)
                if len(nodes) != 1 or not nodes[0].find("b", recursive=False) \
                        or not nodes[0].find("span", recursive=False):
                    r.err("R35", f"QA 每个 __item 需要 __{part}（b 标记 + span 文字）")

    for funnel in scope.select(".ppt-funnel"):
        layers = direct(funnel, "ppt-funnel__layer")
        if not 2 <= len(layers) <= 5:
            r.err("R35", f"FN 漏斗需要 2–5 个 __layer（当前 {len(layers)} 个）")
        seen = []
        for layer in layers:
            for idx in range(1, 6):
                if has(layer, f"ppt-funnel__layer--{idx}"):
                    seen.append(idx)
            if not (layer.find("b", recursive=False) and layer.find("span", recursive=False)
                    and layer.find("em", recursive=False)):
                r.err("R35", "FN 每层需要 b 环节名、span 数值与 em 占比")
        if len(seen) != len(layers) or sorted(seen) != list(range(1, len(layers) + 1)):
            r.err("R35", "FN 每层需要 --1 至 --n 顺序修饰类")

    for circle in scope.select(".ppt-golden-circle"):
        canvases = direct(circle, "ppt-golden-circle__canvas")
        if len(canvases) != 1:
            r.err("R35", "GC 需要一个 __canvas 同心圆画布")
            continue
        for name in ("what", "how", "why"):
            if len(direct(canvases[0], f"ppt-golden-circle__ring--{name}")) != 1:
                r.err("R35", f"GC 需要且只能有一个 __ring--{name}")
            labels = direct(canvases[0], f"ppt-golden-circle__label--{name}")
            if len(labels) != 1 or not (
                    labels[0].find("b", recursive=False) and labels[0].find("span", recursive=False)):
                r.err("R35", f"GC 需要 __label--{name}（b 层名 + span 解释）")

    for gantt in scope.select(".ppt-gantt"):
        heads = direct(gantt, "ppt-gantt__head")
        scales = direct(gantt, "ppt-gantt__scale")
        rows_boxes = direct(gantt, "ppt-gantt__rows")
        legends = direct(gantt, "ppt-gantt__legend")
        if len(heads) != 1 or len(scales) != 1 or len(rows_boxes) != 1 or len(legends) > 1:
            r.err("R35", "GT 需要各一个 __head、__scale、__rows，__legend 可选且最多 1 个")
            continue
        if not (heads[0].find("b", recursive=False) and heads[0].find("span", recursive=False)):
            r.err("R35", "GT __head 需要 b 标题与 span 说明")
        if len(direct(scales[0], "ppt-gantt__spacer")) != 1:
            r.err("R35", "GT __scale 需要一个 __spacer 标签")
        months = [c for c in scales[0].find_all(recursive=False)
                  if c.name == "span" and "ppt-gantt__spacer" not in (c.get("class") or [])]
        if not 3 <= len(months) <= 12 or any(not m.get_text(strip=True) for m in months):
            r.err("R35", f"GT __scale 需要 3–12 个有内容的月份（当前 {len(months)} 个）")
        rows = direct(rows_boxes[0], "ppt-gantt__row")
        if not 2 <= len(rows) <= 6:
            r.err("R35", f"GT 需要 2–6 个任务行（当前 {len(rows)} 个）")
        nows = []
        for row in rows:
            labels = direct(row, "ppt-gantt__label")
            tracks = direct(row, "ppt-gantt__track")
            if len(labels) != 1 or len(tracks) != 1:
                r.err("R35", "GT 每行需要一个 __label 与一个 __track")
                continue
            if not (labels[0].find("b", recursive=False) and labels[0].find("span", recursive=False)):
                r.err("R35", "GT __label 需要 b 任务名与 span 负责方")
            bars = direct(tracks[0], "ppt-gantt__bar")
            if len(bars) != 1:
                r.err("R35", "GT 每个 __track 需要且只需要 1 个 __bar")
            else:
                bar = bars[0]
                for var in ("--l", "--w"):
                    if not re.fullmatch(r"\d+(?:\.\d+)?%", style_var(bar, var) or ""):
                        r.err("R35", f"GT __bar 需要 {var} 百分比")
                if not bar.get_text(strip=True):
                    r.err("R35", "GT __bar 需要写起止日期")
            for mark in direct(tracks[0], "ppt-gantt__now"):
                value = style_var(mark, "--l") or ""
                if not re.fullmatch(r"\d+(?:\.\d+)?%", value):
                    r.err("R35", "GT __now 需要 --l 百分比")
                else:
                    nows.append(value)
        if len(nows) > 1 and len(set(nows)) > 1:
            r.err("R35", "GT 同一页的 __now 应使用同一个 --l")
        if legends:
            items = [c for c in legends[0].find_all(recursive=False) if c.name == "span"]
            if not 1 <= len(items) <= 3 or any(not item.get_text(strip=True) for item in items):
                r.err("R35", "GT __legend 需要 1–3 条有内容的 span")

    for chain in scope.select(".ppt-valuechain"):
        heads = direct(chain, "ppt-valuechain__head")
        supports = direct(chain, "ppt-valuechain__support")
        chains = direct(chain, "ppt-valuechain__chain")
        if len(heads) != 1 or len(supports) != 1 or len(chains) != 1:
            r.err("R35", "VC 需要各一个 __head、__support 与 __chain")
            continue
        if not (heads[0].find("b", recursive=False) and heads[0].find("span", recursive=False)):
            r.err("R35", "VC __head 需要 b 标题与 span 说明")
        support_items = [c for c in supports[0].find_all(recursive=False) if c.name == "span"]
        if not 2 <= len(support_items) <= 4 or any(not item.get_text(strip=True) for item in support_items):
            r.err("R35", f"VC __support 需要 2–4 条有内容的支撑活动（当前 {len(support_items)} 条）")
        links = direct(chains[0], "ppt-valuechain__link")
        if not 4 <= len(links) <= 6:
            r.err("R35", f"VC 需要 4–6 个主活动环节（当前 {len(links)} 个）")
        ends = 0
        keys = 0
        for idx, link in enumerate(links, 1):
            if not (link.find("small", recursive=False) and link.find("b", recursive=False)
                    and link.find("span", recursive=False)):
                r.err("R35", "VC 每个 __link 需要 small 序号、b 环节名与 span 说明")
            if has(link, "ppt-valuechain__link--end"):
                ends += 1
                if idx != len(links):
                    r.err("R35", "VC 只有最后一个环节可以加 --end")
            if has(link, "ppt-valuechain__link--key"):
                keys += 1
                if has(link, "ppt-valuechain__link--end"):
                    r.err("R35", "VC 最后一个环节不能同时是 --key")
        if ends != 1:
            r.err("R35", "VC 需要一个 --end 标最终增值环节")
        if keys > 1:
            r.err("R35", "VC 最多一个 --key 标关键环节")

    for quadrant in scope.select(".ppt-quadrant"):
        bodies = direct(quadrant, "ppt-quadrant__body")
        axes_x = direct(quadrant, "ppt-quadrant__x")
        if len(bodies) != 1 or len(axes_x) != 1:
            r.err("R35", "QD 需要一个 __body 与一个 __x")
            continue
        axes_y = direct(bodies[0], "ppt-quadrant__y")
        grids = direct(bodies[0], "ppt-quadrant__grid")
        if len(axes_y) != 1 or len(grids) != 1:
            r.err("R35", "QD __body 需要一个 __y 与一个 __grid")
            continue
        for axis, name in ((axes_x[0], "__x"), (axes_y[0], "__y")):
            labels = [c for c in axis.find_all(recursive=False) if c.name == "span"]
            if not (axis.find("b", recursive=False) and len(labels) == 2
                    and all(label.get_text(strip=True) for label in labels)):
                r.err("R35", f"QD {name} 需要 b 轴名与两个 span 高低方向")
        rows = direct(grids[0], "ppt-quadrant__row")
        if len(rows) != 2 or any(len(direct(row, "ppt-quadrant__cell")) != 2 for row in rows):
            r.err("R35", "QD __grid 需要 2 个 __row，每行 2 个 __cell")
            continue
        highs = 0
        for row in rows:
            for cell in direct(row, "ppt-quadrant__cell"):
                if has(cell, "ppt-quadrant__cell--hi"):
                    highs += 1
                groups = direct(cell, "ppt-quadrant__items")
                if not cell.find("b", recursive=False) or len(groups) != 1:
                    r.err("R35", "QD 每个 __cell 需要 b 象限名与一个 __items")
                    continue
                items = direct(groups[0], "ppt-quadrant__item")
                if not 1 <= len(items) <= 3 or any(not item.get_text(strip=True) for item in items):
                    r.err("R35", "QD 每个 __items 需要 1–3 个有内容的 __item")
        if highs > 1:
            r.err("R35", "QD 最多一个 --hi 标优先象限")

    for dual in scope.select(".ppt-dual-loop"):
        bodies = direct(dual, "ppt-dual-loop__body")
        if len(bodies) != 1:
            r.err("R35", "DL 需要一个 __body")
            continue
        loops = direct(bodies[0], "ppt-dual-loop__loop")
        links = direct(bodies[0], "ppt-dual-loop__link")
        if len(loops) != 2 or len(links) != 1:
            r.err("R35", "DL __body 需要 2 个 __loop 与 1 个 __link")
            continue
        for index, loop in enumerate(loops, 1):
            titles = direct(loop, "ppt-dual-loop__title")
            nodes = direct(loop, "ppt-dual-loop__nodes")
            returns = direct(loop, "ppt-dual-loop__return")
            if len(titles) != 1 or len(nodes) != 1 or len(returns) != 1:
                r.err("R35", "DL 每个 __loop 需要 __title、__nodes 与 __return")
                continue
            if not (titles[0].find("b", recursive=False) and titles[0].find("span", recursive=False)):
                r.err("R35", "DL __title 需要 b 循环名与 span 说明")
            steps = direct(nodes[0], "ppt-dual-loop__node")
            if len(steps) != 3:
                r.err("R35", f"DL __nodes 需要固定 3 个 __node（当前 {len(steps)} 个）")
            for step in steps:
                if not (step.find("b", recursive=False) and step.find("span", recursive=False)):
                    r.err("R35", "DL 每个 __node 需要 b 环节名与 span 说明")
            if not returns[0].get_text(strip=True):
                r.err("R35", "DL __return 需要写回流说明")
            if has(loop, "ppt-dual-loop__loop--tech") != (index == 2):
                r.err("R35", "DL 只有第二个 __loop 加 --tech")
        handoffs = direct(links[0], "ppt-dual-loop__handoff")
        if len(handoffs) != 2:
            r.err("R35", f"DL __link 需要 2 个 __handoff（当前 {len(handoffs)} 个）")
        for handoff in handoffs:
            if not (handoff.find("b", recursive=False) and handoff.find("span", recursive=False)):
                r.err("R35", "DL 每个 __handoff 需要 b 交接名与 span 内容")

    # ------------------------------------------------ R36 已注册组件骨架
    for root, spec in FLOW_SKELETON.items():
        for node in scope.select("." + root):
            code = FLOW_CODE.get(root, root)
            kids = [k for k in node.find_all(recursive=False) if getattr(k, "name", None)]

            def primary(k, root=root):
                for c in (k.get("class") or []):
                    if c.startswith(root + "__") and "--" not in c[len(root) + 2:]:
                        return c[len(root):]
                return "（无类名）"

            want = ["__head"] + ["__" + m for m in spec["main"]] + ["__foot"]
            got = [primary(k) for k in kids]
            if "inter" in spec:
                # 允许在 main 块之间夹入 inter 类块（如每行下方的差异带）
                inter = "__" + spec["inter"][0]
                if got and got[0] == want[0] and got[-1] == want[-1]:
                    got = [want[0]] + [g for g in got[1:-1] if g != inter] + [want[-1]]
            if got != want:
                r.err("R36", f"{code} 根节点下应依次为 {'、'.join(want)}（当前 {'、'.join(got)}）")
                continue
            if not kids[0].get_text(strip=True):
                r.err("R36", f"{code} __head 需要写标题与读法说明")
            if not kids[-1].get_text(strip=True):
                r.err("R36", f"{code} __foot 需要写结论或规则")

            unit, lo, hi = spec["unit"]
            units = node.select("." + root + "__" + unit)
            if len(units) < lo or (hi is not None and len(units) > hi):
                need = (f"正好 {lo} 个" if hi == lo else
                        f" {lo} 个以上" if hi is None else f" {lo}–{hi} 个")
                r.err("R36", f"{code} 需要{need} __{unit}（当前 {len(units)} 个）")
            if any(not (u.get_text(strip=True) or u.find(True)) for u in units):
                r.err("R36", f"{code} __{unit} 不能为空")

            for name in spec.get("once", ()):
                n = len(node.select("." + root + "__" + name))
                if n != 1:
                    r.err("R36", f"{code} 需要正好 1 个 __{name}（当前 {n} 个）")
            for name, (lo2, hi2) in spec.get("counts", {}).items():
                n = len(node.select("." + root + "__" + name))
                if n < lo2 or (hi2 is not None and n > hi2):
                    need = f" {lo2} 个以上" if hi2 is None else f" {lo2}–{hi2} 个"
                    r.err("R36", f"{code} 需要{need} __{name}（当前 {n} 个）")
            for parent, child, lo2, hi2 in spec.get("each", ()):
                boxes = node.select("." + root + "__" + parent)
                if not boxes:
                    r.err("R36", f"{code} 缺少 __{parent}")
                for box in boxes:
                    n = len(box.select("." + root + "__" + child))
                    if n < lo2 or (hi2 is not None and n > hi2):
                        need = (f"正好 {lo2} 个" if hi2 == lo2 else
                                f" {lo2} 个以上" if hi2 is None else f" {lo2}–{hi2} 个")
                        r.err("R36", f"{code} 每个 __{parent} 需要{need} __{child}（当前 {n} 个）")
            for name in spec.get("same", ()):
                n = len(node.select("." + root + "__" + name))
                if n != len(units):
                    r.err("R36", f"{code} __{name} 数量需与 __{unit} 一致"
                                 f"（{len(units)} 个，当前 {n} 个）")
            if "inter" in spec:
                name, delta = spec["inter"]
                n = len(node.select("." + root + "__" + name))
                if n != len(units) + delta:
                    r.err("R36", f"{code} __{name} 应在每两个 __{unit} 之间放 1 个"
                                 f"（{len(units) + delta} 个，当前 {n} 个）")
            if "link" in spec:
                name, delta = spec["link"]
                n = len(node.select("." + root + "__" + name))
                if n != len(units) + delta:
                    r.err("R36", f"{code} __{name} 应在每两个 __{unit} 之间放 1 个"
                                 f"（{len(units) + delta} 个，当前 {n} 个）")
            if "multiple" in spec:
                name, k = spec["multiple"]
                n = len(node.select("." + root + "__" + name))
                if n % k:
                    r.err("R36", f"{code} __{name} 需每行 {k} 个（当前 {n} 个）")
            for base, mods, parent in spec.get("mods", ()):
                boxes = node.select("." + root + "__" + parent) if parent else [node]
                for box in boxes:
                    where = f"每个 __{parent} 的 " if parent else ""
                    for m in mods:
                        n = len(box.select("." + root + "__" + base + "--" + m))
                        if n != 1:
                            r.err("R36", f"{code} {where}__{base} 需要且只能有 1 个 --{m}"
                                         f"（当前 {n} 个）")
            if spec.get("matrix"):
                head_rows = node.select("." + root + "__row--head")
                if len(head_rows) != 1:
                    r.err("R36", f"{code} 需要正好 1 个 __row--head 表头行"
                                 f"（当前 {len(head_rows)} 个）")
                else:
                    cols = len(head_rows[0].select("." + root + "__col"))
                    if cols < 2:
                        r.err("R36", f"{code} 表头行需要 2 个以上 __col（当前 {cols} 个）")
                    cell = spec.get("cell", "cell")
                    name = spec.get("name", "name")
                    for row in node.select("." + root + "__row"):
                        if any(row is h for h in head_rows):
                            continue
                        cells = row.select("." + root + "__" + cell)
                        names = row.select("." + root + "__" + name)
                        if len(cells) != cols:
                            r.err("R36", f"{code} 每个数据行需要 {cols} 个 __{cell}"
                                         f"（当前 {len(cells)} 个）")
                        if len(names) != 1:
                            r.err("R36", f"{code} 每个数据行需要 1 个 __{name} 行名"
                                         f"（当前 {len(names)} 个）")
            for name, hi2 in spec.get("atmost", {}).items():
                n = len(node.select("." + root + "__" + name))
                if n > hi2:
                    r.err("R36", f"{code} __{name} 最多 {hi2} 个（当前 {n} 个）")

    # ------------------------------------------------ R19 骨架
    if body:
        if not soup.select_one("#slideContainer"):
            r.err("R19", '缺少 <div class="slide-container" id="slideContainer">')
        if not soup.select_one("#slideContent"):
            r.err("R19", '缺少 <div class="content-wrapper" id="slideContent">')
        cw = soup.select_one("#slideContent")
        if cw is not None:
            kids = [c for c in cw.find_all(recursive=False)
                    if getattr(c, "name", None) not in ("script", "style")]
            if not kids:
                r.err("R19", "content-wrapper 内没有业务内容")
            else:
                if not any("slide-header" in (k.get("class") or []) for k in kids):
                    r.err("R19", "content-wrapper 首个业务块不是 .slide-header")
                if not any("row-main" in (k.get("class") or []) for k in kids):
                    r.err("R19", "缺少 .row.row-main 业务区")
            if scope.find("script") and not cw.find("script"):
                r.err("R19", "有 <script> 但不在 content-wrapper 内")
            else:
                r.ok("R19", "骨架与脚本位置符合 §0.1")
        hd = soup.select_one(".slide-header")
        if hd is not None and not hd.select_one(".main-title"):
            r.err("R19", ".slide-header 内缺少 .main-title")
    else:
        r.warn("R19", "输入不含 <body>，跳过骨架检查")

    # ------------------------------------------------ R20 输出边界
    stripped = html.strip()
    if "```" in stripped:
        r.err("R20", "输出中含 Markdown 代码围栏")
    if re.search(r"<style\b|<link\b", stripped, re.I):
        r.err("R20", "输出中含 <style> / <link>")
    if stripped.startswith("<body"):
        if not re.search(r"</body>\s*</html>\s*$", stripped, re.I):
            r.err("R20", "结尾不是 </body></html>")
        else:
            r.ok("R20", "输出边界正确（<body> 开头，</body></html> 结尾）")

    return r

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    quiet = "--quiet" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    src = args[0]
    html = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()

    rep = check(html)

    if as_json:
        print(json.dumps({"file": src, "errors": len(rep.errors),
                          "warnings": len(rep.warns), "items": rep.items},
                         ensure_ascii=False, indent=2))
    else:
        C = {"PASS": "\033[32m", "WARN": "\033[33m", "ERROR": "\033[31m"}
        R = "\033[0m"
        print(f"\n校验文件：{src}\n" + "─" * 62)
        for it in rep.items:
            if it["level"] == "PASS" and quiet:
                continue
            print(f"{C[it['level']]}{it['level']:5}{R} [{it['rule']}] {it['msg']}")
            if it["detail"]:
                for d in it["detail"]:
                    print(f"      └─ {d}")
        print("─" * 62)
        print(f"ERROR {len(rep.errors)}  ·  WARN {len(rep.warns)}")
        if rep.errors:
            print("\n结论：不通过，按上面 ERROR 逐条返工。")
        elif rep.warns:
            print("\n结论：通过，但有可优化项。")
        else:
            print("\n结论：完全通过。")

    sys.exit(1 if rep.errors else 0)

if __name__ == "__main__":
    main()
