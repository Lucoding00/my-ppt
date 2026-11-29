"""生成可离线浏览的版式选型册：python tools/layout_gallery.py。"""
from html import escape
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bs4 import BeautifulSoup
from myppt.layouts import LAYOUTS, compose, slot_names
from tools.validate import COMPONENT_MAP, check
from tools.wrap_page import wrap

DEST = ROOT / "out" / "layout-gallery"
GROW = "flex:1;min-height:0;min-width:0;"
COLUMN = GROW + "display:flex;flex-direction:column;"
PANEL = COLUMN + "padding:24px 28px;gap:14px;"
RED = "#C00000"


def div(content, cls="", style=""):
    return f'<div class="{cls}" style="{style}">{content}</div>'


def label(text):
    return div(escape(text), "label-primary", f"font-size:16px;color:{RED};")


def heading(text):
    return div(escape(text), "text-sm", "font-size:26px;font-weight:700;line-height:1.25;")


def prose(text):
    return div(escape(text), "text-sm", "font-size:19px;line-height:1.55;")


def panel(title, content):
    return div(heading(title) + content, "layout-panel", PANEL)


def lines(*pairs):
    items = []
    for name, detail in pairs:
        items.append(div(div(escape(name), "ppt-numlist__name", "font-size:20px;")
                         + div(escape(detail), "ppt-numlist__desc", "font-size:17px;"),
                         "ppt-numlist__body", "gap:6px;border-top:1px solid #DDD;padding:12px 0;"))
    return div("".join(items), "ppt-numlist", "gap:6px;")


def metric(title, value, unit, caption, more=""):
    number = div(escape(value) + f'<span class="ppt-numwall__unit" style="font-size:22px">{escape(unit)}</span>',
                 "ppt-numwall__num", "font-size:64px;line-height:1.2;")
    item = div(number + div(escape(caption), "ppt-numwall__label", "font-size:18px;"),
               "ppt-numwall__item", "gap:10px;")
    return div(label(title) + div(item, "ppt-numwall") + more, "layout-panel", PANEL)


def corporate_clients():
    return div(label("对公客户 · 2026 年 6 月末")
               + div('1,560<span>万户</span>', "client-total")
               + prose("大型企业与中小微企业")
               + div("2025 年末  1,500 万户", "client-baseline"), "client-hero")


def stats(entries):
    items = []
    for number, unit, caption in entries:
        n = div(number + f'<span class="ppt-numwall__unit">{unit}</span>', "ppt-numwall__num")
        items.append(div(n + div(caption, "ppt-numwall__label"), "ppt-numwall__item"))
    return div("".join(items), "ppt-numwall ppt-numwall--strip")


def band(name, title, detail):
    role = div(escape(name), "label-primary", "flex:0 0 16%;display:flex;align-items:center;"
               "padding:22px;background:#FFF5F3;border-left:4px solid #C00000;color:#C00000;font-size:24px;")
    return div(role + div(heading(title) + prose(detail), style=COLUMN + "justify-content:space-evenly;padding:18px 24px;"),
               "row", GROW + "background:#FBFBFB;")


def timeline(entries, horizontal=False):
    items = []
    for i, (time, name, detail) in enumerate(entries, 1):
        detail_html = div(time, "ppt-data-timeline__time", "font-size:18px;")
        detail_html += div(name, "ppt-data-timeline__title", "font-size:22px;")
        detail_html += div(detail, "ppt-data-timeline__desc", "font-size:16px;")
        items.append(div(f'<span class="ppt-data-timeline__node">{i}</span>'
                         + div(detail_html, "ppt-data-timeline__body"), "ppt-data-timeline__item",
                         "flex:1;min-height:0;"))
    cls = "ppt-data-timeline" + (" ppt-data-timeline--h" if horizontal else "")
    return div("".join(items), cls, GROW + "--tl-node:32px;--tl-gap:18px;")


BANK = [("1984.01", "成立", "国有大型商业银行起步"), ("2005.10", "股份制改制", "整体改制为股份有限公司"),
        ("2006.10", "两地上市", "A 股与 H 股同日挂牌")]
AI = [("e-ICBC", "信息化", "渠道与系统线上化"), ("d-ICBC", "数字化", "形成数字工行生态体系"),
      ("AI-ICBC", "智能化", "建设企业级金融大模型")]
AI_STATS = [("20+", "个", "覆盖业务领域"), ("200+", "个", "赋能场景"), ("10+", "亿次", "累计调用量")]
CUSTOMERS = [("1,560", "万户", "2026 年 6 月末对公客户"), ("1,500", "万户", "2025 年末对公客户"),
             ("60", "万户", "半年净增对公客户"), ("约 7.8", "亿户", "个人客户")]


