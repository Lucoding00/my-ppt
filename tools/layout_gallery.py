"""生成覆盖全部正式版式的纯占位、离线单文件展示册：python -m tools.layout_gallery。

主文件：仓库根目录 formal-layouts.html；同步副本：docs/site/formal-layouts.html。
--export-pages 可额外导出逐版式占位页。
不调用模型、不添加正式版式或组件、不需要候选评审的可选依赖。
"""
from html import escape
from pathlib import Path
import argparse
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bs4 import BeautifulSoup
from myppt.layouts import LAYOUTS, compose, slot_names
from tools.validate import COMPONENT_MAP, check
from tools.wrap_page import wrap
from tools.formal_layout_samples import SAMPLES as APPROVED_SAMPLES
from tools.candidates.layout_fixtures import fixture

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
               + div('1,560<span>万户</span>', "gallery-client-total")
               + prose("大型企业与中小微企业")
               + div("2025 年末  1,500 万户", "gallery-client-baseline"), "gallery-client-hero")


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


def budget_ranks():
    # Qualitative source material must not be turned into invented bar lengths.
    return lines(("金融科技 · 最大项", "科技建设与智能机具，原文仅给出近半量级。"),
                 ("渠道建设 · 次大项", "网点布局、装修改造与配套机具。"),
                 ("基础设施 · 中等项", "用房迁建、维修与档案库房等。"),
                 ("专项预算 · 较小项", "已审议的专项建设项目。"))


def note(title, text):
    return div(f"<strong>{escape(title)}</strong><p>{escape(text)}</p>", "editorial-note")


def facts(title, rows):
    heading = div(escape(title), "ppt-facts__heading")
    items = "".join(div(f"<b>{escape(key)}</b><span>{escape(value)}</span>", "ppt-facts__row")
                    for key, value in rows)
    return div(heading + items, "ppt-facts")


def geometric_samples():
    cutaway = div("".join(div(f"<b>{name}</b><span>{description}</span>", "ppt-cutaway__tier")
                          for name, description in [
                              ("模型应用", "企业级金融大模型进入业务场景，累计调用超 10 亿次。"),
                              ("数据平台", "企业级数据中台与大数据平台提供数据，多地多中心架构支持日内供给。"),
                              ("计算与存储", "千卡规模的自主可控 AI 算力云，配套数百 PB 级存储。"),
                          ]), "ppt-cutaway")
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

    return [
        ("dependency-review", "关口与依赖", "流程与职责", "上方交代触发条件，主图读分流合流，下方查例外。",
         "上线控制 · 演示流程", "发布须等待三路验证通过", [
             prose("发布申请通过初审后，同时启动功能、迁移和监控验证。"),
             dependencies,
             heading("合流门槛") + prose("三个分支都要留下验收记录，统一核对后进入发布。"),
             heading("异常处理") + prose("任一分支未通过，暂缓发布，仅对问题分支补测。"),
         ]),
    ]


def samples():
    return geometric_samples() + review_samples() + [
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
         [stats(CUSTOMERS), facts("客户分层", [("对公","大型企业、中小微企业"),("个人","个人及高净值客群")]), panel("发展沿革", timeline(BANK))]),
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
         [panel("接入路径", lines(("直连", "设备直接接入平台"), ("代理", "设备经本地客户端接入平台"))),
          panel("设备直连",lines(("配置方式","在 DeviceManager 配置设备接入。"),("适用条件","设备较少，且仅有存储设备。"))),
          panel("网关代理",lines(("部署方式","本地部署 DME IQ Client，连接设备后接入云端。"),("适用条件","设备较多，或包含服务器、虚拟化环境。")))])
    ]


def approved_samples():
    """已确认版式复用正式组件和图元，示例数据仅用于预览。"""
    return [(item['key'], item['name'], item['family'], item['use'], item['topic'], item['title'],
             [fixture(item['refs'][name]) for name in slot_names(LAYOUTS[item['key']][1])])
            for item in APPROVED_SAMPLES]


