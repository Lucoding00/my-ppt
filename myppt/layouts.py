"""将模型填好的内容区组装成固定的 Flex 版式。"""
from math import isfinite

from bs4 import BeautifulSoup, Comment, Tag

# 每行包含 (槽位名, 相对宽度)。一列里的槽位名元组表示纵向分区。
LAYOUTS = {
    "layer-cutaway": ("上方通栏用 AV 拆解支撑层次，下方两栏说明运行条件与应用",
                      ((("cutaway", 1),), (("foundation", 1), ("application", 1)))),
    "exchange-brief": ("上方是 AX 双向交换，下方三列分别交代输入要求、处理条件和验收",
                       ((("exchange", 1),), (("entry", 1), ("handling", 1), ("acceptance", 1)))),
    "scope-atlas": ("左侧为阅读索引，右侧 AY 嵌套范围图，下方通栏注明适用边界",
                    ((("index", 2), ("boundaries", 3)), (("limit", 1),))),
    "dependency-review": ("顶部交代启动条件，中部通栏展示 AS 分流与合流，下方宽窄两区分别解释合流门槛和异常处理",
                          ((("trigger", 1),), (("dependencies", 1),), (("gate", 3), ("fallback", 2)))),
    "focus": ("单个主视觉：流程、时间轴、架构或矩阵", ((("main", 1),),)),
    "compare": ("两组并列内容，等宽对照", ((("left", 1), ("right", 1)),)),
    "sidebar": ("主区展示证据或过程，窄栏补充指标、定义或解释",
                ((("main", 2), ("aside", 1)),)),
    "overview": ("上半页讲全貌，下半页并列展开两个方面",
                 ((("overview", 1),), (("left", 1), ("right", 1)))),
    "briefing": ("上方紧凑指标带，下方宽区解释业务、窄区呈现沿革或要点",
                 ((("metrics", 1),), (("detail", 2), ("context", 1)))),
    "triptych": ("三栏等宽，适合并列的能力、阶段或支柱",
                 ((("first", 1), ("second", 1), ("third", 1)),)),
    "quadrants": ("四个并列议题，两行两列，适合逐项说明",
                  ((("top_left", 1), ("top_right", 1)), (("bottom_left", 1), ("bottom_right", 1)))),
    "feature": ("左侧主视觉贯穿全高，右上、右下分别解释证据和影响",
                ((("feature", 3), (("evidence", "impact"), 2)),)),
    "panorama": ("上方全宽展示演进或总貌，下方三栏给出支撑事实",
                 ((("panorama", 1),), (("first", 1), ("second", 1), ("third", 1)))),
    "evidence": ("上方等宽两栏解释两条主线，底部通栏放紧凑的数据依据",
                 ((("left", 1), ("right", 1)), (("evidence", 1),))),
    "hub": ("宽中心展示主体，两侧窄栏分别说明输入和输出",
            ((("input", 1), ("subject", 2), ("output", 1)),)),
    "bands": ("三条通栏，从上到下说明递进的层次或连续阶段",
              ((("first", 1),), (("second", 1),), (("third", 1),))),
    "sixup": ("六个同级主题，两行三列，每区适合短标题与一两条事实",
              ((("one", 1), ("two", 1), ("three", 1)), (("four", 1), ("five", 1), ("six", 1)))),
    # L32 · 结论、主图与行动，槽位与评审版保持一致。
    'answer-visual-action': ('结论 → 主图与依据 → 下一步；有明确判断，需要用一张主图解释并落到行动。',
        (((('answer',), 1.0),), ((('main',), 3.0), (('basis',), 1.0)), ((('action',), 1.0),))),
    # L33 · 左侧引导、右侧主图，槽位与评审版保持一致。
    'guide-right-visual': ('左侧背景与约束 → 右侧主体；读者需要先了解背景和判断边界，再阅读宽幅主图。',
        (((('context', 'criteria'), 1.0), (('main',), 3.0)),)),
    # L34 · 三条依据、底部主图，槽位与评审版保持一致。
    'proofs-then-map': ('三项依据 → 汇总到一张主图；先列并行依据，再用一张较大主图统一解释。',
        (((('proof1',), 1.0), (('proof2',), 1.0), (('proof3',), 1.0)), ((('main',), 1.0),))),
    # L35 · 交错主次双行，槽位与评审版保持一致。
    'alternating-comparison': ('第一组主项与解释 → 第二组解释与主项；两组对象需要交替强调，且每组都有自己的说明。',
        (((('main1',), 2.0), (('note1',), 1.0)), ((('note2',), 1.0), (('main2',), 2.0)))),
    # L36 · 主图、双注与行动，槽位与评审版保持一致。
    'feature-notes-action': ('主图 → 两项说明 → 底部行动；主体关系较复杂，同时需要解释条件与后续动作。',
        (((('main',), 3.0), (('detail', 'risk'), 2.0)), ((('action',), 1.0),))),
    # L37 · 中轴主图、四角支撑，槽位与评审版保持一致。
    'center-four-supports': ('中央主体 ↔ 四项外围支撑；一个主体需要从四个方向补充条件、证据或应用。',
        (((('left1', 'left2'), 1.0), (('main',), 2.4), (('right1', 'right2'), 1.0)),)),
    # L38 · 主图侧注、下方双依据，槽位与评审版保持一致。
    'map-side-two-proofs': ('主图与侧注 → 两条独立依据；一张主图需要同步提示边界，再用两栏解释依据。',
        (((('main',), 3.0), (('aside',), 1.0)), ((('proof1',), 1.0), (('proof2',), 1.0)))),
    # L39 · 双证据、下方主图，槽位与评审版保持一致。
    'two-proofs-one-map': ('两条证据 → 主体解释；先给两类观察，再用完整主图整理关系。',
        (((('proof1',), 1.0), (('proof2',), 1.0)), ((('main',), 1.0),))),
    # L40 · 结论、三项展开与行动，槽位与评审版保持一致。
    'answer-three-action': ('结论 → 三项并列展开 → 下一步；已有一个判断，需要分成三个方面解释并结束在行动。',
        (((('answer',), 1.0),),
 ((('first',), 1.0), (('second',), 1.0), (('third',), 1.0)),
 ((('action',), 1.0),))),
    # L41 · 主图、非等宽三项支撑，槽位与评审版保持一致。
    'main-weighted-supports': ('整体主图 → 三项支撑（中间重点）；总览之后有三项支撑，其中中项需要更多空间。',
        (((('main',), 1.0),), ((('first',), 1.0), (('middle',), 2.0), (('third',), 1.0)))),
    # L42 · 双提示、主图、三项收束，槽位与评审版保持一致。
    'two-main-three': ('两项前提 → 通栏主体 → 三项后续；主体关系需要先明确两个前提，最后分三个方面交代。',
        (((('pre1',), 1.0), (('pre2',), 1.0)),
 ((('main',), 1.0),),
 ((('post1',), 1.0), (('post2',), 1.0), (('post3',), 1.0)))),
    # L43 · 主图与三级侧栏，槽位与评审版保持一致。
    'main-three-rail': ('宽主图 + 侧栏三个连续说明；一张主图需要附带背景、边界及下一步三个短区。',
        (((('main',), 2.0), (('background', 'boundary', 'next'), 1.0)),)),
    # 2026-12-06 · 补骨架 8 类：垂直（通高对切、纵向时间轴）、密集（数据表、长清单）、
    # 图形（带轴矩阵、中心放射、杂志式、五段流程）。代号 L44–L63 已被候选占用，故只用正式 key。
    'split-contrast': ('左右各占一半通高，每侧上块写立场、下块写依据；两个相反结论或两个方案对置时用。',
        (((('left_stance', 'left_basis'), 1.0), (('right_stance', 'right_basis'), 1.0)),)),
    'timeline-rail': ('左侧一条时间轴，右侧六段里程碑逐行对应；路线图、演进阶段、关键节点用。',
        (((('axis',), 1.0), (('step1', 'step2', 'step3', 'step4', 'step5', 'step6'), 5.0)),)),
    'data-table': ('说明行、表头、多行数据、脚注四段；指标对比、预算分配、考核结果用。',
        (((('caption',), 1.0),), ((('thead',), 1.0),), ((('tbody',), 6.0),), ((('tfoot',), 1.0),))),
    'axis-matrix': ('纵轴标签、绘图区、图例三栏，下方补横轴刻度；带轴的取舍判断与优先级定位用。',
        (((('yaxis',), 1.0), (('plot',), 6.0), (('legend',), 2.0)),
         ((('pad',), 1.0), (('xaxis',), 8.0)))),
    'radial-fan': ('3×3 九宫：中心放主体，八个方向块环绕；能力辐射、影响因素、生态位用。',
        (((('nw',), 1.0), (('n',), 1.0), (('ne',), 1.0)),
         ((('w',), 1.0), (('core',), 1.0), (('e',), 1.0)),
         ((('sw',), 1.0), (('s',), 1.0), (('se',), 1.0)))),
    'bleed-editorial': ('上半整幅主图压题注，下半两栏正文加右侧元信息；开篇页、章节页、观点页用。',
        (((('visual',), 3.0), (('caption',), 1.0)),
         ((('col1', 'col2'), 2.0), (('meta',), 1.0)))),
    'five-step': ('五段等宽横向推进，每段一个步骤与产出；工序、阶段门、五步法用。',
        (((('s1',), 1.0), (('s2',), 1.0), (('s3',), 1.0), (('s4',), 1.0), (('s5',), 1.0)),)),
    'long-list': ('标题、双栏长清单、底部结论三段；8–12 条待办、风险、口径清单用。',
        (((('title',), 1.0),), ((('list_a', 'list_b'), 1.0),), ((('foot',), 1.0),))),
}