def coverage():
    audiences = ["大型企业", "中小微企业", "个人及高净值客群"]
    services = "公司 机构 个人 个人信贷 普惠 国际 养老 投行 金融市场".split()
    def chips(words):
        return "".join(f"<span>{w}</span>" for w in words)
    return div(div(chips(audiences), "ppt-coverage__audience")
               + div(chips(services), "ppt-coverage__services")
               + div("坚持以服务创造价值", "ppt-coverage__base"), "ppt-coverage")


def governance():
    layers = []
    for name, cells in [
        ("决策层", [("数字金融委员会", "行长任主任委员，统筹数字金融与金融科技决策。")]),
        ("管控层", [("金融科技部", "战略规划、技术架构与科技资源"), ("数据管理部", "数据治理、资产运营与标准体系")]),
        ("执行层", [("软件开发中心", "七地协同开发"), ("业务研发中心", "需求与研发闭环"), ("数据中心", "运行与连续性保障")]),
    ]:
        modules = "".join(div(div(title, "ppt-arch__name", "font-size:22px;")
                              + div(detail, "ppt-arch__desc", "font-size:17px;"), "ppt-arch__cell")
                          for title, detail in cells)
        layers.append(div(div(name, "ppt-arch__label", "font-size:22px;")
                          + div(modules, "ppt-arch__cells"), "ppt-arch__layer"))
    return div(div("".join(layers), "ppt-arch__main") + div("全链路协同", "ppt-arch__rail"), "ppt-arch")


def ingress():
    library = BeautifulSoup((ROOT / "examples/components-new.html").read_text(encoding="utf-8-sig"), "html.parser")
    return str(library.select_one(".ppt-ingress"))


def budget_ranks():
    entries = [("金融科技", "最大项", "近半", 84), ("渠道建设", "次大项", "网点与机具", 68),
               ("基础设施", "中等项", "用房与维修", 52), ("专项预算", "较小项", "数据中心等", 36)]
    rows = []
    for i, (name, rank, note, width) in enumerate(entries):
        bar = div(div(rank, "ppt-rankbar__tag"), "ppt-rankbar__bar", f"--w:{width}%;")
        rows.append(div(div(name, "ppt-rankbar__label") + div(bar, "ppt-rankbar__track")
                        + div(note, "ppt-rankbar__note"), "ppt-rankbar__row" + (" ppt-rankbar__row--max" if i == 0 else "")))
    return div("".join(rows), "ppt-rankbar", "--rank-note:92px;")


def note(title, text):
    return div(f"<strong>{escape(title)}</strong><p>{escape(text)}</p>", "editorial-note")


def facts(title, rows):
    heading = div(escape(title), "ppt-facts__heading")
    items = "".join(div(f"<b>{escape(key)}</b><span>{escape(value)}</span>", "ppt-facts__row")
                    for key, value in rows)
    return div(heading + items, "ppt-facts")


