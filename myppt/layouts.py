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
}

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


def layout_contract(requested: str) -> str:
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
    """装配槽位；row_weights 供候选版式测试不等高行，不改变正式版式默认行为。"""
    soup = BeautifulSoup(body, "html.parser")
    mains = soup.select("#slideContent > .row-main")
    if len(mains) != 1:
        raise ValueError("需要唯一的 .row-main 主区")
    main = mains[0]
    layout = main.get("data-layout", "")
    if layout not in LAYOUTS or requested not in ("auto", layout):
        raise ValueError(f"data-layout={layout!r} 不符合版式要求 {requested}")
    rows = LAYOUTS[layout][1]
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
