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

STRUCT_LETTERS = set("BGHIJKNPVXY") | {"AB", "AC", "AD", "AE", "AF", "AG", "AJ", "AK", "AM", "AN", "AO", "AP", "AQ", "AS", "AT", "AV", "AX", "AY", "BA", "BB"}  # 主结构组件，每页 ≤2
DATA_LETTERS = {"A", "AA", "AH", "AI", "AR", "AU", "AW", "AZ", "BC"}
AUX_LETTERS = {"C", "T", "AL"}       # C 视觉承托、T 结论条、AL 图文标注
MAX_TOTAL = 3                       # 数据 / 结构 / 辅助合计 ≤3 类

COMPONENT_MAP = {
    "A": ["ppt-metric-ring"],
    "B": ["ppt-data-timeline"],
    "C": ["ppt-tray"],
    "G": ["ppt-cards"],
    "H": ["ppt-sequence"],
    "I": ["ppt-flow"],
    "J": ["ppt-arch"],
    "K": ["ppt-matrix"],
    "N": ["ppt-tree"],
    "P": ["ppt-compare"],
    "T": ["ppt-insight-bar"],
    "V": ["ppt-cycle"],
    "X": ["ppt-pyramid"],
    "Y": ["ppt-gantt"],
    "AA": ["ppt-assessment"],
    "AB": ["ppt-profile"],
    "AC": ["ppt-coverage"],
    "AD": ["ppt-diagnosis"],
    "AE": ["ppt-compat"],
    "AF": ["ppt-outcomes"],
    "AG": ["ppt-ingress"],
    "AH": ["ppt-bridge"],
    "AI": ["ppt-portion"],
    "AJ": ["ppt-priority"],
    "AK": ["ppt-signals"],
    "AL": ["ppt-figure-notes"],
    "AM": ["ppt-comparison-table"],
    "AN": ["ppt-convergence"],
    "AO": ["ppt-decision-fork"],
    "AP": ["ppt-capability-steps"],
    "AQ": ["ppt-swimlanes"],
    "AR": ["ppt-rangeplot"],
    "AS": ["ppt-dependency-map"],
    "AT": ["ppt-evidence-map"],
    "AU": ["ppt-transition-grid"],
    "AV": ["ppt-cutaway"],
    "AW": ["ppt-unitfield"],
    "AX": ["ppt-exchange"],
    "AY": ["ppt-enclosure"],
    "AZ": ["ppt-window-ruler"],
    "BA": ["ppt-checkline"],
    "BB": ["ppt-hub-spokes"],
    "BC": ["ppt-paired-bars"],
}

ACTIVE = sorted(COMPONENT_MAP)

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
    "ppt-funnel": "漏斗 / 金字塔（M）→ 无数值用 I ppt-flow（--v 纵向）；有数值用 §5.3 漏斗图",
}

BASE_CLASSES = {
    "slide-container", "content-wrapper", "slide-header", "row", "row-main", "col",
    "card", "flex-1", "main-title", "section-title", "text-sm", "text-xs",
    "metric-num", "label-primary", "list-item", "slide-kicker", "slide-subtitle",
    "chart-box", "chart-dom",
}

COMPONENT_PREFIXES = (
    "ppt-bridge", "ppt-portion", "ppt-priority", "ppt-signals",
    "ppt-figure-notes", "ppt-comparison-table", "ppt-convergence",
    "ppt-decision-fork", "ppt-capability-steps",
    "ppt-swimlanes",
    "ppt-window-ruler", "ppt-checkline", "ppt-hub-spokes", "ppt-paired-bars",
    "ppt-cutaway", "ppt-unitfield", "ppt-exchange", "ppt-enclosure",
    "ppt-rangeplot", "ppt-dependency-map", "ppt-evidence-map", "ppt-transition-grid",
    "ppt-metric-ring", "ppt-assessment", "ppt-profile", "ppt-coverage",
    "ppt-data-timeline", "ppt-tray", "ppt-cards", "ppt-sequence",
    "ppt-flow", "ppt-arch", "ppt-matrix",
    "ppt-tree", "ppt-compare", "ppt-insight-bar",
    "ppt-cycle", "ppt-pyramid", "ppt-gantt", "ppt-diagnosis", "ppt-compat", "ppt-outcomes", "ppt-ingress",
)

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

TRAY_PREFIX = "ppt-tray"
TRAY_VARIANTS = {TRAY_PREFIX + "--" + x for x in ("standard", "full", "double", "floor", "oval")}
TRAY_ROLES = {TRAY_PREFIX + "--panel", TRAY_PREFIX + "--rule"}
# C 的三种角色：默认承托 / --panel 容器 / --rule 分隔带（与三种外观正交）
TRAY_CLASSES = {TRAY_PREFIX, *TRAY_ROLES, TRAY_PREFIX + "__label", TRAY_PREFIX + "__content",
                TRAY_PREFIX + "__stat", TRAY_PREFIX + "__num", TRAY_PREFIX + "__cap", *TRAY_VARIANTS}