def editorial_samples():
    bridge = div("".join(div(f"<small>{label}</small><strong>{value}</strong><span>万户</span>",
                             "ppt-bridge__" + part) for part, label, value in [
        ("start", "2025 年末", "1,500"), ("change", "半年净增", "+60"), ("end", "2026 年 6 月末", "1,560")]), "ppt-bridge")
    portion = div(div("<small>金融科技人员占全行员工</small><strong>8.6%</strong>", "ppt-portion__value")
                  + div('<span>占全行员工</span>', "ppt-portion__meter", "--portion:8.6%;")
                  + div("全行员工为总体 · 2024 年口径", "ppt-portion__caption"), "ppt-portion")
    rows = [("最大项 · 近半", "金融科技", "科技建设与智能机具"), ("次大项", "渠道建设", "网点布局、装修与机具"),
            ("中等项", "基础设施", "用房迁址购建、保障性维修、档案库房及现金运营中心"), ("较小项", "专项预算", "西部数据中心等项目")]
    priority = div(div("预算投向", "ppt-priority__heading") + div("".join(
        f"<div><small>{rank}</small><strong>{name}</strong><span>{detail}</span></div>" for rank,name,detail in rows),
        "ppt-priority__rows"), "ppt-priority")
    signals = div(div("风险抵补指标", "ppt-signals__heading") + div(
        "<div><strong>拨备覆盖率</strong><span>较年初明显提升</span></div><div><strong>拨贷比</strong><span>同步上升</span></div>",
        "ppt-signals__items"), "ppt-signals")
    return [
        ("ledger", "客户增长桥", "主次叙事", "沿同一条线读期初、增量和期末。", "客户经营", "对公客户半年净增 60 万户",
         [bridge, facts("对公服务覆盖", [("大型企业", "公司金融与机构服务，重点覆盖制造业、基础设施。"), ("中小微企业", "普惠金融服务小微企业，事业部统筹推进小微与涉农贷款。"), ("国际业务", "依托境内外分支机构及子公司提供跨境服务。")]),
          facts("个人业务另计", [("约 7.8 亿户", "个人客户规模，与对公指标分别统计。"), ("服务内容", "个人信贷、财富管理、养老金融。"), ("高净值客群", "私人银行提供专属服务。")])]),
        ("register", "投资优先序", "并列分析", "以序位组织四类投向，右侧解释总盘子。", "固定资产投资", "百亿级投资预算中，金融科技占近半",
         [priority, note("百亿级", "2025 年新增固定资产投资预算"), facts("从预算到建设", [("区域布局", "重点建设数字化转型示范分行。"), ("项目进展", "西部数据中心两个园区项目已获批复。"), ("数据口径", "股东大会审议材料仅披露量级与序位。")])]),
        ("dossier", "人才构成剖面", "主次叙事", "从人数读到占比，再核对总体口径。", "科技人才", "金融科技人才约 3.6 万人",
         [note("约 3.6 万人", "全行金融科技人员规模"), facts("科技建设的投入方向", [("算力", "千卡规模自主可控 AI 算力云。"), ("存储", "数百 PB 存储容量，支撑多地多中心架构。"), ("模型", "十余个大模型，形成企业级金融大模型体系。")]),
          portion + facts("大模型应用规模", [("覆盖范围", "20 余个业务领域、200 余个应用场景。"), ("累计调用", "超过 10 亿次。")])]),
        ("monitor", "风险观察页", "演进与支撑", "上方对读风险与拨备，下方交代处置动作。", "资产质量", "不良率降至约 1.3%，风险抵补能力增强",
         [note("约 1.3%", "不良贷款率稳降至该区间"), signals, facts("风险处置与经营背景", [("核销资源", "上半年安排数百亿元清理不良贷款，力度为近几年最大。"), ("资产规模", "截至 6 月末，总资产超过 50 万亿元量级。"), ("经营表现", "公司、机构、市场、个人四大条线营收均实现正增长。")])])
    ]


def geometric_samples():
    cutaway = div("".join(div(f"<b>{name}</b><span>{description}</span>", "ppt-cutaway__tier")
                          for name, description in [
                              ("模型应用", "企业级金融大模型进入业务场景，累计调用超 10 亿次。"),
                              ("数据平台", "企业级数据中台与大数据平台提供数据，多地多中心架构支持日内供给。"),
                              ("计算与存储", "千卡规模的自主可控 AI 算力云，配套数百 PB 级存储。"),
                          ]), "ppt-cutaway")
    field = ('<div class="ppt-unitfield" data-percent="8.6">'
             + div("金融科技人员占比", "ppt-unitfield__label")
             + div("以全行员工为总体，每个点代表 1 个百分点。", "ppt-unitfield__legend") + "</div>")
    exchange = ('<div class="ppt-exchange__left" data-symbol="data">数据管理方</div>'
                + div("发布数据集与字段说明", "ppt-exchange__outbound")
                + div("返回质量反馈与字段需求", "ppt-exchange__inbound")
                + '<div class="ppt-exchange__right" data-symbol="code">应用开发方</div>')
    nested = ""
    for domain in ("机房", "楼层", "楼宇"):
        nested = div(f"<b>{domain}</b>" + nested, "ppt-enclosure__ring")
    return [
        ("layer-cutaway", "技术栈拆解", "结构与范围", "按支撑关系拆开技术栈，在每一层旁边直接解释其作用。",
         "金融科技 · 平台架构", "算力与数据共同支撑金融大模型",
         [cutaway, facts("应用覆盖", [("业务范围", "覆盖 20 余个领域，赋能 200 余个场景。")]),
          facts("运行保障", [("业务连续性", "境内外机构配备网络安全官，保障系统连续性。")])]),
        ("share-study", "占比特写", "数据与证据", "用百点图解释一个占比，侧栏给出同一主题的规模和建设情况。",
         "金融科技 · 人员构成", "科技人员约占全行员工的 8.6%",
         [field, facts("统计口径", [("时间", "占比采用 2024 年口径，人数和比例均为约数。")]),
          heading("约 3.6 万人") + prose("全行金融科技人员规模。")
          + facts("科技建设", [("投入", "金融科技投入逐年稳步增长，达到数百亿元量级。"),
                            ("模型", "十余个大模型共同构成企业级金融大模型体系。")])]),
        ("exchange-brief", "双向协作", "流程与职责", "两个角色共用一张主图，交付与反馈各走一条方向明确的线。",
         "数据平台 · 协作示例", "数据发布与质量反馈形成闭环",
         [div(exchange, "ppt-exchange"), facts("发布前", [("管理方", "确认字段定义、版本和使用范围。")]),
          facts("使用中", [("开发方", "验证样例并记录复现问题的数据版本。")]),
          facts("反馈后", [("双方", "复核修订结果，更新发布说明。")])]),
        ("scope-atlas", "范围剖面", "结构与范围", "左侧逐级索引，右侧嵌套轮廓表达包含关系，页底注明范围。",
         "设施管理 · 空间示例", "从楼宇逐级定位到机房",
         [facts("空间索引", [("楼宇", "按楼栋编号归集空间，检索该建筑的楼层。"),
                             ("楼层", "在所选楼宇内定位楼层、功能区与房间。"),
                             ("机房", "在当前房间查询已登记的机柜与设备。")]),
          div(nested, "ppt-enclosure"), facts("登记边界", [("本页范围", "示例描述物理位置的归属，设备使用权限单独管理。")])]),
    ]


