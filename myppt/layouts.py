"""将模型填好的内容区组装成固定的 Flex 版式。"""
from bs4 import BeautifulSoup, Comment, Tag

# 每行包含 (槽位名, 相对宽度)。一列里的槽位名元组表示纵向分区。
LAYOUTS = {
    "layer-cutaway": ("上方通栏用 AV 拆解支撑层次，下方两栏说明运行条件与应用", 
                      ((("cutaway", 1),), (("foundation", 1), ("application", 1)))),
    "share-study": ("左侧 AW 百点占比配统计口径，右栏展示人数与独立事实",
                    (((("share", "basis"), 3), ("profile", 2)),)),
    "exchange-brief": ("上方是 AX 双向交换，下方三列分别交代输入要求、处理条件和验收",
                       ((("exchange", 1),), (("entry", 1), ("handling", 1), ("acceptance", 1)))),
    "scope-atlas": ("左侧为阅读索引，右侧 AY 嵌套范围图，下方通栏注明适用边界",
                    ((("index", 2), ("boundaries", 3)), (("limit", 1),))),
    "range-review": ("左侧宽区放 AR 区间对照，右侧指出超出区间的项目，底部通栏解释比较口径",
                     ((("ranges", 5), ("readout", 2)), (("scope", 1),))),
    "dependency-review": ("顶部交代启动条件，中部通栏展示 AS 分流与合流，下方宽窄两区分别解释合流门槛和异常处理",
                          ((("trigger", 1),), (("dependencies", 1),), (("gate", 3), ("fallback", 2)))),
    "evidence-review": ("顶部提出待判断的问题，下方中间宽栏放 AT 证据图，两侧分别交代来源与行动",
                        ((("question", 1),), (("sources", 2), ("argument", 6), ("decision", 2)))),
    "transition-review": ("宽栏展示 AU 状态迁移矩阵，右侧上下两区分别解读重点迁移和变化原因，底部说明统计边界",
                          ((("migration", 7), (("highlights", "method"), 3)), (("scope", 1),))),
    "process-audit": ("用于多角色分阶段流程：左侧通高窄栏给读图提示，右侧上方放 AQ 泳道图，下方放独立的交接或复核说明",
                      ((("guide", 1), (("process", "checks"), 4)),)),
    "ledger": ("宽幅期初至期末增量桥，下接一行服务范围与统计口径；主图优先 AH",
               ((("movement", 1),), (("scope", 3), ("basis", 2)))),
    "dossier": ("左侧两段解释与出处，右侧跨行展示资产或人员构成；主图优先 AI",
                (((("finding", "basis"), 2), ("portrait", 3)),)),
    "register": ("宽区列示投资序位，窄区纵向分列预算与口径；宽区优先 AJ",
                 ((("ranking", 7), (("budget", "basis"), 3)),)),
    "monitor": ("上行按一比二展示读数和依据，下行通栏解释处置；依据区优先 AK",
                ((("reading", 1), ("signals", 2)), (("response", 1),))),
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
    "share-study": ("share", "ppt-unitfield", "AW 百点占比"),
    "exchange-brief": ("exchange", "ppt-exchange", "AX 双向交换图"),
    "scope-atlas": ("boundaries", "ppt-enclosure", "AY 嵌套范围图"),
    "process-audit": ("process", "ppt-swimlanes", "AQ 泳道图"),
    "range-review": ("ranges", "ppt-rangeplot", "AR 区间对照图"),
    "dependency-review": ("dependencies", "ppt-dependency-map", "AS 并行依赖图"),
    "evidence-review": ("argument", "ppt-evidence-map", "AT 证据与边界图"),
    "transition-review": ("migration", "ppt-transition-grid", "AU 状态迁移矩阵"),
}

COMPACT_ROWS = {("layer-cutaway", 1), ("exchange-brief", 1), ("scope-atlas", 1), ("briefing", 0), ("evidence", 1), ("range-review", 1),
                ("dependency-review", 0), ("evidence-review", 0), ("transition-review", 1)}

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
按信息量分配空间：横向时间轴按内容取高，禁止给它 flex:1；
有多个日期、每项说明较短时优先在侧栏使用纵向时间轴。
主标题中的核心数字应在宽区形成视觉重点。多项指标可用数字墙，产品、客群等
枚举按原稿逐项排列成分栏列表。把完整日期、单位、比较口径保留下来。
不要让两行短文独占半页或用 flex:1 把脚注推到卡底。短内容随内容取高，
把剩余空间留给数据与多条目组件。用字号、分组和层级改善可读性，禁止编造素材填空。
briefing 版式的 metrics 放 ppt-numwall ppt-numwall--strip（保留原有子类）；
detail 用 ppt-cards ppt-cards--catalog 展开并列分类，或用 ppt-numlist ppt-numlist--rail
逐行展开原稿中的要点。若素材同时含产品矩阵、客户分层、服务理念，detail 优先选 AC ppt-coverage；也可按语义选 AB ppt-profile 或 AA ppt-assessment。有对应素材时可在 detail 使用诊断链、兼容矩阵、案例成效或双路径接入。context 可用纵向时间轴并提供简短小标题。
主区里只放槽位，跨槽的行列由程序创建。完成单页所需的脚本仍放到主区外的 content-wrapper 内。
""" + "\n".join(lines)


def compose(body: str, requested: str) -> tuple[str, str]:
    soup = BeautifulSoup(body, "html.parser")
    mains = soup.select("#slideContent > .row-main")
    if len(mains) != 1:
        raise ValueError("需要唯一的 .row-main 主区")
    main = mains[0]
    layout = main.get("data-layout", "")
    if layout not in LAYOUTS or requested not in ("auto", layout):
        raise ValueError(f"data-layout={layout!r} 不符合版式要求 {requested}")
    rows = LAYOUTS[layout][1]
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
        if not slots["detail"].select_one(".ppt-cards.ppt-cards--catalog, .ppt-numlist.ppt-numlist--rail, .ppt-assessment, .ppt-profile, .ppt-coverage, "
                                           ".ppt-diagnosis, .ppt-compat, .ppt-outcomes, .ppt-ingress"):
            raise ValueError("briefing 的 detail 需要分类栏目、条目清单或 AA 到 AG 中适合素材的组件")
    main.clear()
    main["class"] = ["row", "row-main"]
    main["style"] = "flex: 1; min-height: 0; gap: 14px;"
    for index, row in enumerate(rows):
        compact = (layout, index) in COMPACT_ROWS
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