def build_component_reuse(css):
    """Use the same catalog fragment in two existing production layouts."""
    catalog = BeautifulSoup((ROOT / "examples/component-catalog.html").read_text(encoding="utf8"),
                           "html.parser")
    destination = ROOT / "out/component-reuse"
    destination.mkdir(parents=True, exist_ok=True)
    scenes = {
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
            if code == "BC" and layout == "focus":
                main_content += div("按时办结率提高 22 个百分点，退回率下降 9 个百分点。", "hub-example")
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


# All eight recently registered skeletons have explicit, content-bearing examples.
# They remain ordinary layouts: no new mandatory component bindings are introduced.
NEW_SKELETONS = {
    'split-contrast', 'timeline-rail', 'data-table', 'axis-matrix',
    'radial-fan', 'bleed-editorial', 'five-step', 'long-list',
}
GROUPS = {
    '主次叙事': 'focus sidebar overview briefing feature hub guide-right-visual center-four-supports bleed-editorial',
    '并列对照': 'compare triptych quadrants sixup alternating-comparison split-contrast axis-matrix',
    '层次关系': 'layer-cutaway scope-atlas bands radial-fan',
    '流程演进': 'exchange-brief dependency-review panorama timeline-rail five-step two-main-three main-three-rail',
    '结论证据': 'evidence answer-visual-action proofs-then-map feature-notes-action map-side-two-proofs two-proofs-one-map answer-three-action main-weighted-supports',
    '密集信息': 'data-table long-list',
}


def skeleton_samples():
    def short_panel(title, rows):
        return div(heading(title) + facts('', rows), 'layout-panel',
                   COLUMN + 'padding:18px 22px;gap:12px;')

    stages = [('定义问题', '明确讨论对象、目标和范围。'),
              ('整理材料', '收集来源，区分事实与假设。'),
              ('建立方案', '给出备选路径与适用条件。'),
              ('开展验证', '按事先约定的标准检查。'),
              ('复核结果', '核对差异，记录边界与例外。'),
              ('推进下一步', '落实责任，并约定反馈时点。')]
    axis = div(''.join(div(f'<span class="ppt-numlist__no">{i:02d}</span><div class="ppt-numlist__body"><div class="ppt-numlist__name">阶段</div></div>', 'ppt-numlist__item gallery-time-mark')
                       for i in range(1, 7)), 'ppt-numlist gallery-time-axis', COLUMN)
    time_rows = [div(f'<b>{escape(t)}</b><span>{escape(d)}</span>',
                     'gallery-time-row ppt-callout', GROW) for t, d in stages]
    table_head = div(''.join(div(escape(t), 'text-sm', 'flex:1;min-height:0;min-width:0;font-weight:700;')
                            for t in ['工作事项', '当前状态', '责任角色', '下一步']),
                     'row', 'gap:18px;align-items:center;padding:0 18px;')
    table = ('<div class="chart-box" style="flex:1;min-height:0;">'
             '<div class="chart-dom" id="formalDataTable" role="img" aria-label="ECharts 状态表，全部为演示文字">'
             '<div class="text-sm">ECharts 状态表 · 演示文字</div></div>'
             '<div class="text-xs">数据来源：版式演示用虚构事项，不对应实际业务。</div></div>')
    matrix = ('<div class="chart-box" style="flex:1;min-height:0;">'
              '<div class="chart-dom" id="formalAxisMatrix" role="img" aria-label="ECharts 定性矩阵，无项目评分">'
              '<div class="text-sm">ECharts 定性矩阵 · 无项目评分</div></div>'
              '<div class="text-xs">数据来源：布局示意；分区不代表实际对象的分数。</div></div>')
    spokes = [('用户', '需求与使用场景'), ('流程', '关键环节与交接'), ('组织', '职责与协作关系'),
              ('数据', '来源与使用口径'), ('共同目标', '协同交付'), ('技术', '平台与运行支撑'),
              ('资源', '投入与保障条件'), ('风险', '边界与复核机制'), ('反馈', '观察与改进动作')]
    radial = [div(f'<b>{escape(a)}</b><span>{escape(b)}</span>',
                  'gallery-radial-core ppt-callout' if i == 4 else 'gallery-radial-node ppt-callout', COLUMN)
              for i, (a, b) in enumerate(spokes)]
    five = [div(div(f'{i:02d}', 'metric-num', 'font-size:58px;') + heading(t)
                + prose(d) + div('阶段产出 · 示意', 'ppt-note'),
                'layout-panel', COLUMN + 'padding:22px 18px;gap:20px;')
            for i, (t, d) in enumerate([('定义', '明确对象与目标。'), ('采集', '整理材料与口径。'),
                                       ('分析', '建立解释与方案。'), ('复核', '检验条件与边界。'),
                                       ('行动', '落实责任与反馈。')], 1)]
    return [
        ('split-contrast', '通高对切', '并列对照', '两个方案各自给出立场与依据；左右对置，上下展开。',
         '方案比较 · 示意内容', '两种推进路径，各有适用条件',
         [short_panel('路径 A · 集中推进', [('适用情形', '范围清晰，协作关系稳定。'), ('关注重点', '统一规则与交付节奏。')]),
          short_panel('路径 A · 判断依据', [('前提', '必要资源可以同步到位。'), ('边界', '关键例外需单独处理。')]),
          short_panel('路径 B · 分步验证', [('适用情形', '存在不确定性，需先试点。'), ('关注重点', '反馈质量与调整空间。')]),
          short_panel('路径 B · 判断依据', [('前提', '可以界定试点与扩展范围。'), ('边界', '阶段交接需要留痕。')])]),
        ('timeline-rail', '纵向时间轴', '流程演进', '左侧阶段索引，右侧六段内容逐行对应。',
         '推进路线 · 示意内容', '从明确问题到落实下一步', [axis] + time_rows),
        ('data-table', '数据表', '密集信息', '说明、表头、数据区与脚注分开；表体使用 ECharts，不新增表格组件。',
         '信息核对 · 示意内容', '事项、状态与责任逐行核对',
         [div('先对齐口径，再按同一组字段逐项阅读。', 'ppt-callout'), table_head, table,
          div('使用提示：本页为定性状态表；真实指标需补充来源、单位与统计时点。', 'ppt-note')]),
        ('axis-matrix', '带轴矩阵', '并列对照', '独立的纵轴、ECharts 绘图区、图例与横轴区域。',
         '取舍判断 · 示意内容', '先明确判断维度，再看分区含义',
         [div('影响程度 · 定性', 'gallery-axis-label', GROW), matrix,
          facts('阅读方法', [('纵向', '观察影响程度。'), ('横向', '观察投入条件。'), ('边界', '未放置实际对象或评分。')]),
          div('', 'text-xs'), div('资源投入：低 → 高（示意维度，不表示数值刻度）', 'text-sm', 'text-align:center;')]),
        ('radial-fan', '中心放射', '层次关系', '中心主体与八个外围方向；按正式九宫分区展示。',
         '协同关系 · 示意内容', '围绕一个共同目标组织支撑', radial),
        ('bleed-editorial', '杂志式主图', '主次叙事', '上部主视觉与题注；下部两段正文和元信息。',
         '观点呈现 · 示意内容', '先用主视觉建立整体印象',
         [div('<span>FIELD NOTES / 01</span><b><span>先看全貌</span><span>再读细节</span></b><small>一幅主图，承接一个清晰主张。</small>',
              'gallery-editorial-visual', COLUMN),
          facts('主图题注', [('对象', '交代画面与主张的关系。'), ('范围', '说明覆盖与未覆盖的内容。')]),
          facts('正文一 · 解释', [('重点', '解释主体关系及其依据。')]),
          facts('正文二 · 边界', [('限制', '标记前提、例外与待验证项。')]),
          facts('元信息', [('类型', '结构示意'), ('用途', '观点 / 章节'), ('来源', '使用时填写')])]),
        ('five-step', '五段流程', '流程演进', '五个等宽阶段，每段写步骤与对应产出。',
         '交付流程 · 示意内容', '五个阶段串起完整交付过程', five),
        ('long-list', '长清单', '密集信息', '标题、清单 A / B、底部结论；按当前正式定义，两段清单上下排列。',
         '复核清单 · 示意内容', '把检查事项与后续动作分开读',
         [div('先核对材料，再落实动作；两组事项按同一阅读顺序组织。', 'ppt-callout'),
          facts('清单 A · 材料检查', [('来源', '检查材料能否追溯。'), ('口径', '统一对象与观察时点。'),
                                     ('关系', '区分事实、假设与推断。'), ('边界', '记录未覆盖的情况。')]),
          facts('清单 B · 行动落实', [('动作', '明确需要推进的事项。'), ('责任', '落实协作接口与负责人。'),
                                     ('时点', '约定反馈与复核时间。'), ('结果', '保留处理记录与改进建议。')]),
          div('收束：每项检查都有依据，每项行动都有责任与反馈。', 'ppt-callout')]),
    ]


PREVIEW_CSS = r'''
body{margin:0;padding:0;background:#FFFFFF;font-family:"Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif}
.slide-container{flex:none;border:0}
.content-wrapper{padding:30px 44px 22px;gap:18px}
.slide-header{gap:7px;border-bottom:1px solid #C2C2C2;padding-bottom:15px}
.slide-kicker{font-size:12px;color:#C00000;letter-spacing:.12em}
.main-title{font-size:29px!important;line-height:1.32}
[data-preview-role="demo-note"]{font-size:12px;color:#666666;letter-spacing:.02em;flex:0 0 auto}
[data-preview-role="client-hero"]{display:flex;flex:1 1 auto;min-height:0;min-width:0;flex-direction:column;gap:22px;justify-content:space-evenly;padding:36px 30px;background:#FFF5F3}
[data-preview-role="client-total"]{font-size:96px;color:#C00000;line-height:1;font-weight:700;letter-spacing:-.04em}
[data-preview-role="client-total"] span{font-size:25px;letter-spacing:0;margin-left:10px}
[data-preview-role="client-baseline"]{font-size:20px;color:#666666;border-top:1px solid #C2C2C2;padding-top:20px}
[data-preview-role="time-axis"]{gap:12px;border-left:3px solid #C00000;padding-left:18px}
[data-preview-role="time-mark"]{display:flex;flex:1 1 auto;min-height:0;align-items:center;gap:14px}
[data-preview-role="time-mark"] b{color:#C00000;font-size:30px;line-height:1}
[data-preview-role="time-mark"] span{color:#666666;font-size:14px}
[data-preview-role="time-row"]{display:flex;align-items:center;gap:28px;padding:10px 24px;background:#FBFBFB;border-left:2px solid #C2C2C2}
[data-preview-role="time-row"] b{font-size:21px;flex:0 0 126px}
[data-preview-role="time-row"] span{font-size:17px;color:#666666}
[data-preview-role="axis-label"]{display:flex;align-items:center;writing-mode:vertical-rl;letter-spacing:.18em;font-size:18px;justify-content:space-around}
[data-preview-role="radial-node"],[data-preview-role="radial-core"]{padding:16px 22px;justify-content:space-evenly;gap:12px;background:#FBFBFB;border-top:2px solid #C2C2C2}
[data-preview-role="radial-node"] b,[data-preview-role="radial-core"] b{font-size:22px}
[data-preview-role="radial-node"] span,[data-preview-role="radial-core"] span{font-size:16px;color:#666666}
[data-preview-role="radial-core"]{background:#C00000;color:#FFFFFF;border-color:#C00000;text-align:center}
[data-preview-role="radial-core"] span{color:#FFFFFF}
[data-preview-role="editorial-visual"]{padding:28px 34px;background:#1D1D1A;color:#FFFFFF;justify-content:space-between;border-left:9px solid #C00000}
[data-preview-role="editorial-visual"]>span{font-size:13px;letter-spacing:.16em;color:#FFFFFF}
[data-preview-role="editorial-visual"]>b{font-size:43px;line-height:1.2;letter-spacing:.02em}
[data-preview-role="editorial-visual"]>small{font-size:16px;color:#FFFFFF}
[data-layout="long-list"] .ppt-facts{gap:5px;flex:1 1 auto;min-height:0}
[data-layout="long-list"] .ppt-facts__row{padding:0;font-size:15px;line-height:1.42}
[data-layout="long-list"] .ppt-facts__row>b,[data-layout="long-list"] .ppt-facts__row>span{padding:4px 10px}
[data-layout="long-list"] .ppt-facts__heading{font-size:17px;line-height:1.4;padding:3px 10px 6px}
[data-layout="data-table"] [data-slot="caption"] .ppt-callout{padding:7px 14px;font-size:14px;line-height:1.5}
[data-preview-role="editorial-visual"]>b>span{display:block}
.wire [data-slot]{position:relative;isolation:isolate}
.wire [data-slot]>*{visibility:hidden}
.wire [data-slot]::after{content:attr(data-region) "\A" attr(data-slot);white-space:pre-line;position:absolute;inset:0;
display:flex;align-items:center;justify-content:center;text-align:center;background:#FFF5F3;
border:1.5px dashed #C00000;color:#C00000;font:600 21px/1.65 "Microsoft YaHei","Noto Sans CJK SC",sans-serif}
.wire .row-main>.row:nth-child(even) [data-slot]::after,.wire [data-slot]:nth-child(even)::after{background:#F2F2F2;border-color:#666666;color:#333333}
.wire :is([data-slot="answer"],[data-slot="action"],[data-slot="pre1"],[data-slot="pre2"],[data-slot="post1"],[data-slot="post2"],[data-slot="post3"],[data-slot="title"],[data-slot="foot"],[data-slot="thead"],[data-slot="tfoot"],[data-slot="xaxis"],[data-slot="pad"])::after,
.wire [data-layout="data-table"] [data-slot="caption"]::after{font-size:14px;line-height:1.25}
'''

CHART_JS = r'''
(function(){
function start(){
 if(!window.echarts)return;
 document.querySelectorAll('.chart-dom').forEach(function(el){
  el.innerHTML='';var chart=echarts.init(el,null,{renderer:'canvas'});window.charts=window.charts||[];window.charts.push(chart);
  function text(x,y,value,size,color){return {type:'text',silent:true,style:{x:x,y:y,text:value,fill:color||'#1D1D1A',fontSize:size||17,fontFamily:'Microsoft YaHei, Noto Sans CJK SC, sans-serif',textVerticalAlign:'middle'}}}
  function rect(x,y,w,h,fill){return {type:'rect',silent:true,shape:{x:x,y:y,width:w,height:h},style:{fill:fill,stroke:'#C2C2C2',lineWidth:1}}}
  function draw(){
   var w=chart.getWidth(),h=chart.getHeight(),g=[];
   if(el.id==='formalDataTable'){
    var rows=[['对象与范围','已明确','项目负责人','复核边界'],['材料与口径','待核对','资料维护人','补齐出处'],['方案与依据','验证中','方案负责人','记录结果'],['动作与责任','待落实','协作接口人','约定时点'],['反馈与改进','持续跟进','复核负责人','更新记录']];
    rows.forEach(function(row,r){var y=r*h/5;g.push(rect(0,y,w,h/5,r%2?'#FBFBFB':'#FFFFFF'));row.forEach(function(t,c){g.push(text(18+c*w/4,y+h/10,t,18,c===1?'#C00000':'#1D1D1A'))})});
   }else{
    var gap=12,hw=(w-gap)/2,hh=(h-gap)/2;
    [['高影响 · 低投入','优先验证'],['高影响 · 高投入','分步论证'],['低影响 · 低投入','按需推进'],['低影响 · 高投入','审慎评估']].forEach(function(row,i){var x=(i%2)*(hw+gap),y=Math.floor(i/2)*(hh+gap);g.push(rect(x,y,hw,hh,i===0?'#FFF5F3':'#FBFBFB'));g.push(text(x+22,y+hh*.35,row[0],16,'#666666'));g.push(text(x+22,y+hh*.62,row[1],25,i===0?'#C00000':'#1D1D1A'))});
   }
   chart.setOption({animation:false,graphic:g},true);el.dataset.rendered='true';
  }
  draw();if(window.ResizeObserver)new ResizeObserver(function(){chart.resize();draw()}).observe(el);
 });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
'''


def build(*, export_pages=True):
    """Build one self-contained document; optional legacy exports support existing callers."""
    from myppt.layouts import APPROVED_LAYOUT_IDS, MAIN_COMPONENTS
    if export_pages:
        DEST.mkdir(parents=True, exist_ok=True)
    original = {key: (name, group, use, topic, title, contents)
                for key, name, group, use, topic, title, contents in samples() + approved_samples() + skeleton_samples()}
    if set(original) != set(LAYOUTS):
        raise ValueError('正式版式样例与注册表不一致：' + repr(set(original) ^ set(LAYOUTS)))
    aliases = {key: alias for alias, key in APPROVED_LAYOUT_IDS.items()}
    region_names = {
        'cutaway':'分层拆解','foundation':'支撑事实','application':'应用说明',
        'exchange':'双向传递','entry':'输入要求','handling':'处理中','acceptance':'验收反馈',
        'index':'范围索引','boundaries':'包含关系','limit':'使用边界',
        'trigger':'启动条件','dependencies':'并行依赖','gate':'合流门槛','fallback':'异常处理',
        'main':'主图区','aside':'侧栏说明','left':'左侧内容','right':'右侧内容','overview':'总览',
        'metrics':'关键指标','detail':'业务说明','context':'背景 / 沿革','feature':'主视觉',
        'evidence':'证据','impact':'补充解释','panorama':'整体路径','input':'输入 / 基础','subject':'主体','output':'输出 / 应用',
        'first':'第一项','second':'第二项','third':'第三项','one':'第一项','two':'第二项','three':'第三项','four':'第四项','five':'第五项','six':'第六项',
        'top_left':'左上事项','top_right':'右上事项','bottom_left':'左下事项','bottom_right':'右下事项',
        'left_stance':'左侧立场','left_basis':'左侧依据','right_stance':'右侧立场','right_basis':'右侧依据',
        'axis':'阶段索引','caption':'说明 / 题注','thead':'表头','tbody':'ECharts 表体','tfoot':'脚注 / 口径',
        'yaxis':'纵轴标签','plot':'ECharts 绘图区','legend':'图例 / 方法','pad':'留空对齐','xaxis':'横轴标签',
        'nw':'左上支撑','n':'上方支撑','ne':'右上支撑','w':'左侧支撑','core':'中心主体','e':'右侧支撑','sw':'左下支撑','s':'下方支撑','se':'右下支撑',
        'visual':'主视觉','col1':'正文一','col2':'正文二','meta':'元信息','title':'标题 / 导读','list_a':'清单 A','list_b':'清单 B','foot':'结论 / 提示',
        **{f'step{i}':f'第 {i} 阶段' for i in range(1,7)}, **{f's{i}':f'第 {i} 步' for i in range(1,6)},
    }
    approved_regions = {item['key']: item['regions'] for item in APPROVED_SAMPLES}
    css = '\n'.join((ROOT/'assets'/name).read_text(encoding='utf-8-sig')
                    for name in ('base-shell.css','components-v2.css')) + '\n' + PREVIEW_CSS
    vendor = (ROOT/'assets/vendor/echarts.min.js').read_text(encoding='utf-8')
    entries = []
    for serial, key in enumerate(LAYOUTS, 1):
        name, _, use, topic, title, contents = original[key]
        names = slot_names(LAYOUTS[key][1])
        if len(names) != len(contents):raise ValueError(f'{key}: 槽位数量不一致')
        labels = {**region_names, **approved_regions.get(key,{})}
        slots=''.join(f'<div data-slot="{n}" data-region="{escape(labels.get(n,n))}">{c}</div>' for n,c in zip(names,contents))
        soup=BeautifulSoup(slots,'html.parser')
        for el in soup.select('[class]'):
            styles=[c for c in el.get('class',[]) if c.startswith('gallery-')]
            if styles:
                el['data-preview-role']=styles[0].removeprefix('gallery-')
                el['class']=[c for c in el.get('class',[]) if not c.startswith('gallery-')]
        slots=str(soup)
        used=sorted(code for code,roots in COMPONENT_MAP.items() if any(soup.select_one('.'+r) for r in roots))
        decl=' '.join(c+'=yes' for c in used) or 'none'
        header=div(div(escape(topic),'slide-kicker')+div(escape(title),'main-title'),'slide-header')
        has_chart=bool(soup.select('.chart-dom'))
        body=(f'<body><!-- components: {decl} --><div id="slideContainer" class="slide-container">'
              f'<div id="slideContent" class="content-wrapper">{header}<div class="row row-main" data-layout="{key}">{slots}</div>'
              '<div class="text-xs" data-preview-role="demo-note">版式内容示例 · 非正式业务结论；请以真实素材替换并重新校验。</div>'
              + ('<script>'+CHART_JS+'</script>' if has_chart else '')+'</div></div></body></html>')
        body,_=compose(body,key)
        report=check(body)
        if report.errors:raise ValueError(f'{key}: {report.errors}')
        group=next(group for group,keys in GROUPS.items() if key in keys.split())
        entries.append(dict(key=key,name=name,group=group,use=use,title=title,topic=topic,
            serial=serial,recent=key in NEW_SKELETONS,newSkeleton=key in NEW_SKELETONS,alias=aliases.get(key,''),
            body=body,hasChart=has_chart,components=used,
            slots=[dict(key=n,label=labels.get(n,n)) for n in names],
            binding=MAIN_COMPONENTS[key][2] if key in MAIN_COMPONENTS else '',
            special='指标带使用 ppt-numwall--strip' if key=='briefing' else '',
            warnings=report.warns))
        script=('<script>'+vendor.replace('</script','<\\/script')+'</script>') if has_chart else ''
        wire_script='<script>document.documentElement.classList.toggle("wire",location.hash==="#structure");addEventListener("hashchange",()=>document.documentElement.classList.toggle("wire",location.hash==="#structure"));</script>'
        page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+escape(name)+'</title><style>'+css+'</style>'+script+wire_script+'</head>'+body
        if export_pages:
            (DEST/f'{key}.html').write_bytes(page.encode('utf-8'))
    template=(ROOT/'tools/layout-gallery.template.html').read_text(encoding='utf-8')
    resources={'css':css,'vendor':vendor,'charts':CHART_JS,'count':len(entries),'signatureCount':len(MAIN_COMPONENTS)}
    encode=lambda data:json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    assert template.count('/*LAYOUTS*/[]')==1 and template.count('/*RESOURCES*/{}')==1
    html=template.replace('/*LAYOUTS*/[]',encode(entries)).replace('/*RESOURCES*/{}',encode(resources))
    if export_pages:
        (DEST/'index.html').write_bytes(html.encode('utf-8'))
    print(f'正式版式 {len(entries)}/{len(LAYOUTS)}；单文件 HTML {len(html.encode("utf-8")):,} bytes')
    return html


# The public gallery is intentionally an empty structural preview. The earlier
# build() is retained for existing content-sample regression callers only.
PLACEHOLDER_DEST = ROOT / 'out' / 'layout-placeholders'
PLACEHOLDER_META = {'layer-cutaway': {'name': '上主图 · 下双栏',
                   'regions': {'cutaway': '主图区', 'foundation': '支撑事实', 'application': '应用说明'}},
 'exchange-brief': {'name': '上主图 · 下三栏',
                    'regions': {'exchange': '主图区', 'entry': '输入要求', 'handling': '处理中', 'acceptance': '验收反馈'}},
 'scope-atlas': {'name': '左索引 · 右主图', 'regions': {'index': '范围索引', 'boundaries': '主图区', 'limit': '使用边界'}},
 'dependency-review': {'name': '条件 · 主图 · 双说明',
                       'regions': {'trigger': '启动条件',
                                   'dependencies': '主图区',
                                   'gate': '合流门槛',
                                   'fallback': '异常处理'}},
 'focus': {'name': '单区通栏', 'regions': {'main': '主图区'}},
 'compare': {'name': '等宽双栏', 'regions': {'left': '左侧内容', 'right': '右侧内容'}},
 'sidebar': {'name': '左主右辅', 'regions': {'main': '主图区', 'aside': '侧栏说明'}},
 'overview': {'name': '上总下分', 'regions': {'overview': '总览', 'left': '左侧内容', 'right': '右侧内容'}},
 'briefing': {'name': '指标带 · 宽窄双栏', 'regions': {'metrics': '关键指标', 'detail': '业务说明', 'context': '背景 / 沿革'}},
 'triptych': {'name': '等宽三栏', 'regions': {'first': '第一项', 'second': '第二项', 'third': '第三项'}},
 'quadrants': {'name': '四项并列分区',
               'regions': {'top_left': '左上事项',
                           'top_right': '右上事项',
                           'bottom_left': '左下事项',
                           'bottom_right': '右下事项'}},
 'feature': {'name': '左侧通高 · 右侧双区', 'regions': {'feature': '主视觉', 'evidence': '证据', 'impact': '补充解释'}},
 'panorama': {'name': '上通栏 · 下三栏',
              'regions': {'panorama': '整体路径', 'first': '第一项', 'second': '第二项', 'third': '第三项'}},
 'evidence': {'name': '双栏 · 底部通栏', 'regions': {'left': '左侧内容', 'right': '右侧内容', 'evidence': '证据'}},
 'hub': {'name': '中间主区 · 两侧辅助', 'regions': {'input': '输入 / 基础', 'subject': '主体', 'output': '输出 / 应用'}},
 'bands': {'name': '三条横带', 'regions': {'first': '第一项', 'second': '第二项', 'third': '第三项'}},
 'sixup': {'name': '两行三列',
           'regions': {'one': '第一项',
                       'two': '第二项',
                       'three': '第三项',
                       'four': '第四项',
                       'five': '第五项',
                       'six': '第六项'}},
 'answer-visual-action': {'name': '结论、主图与行动',
                          'regions': {'answer': '结论', 'main': '主图', 'basis': '依据 / 边界', 'action': '后续行动'}},
 'guide-right-visual': {'name': '左侧引导、右侧主图',
                        'regions': {'context': '背景', 'criteria': '前提 / 边界', 'main': '主图'}},
 'proofs-then-map': {'name': '三条依据、底部主图',
                     'regions': {'proof1': '依据一', 'proof2': '依据二', 'proof3': '依据三', 'main': '汇总主图'}},
 'alternating-comparison': {'name': '交错主次双行',
                            'regions': {'main1': '第一组主项',
                                        'note1': '第一组说明',
                                        'note2': '第二组说明',
                                        'main2': '第二组主项'}},
 'feature-notes-action': {'name': '主图、双注与行动',
                          'regions': {'main': '主图', 'detail': '解释', 'risk': '边界 / 风险', 'action': '后续行动'}},
 'center-four-supports': {'name': '中轴主图、四角支撑',
                          'regions': {'left1': '左上支撑',
                                      'left2': '左下支撑',
                                      'main': '中央主体',
                                      'right1': '右上支撑',
                                      'right2': '右下支撑'}},
 'map-side-two-proofs': {'name': '主图侧注、下方双依据',
                         'regions': {'main': '主图', 'aside': '侧注', 'proof1': '依据一', 'proof2': '依据二'}},
 'two-proofs-one-map': {'name': '双证据、下方主图', 'regions': {'proof1': '证据一', 'proof2': '证据二', 'main': '综合主图'}},
 'answer-three-action': {'name': '结论、三项展开与行动',
                         'regions': {'answer': '结论',
                                     'first': '第一项',
                                     'second': '第二项',
                                     'third': '第三项',
                                     'action': '行动'}},
 'main-weighted-supports': {'name': '主图、非等宽三项支撑',
                            'regions': {'main': '整体主图', 'first': '左支撑', 'middle': '重点支撑', 'third': '右支撑'}},
 'two-main-three': {'name': '双提示、主图、三项收束',
                    'regions': {'pre1': '前提一',
                                'pre2': '前提二',
                                'main': '主体',
                                'post1': '后续一',
                                'post2': '后续二',
                                'post3': '后续三'}},
 'main-three-rail': {'name': '主图与三级侧栏',
                     'regions': {'main': '主图', 'background': '背景', 'boundary': '边界', 'next': '下一步'}},
 'split-contrast': {'name': '通高对切',
                    'regions': {'left_stance': '左侧立场',
                                'left_basis': '左侧依据',
                                'right_stance': '右侧立场',
                                'right_basis': '右侧依据'}},
 'timeline-rail': {'name': '纵向时间轴',
                   'regions': {'axis': '阶段索引',
                               'step1': '第 1 阶段',
                               'step2': '第 2 阶段',
                               'step3': '第 3 阶段',
                               'step4': '第 4 阶段',
                               'step5': '第 5 阶段',
                               'step6': '第 6 阶段'}},
 'data-table': {'name': '数据表',
                'regions': {'caption': '说明 / 题注', 'thead': '表头', 'tbody': '表体', 'tfoot': '脚注 / 口径'}},
 'axis-matrix': {'name': '带轴矩阵',
                 'regions': {'yaxis': '纵轴标签',
                             'plot': '绘图区',
                             'legend': '图例 / 方法',
                             'pad': '留空对齐',
                             'xaxis': '横轴标签'}},
 'radial-fan': {'name': '中心放射',
                'regions': {'nw': '左上支撑',
                            'n': '上方支撑',
                            'ne': '右上支撑',
                            'w': '左侧支撑',
                            'core': '中心主体',
                            'e': '右侧支撑',
                            'sw': '左下支撑',
                            's': '下方支撑',
                            'se': '右下支撑'}},
 'bleed-editorial': {'name': '杂志式主图',
                     'regions': {'visual': '主视觉',
                                 'caption': '说明 / 题注',
                                 'col1': '正文一',
                                 'col2': '正文二',
                                 'meta': '元信息'}},
 'five-step': {'name': '五段流程',
               'regions': {'s1': '第 1 步', 's2': '第 2 步', 's3': '第 3 步', 's4': '第 4 步', 's5': '第 5 步'}},
 'long-list': {'name': '长清单',
               'regions': {'title': '标题 / 导读', 'list_a': '清单 A', 'list_b': '清单 B', 'foot': '结论 / 提示'}}}

PLACEHOLDER_CSS = r'''
*{box-sizing:border-box;margin:0;padding:0}
body{margin:0;background:#FFFFFF;color:#535B50;font-family:"Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif}
.ph-canvas{width:1280px;height:720px;background:#FFFFFF}
.ph-page{width:100%;height:100%;padding:30px 44px 22px;display:flex;flex-direction:column;gap:14px}
.ph-header{display:flex;flex-direction:column;gap:6px;flex:0 0 auto;padding-bottom:9px;border-bottom:1px solid #DADDD4}
.ph-title{font-size:28px;line-height:36px;font-weight:600;letter-spacing:.04em;color:#92988D}
.ph-subtitle{font-size:14px;line-height:20px;color:#A1A69A}
.ph-main{display:flex;flex-direction:column;flex:1 1 auto;min-height:0;min-width:0;gap:14px}
.ph-row{display:flex;align-items:stretch;min-height:0;min-width:0;gap:14px}
.ph-col{display:flex;flex-direction:column;min-height:0;min-width:0;gap:12px}
.ph-slot{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;padding:0 10px;min-height:0;min-width:0;background:#F7F8F5;border:1.5px dashed #B8BEB0;border-radius:2px;text-align:center}
.ph-slot[data-primary="true"]{background:#FCF3F1;border-color:#C07872}
.ph-slot-label{display:block;max-width:100%;font-size:22px;line-height:1.25;font-weight:500;overflow-wrap:anywhere;color:#7B8471}
.ph-slot-code{display:block;max-width:100%;font:14px/1.25 ui-monospace,SFMono-Regular,Consolas,monospace;overflow-wrap:anywhere;color:#A1AA96}
.ph-slot[data-primary="true"] .ph-slot-label{color:#A85E58}
.ph-slot[data-primary="true"] .ph-slot-code{color:#BD8C85}
.ph-row[data-short="true"] .ph-slot{gap:3px}
.ph-row[data-short="true"] .ph-slot-label{font-size:14px}
.ph-row[data-short="true"] .ph-slot-code{font-size:12px}
.ph-row[data-compact="true"] .ph-slot{padding:12px 10px;gap:4px}
.ph-row[data-compact="true"] .ph-slot-label{font-size:16px}
.ph-row[data-compact="true"] .ph-slot-code{font-size:12px}
.ph-footer{font-size:12px;line-height:20px;color:#A5AB9D;flex:0 0 auto}
'''


def placeholder_body(key):
    """Render row/column weights directly; do not instantiate required components.

    compose() deliberately requires content and signature components for production
    pages. An empty preview is not a production page: it reads the same registered
    geometry without changing those validation rules or the registry.
    """
    from myppt.layouts import LAYOUT_ROW_WEIGHTS, COMPACT_ROWS
    rows = LAYOUTS[key][1]
    weights = LAYOUT_ROW_WEIGHTS.get(key)
    regions = PLACEHOLDER_META[key]['regions']
    primary = {'main','feature','subject','core','visual','plot','tbody',
               'cutaway','exchange','boundaries','dependencies'}

    def slot(name, weight=1, column=False):
        label = regions.get(name,name)
        cls = 'ph-col ph-slot' if column else 'ph-slot'
        return (f'<div class="{cls}" data-slot="{escape(name)}" data-region="{escape(label)}" '
                f'data-primary="{str(name in primary).lower()}" style="flex:{float(weight):g};min-height:0;min-width:0;">'
                f'<span class="ph-slot-label">{escape(label)}占位</span>'
                f'<code class="ph-slot-code">{escape(name)}</code></div>')

    bands=[]
    for index,row in enumerate(rows):
        compact=(key,index) in COMPACT_ROWS
        row_weight=weights[index] if weights else 1
        columns=[]
        for cell,weight in row:
            if isinstance(cell,str):
                columns.append(slot(cell,weight,column=True))
            else:
                columns.append(f'<div class="ph-col" data-column-weight="{float(weight):g}" '
                               f'style="flex:{float(weight):g};min-height:0;min-width:0;">'
                               +''.join(slot(name) for name in cell)+'</div>')
        flex='0 0 auto' if compact else f'{float(row_weight):g}'
        bands.append(f'<div class="ph-row" data-row="{index}" data-row-weight="{float(row_weight):g}" '
                     f'data-compact="{str(compact).lower()}" data-short="{str(not compact and row_weight < 1).lower()}" '
                     f'style="flex:{flex};min-height:0;min-width:0;">'+''.join(columns)+'</div>')
    return ('<body class="ph-preview"><div id="slideContainer" class="ph-canvas">'
            '<div id="slideContent" class="ph-page"><header class="ph-header">'
            '<div class="ph-title">标题占位</div><div class="ph-subtitle">副标题 / 一句话结论占位</div></header>'
            f'<main class="ph-main" data-layout="{key}">'+''.join(bands)+'</main>'
            '<footer class="ph-footer">页脚 / 来源注释占位</footer></div></div></body></html>')


def placeholder_entries():
    from myppt.layouts import APPROVED_LAYOUT_IDS, MAIN_COMPONENTS, COMPACT_ROWS
    if set(PLACEHOLDER_META) != set(LAYOUTS):
        raise ValueError('纯占位目录需覆盖所有正式版式，不得包含候选')
    aliases={key:alias for alias,key in APPROVED_LAYOUT_IDS.items()}
    entries=[]
    for serial,key in enumerate(LAYOUTS,1):
        meta=PLACEHOLDER_META[key]
        body=placeholder_body(key)
        doc=BeautifulSoup(body,'html.parser')
        actual=[el['data-slot'] for el in doc.select('[data-slot]')]
        if actual != slot_names(LAYOUTS[key][1]):raise ValueError(f'{key}: 占位槽位不一致')
        if doc.select('script,svg,canvas,img') or any(c.startswith('ppt-') for el in doc.select('[class]') for c in el.get('class',[])):
            raise ValueError(f'{key}: 纯占位预览不能包含组件、图表或图片')
        use=LAYOUTS[key][0]
        if key=='long-list':use='标题、两段清单、底部结论；当前正式定义中的清单 A / B 为上下排列。'
        if key=='bleed-editorial':use='主视觉与题注在上；两段正文和元信息在下。'
        entries.append(dict(key=key,name=meta['name'],group=next(g for g,keys in GROUPS.items() if key in keys.split()),
            use=use,title='标题占位',topic='副标题占位',serial=serial,
            recent=key in NEW_SKELETONS,newSkeleton=key in NEW_SKELETONS,alias=aliases.get(key,''),
            body=body,hasChart=False,components=[],binding=MAIN_COMPONENTS[key][2] if key in MAIN_COMPONENTS else '',
            special='',compact=any(k==key for k,_ in COMPACT_ROWS),
            slots=[dict(key=n,label=meta['regions'].get(n,n)) for n in actual]))
    return entries


def build_placeholders(*, export_pages=False):
    """Return a single HTML with only title/footer and empty, named slots."""
    from myppt.layouts import MAIN_COMPONENTS
    entries=placeholder_entries()
    template=(ROOT/'tools/layout-gallery.template.html').read_text(encoding='utf-8')
    doc=BeautifulSoup(template,'html.parser')
    doc.title.string='正式版式库 · 纯占位'
    doc.select_one('meta[name="description"]')['content']='37 种正式版式的纯占位骨架，只有标题、分区与槽位名称，不填充组件或业务内容。'
    doc.body['data-gallery-kind']='placeholders'
    h1=doc.select_one('h1');h1.clear();h1.append('正式版式，')
    em=doc.new_tag('em');em.string='纯占位。';h1.append(em)
    doc.select_one('.lc-eyebrow').string='FORMAL LAYOUT WIREFRAMES / 37'
    lead=doc.select_one('.lc-lead');lead.clear();lead.append('只展示标题区、正文分区和槽位名称，不填充任何组件。')
    lead.append(doc.new_tag('br'));lead.append('点击任一版式，放大查看位置、比例与正式 key。')
    top=doc.select_one('.lc-top-note');top.clear();top.append('纯占位 · 离线可用')
    doc.select_one('#signatureLayouts').string='00'
    doc.select_one('#signatureLayouts').parent.find('span').string='已填充组件'
    doc.select_one('.lc-segment').decompose()
    doc.select_one('#toggle').decompose()
    doc.select_one('#viewComponents').decompose()
    doc.select_one('#viewBinding').parent.find('h3').string='占位说明'
    doc.select_one('.lc-section-head p').string='1280 × 720 · 仅显示占位分区 · 不含组件与业务数据'
    footer=doc.select_one('.lc-footer>div');footer.clear()
    footer.append('仅展示正式版式的占位骨架，行列、槽位与权重来自 myppt/layouts.py。')
    footer.append(doc.new_tag('br'))
    footer.append('内容自适应短带由占位标签自然撑开；真实内容的高度仍随素材变化。')
    doc.select_one('.lc-footer-right').clear()
    doc.select_one('.lc-footer-right').append('MY–PPT · EMPTY LAYOUTS / 单文件离线版')
    foot=doc.select_one('.lc-dialog-foot p');foot.clear();foot.append('← → 切换版式 · Esc 关闭')
    foot.append(doc.new_tag('br'));foot.append('仅查看占位分区，不加载组件')
    doc.select_one('#previewMode').string='EMPTY LAYOUT / 1280 × 720'
    resources={'css':PLACEHOLDER_CSS,'count':len(entries),'signatureCount':len(MAIN_COMPONENTS),
               'componentInstances':0,'kind':'placeholders'}
    encode=lambda data:json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    html=str(doc).replace('/*LAYOUTS*/[]',encode(entries)).replace('/*RESOURCES*/{}',encode(resources))
    if export_pages:
        PLACEHOLDER_DEST.mkdir(parents=True,exist_ok=True)
        for item in entries:
            page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>'+escape(item['name'])+'</title><style>'+PLACEHOLDER_CSS+'</style></head>'+item['body']
            (PLACEHOLDER_DEST/(item['key']+'.html')).write_bytes(page.encode('utf-8'))
        (PLACEHOLDER_DEST/'index.html').write_bytes(html.encode('utf-8'))
    print(f'纯占位版式 {len(entries)}/{len(LAYOUTS)}；组件实例 0；单文件 HTML {len(html.encode("utf-8")):,} bytes')
    return html


def publish_placeholders(*, export_pages=False):
    """Publish a prominent root entry and its byte-identical site copy."""
    html=build_placeholders(export_pages=export_pages)
    data=html.encode('utf-8')
    paths=(ROOT/'formal-layouts.html', ROOT/'docs/site/formal-layouts.html')
    for path in paths:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
        print('已发布：'+str(path.relative_to(ROOT)))
    return paths


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--export-pages',action='store_true',help='额外导出 out/layout-placeholders 的逐版式占位页')
    args=parser.parse_args()
    publish_placeholders(export_pages=args.export_pages)