def review_samples():
    range_rows = [
        ("工单受理", 4, 10, 7), ("资料核验", 9, 19, 24), ("结果通知", 2, 6, 4),
    ]
    ranges = '<div class="ppt-rangeplot" data-min="0" data-max="30" data-unit="分钟">' + "".join(
        f'<div class="ppt-rangeplot__row" data-low="{low}" data-high="{high}" data-value="{value}">'
        + div(escape(name), "ppt-rangeplot__label") + div("", "ppt-rangeplot__track") + "</div>"
        for name, low, high, value in range_rows
    ) + "</div>"

    dependencies = div(
        div("发布申请", "ppt-dependency-map__start")
        + div("".join(
            div("".join(div(escape(step), "ppt-dependency-map__step") for step in steps),
                "ppt-dependency-map__branch")
            for steps in [("接口联调", "功能验收"), ("迁移演练", "回滚验证"), ("巡检配置", "告警验证")]
        ), "ppt-dependency-map__tracks")
        + div("三路通过后发布", "ppt-dependency-map__gate"),
        "ppt-dependency-map",
    )

    def evidence_items(items):
        return "".join(div(div(escape(fact), "ppt-evidence-map__fact")
                           + div(escape(source), "ppt-evidence-map__source"),
                           "ppt-evidence-map__item") for fact, source in items)

    evidence = div(
        div("金融科技与渠道建设是预算的前两项", "ppt-evidence-map__claim")
        + div(evidence_items([
            ("金融科技为最大项，原文称占近半。", "p04 · 投资预算结构"),
            ("渠道建设为次大项。", "p04 · 投资预算结构"),
        ]), "ppt-evidence-map__support")
        + div(evidence_items([
            ("预算总额只披露为百亿级。", "p04 · 口径"),
            ("各项未给出具体金额和精确比例。", "p04 · 本页图表数据"),
        ]), "ppt-evidence-map__limit"),
        "ppt-evidence-map",
    )

    def transition_cells(values):
        return "".join(div(escape(str(value)), "ppt-transition-grid__cell") for value in values)

    states = ("待认领", "处理中", "已完成")
    transitions = [(8, 16, 6), (1, 14, 15), (0, 2, 38)]
    matrix = div(
        div(transition_cells((*states, "合计")), "ppt-transition-grid__head")
        + "".join(div(div(name, "ppt-transition-grid__state") + transition_cells((*row, sum(row))),
                      "ppt-transition-grid__row") for name, row in zip(states, transitions))
        + div(div("合计", "ppt-transition-grid__state")
              + transition_cells([*(sum(column) for column in zip(*transitions)), sum(map(sum, transitions))]),
              "ppt-transition-grid__totals"),
        "ppt-transition-grid",
    )

    return [
        ("range-review", "区间审阅", "数据与证据", "将参考区间与实际值放到同一把尺上，右侧找异常。",
         "服务耗时 · 演示数据", "资料核验超出参考区间", [
             ranges, heading("需要优先核查") + prose("核验耗时为 24 分钟，较参考上限高 5 分钟。"),
             prose("口径 · 三个项目均以分钟计量。色带是各项目的参考区间。"),
         ]),
        ("dependency-review", "关口与依赖", "流程与职责", "上方交代触发条件，主图读分流合流，下方查例外。",
         "上线控制 · 演示流程", "发布须等待三路验证通过", [
             prose("发布申请通过初审后，同时启动功能、迁移和监控验证。"),
             dependencies,
             heading("合流门槛") + prose("三个分支都要留下验收记录，统一核对后进入发布。"),
             heading("异常处理") + prose("任一分支未通过，暂缓发布，仅对问题分支补测。"),
         ]),
        ("evidence-review", "证据与决策", "数据与证据", "围绕一个问题，把事实、证据边界和下一步放在同一页。",
         "固定资产投资", "预算优先级有依据，金额仍需查证", [
             prose("本页问题 · 已披露的材料能支持哪些投资判断？"),
             label("取材范围") + prose("2025 年新增固定资产投资预算。"),
             evidence,
             label("下一步") + prose("如需比较各项预算金额，查阅原始议案与明细。"),
         ]),
        ("transition-review", "状态变化复盘", "数据与证据", "主区对照对象流向，侧栏解读重点变化，底部固定统计范围。",
         "工单追踪 · 演示数据", "已完成工单从 40 件增至 59 件", [
             matrix, heading("主流向") + prose("待认领或处理中转为已完成，共 21 件。"),
             heading("反向变化") + prose("期初已完成的工单中，有 2 件重新进入处理。"),
             prose("口径 · 追踪同一批 100 件工单，纵向是期初，横向是期末。"),
         ]),
    ]