# 已确认的评审编号可以作为 --layout 的别名；模型和输出使用正式 key。
APPROVED_LAYOUT_IDS = {'L32': 'answer-visual-action',
 'L33': 'guide-right-visual',
 'L34': 'proofs-then-map',
 'L35': 'alternating-comparison',
 'L36': 'feature-notes-action',
 'L37': 'center-four-supports',
 'L38': 'map-side-two-proofs',
 'L39': 'two-proofs-one-map',
 'L40': 'answer-three-action',
 'L41': 'main-weighted-supports',
 'L42': 'two-main-three',
 'L43': 'main-three-rail'}

# 行高权重仅用于这批已确认版式；原有版式继续按原有规则组装。
LAYOUT_ROW_WEIGHTS = {'answer-visual-action': (0.55, 3.2, 0.55),
 'guide-right-visual': (1.0,),
 'proofs-then-map': (1.0, 2.5),
 'alternating-comparison': (1.0, 1.0),
 'feature-notes-action': (3.4, 0.6),
 'center-four-supports': (1.0,),
 'map-side-two-proofs': (2.5, 1.2),
 'two-proofs-one-map': (1.0, 2.1),
 'answer-three-action': (0.55, 3.2, 0.55),
 'main-weighted-supports': (2.2, 1.2),
 'two-main-three': (0.55, 3.2, 0.6),
 'main-three-rail': (1.0,),
 'split-contrast': (1.0,),
 'timeline-rail': (1.0,),
 'data-table': (0.7, 0.7, 6.0, 0.9),
 'axis-matrix': (4.4, 0.8),
 'radial-fan': (1.0, 1.0, 1.0),
 'bleed-editorial': (4.2, 3.0),
 'five-step': (1.0,),
 'long-list': (0.7, 6.0, 0.9)}