# C 的 3 个原始 SVG 均内嵌在 components-v2.css；页面只写固定标签骨架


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
    if token.startswith(TRAY_PREFIX):
        return token in TRAY_CLASSES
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
        r.err("R22", f"出现原生 <table>（{len(tables)} 处）：定性多维对照用 AM，可量化对照用 §5 图表")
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

    # ------------------------------------------------ R12 结论条 / 强调数
    n_bar = len(scope.select(".ppt-insight-bar"))
    if n_bar > 1:
        r.err("R12", f"ppt-insight-bar 出现 {n_bar} 次（每页 ≤1）")
    hi = (len(scope.select(".ppt-matrix__cell--hi"))
          + len(scope.select(".ppt-flow__node--accent")))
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
        if c.find_parent(class_=TRAY_PREFIX):      # 托板上的货架卡片按设计就短，不按正文密度要求
            continue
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

    # ------------------------------------------------ R28 梯形托板（C）
    def tray_label_too_long(text):
        """标签是红底上的单行短语：汉字 ≤8 个，非空白字符 ≤12 个。"""
        han = sum(1 for ch in text if "一" <= ch <= "鿿")
        return han > 8 or len(text.replace(" ", "")) > 12

    trays = scope.select(".ppt-tray")
    if len(trays) > 3:
        r.err("R28", f"梯形托板 {len(trays)} 个实例（每页最多 3 个）")
    if any(t.startswith(TRAY_PREFIX) for t in classes_all) and not trays:
        r.err("R28", "有托板子类 / 修饰类，但缺少 ppt-tray 根节点")

    used_variants = set()
    for idx, tray in enumerate(trays, 1):
        prefix = f"第 {idx} 个梯形托板："
        cl = set(tray.get("class") or [])
        variants = cl & TRAY_VARIANTS
        if len(variants) != 1:
            r.err("R28", prefix + "--standard / --full / --double / --floor / --oval 必须且只能选一个")
        else:
            used_variants.update(variants)
        if tray.name != "div":
            r.err("R28", prefix + "根节点必须为 div")
        if tray.find_parent(class_=TRAY_PREFIX):
            r.err("R28", prefix + "不得嵌套梯形托板")
        if tray.find(["svg", "path", "defs", "lineargradient", "img", "i"]):
            r.err("R28", prefix + "原始 SVG 已内嵌在 CSS，内部禁止手写图形或图标")

        styles = {}
        for part in (tray.get("style", "") or "").split(";"):
            if not part.strip():
                continue
            if ":" not in part:
                r.err("R28", prefix + "style 声明不完整")
                continue
            k, v = (x.strip() for x in part.split(":", 1))
            if k in styles:
                r.err("R28", prefix + f"重复 style 属性 {k}")
            styles[k] = v
        allowed_styles = {"--tray-width", "--tray-label-w", "--tray-gap", "--tray-plate-h",
                          "--tray-num-size", "--tray-arrow-w",
                          "margin", "margin-top",
                          "margin-right", "margin-bottom", "margin-left"}
        for k in styles.keys() - allowed_styles:
            r.err("R28", prefix + f"不允许覆盖 {k}，只能调托板尺寸 / 数字字号 / 箭头宽度与外边距")
        for key, low, high in (("--tray-width", 180, 300), ("--tray-label-w", 72, 144),
                               ("--tray-num-size", 18, 30), ("--tray-arrow-w", 14, 28)):
            if key in styles:
                msize = re.fullmatch(r"(\d+(?:\.\d+)?)(pt|px)", styles[key])
                amount_pt = (float(msize.group(1)) if msize and msize.group(2) == "pt"
                             else float(msize.group(1)) * .75 if msize else 0)
                if not low <= amount_pt <= high:
                    r.err("R28", prefix + f"{key} 应为 {low}pt~{high}pt（或等值 px）")

        roles = cl & TRAY_ROLES
        is_rule = TRAY_PREFIX + "--rule" in cl
        if len(roles) > 1:
            r.err("R28", prefix + "--panel / --rule 不能同时使用（角色只能选一个）")
        if (TRAY_PREFIX + "--oval" in cl or TRAY_PREFIX + "--floor" in cl) and roles:
            r.err("R28", prefix + "--oval / --floor 只用于承托角色，不能配 --panel / --rule")

        kids = tray.find_all(recursive=False)
        if is_rule:
            # 角色 3 · 分隔带：只留板子，根节点必须为空
            if kids or tray.get_text(strip=True):
                r.err("R28", prefix + "--rule 分隔带的根节点必须为空，不要往里放内容")
            if TRAY_PREFIX + "--double" not in cl:
                r.err("R28", prefix + "--rule 分隔带必须配 --double（最薄的一张），否则压过正文")
            kids = []
        # 两种合法形态：C-1 单标签 / C-2 内容槽
        elif len(kids) != 1 or kids[0].name != "div":
            r.err("R28", prefix + "根节点只能放一个 div（__label 或 __content），不要混放")
            kids = []
        else:
            only = kids[0]
            ocls = only.get("class") or []
            if ocls == [TRAY_PREFIX + "__label"] and TRAY_PREFIX + "--panel" in cl:
                r.err("R28", prefix + "--panel 容器必须用 __content 包住内容，不能直接挂 __label")
            elif ocls == [TRAY_PREFIX + "__label"]:
                label = only
                text = label.get_text(strip=True)
                if not text:
                    r.err("R28", prefix + "__label 不可为空")
                elif tray_label_too_long(text):
                    r.warn("R28", prefix + "标签可能过长（建议 ≤8 个汉字 / ≤12 个拉丁字符）")
                if label.get("style") or label.find(True):
                    r.err("R28", prefix + "__label 只放纯文本，不加样式或嵌套标签")
            elif ocls == [TRAY_PREFIX + "__content"]:
                slot = only.find_all(recursive=False)
                if not 1 <= len(slot) <= 3:
                    r.err("R28", prefix + f"__content 槽内有 {len(slot)} 个子元素（允许 1~3 个）")
                ok_label = TRAY_PREFIX + "__label"
                ok_stat = TRAY_PREFIX + "__stat"
                ok_from = TRAY_PREFIX + "__stat--from"
                ok_arrow = TRAY_PREFIX + "__arrow"
                ok_arrow_down = TRAY_PREFIX + "__arrow--down"
                stat_cls = {ok_stat, ok_from}
                stats = [c for c in slot if stat_cls & set(c.get("class") or [])]
                arrows = [c for c in slot if ok_arrow in (c.get("class") or [])]
                for c in slot:
                    ccls = c.get("class") or []
                    if ccls == [ok_label]:
                        ltext = c.get_text(strip=True)
                        if not ltext:
                            r.err("R28", prefix + "__content 内的 __label 不可为空")
                        elif tray_label_too_long(ltext):
                            r.warn("R28", prefix + "__content 内的 __label 可能过长"
                                           "（建议 ≤8 个汉字 / ≤12 个拉丁字符）")
                    elif c in stats:
                        if not set(ccls) <= stat_cls:
                            r.err("R28", prefix + "__stat 只允许加 --from 修饰（" + " ".join(ccls) + "）")
                        nums = [x for x in c.find_all(recursive=False)
                                if TRAY_PREFIX + "__num" in (x.get("class") or [])]
                        caps = [x for x in c.find_all(recursive=False)
                                if TRAY_PREFIX + "__cap" in (x.get("class") or [])]
                        others = [x for x in c.find_all(recursive=False) if x not in nums + caps]
                        if len(nums) != 1 or len(caps) != 1:
                            r.err("R28", prefix + "每个 __stat 必须恰有 1 个 __num + 1 个 __cap")
                        if others:
                            r.err("R28", prefix + "__stat 内只能放 __num / __cap")
                        for x in nums + caps:
                            if not x.get_text(strip=True):
                                r.err("R28", prefix + "__stat 的 __num / __cap 不可为空")
                            if x.get("style") or x.find(True):
                                r.err("R28", prefix + "__num / __cap 只放纯文本，不加样式或嵌套标签")
                        if nums and len(nums[0].get_text(strip=True)) > 14:
                            r.warn("R28", prefix + "数字偏长（建议 ≤14 个字符）")
                    elif ok_arrow in ccls:
                        if not set(ccls) <= {ok_arrow, ok_arrow_down}:
                            r.err("R28", prefix + "__arrow 只允许加 --down 修饰（" + " ".join(ccls) + "）")
                        if c.get_text(strip=True) or c.find(True):
                            r.err("R28", prefix + "__arrow 必须为空元素（图形由 CSS 绘制）")
                        if c.get("style"):
                            r.err("R28", prefix + "__arrow 不写 style，箭头尺寸走 --tray-arrow-w")
                    elif "card" in ccls:
                        pass          # 02 卡片货架 / 05 双层基座：板上放 .card 合法
                    else:
                        r.err("R28", prefix + "__content 内只能放 ppt-tray__label / .card / "
                                       "__stat / __arrow（" + " ".join(ccls) + "）")
                if stats:
                    if len(stats) + len(arrows) != len(slot):
                        r.err("R28", prefix + "__content 里 __stat 不能与 __label / .card 混放")
                    if not 2 <= len(stats) <= 3:
                        r.err("R28", prefix + f"数字对比需要 2~3 个 __stat（当前 {len(stats)} 个）")
                    if len(arrows) > 1:
                        r.err("R28", prefix + "A→B 箭头最多 1 个")
                    if arrows:
                        if len(stats) != 2:
                            r.err("R28", prefix + "用了 __arrow 就必须正好 2 个 __stat（A → B）")
                        if slot.index(arrows[0]) not in (1, len(slot) - 2):
                            r.err("R28", prefix + "__arrow 必须夹在两个 __stat 中间")
                        if sum(1 for s in stats if ok_from in (s.get("class") or [])) > 1:
                            r.err("R28", prefix + "__stat--from 最多 1 个")
                if only.find(class_=TRAY_PREFIX):
                    r.err("R28", prefix + "__content 内不得再放 ppt-tray（托板套托板）")
                if slot and any(f"{TRAY_PREFIX}__content" in (c.get("class") or []) for c in slot):
                    r.err("R28", prefix + "__content 不得嵌套 __content")
            else:
                r.err("R28", prefix + "根节点只能放 div.ppt-tray__label 或 div.ppt-tray__content")

        # 托板是点缀不是页框：不得包住主业务区
        if tray.find(class_="row-main") or tray.find(class_="slide-header"):
            r.err("R28", prefix + "托板不得包住 row-main / slide-header —— 它是承托层，不是页框")
        # 只有「板上放卡片」时才算卡内嵌套卡片；纯标签底座放进 .card 是合法的
        if tray.find(class_="card") and tray.find_parent(class_="card"):
            r.err("R28", prefix + "托板里放了 .card 又位于 .card 内 —— 这就是卡内嵌套卡片；"
                                  "卡片货架必须直接挂在 row / row-main 下")

    rules = [t for t in trays if TRAY_PREFIX + "--rule" in (t.get("class") or [])]
    if len(rules) > 1:
        r.err("R28", f"--rule 分隔带 {len(rules)} 条（每页最多 1 条）")
    if len(used_variants) > 1:
        r.err("R28", "同一页混用了多种托板外观；--standard / --full / --double / --floor / --oval 只选一种")
    laid = [t for t in trays if TRAY_PREFIX + "--rule" not in (t.get("class") or [])
            and TRAY_PREFIX + "--panel" not in (t.get("class") or [])]
    if len(laid) > 1:
        parents = {id(t.parent) for t in laid}
        parent = laid[0].parent
        if len(parents) != 1 or "row" not in (parent.get("class") or []):
            r.err("R28", "2~3 个承托角色的托板必须放在同一个 class=\"row\" 容器中横排")
    if not any(i["rule"] == "R28" and i["level"] in ("WARN", "ERROR") for i in r.items):
        r.ok("R28", f"{len(trays)} 个梯形托板的外观与固定骨架合规" if trays else "无梯形托板，跳过")

    # ------------------------------------------------ R32 结构组件 G / H / V / X / Y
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

    pyramids = scope.select(".ppt-pyramid")
    for idx, py in enumerate(pyramids, 1):
        levels = direct(py, "ppt-pyramid__level")
        if not 3 <= len(levels) <= 5:
            r32_bad.append(f"第 {idx} 个金字塔有 {len(levels)} 层（只允许 3~5 层）")
        widths = []
        for li, lv in enumerate(levels, 1):
            w = style_var(lv, "--w")
            mw = re.fullmatch(r"(\d+(?:\.\d+)?)%", w or "")
            if not mw:
                r32_bad.append(f"第 {idx} 个金字塔第 {li} 层缺少 --w（百分比）")
            else:
                widths.append(float(mw.group(1)))
        if len(widths) == len(levels) and any(
                widths[i] >= widths[i + 1] for i in range(len(widths) - 1)):
            r32_warn.append(f"第 {idx} 个金字塔的 --w 未自上而下递增，看不出逐级收窄")

    gantts = scope.select(".ppt-gantt")
    for idx, gt in enumerate(gantts, 1):
        ticks = gt.select(".ppt-gantt__tick")
        if len(ticks) < 2:
            r32_bad.append(f"第 {idx} 张甘特图只有 {len(ticks)} 个 __tick（至少 2 个）")
        cols = style_var(gt, "--gantt-cols")
        if cols and cols.isdigit() and int(cols) != len(ticks):
            r32_warn.append(f"第 {idx} 张甘特图 --gantt-cols={cols}，但 __tick 有 {len(ticks)} 个")
        rows = direct(gt, "ppt-gantt__rows")
        if len(rows) != 1:
            r32_bad.append(f"第 {idx} 张甘特图应有且只有 1 个 __rows")
        else:
            for ri, row in enumerate(direct(rows[0], "ppt-gantt__row"), 1):
                if not direct(row, "ppt-gantt__task"):
                    r32_bad.append(f"第 {idx} 张甘特图第 {ri} 行缺少 __task")
                track = direct(row, "ppt-gantt__track")
                if len(track) != 1:
                    r32_bad.append(f"第 {idx} 张甘特图第 {ri} 行应有且只有 1 个 __track")
                    continue
                for bar in direct(track[0], "ppt-gantt__bar"):
                    start, span = style_var(bar, "--start"), style_var(bar, "--span")
                    ms = re.fullmatch(r"(\d+(?:\.\d+)?)%", start or "")
                    mw = re.fullmatch(r"(\d+(?:\.\d+)?)%", span or "")
                    if not (ms and mw):
                        r32_bad.append(f"第 {idx} 张甘特图第 {ri} 行的条带必须写 --start / --span（百分比）")
                    elif float(mw.group(1)) <= 0 or float(ms.group(1)) + float(mw.group(1)) > 100.5:
                        r32_bad.append(f"第 {idx} 张甘特图第 {ri} 行条带越界："
                                       f"start={start}, span={span}")

    card_groups = scope.select(".ppt-cards")
    for idx, cg in enumerate(card_groups, 1):
        cards = direct(cg, "ppt-cards__card")
        if not 3 <= len(cards) <= 4:
            r32_bad.append(f"第 {idx} 个并列卡组有 {len(cards)} 张 __card（只允许 3~4 张）")
        hi_cards = sum(1 for c in cards if has(c, "ppt-cards__card--hi"))
        if hi_cards > 1:
            r32_bad.append(f"第 {idx} 个并列卡组有 {hi_cards} 张 --hi（至多 1 张）")
        for ci, c in enumerate(cards, 1):
            if len(direct(c, "ppt-cards__title")) != 1:
                r32_bad.append(f"第 {idx} 个并列卡组第 {ci} 张卡应有且只有 1 个 __title")
            if len(direct(c, "ppt-cards__text")) != 1:
                r32_bad.append(f"第 {idx} 个并列卡组第 {ci} 张卡应有且只有 1 个 __text")
            if len(direct(c, "ppt-cards__item")) > 3:
                r32_bad.append(f"第 {idx} 个并列卡组第 {ci} 张卡的 __item 超过 3 条")
        if cg.find_parent(class_="card") is not None:
            r32_bad.append(f"第 {idx} 个并列卡组被套进了 .card（卡内并列请用等宽分栏）")

    sequences = scope.select(".ppt-sequence")
    for idx, sq in enumerate(sequences, 1):
        steps = direct(sq, "ppt-sequence__step")
        if not 3 <= len(steps) <= 5:
            r32_bad.append(f"第 {idx} 个交互序列有 {len(steps)} 行（只允许 3~5 行）")
        hi_steps = sum(1 for st in steps if has(st, "ppt-sequence__step--hi"))
        if hi_steps > 2:
            r32_bad.append(f"第 {idx} 个交互序列有 {hi_steps} 行 --hi（至多 2 行）")
        for si, st in enumerate(steps, 1):
            for part in ("no", "from", "arrow", "to", "text"):
                if len(direct(st, f"ppt-sequence__{part}")) != 1:
                    r32_bad.append(f"第 {idx} 个交互序列第 {si} 行应有且只有 1 个 __{part}")
        chip = style_var(sq, "--seq-chip")
        if chip:
            m = re.fullmatch(r"(\d+(?:\.\d+)?)pt", chip)
            if not m:
                r32_warn.append(f"第 {idx} 个交互序列的 --seq-chip 必须是 pt 值")
            elif not 80 <= float(m.group(1)) <= 96:
                r32_warn.append(f"第 {idx} 个交互序列的 --seq-chip={chip}，建议 80~96pt")

    if r32_bad:
        r.err("R32", f"新结构组件骨架不合规（{len(r32_bad)} 处）", r32_bad[:6])
    for w in r32_warn[:4]:
        r.warn("R32", w)
    if not r32_bad and not r32_warn:
        used = [n for n, e in (("G 并列卡组", card_groups), ("H 交互序列", sequences),
                               ("V 闭环", cycles), ("X 金字塔", pyramids),
                               ("Y 甘特", gantts)) if e]
        r.ok("R32", f"{'、'.join(used)} 骨架合规" if used else "无 G/H/V/X/Y 组件，跳过")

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
                     "（A 的圆环 / 箭头与 C 的梯形托板均内嵌在 components-v2.css），页面不手写 SVG")
    else:
        r.ok("R26", "页面无手写 SVG")

    # 内网参考组件以语义区而非修饰类区分，每个区需要有实际内容。
    for root, parts in {
        "ppt-hub-spokes": ("core",),
        "ppt-window-ruler": ("scale",),
        "ppt-paired-bars": ("scale",),
        "ppt-exchange": ("left", "outbound", "inbound", "right"),
        "ppt-unitfield": ("label", "legend"),
        "ppt-bridge": ('start', 'change', 'end'),
        "ppt-portion": ('value', 'meter', 'caption'),
        "ppt-priority": ('heading', 'rows'),
        "ppt-signals": ('heading', 'items'),
        "ppt-assessment": ("reading", "evidence"),
        "ppt-profile": ("left", "subject", "right"),
        "ppt-coverage": ("audience", "services", "base"),
        "ppt-diagnosis": ("inputs", "engine", "action"),
        "ppt-ingress": ("direct", "hub", "proxy"),
    }.items():
        for component in scope.select("." + root):
            for part in parts:
                children = direct(component, root + "__" + part)
                if len(children) != 1 or not children[0].get_text(strip=True):
                    r.err("R34", f"{root} 需要一个有内容的直接子区 __{part}")

    for root, item, low, high in (
        ("ppt-window-ruler", "row", 2, 4), ("ppt-checkline", "step", 2, 5),
        ("ppt-hub-spokes", "node", 4, 4), ("ppt-paired-bars", "row", 2, 4),
    ):
        for chart in scope.select("." + root):
            items = direct(chart, root + "__" + item)
            if not low <= len(items) <= high or any(not entry.get_text(strip=True) for entry in items):
                r.err("R34", f"{root} 需要 {low}–{high} 个非空的直接子项 __{item}")
    for row in scope.select(".ppt-window-ruler__row"):
        track = row.find("span", recursive=False)
        start = str(track.get("data-start", "")) if track else ""
        end = str(track.get("data-end", "")) if track else ""
        if not (re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]+)?", start)
                and re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]+)?", end)
                and 0 <= float(start) < float(end) <= 24):
            r.err("R34", "AZ 每条时间区间须在同一天内，0 ≤ data-start < data-end ≤ 24")
            continue
        if track.has_attr("data-overlap-start") or track.has_attr("data-overlap-end"):
            overlap_start = str(track.get("data-overlap-start", ""))
            overlap_end = str(track.get("data-overlap-end", ""))
            if not (re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]+)?", overlap_start)
                    and re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]+)?", overlap_end)
                    and float(start) <= float(overlap_start) < float(overlap_end) <= float(end)):
                r.err("R34", "AZ 高亮区间必须落在该行的时间窗内")
    for step in scope.select(".ppt-checkline__step"):
        if step.get("data-status") not in {"passed", "pending", "blocked"}:
            r.err("R34", "BA 每一步须标明 passed、pending 或 blocked")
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
    for field in scope.select(".ppt-unitfield"):
        pct = str(field.get("data-percent", ""))
        if not re.fullmatch(r"(?:0|[1-9]\d?|100)(?:\.\d+)?", pct) or float(pct) > 100:
            r.err("R34", "AW 的 data-percent 必须为 0–100 的百分数")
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

    for group in scope.select(".ppt-outcomes"):
        rows = direct(group, "ppt-outcomes__row")
        if len(rows) < 2:
            r.err("R34", "成效组至少需要两行结果与说明")
        for row in rows:
            for part in ("ppt-outcomes__result", "ppt-outcomes__detail"):
                cells = direct(row, part)
                if len(cells) != 1 or not cells[0].get_text(strip=True):
                    r.err("R34", f"每个成效行需要一个有内容的 {part}")

    for matrix in scope.select(".ppt-compat"):
        heads = direct(matrix, "ppt-compat__head")
        rows = direct(matrix, "ppt-compat__row")
        columns = heads[0].find_all("span", recursive=False) if len(heads) == 1 else []
        if len(columns) < 2 or not rows or any(not c.get_text(strip=True) for c in columns):
            r.err("R34", "兼容矩阵需要有效表头和数据行")
        for row in rows:
            cells = row.find_all("span", recursive=False)
            if len(cells) != len(columns) or any(not c.get_text(strip=True) for c in cells):
                r.err("R34", "兼容矩阵每行必须与表头列数一致且单元格非空")
            if any(c.get("data-state") not in ("yes", "no", "na", "unknown") for c in cells[1:]):
                r.err("R34", "兼容状态必须明确标识 yes / no / na / unknown")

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

    for matrix in scope.select(".ppt-comparison-table"):
        heads = direct(matrix, "ppt-comparison-table__head")
        rows = direct(matrix, "ppt-comparison-table__row")
        if len(heads) != 1 or not 2 <= len(rows) <= 6:
            r.err("R34", "多维对照表需要一个表头和 2 至 6 行对照")
            continue
        header = direct(heads[0], "ppt-comparison-table__cell")
        if not 3 <= len(header) <= 5:
            r.err("R34", "多维对照表需要一个维度列和 2 至 4 个对象列")
            continue
        focus = [i for i, cell in enumerate(header) if cell.has_attr("data-focus")]
        if len(focus) > 1 or 0 in focus:
            r.err("R34", "多维对照表最多高亮一个对象列")
        for row in [heads[0], *rows]:
            cells = direct(row, "ppt-comparison-table__cell")
            if len(cells) != len(header) or any(not cell.get_text(strip=True) for cell in cells):
                r.err("R34", "多维对照表的各行必须与表头列数一致且单元格非空")
            if [i for i, cell in enumerate(cells) if cell.has_attr("data-focus")] != focus:
                r.err("R34", "多维对照表高亮必须对齐同一列")

    for convergence in scope.select(".ppt-convergence"):
        branches = direct(convergence, "ppt-convergence__branches")
        targets = direct(convergence, "ppt-convergence__target")
        if len(branches) != 1 or len(targets) != 1 or not targets[0].get_text(strip=True):
            r.err("R34", "多路汇聚图需要一个分支区和一个共同汇聚目标")
            continue
        rows = direct(branches[0], "ppt-convergence__branch")
        if not 2 <= len(rows) <= 4:
            r.err("R34", "多路汇聚图需要 2 至 4 条分支")
        for row in rows:
            sources = direct(row, "ppt-convergence__source")
            via = direct(row, "ppt-convergence__via")
            if len(sources) != 1 or len(via) > 1 or any(not node.get_text(strip=True) for node in sources + via):
                r.err("R34", "每条汇聚分支需要一个来源，最多可带一个中间节点")

    for fork in scope.select(".ppt-decision-fork"):
        questions = direct(fork, "ppt-decision-fork__question")
        options = direct(fork, "ppt-decision-fork__options")
        if len(questions) != 1 or not questions[0].get_text(strip=True) or len(options) != 1:
            r.err("R34", "分支决策图需要一个判断问题和一个选项区")
            continue
        branches = direct(options[0], "ppt-decision-fork__branch")
        conditions = []
        if not 2 <= len(branches) <= 3:
            r.err("R34", "分支决策图需要 2 至 3 条分支")
        for branch in branches:
            labels = direct(branch, "ppt-decision-fork__condition")
            outcomes = direct(branch, "ppt-decision-fork__outcome")
            if len(labels) != 1 or len(outcomes) != 1 or any(not node.get_text(strip=True) for node in labels + outcomes):
                r.err("R34", "决策分支需要一个明确条件和一个对应去向")
                continue
            conditions.append(labels[0].get_text(strip=True))
        if len(conditions) != len(set(conditions)):
            r.err("R34", "决策分支的条件不能重复")

    for staircase in scope.select(".ppt-capability-steps"):
        steps = direct(staircase, "ppt-capability-steps__step")
        if not 3 <= len(steps) <= 4:
            r.err("R34", "能力阶梯需要 3 至 4 个有序阶段")
        for step in steps:
            for part in ("stage", "gain"):
                nodes = direct(step, "ppt-capability-steps__" + part)
                if len(nodes) != 1 or not nodes[0].get_text(strip=True):
                    r.err("R34", "能力阶梯的每一阶需要一个阶段名和一项能力变化")

    for diagram in scope.select(".ppt-swimlanes"):
        heads = direct(diagram, "ppt-swimlanes__head")
        roles = direct(diagram, "ppt-swimlanes__row")
        stages = direct(heads[0], "ppt-swimlanes__stage") if len(heads) == 1 else []
        stage_names = [stage.get_text(strip=True) for stage in stages]
        if not 2 <= len(stages) <= 4 or "" in stage_names or len(set(stage_names)) != len(stages):
            r.err("R34", "泳道图需要一个表头与 2 至 4 个互不重复的阶段")
        if not 2 <= len(roles) <= 4:
            r.err("R34", "泳道图需要 2 至 4 条角色泳道")
        role_names = []
        handoffs = {}
        for index, row in enumerate(roles):
            names = direct(row, "ppt-swimlanes__role")
            actions = direct(row, "ppt-swimlanes__action")
            if len(names) != 1 or not names[0].get_text(strip=True):
                r.err("R34", "每条泳道需要一个角色名")
            else:
                role_names.append(names[0].get_text(strip=True))
            if len(actions) != len(stages) or any(not action.get_text(strip=True) for action in actions):
                r.err("R34", "每条泳道的动作格必须与阶段列一一对齐")
            if not any(action.get_text(strip=True) != "—" for action in actions):
                r.err("R34", "每条泳道至少需要一个已知动作")
            for action in actions:
                if action.has_attr("data-empty") != (action.get_text(strip=True) == "—"):
                    r.err("R34", "泳道图的空动作格需要 data-empty 和 —")
                if action.has_attr("data-handoff"):
                    mark = action["data-handoff"]
                    if mark not in ("1", "2", "3", "4") or action.has_attr("data-empty"):
                        r.err("R34", "泳道交接编号必须是 1 至 4，且只能标在已知动作上")
                    handoffs.setdefault(mark, []).append(index)
        if len(set(role_names)) != len(role_names):
            r.err("R34", "泳道图的角色名不能重复")
        if any(len(rows) != 2 or rows[0] == rows[1] for rows in handoffs.values()):
            r.err("R34", "同一交接编号需要出现在两个不同角色的动作格中")

    def content_nodes(parent, cls, count):
        nodes = direct(parent, cls)
        return len(nodes) == count and all(node.get_text(strip=True) for node in nodes)

    def finite_attr(node, attribute):
        value = node.get(attribute, "")
        if not re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", value):
            return math.nan
        number = float(value)
        return number if math.isfinite(number) else math.nan

    for plot in scope.select(".ppt-rangeplot"):
        lower, upper = (finite_attr(plot, name) for name in ("data-min", "data-max"))
        rows = direct(plot, "ppt-rangeplot__row")
        if not lower < upper or not math.isfinite(upper - lower) or not plot.get("data-unit", "").strip():
            r.err("R34", "区间对照图需要统一单位和递增的有效坐标范围")
        if not 2 <= len(rows) <= 5:
            r.err("R34", "区间对照图需要 2 至 5 个项目")
        for row in rows:
            start, end, reading = (finite_attr(row, name) for name in ("data-low", "data-high", "data-value"))
            if not (lower <= start < end <= upper and lower <= reading <= upper):
                r.err("R34", "项目参考区间与实际值必须在共同坐标范围内")
            if not content_nodes(row, "ppt-rangeplot__label", 1) or len(direct(row, "ppt-rangeplot__track")) != 1:
                r.err("R34", "区间项目需要一个标签和一条坐标轨道")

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

    for evidence in scope.select(".ppt-evidence-map"):
        if not content_nodes(evidence, "ppt-evidence-map__claim", 1):
            r.err("R34", "证据与边界图需要一个明确判断")
        for kind in ("support", "limit"):
            groups = direct(evidence, "ppt-evidence-map__" + kind)
            items = direct(groups[0], "ppt-evidence-map__item") if len(groups) == 1 else []
            if not 1 <= len(items) <= 3:
                r.err("R34", "证据与边界图的支撑与限制各需要 1 至 3 项")
            for item in items:
                if not all(content_nodes(item, "ppt-evidence-map__" + part, 1)
                           for part in ("fact", "source")):
                    r.err("R34", "每项证据或限制都需要一个事实和一个来源")

    for matrix in scope.select(".ppt-transition-grid"):
        heads = direct(matrix, "ppt-transition-grid__head")
        bodies = direct(matrix, "ppt-transition-grid__row")
        totals = direct(matrix, "ppt-transition-grid__totals")
        states = direct(heads[0], "ppt-transition-grid__cell") if len(heads) == 1 else []
        names = [cell.get_text(strip=True) for cell in states]
        if not 3 <= len(names) <= 5 or names[-1] != "合计" or "" in names or len(set(names)) != len(names):
            r.err("R34", "迁移矩阵表头需要 2 至 4 个不同状态，末列为合计")
            continue
        rows = []
        for row in [*bodies, *totals]:
            cells = [cell.get_text(strip=True) for cell in direct(row, "ppt-transition-grid__cell")]
            if len(cells) != len(names) or any(not re.fullmatch(r"[0-9]{1,12}", cell) for cell in cells):
                r.err("R34", "迁移矩阵各行需要与表头对齐的非负整数")
                break
            rows.append([int(cell) for cell in cells])
        labels = [row.select_one(".ppt-transition-grid__state") for row in [*bodies, *totals]]
        if len(totals) != 1 or [label.get_text(strip=True) if label else "" for label in labels] != names:
            r.err("R34", "迁移矩阵的行状态及末行合计必须与列顺序一致")
        elif len(rows) == len(names):
            column_sums = [sum(values) for values in zip(*rows[:-1])]
            if any(sum(row[:-1]) != row[-1] for row in rows) or column_sums != rows[-1] or rows[-1][-1] == 0:
                r.err("R34", "迁移矩阵行列合计必须一致且总量大于零")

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