def samples():
    lane_stages = ("生成草稿", "校验与返修", "包装预览")
    lane_rows = [
        ("模型", "按当前大纲生成 HTML 片段", "根据错误清单修正", "—"),
        ("组装程序", "读取所选版式和内容槽位", "组装整页并触发校验", "注入页面壳与组件样式"),
        ("校验器", "—", "检查结构并反馈错误清单", "—"),
    ]
    lane_status = {"—": " data-empty", "根据错误清单修正": ' data-handoff="1"',
                   "检查结构并反馈错误清单": ' data-handoff="1"'}
    lane_head = div("".join(div(stage, "ppt-swimlanes__stage") for stage in lane_stages),
                    "ppt-swimlanes__head")
    lane_body = "".join(
        div(div(role, "ppt-swimlanes__role") + "".join(
            f'<div class="ppt-swimlanes__action"{lane_status.get(action, "")}>{escape(action)}</div>'
            for action in actions), "ppt-swimlanes__row")
        for role, *actions in lane_rows
    )
    return geometric_samples() + review_samples() + [
        ("process-audit", "流程审阅", "流程与职责", "按阶段对齐不同角色，底部解释返修触发条件。",
         "HTML 生成流程", "从大纲生成 HTML 到可预览页面", [
             heading("阅读方式") + prose("横向看生成、校验和包装的顺序。")
             + prose("纵向看同一阶段各角色的动作，同号对应一次交接。")
             + prose("— 表示该阶段未列出动作。"),
             div(lane_head + lane_body, "ppt-swimlanes"),
             heading("返修与交付") + prose("校验报错时将错误清单回喂模型。通过校验才生成独立预览页。"),
         ]),
    ] + editorial_samples() + [
        ("feature", "头条与双注", "主次叙事", "左侧放主数字，右侧两段分别解释变化和口径。", "客户规模与增长", "对公客户达到 1,560 万户",
         [corporate_clients(),
          metric("半年变化", "60", "万户", "对公客户较 2025 年末净增"),
          panel("业务覆盖", lines(("机构与公司", "公司金融、机构金融、国际业务"), ("普惠与投资", "普惠金融、投行与金融市场")))]),
        ("panorama", "全景加三项支撑", "演进与支撑", "上方读完整路径，下方三栏各放一项支撑。", "金融科技", "数字工行的三步演进",
         [panel("演进路径", timeline(AI, True)), metric("算力", "千卡", "规模", "自主可控 AI 算力云"),
          metric("存储", "数百", "PB", "支撑多地多中心数据架构"), metric("人才", "3.6", "万人", "金融科技人员约 3.6 万人")]),
        ("bands", "三级横带", "演进与支撑", "每一层同时交代角色与职责，适合治理架构。", "组织治理", "从顶层决策到全链路执行",
         [band("决策层", "数字金融委员会", "由行长任主任委员，统筹数字金融与金融科技的顶层规划。"),
          band("管控层", "金融科技部与数据管理部", "分别承担技术架构与科技资源统筹，以及数据治理、数据资产运营和标准建设。"),
          band("执行层", "三中心、一公司、一研究院", "软件开发、业务研发和数据中心共同支撑需求、研发、架构到生产运行。")
          + div("需求、研发、架构形成执行闭环。", "ppt-note")]),
        ("briefing", "指标带简报", "主次叙事", "整页先读关键数字，再读业务覆盖和发展沿革。", "客户经营", "客户基础覆盖对公与个人两端",
         [stats(CUSTOMERS), coverage(), panel("发展沿革", timeline(BANK))]),
        ("quadrants", "四项并列", "并列分析", "四个同级事项逐项展开，信息量尽量接近。", "固定资产投资", "百亿级预算投向四类建设",
         [panel(a, label(b) + prose(c) + div(d,"ppt-note")) for a,b,c,d in [
             ("金融科技","最大项 · 近半","科技建设投资与智能机具设备。","2025 年新增固定资产投资预算"),
             ("渠道建设","次大项","优化网点布局，推进装修改造与配套机具建设。","覆盖分支行渠道"),
             ("基础设施","中等项","用房迁址购建、保障性维修与档案库房等建设。","包括现金运营中心"),
             ("专项预算","较小项","围绕西部数据中心等已审议项目安排专项投入。","两个园区项目已获批")]]),
        ("hub", "中心与两翼", "主次叙事", "中央突出主体，两侧分别说明其基础与应用。", "金融科技", "企业级金融大模型的基础与应用",
         [panel("技术基础", lines(("算力","自主可控千卡规模 AI 算力云。"),("数据","企业级数据中台与大数据平台。"))),
          metric("模型体系", "千亿", "级", "企业级金融大模型", prose("十余个大模型共同构成技术体系。")),
          panel("应用范围", lines(("业务领域","覆盖 20 余个领域。"),("应用场景","赋能 200 余个场景。"),("使用规模","累计调用超 10 亿次。")))]),
        ("evidence", "双论点与数据底栏", "并列分析", "先展开两条主线，底部用一组数据收束。", "科技建设", "算力与数据共同支撑模型应用",
         [panel("算力与算法", lines(("算力云","建设自主可控的千卡规模 AI 算力云。"),("模型体系","构建十余个大模型，推进企业级千亿金融大模型建设。"))),
          panel("数据与运营", lines(("数据平台","企业级数据中台和大数据平台形成统一支撑。"),("运营保障","采用多地多中心架构，数据时效达 T+1 日内供给。"))), stats(AI_STATS)]),
        ("triptych", "三栏支柱", "并列分析", "三个并列支柱各占一栏，适合战略与举措。", "经营战略", "三项支撑共同推动数字化转型",
         [panel(a, label(b) + lines((c,d),(e,f))) for a,b,c,d,e,f in [
             ("区域布局","示范分行","布局方向","围绕国家区域协调发展战略开展布局。","落地方式","建设数字化转型示范分行，以点带面。"),
             ("运营布局","中台与团队","中台建设","建立数据中台运营中心。","生态拓展","组建金融科技生态拓展团队，支撑业务拓展。"),
             ("风险管理","稳健经营","风险理念","坚持理性稳健的风险经营理念。","资源安排","上半年安排数百亿元核销资源清淤不良。")]]),
        ("sixup", "六项业务全览", "并列分析", "两行三列放六项同级业务，适合目录型内容。", "业务覆盖", "六大业务板块协同服务",
         [panel(a, div(escape(b), "ppt-callout") + prose(c)) for a,b,c in [
             ("公司金融","企业客户","聚焦制造业和基础设施，服务约 1,560 万对公客户。"),
             ("个人金融","个人客户","覆盖个人信贷、财富管理与私人银行业务。"),
             ("金融市场","交易与做市","强化投资交易与做市能力，与其他条线协同。"),
             ("普惠与乡村振兴","小微与涉农","事业部统筹推进普惠型小微与涉农贷款。"),
             ("养老与绿色金融","专属服务","养老金融部专司养老，绿色信贷支持低碳转型。"),
             ("跨境与国际化","境内外网络","依托国际业务部、境内外分支机构与子公司。")]]),
        ("focus", "单幅主图", "主次叙事", "给一张完整关系图留足宽度，适合说明层级与分工。", "组织治理", "金融科技治理分为决策、管控与执行三层",
         [governance()]),
        ("compare", "等宽双栏", "并列分析", "两类对象使用相同列宽和阅读层次。", "客户经营", "对公与个人两类客户基础",
         [metric("对公客户","1,560","万户","截至 2026 年 6 月末",lines(("主要客群","大型企业、中小微企业。"),("服务重点","公司、机构、普惠及国际金融等业务。"))),
          metric("个人客户","约 7.8","亿户","个人客户规模",lines(("主要客群","个人及高净值客群。"),("服务重点","个人信贷、财富管理及私人银行。")))]),
        ("sidebar", "左主右辅", "主次叙事", "左侧呈现完整主体，右侧放辅助口径。", "投资结构", "科技与渠道是投资的两大重点",
         [panel("四项投资的相对序位", budget_ranks()),
          metric("预算合计","百亿","级","2025 年新增固定资产投资预算",div("资料给出量级与序位，未列各项具体金额。","ppt-note"))]),
        ("overview", "上总下分", "演进与支撑", "通栏先给总体结构，下方两栏分别解释适用条件。", "DME IQ · 接入方案", "设备直连与网关代理接入同一平台",
         [panel("接入路径", ingress()),
          panel("设备直连",lines(("配置方式","在 DeviceManager 配置设备接入。"),("适用条件","设备较少，且仅有存储设备。"))),
          panel("网关代理",lines(("部署方式","本地部署 DME IQ Client，连接设备后接入云端。"),("适用条件","设备较多，或包含服务器、虚拟化环境。")))])
    ]