MAIN_COMPONENTS = {
    "layer-cutaway": ("cutaway", "ppt-cutaway", "AV 分层拆解图"),
    "exchange-brief": ("exchange", "ppt-exchange", "AX 双向交换图"),
    "scope-atlas": ("boundaries", "ppt-enclosure", "AY 嵌套范围图"),
    "dependency-review": ("dependencies", "ppt-dependency-map", "AS 并行依赖图"),
}

COMPACT_ROWS = {("layer-cutaway", 1), ("exchange-brief", 1), ("scope-atlas", 1),
                ("briefing", 0), ("evidence", 1), ("dependency-review", 0)}


def slot_names(rows):
    return [name for row in rows for cell, _ in row
            for name in ((cell,) if isinstance(cell, str) else cell)]


def resolve_layout(name: str) -> str:
    """已确认的评审编号与正式 key 指向同一版式，不增加重复的自动选项。"""
    return APPROVED_LAYOUT_IDS.get(name.upper(), name)


def layout_contract(requested: str) -> str:
    requested = resolve_layout(requested)
    choices = LAYOUTS if requested == "auto" else {requested: LAYOUTS[requested]}
    lines = []
    for name, (description, rows) in choices.items():
        slots = ", ".join(slot_names(rows))
        lines.append(f"{name}（{description}），槽位：{slots}")
    return """
本次启用版式组合。遵守组件骨架、图表和页头页尾规则，主区布局按以下协议交给程序。
先确定素材要说明的关系和适合的主组件，再从下列版式选能容纳它的一个。在 .row-main 上写 data-layout="版式名"。
如果调用方指定版式，在给定槽位内选择适合的组件。下列槽位必须填入有原文依据的不同信息。
每个指定槽位恰好输出一个直接子元素 <div data-slot="槽位名">…</div>。
槽内按素材语义选用 §4 的已有组件或图元，保留组件的完整内部结构。
窄栏宜用短列表或单指标，宽流程、横向时间轴放在宽区。避免重复同一组信息。
多队列账龄分布 AG 宜放 focus 或 sidebar 的主宽区；没有完整分段数量时不用它。
因果关系图 BF / IP / TC 宜放 focus 或 sidebar 的主宽区；节点用短名，长说明留在图外，关系须有素材依据。
按信息量分配空间：横向时间轴按内容取高，禁止给它 flex:1；
有多个日期、每项说明较短时优先在侧栏使用纵向时间轴。
主标题中的核心数字应在宽区形成视觉重点。多项指标可用数字墙，产品、客群等
枚举按原稿逐项排列成分栏列表。把完整日期、单位、比较口径保留下来。
不要让两行短文独占半页或用 flex:1 把脚注推到卡底。短内容随内容取高，
把剩余空间留给数据与多条目组件。用字号、分组和层级改善可读性，禁止编造素材填空。
briefing 版式的 metrics 放 ppt-numwall ppt-numwall--strip（保留原有子类）；
主区里只放槽位，跨槽的行列由程序创建。完成单页所需的脚本仍放到主区外的 content-wrapper 内。
""" + "\n".join(lines)