def build_component_reuse(css):
    """Use the same catalog fragment in two existing production layouts."""
    catalog = BeautifulSoup((ROOT / "examples/component-catalog.html").read_text(encoding="utf8"),
                           "html.parser")
    destination = ROOT / "out/component-reuse"
    destination.mkdir(parents=True, exist_ok=True)
    scenes = {
        "AZ": ("核心应用与数据平台的维护窗口重叠",
               facts("协调安排", [("重叠时段", "11:00 至 14:30，共 3 小时 30 分。"),
                                  ("发布安排", "在重叠时段内协调需要双方参加的联调。")])),
        "BA": ("业务切换仍需等待依赖接口验收",
               facts("下一步", [("责任方", "接口团队补齐验收记录。"),
                                ("放行条件", "完成关键用例并确认依赖接口结果。")])),
        "BB": ("数据中台提供四类基础能力",
               facts("查询示例", [("定位资产", "在数据目录检索资产与责任人。"),
                                  ("申请使用", "取得相应授权后，通过共享接口获取数据。")])),
        "BC": ("试点后按时办结率达到 84%",
               facts("重点变化", [("办结率", "较试点前提高 22 个百分点。"),
                                  ("退回率", "从 18% 降至 9%。")])),
    }
    preview_css = css + """
body {margin:0;padding:0;background:white}
.slide-container {flex:none}
.content-wrapper {padding:36px 44px;gap:28px}
.slide-header {border-bottom:1px solid #c3c1c4;padding-bottom:14px}
.slide-kicker {color:#921827;font-size:15px}
.main-title {font-size:33px}
[data-slot="main"] {justify-content:flex-start;padding-top:36px}
[data-slot="aside"] {justify-content:flex-start;border-left:1px solid #ccc;padding:48px 0 0 24px}
.row-main :is(.ppt-window-ruler,.ppt-checkline,.ppt-paired-bars) {font-size:20px}
.content-wrapper .main-title {
  font-size:42px;border-left:7px solid #a7192b;padding-left:16px
}
.content-wrapper .slide-kicker {margin-left:23px}
[data-slot="main"]:has(.ppt-hub-spokes) {justify-content:center;padding-top:0;padding-bottom:30px}
.row-main .ppt-hub-spokes {grid-template-rows:repeat(2,minmax(200px,auto))}
[data-layout="focus"] .ppt-hub-spokes__node {padding-inline:26px}
[data-layout="focus"] .ppt-hub-spokes__node:nth-child(2),
[data-layout="focus"] .ppt-hub-spokes__node:nth-child(5) {width:min(100%,303px);justify-self:end}


"""
    for code, (title, aside) in scenes.items():
        sample = catalog.select_one(f"#{code} .sample > *")
        component = str(sample)
        for layout in ("focus", "sidebar"):
            main_content = component
            if code != "BB" and layout == "focus":
                summary = {"AZ":"核心应用与数据平台共同维护的时段为 11:00 至 14:30，共 3 小时 30 分。",
                           "BA":"放行条件为功能验证通过，且依赖接口完成验收。",
                           "BC":"按时办结率提高 22 个百分点，退回率下降 9 个百分点。"}
                main_content += div(summary[code], "hub-example")
            if code == "BB" and layout == "focus":
                main_content += div("<strong>业务取数示例</strong>在目录中定位资产，取得授权后调用共享接口。",
                                    "hub-example")
            slots = f'<div data-slot="main">{main_content}</div>'
            if layout == "sidebar":
                slots += f'<div data-slot="aside">{aside}</div>'
            header = div(div("演示样稿", "slide-kicker") + div(title, "main-title"), "slide-header")
            body = (f'<body><!-- components: {code}=yes --><div id="slideContainer" class="slide-container">'
                    f'<div id="slideContent" class="content-wrapper">{header}'
                    f'<div class="row row-main" data-layout="{layout}">{slots}</div></div></div></body></html>')
            body, _ = compose(body, layout)
            errors = check(body).errors
            if errors:
                raise ValueError(f"{code}/{layout}: {errors}")
            (destination / f"{code.lower()}-{layout}.html").write_text(wrap(body, preview_css), encoding="utf8")