def compose(body: str, requested: str, *, row_weights: tuple[float, ...] | None = None) -> tuple[str, str]:
    """装配槽位；正式版式使用注册的行权重，候选可显式传入权重。"""
    soup = BeautifulSoup(body, "html.parser")
    mains = soup.select("#slideContent > .row-main")
    if len(mains) != 1:
        raise ValueError("需要唯一的 .row-main 主区")
    main = mains[0]
    layout = resolve_layout(main.get("data-layout", ""))
    requested = resolve_layout(requested)
    if layout not in LAYOUTS or requested not in ("auto", layout):
        raise ValueError(f"data-layout={layout!r} 不符合版式要求 {requested}")
    rows = LAYOUTS[layout][1]
    if row_weights is None:
        row_weights = LAYOUT_ROW_WEIGHTS.get(layout)
    if row_weights is not None:
        if not isinstance(row_weights, (list, tuple)) or any(isinstance(weight, bool) for weight in row_weights):
            raise ValueError("版式行权重必须是正数列表")
        try:
            weights = tuple(float(weight) for weight in row_weights)
        except (TypeError, ValueError) as exc:
            raise ValueError("版式行权重必须是正数") from exc
        if len(weights) != len(rows) or any(not isfinite(weight) or weight <= 0 for weight in weights):
            raise ValueError("版式行权重须为与行数一致的正数")
        if any((layout, index) in COMPACT_ROWS for index in range(len(rows))):
            raise ValueError("不等高行权重不能与内容自适应行同时使用")
    else:
        weights = None
    expected = slot_names(rows)
    slots = {}
    for child in main.children:
        if isinstance(child, Comment) or not str(child).strip():
            continue
        if not isinstance(child, Tag) or child.name != "div":
            raise ValueError("主区只能直接包含 div[data-slot]")
        name = child.get("data-slot")
        if name not in expected or name in slots or not child.find(True):
            raise ValueError(f"{layout} 的槽位 {name!r} 无效、重复或为空，需要 {expected}")
        slots[name] = child
    if set(slots) != set(expected):
        raise ValueError(f"{layout} 需要槽位 {expected}，实际为 {list(slots)}")
    if layout in MAIN_COMPONENTS:
        slot, root, component = MAIN_COMPONENTS[layout]
        if not slots[slot].select_one("." + root):
            raise ValueError(f"{layout} 的 {slot} 槽位需要 {component}")
    if layout == "briefing":
        if not slots["metrics"].select_one(".ppt-numwall.ppt-numwall--strip"):
            raise ValueError("briefing 的 metrics 需要 ppt-numwall ppt-numwall--strip")
    main.clear()
    main["data-layout"] = layout
    main["class"] = ["row", "row-main"]
    main["style"] = "flex: 1; min-height: 0; gap: 14px;"
    for index, row in enumerate(rows):
        compact = (layout, index) in COMPACT_ROWS
        if weights is not None:
            style = f"flex: {weights[index]:g}; min-height: 0; min-width: 0; gap: 14px;"
        else:
            style = "flex: 0 0 auto;" if compact else main["style"]
        band = soup.new_tag("div", attrs={"class": "row", "style": style})
        main.append(band)
        for cell, weight in row:
            col_style = f"flex: {weight}; min-height: 0; min-width: 0; gap: 12px;"
            if isinstance(cell, str):
                column = slots[cell]
                column["class"] = ["col"]
                column["style"] = col_style
            else:
                column = soup.new_tag("div", attrs={"class": "col", "style": col_style})
                for name in cell:
                    slot = slots[name]
                    slot["class"] = ["col"]
                    growth = 3 if layout == "process-audit" and name == "process" else 1
                    slot["style"] = f"flex: {growth}; min-height: 0; min-width: 0; gap: 12px;"
                    column.append(slot)
            band.append(column)
    # body 片段的 </html> 没有对应开标签，HTML 解析器会丢弃。
    if soup.body is None:
        raise ValueError("缺少 body")
    return str(soup.body) + "</html>", layout