def build():
    DEST.mkdir(parents=True, exist_ok=True)
    entries = []
    recent = {row[0] for row in geometric_samples()}
    region_names = {
        "cutaway":"分层拆解", "foundation":"支撑事实", "application":"应用说明", "share":"占比主图", "profile":"规模背景",
        "exchange":"双向传递", "entry":"发布前", "handling":"使用中", "acceptance":"反馈后", "index":"范围索引", "boundaries":"嵌套范围", "limit":"统计边界",
        "ranges": "区间图", "readout": "异常解读", "trigger": "启动条件", "dependencies": "分流与合流",
        "gate": "合流门槛", "fallback": "例外处理", "question": "待回答问题", "sources": "取材来源",
        "argument": "证据与边界", "decision": "下一步", "migration": "迁移矩阵", "highlights": "重点变化", "method": "反向变化",
        "guide": "阅读指引", "process": "角色泳道图", "checks": "复核说明",
        "movement":"客户增量", "scope":"服务对象", "basis":"统计口径", "finding":"人员规模", "portrait":"人员占比", "ranking":"预算序位", "budget":"预算规模", "reading":"风险读数", "signals":"拨备指标", "response":"处置动作",
        "main": "主图区", "aside": "辅助说明", "left": "左栏", "right": "右栏", "overview": "总览",
        "metrics": "关键指标", "detail": "业务说明", "context": "背景", "top_left": "左上",
        "top_right": "右上", "bottom_left": "左下", "bottom_right": "右下", "feature": "主视觉",
        "evidence": "证据", "impact": "补充说明", "panorama": "整体路径", "first": "第一项",
        "second": "第二项", "third": "第三项", "input": "基础", "subject": "主体", "output": "应用",
        "one": "第一项", "two": "第二项", "three": "第三项", "four": "第四项", "five": "第五项", "six": "第六项",
    }
    standalone_css = "\n".join((ROOT / "assets" / name).read_text(encoding="utf-8-sig")
                               for name in ("base-shell.css", "components-v2.css"))
    build_component_reuse(standalone_css)
    for key, name, group, use, topic, title, contents in samples():
        names = slot_names(LAYOUTS[key][1])
        if len(names) != len(contents):
            raise ValueError(f"{key} 示例的槽位数量不一致")
        slots = "".join(f'<div data-slot="{n}" data-region="{region_names[n]}">{c}</div>' for n, c in zip(names, contents))
        blocks = BeautifulSoup(slots, "html.parser")
        used = sorted(code for code, roots in COMPONENT_MAP.items() if any(blocks.select_one("." + r) for r in roots))
        decl = " ".join(c+"=yes" for c in used) or "none"
        # 统一的页头和画布让候选页可以在同一尺度下比较。
        header = div(div(topic, "slide-kicker") + div(title, "main-title", "font-size:33px;"), "slide-header")
        main = f'<div class="row row-main" data-layout="{key}">{slots}</div>'
        body = f'<body><!-- components: {decl} --><div id="slideContainer" class="slide-container"><div id="slideContent" class="content-wrapper">{header}{main}</div></div></body></html>'
        body, _ = compose(body, key)
        errors = check(body).errors
        if errors:
            raise ValueError(f"{key}: {errors}")
        sheet = (f"<style>{standalone_css}</style>" if key in recent else
                 '<link rel="stylesheet" href="../../assets/base-shell.css">'
                 '<link rel="stylesheet" href="../../assets/components-v2.css">')
        head = ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
                f'<title>{name} · {title}</title>{sheet}'
                '<style>body{margin:0;padding:0;background:white}.slide-container{flex:none}'
                '.content-wrapper{padding:36px 44px;gap:24px}.slide-header{gap:5px}.slide-kicker{font-size:15px}'
                '.wire [data-slot]{position:relative;isolation:isolate}.wire [data-slot]::after{content:attr(data-region);'
                'position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:#f9e4df;'
                'border:2px dashed #bb6355;color:#723329;font:600 24px "Microsoft YaHei",sans-serif}'
                '.wire .row-main>.row:nth-child(even) [data-slot]::after,.wire [data-slot]:nth-child(even)::after'
                '{background:#eeeae3;border-color:#9b8b78;color:#625744}</style></head>')
        # 结构模式仍使用实稿的排版尺寸，内容驱动的指标带保持原高。
        wire_script = ('<script>function showStructure(){document.documentElement.classList.toggle("wire",'
                       'location.hash==="#structure")}showStructure();addEventListener("hashchange",showStructure)</script>')
        (DEST / f"{key}.html").write_text(head.replace("</head>", wire_script + "</head>") + body, encoding="utf8")
        entries.append(dict(key=key, name=name, group=group, use=use, title=title, recent=key in recent))
    if {e["key"] for e in entries} != set(LAYOUTS):
        raise ValueError("版式册需要覆盖所有生产版式")
    template = (ROOT / "tools/layout-gallery.template.html").read_text(encoding="utf8")
    (DEST / "index.html").write_text(template.replace("/*LAYOUTS*/[]", json.dumps(entries, ensure_ascii=False)), encoding="utf8")


if __name__ == "__main__":
    build()

