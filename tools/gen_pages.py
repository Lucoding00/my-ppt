# -*- coding: utf-8 -*-
"""按 inputs/p01-p10.md 生成正文 → compose → validate → 输出 out/composed。

结构约定：
- 每个槽位内容包在 .layout-panel（企业风卡片）里，panel 自身 flex:1 1 auto，保证填满版式区。
- 组件根一律 flex:1 1 auto（不写死高度，不改库 CSS）。
"""
import pathlib

from bs4 import BeautifulSoup

from myppt.layouts import compose
from tools.validate import COMPONENT_MAP, check

ROOT = pathlib.Path(".")
try:
    from tools.wrap_page import wrap
    CSS = ((ROOT / "assets/base-shell.css").read_text(encoding="utf-8-sig")
           + (ROOT / "assets/components-v2.css").read_text(encoding="utf-8-sig"))
except Exception:  # 沙箱内渲染时不注入
    wrap = lambda b, c="": b
    CSS = ""


# ── 图元 helper ────────────────────────────────────────────────
def panel(inner, pad="18px 20px"):
    return ('<div class="layout-panel" style="flex:1 1 auto;min-height:0;'
            'display:flex;flex-direction:column;padding:%s">%s</div>' % (pad, inner))


def head(txt, color="#C00000"):
    return ('<div class="text-sm" style="flex:0 0 auto;margin-bottom:10px;font-weight:700;'
            'font-size:16px;letter-spacing:.04em;color:%s">%s</div>' % (color, txt))


def nw_fill(items):
    """满高数字墙：不用 --strip，随容器拉伸"""
    cells = "".join(
        '<div class="ppt-numwall__item"><div class="ppt-numwall__num">%s'
        '<span class="ppt-numwall__unit">%s</span></div>'
        '<div class="ppt-numwall__label">%s</div></div>' % (v, u, c) for v, u, c in items)
    return '<div class="ppt-numwall">%s</div>' % cells


def nw(items):
    """数字墙（图元 strip）：items = [(数值, 单位, 说明), ...]"""
    cells = "".join(
        '<div class="ppt-numwall__item"><div class="ppt-numwall__num">%s'
        '<span class="ppt-numwall__unit">%s</span></div>'
        '<div class="ppt-numwall__label">%s</div></div>' % (v, u, c) for v, u, c in items)
    return '<div class="ppt-numwall ppt-numwall--strip">%s</div>' % cells


def nl(items, rail=False):
    """编号清单（图元）：items = [(名称, 说明), ...]"""
    rows = "".join('<div class="ppt-numlist__item">'
                   '<div class="ppt-numlist__no">%02d</div>'
                   '<div class="ppt-numlist__body">'
                   '<div class="ppt-numlist__name">%s</div>'
                   '<div class="ppt-numlist__desc">%s</div>'
                   '</div></div>' % (i, n, d) for i, (n, d) in enumerate(items, 1))
    cls = "ppt-numlist ppt-numlist--rail" if rail else "ppt-numlist"
    return '<div class="%s">%s</div>' % (cls, rows)


def tl_v(items):
    """纵向时间轴 B：items = [(时间, 标题, 说明), ...]"""
    body = "".join(
        '<div class="ppt-data-timeline__item" style="flex:1 1 auto;min-height:0;">'
        '<span class="ppt-data-timeline__node">%d</span>'
        '<div class="ppt-data-timeline__body"><div class="ppt-data-timeline__time">%s</div>'
        '<div class="ppt-data-timeline__title">%s</div>'
        '<div class="ppt-data-timeline__desc">%s</div></div></div>' % (i, t, k, d)
        for i, (t, k, d) in enumerate(items, 1))
    return ('<div class="ppt-data-timeline" style="flex:1 1 auto;min-height:0;">%s</div>' % body)


def arch(layers, label_w="62pt"):
    """架构分层图 J：layers = [(层名, [(模块, 说明), ...]), ...]"""
    rows = "".join(
        '<div class="ppt-arch__layer"><div class="ppt-arch__label">%s</div>'
        '<div class="ppt-arch__cells">%s</div></div>'
        % (name, "".join('<div class="ppt-arch__cell"><div class="ppt-arch__name">%s</div>'
                         '<div class="ppt-arch__desc">%s</div></div>' % (n, d) for n, d in cells))
        for name, cells in layers)
    return ('<div class="ppt-arch" style="flex:1 1 auto;min-height:0;--arch-label-w:%s">'
            '<div class="ppt-arch__main">%s</div></div>' % (label_w, rows))


def tree(root, leaves, hi=0):
    """树状图 N：leaves = [(名称, 说明), ...]"""
    body = "".join(
        '<div class="ppt-tree__leaf" style="flex:1 1 0;justify-content:flex-start">'
        '<div class="ppt-tree__box%s"><div class="ppt-tree__name">%s</div>'
        '<div class="ppt-tree__desc">%s</div></div></div>'
        % (" ppt-tree__box--hi" if i == hi else "", n, d) for i, (n, d) in enumerate(leaves))
    return ('<div class="ppt-tree" style="flex:0 0 auto;margin:auto 0">'
            '<div class="ppt-tree__root">%s</div><div class="ppt-tree__stem"></div>'
            '<div class="ppt-tree__branches" style="flex:0 0 auto">%s</div></div>'
            % (root, body))


def hub(core, sub, nodes):
    """能力辐射 BB：nodes = [(icon, 名称, 说明1, 说明2), ...]"""
    return ('<div class="ppt-hub-spokes" style="flex:1 1 auto;min-height:0">'
            '<div class="ppt-hub-spokes__core">%s<small>%s</small></div>%s</div>'
            % (core, sub, "".join(
                '<div class="ppt-hub-spokes__node"><div aria-hidden="true" class="ppt-icon %s ppt-icon--ink"></div>'
                '<b>%s</b><small>%s</small><small>%s</small></div>' % n for n in nodes)))


def mid(inner):
    """内容垂直居中，填满整行（数字墙 / 阶梯用）"""
    return '<div style="flex:1 1 auto;min-height:0;display:flex;flex-direction:column">%s</div>' % inner


def steps(items):
    """能力阶梯 AP：items = [(阶段, 名称, 收益), ...]"""
    return ('<div class="ppt-capability-steps" style="flex:1 1 auto;min-height:0;align-items:stretch">%s</div>'
            % "".join('<div class="ppt-capability-steps__step" style="display:flex;flex-direction:column">'
                      '<span class="ppt-capability-steps__stage">%s · %s</span>'
                      '<span class="ppt-capability-steps__gain">%s</span></div>' % s for s in items))


# 行权重（正数；用于压缩内容少的通栏行）
WEIGHTS = {"p07": (0.9, 2.4), "p02": (1.1, 2.4)}

PAGES = {}

# ── p01 客户基础 ───────────────────────────────────────────────
PAGES["p01"] = ("briefing", "客户基础", "国有大行龙头：1,560 万对公客户", {
    "metrics": nw([("1,560", "万户", "对公客户 · 2026 年 6 月末"),
                   ("1,500", "万户", "对公客户 · 2025 年末"),
                   ("60", "万户", "半年净增对公客户"),
                   ("7.8", "亿户", "个人客户")]),
    "detail": panel(nl([("产品矩阵", "公司金融、机构金融、个人金融、个人信贷、普惠金融、国际业务、养老金融、投行、金融市场"),
                        ("客户分层", "大型企业、中小微企业、个人及高净值客群（私人银行）分层经营"),
                        ("服务理念", "将服务作为立行之本，坚持以服务创造价值"),
                        ("社会责任", "融入发展战略与经营管理活动，与经营主线同步推进")], rail=True),
                    pad="10px 4px"),
    "context": panel(tl_v([("1984.01", "成立", "国有大型商业银行起步"),
                           ("2005.10", "股份制改制", "整体改制为股份有限公司"),
                           ("2006.10", "两地上市", "A+H 同日挂牌，A 股 601398"),
                           ("至今", "全球系统重要性银行", "国有大型商业银行定位")]),
                     pad="12px 6px"),
})

# ── p02 资产规模与地位 ─────────────────────────────────────────
PAGES["p02"] = ("overview", "经营实力", "50 万亿资产领跑全球银行业", {
    "overview": panel(nw_fill([("50", "万亿元量级", "总资产 · 截至 6 月末，比上年末继续增加"),
                    ("3.6", "万人", "金融科技人员"),
                    ("8.6", "%", "科技人员占全行员工"),
                    ("41", "亿元", "华商银行注册资本")]), pad="10px 6px"),
    "left": panel(head("规模与网络") + nl([
        ("资产规模", "总资产超 50 万亿元量级，体量位居全球银行业前列"),
        ("网络布局", "境内外分支机构广泛布局，覆盖主要经济区域"),
        ("控股机构", "控股华商银行（1993 年 6 月成立于深圳），注册资本约 41 亿元"),
        ("行业赛道", "金融服务 —— 国有大型商业银行")], rail=True), pad="14px 18px"),
    "right": panel(head("地位与动态") + nl([
        ("全球地位", "全球系统重要性银行，国内同业资产规模领先"),
        ("多元结构", "多元业务结构与强劲市场竞争力支撑规模领跑"),
        ("关键动态", "董事长在国际经济峰会披露 AI-ICBC 演进路径"),
        ("基建推进", "西部数据中心等重大基础设施项目同步推进")], rail=True), pad="14px 18px"),
})

# ── p03 资产质量 ───────────────────────────────────────────────
PAGES["p03"] = ("evidence", "资产质量", "不良率降至约 1.3%，风险抵补厚实", {
    "left": panel(head("规模与质量") + nl([
        ("总资产", "截至 6 月末超 50 万亿元量级，比上年末继续增加"),
        ("资产质量", "不良贷款率稳降至约 1.3% 区间"),
        ("核销力度", "上半年安排数百亿元核销资源对不良贷款实施清淤"),
        ("风险抵补", "拨备覆盖率较年初明显提升，拨贷比同步上升")], rail=True), pad="14px 18px"),
    "right": panel(head("经营与结论") + nl([
        ("条线营收", "公司、机构、市场、个人四大条线全部实现营收正增长"),
        ("清淤效果", "核销力度为近几年最大，为后续经营腾出空间"),
        ("科技投入", "百亿级投资中金融科技占比近半，投向科技建设与智能机具"),
        ("结论", "规模、质量、抵补三者同向改善，风险成本可控")], rail=True), pad="14px 18px"),
    "evidence": nw([("≈1.3", "%", "不良贷款率"),
                    ("数百", "亿元", "上半年核销资源"),
                    ("近半", "", "金融科技占百亿级投资比重"),
                    ("4", "条线", "公司 · 机构 · 市场 · 个人营收全部正增长")]),
})

# ── p04 投资预算 ───────────────────────────────────────────────
PAGES["p04"] = ("sidebar", "投资预算", "百亿级投资锚定「科技 + 渠道」双轮", {
    "main": panel(head("2025 年度新增固定资产投资预算结构") + nl([
        ("金融科技 · 近半", "最大项：科技建设投资、智能机具设备等，科技投入强度持续加码"),
        ("渠道建设 · 次大项", "网点布局优化、装修改造及配套机具，线下触点升级"),
        ("基础设施 · 中等项", "分支行用房迁址购建、保障性维修、档案库房、现金运营中心"),
        ("专项预算 · 较小项", "另设专项预算，含西部数据中心等已审议项目")], rail=True), pad="16px 20px"),
    "aside": panel(head("口径与投向") + nl([
        ("预算合计", "总额为百亿级，四项按序位排布"),
        ("数据口径", "原文只给序位与量级，未给具体金额与百分比"),
        ("建设节点", "西部某数据中心两个园区项目已批复"),
        ("审批主体", "分属地方发改委及新区管委会审批")], rail=True), pad="14px 18px"),
})

# ── p05 六大板块 ───────────────────────────────────────────────
PAGES["p05"] = ("sidebar", "业务板块", "服务立行：六大板块协同发力", {
    "main": panel(hub("服务立行", "以服务创造价值", [
        ("ppt-icon--catalog", "公司金融", "约 1,560 万对公客户", "制造业、基础设施重点客群"),
        ("ppt-icon--share", "个人金融", "超 7.8 亿个人客户", "信贷、财富、私人银行"),
        ("ppt-icon--quality", "金融市场", "投资交易与做市", "与公司、机构、个人协同"),
        ("ppt-icon--policy", "普惠 · 乡村", "小微与涉农贷款数万亿元量级", "事业部统筹推进")]), pad="14px 18px"),
    "aside": panel(head("另外两块与结论") + nl([
        ("养老金融", "养老金融部专司养老；绿色贷款余额达数万亿元量级"),
        ("跨境 · 国际化", "国际业务部统筹，依托境内外分支与子公司全球布局"),
        ("协同逻辑", "六大板块互为场景与客户入口，形成综合服务能力"),
        ("结论", "以多元业务结构支撑世界一流现代金融机构建设")], rail=True), pad="14px 18px"),
})

# ── p06 区域 / 运营 / 风险 ─────────────────────────────────────
PAGES["p06"] = ("triptych", "战略支撑", "区域布局、运营新布局与风险战略", {
    "first": panel(head("区域战略") + nl([
        ("围绕国家战略", "围绕国家区域协调发展战略需要展开布局"),
        ("示范分行", "重点建设若干家数字化转型示范分行"),
        ("以点带面", "以示范分行经验复制推广，带动全辖转型")]),
        pad="20px 18px"),
    "second": panel(head("运营新布局") + nl([
        ("数据中台运营中心", "建立数据中台运营中心，支撑业务拓展"),
        ("生态拓展团队", "组建金融科技生态拓展团队"),
        ("支撑方式", "以中台与生态团队支撑业务一线快速响应"),
        ("落地抓手", "示范分行以点带面，配合中台与生态团队形成抓手")]),
        pad="20px 18px"),
    "third": panel(head("风险战略") + nl([
        ("风险理念", "坚持理性稳健的风险经营理念"),
        ("核销清淤", "上半年安排数百亿元核销资源，力度近几年最大"),
        ("口径", "上述举措来自企业战略章节，未涉及金额与时间表")]),
        pad="20px 18px"),
})

# ── p07 三步演进 ───────────────────────────────────────────────
PAGES["p07"] = ("overview", "科技强行", "沿 e-ICBC 三步演进至 AI-ICBC", {
    "overview": panel(steps([("e-ICBC", "信息化", "渠道与系统线上化"),
                             ("d-ICBC", "数字化", "数字工行生态体系"),
                             ("AI-ICBC", "智能化", "企业级千亿金融大模型")]), pad="4px 10px"),
    "left": panel(head("底座能力") + nl([
        ("算力底座", "同业首个自主可控千卡规模 AI 算力云，存储数百 PB 量级"),
        ("算法与模型", "十余个大模型，企业级千亿金融大模型技术体系"),
        ("数据能力", "企业级数据中台与大数据平台，多地多中心，T+1 日内供给"),
        ("投入与人才", "科技投入数百亿元量级逐年增长，科技人员约 3.6 万人")], rail=True), pad="14px 18px"),
    "right": panel(head("应用与运营") + nl([
        ("新技术应用", "AI、区块链、隐私计算承担工作量超万人数年级，专利同业领先"),
        ("安全运营", "境内外机构全面配备网络安全官，保障汛期与地震期间连续性"),
        ("大模型成效", "赋能 20 余个领域、200 余个场景，累计调用超 10 亿次"),
        ("结论", "安全、高效、领先：科技强行与数字工行同向推进")], rail=True), pad="14px 18px"),
})

# ── p08 三会审议 ───────────────────────────────────────────────
PAGES["p08"] = ("sidebar", "治理机制", "三会审议 + 数业融合，激活创新活力", {
    "main": panel(head("三层审议：从规划源头加大把控力度", "#1D1D1A") + arch([
        ("决策层", [("数字金融委员会", "行长任主任委员 · 参与规划安排的最高层审议")]),
        ("评审层", [("金融科技推进与评审委员会", "科技项目推进与方案评审常态化，把住过程关口"),
                    ("金融科技架构评审会", "从技术架构评审，守住底层一致性")]),
        ("执行层", [("科技项目建设", "避免重复建设，统一架构基线"),
                    ("数业融合", "科技指标与业务指标同口径")]),
    ], label_w="52pt"), pad="14px 18px"),
    "aside": panel(head("治理与机制") + nl([
        ("治理结论", "三条线共同形成规划安排，从源头加大把控力度"),
        ("数业融合", "深化价值赋能，加强科技基础治理"),
        ("创新机制", "完善科技创新机制，激活释放全行创新活力"),
        ("风险管控", "强化新技术安全风险管控，守住上线前最后关口"),
        ("工作机制", "明确试点范围与退出条件")], rail=True), pad="14px 18px"),
})

# ── p09 组织架构 ───────────────────────────────────────────────
PAGES["p09"] = ("sidebar", "组织架构", "37 个部门 + 9 个直属机构", {
    "main": panel(head("总行部门骨架（节选）", "#1D1D1A") + tree("总行 · 37 个部门 + 9 个直属机构", [
        ("公司金融部", "对公客户与产品统筹"),
        ("机构金融业务部", "机构客户专属条线"),
        ("个人金融业务部", "含消费者权益保护办公室"),
        ("个人信贷业务部", "本次新设部门"),
        ("普惠金融事业部", "小微与涉农贷款"),
    ], hi=3) + nw([("37", "个", "总行部门"), ("9", "个", "总行直属机构"),
                   ("7", "地", "软件开发中心办公城市"), ("7,300", "人", "软件开发中心员工"),
                   ("6", "亿元", "工银科技注册资本")]), pad="16px 18px"),
    "aside": panel(head("规模 · 变动 · 科技格局") + nl([
        ("规模", "总行 37 个部门 + 9 个直属机构"),
        ("新设", "个人信贷业务部"),
        ("更名", "管理信息部 → 数据管理部；工会工作委员会 → 工会办公室"),
        ("科技格局", "一部、三中心、一公司、一研究院"),
        ("支撑实体", "工银科技注册资本约 6 亿元；研究院承担技术与场景研究")], rail=True), pad="14px 18px"),
})

# ── p10 科技组织 ───────────────────────────────────────────────
PAGES["p10"] = ("feature", "组织架构", "一部、三中心、一公司、一研究院", {
    "feature": panel(head("科技条线：决策 — 管控 — 执行 — 支撑", "#1D1D1A") + arch([
        ("决策层", [("数字金融委员会", "行长任主任委员，全行顶层决策机构")]),
        ("管控层", [("金融科技部", "IT 战略规划 / 技术架构管理 / 科技资源统筹"),
                    ("数据管理部", "数据治理 / 数据资产运营 / 数据标准体系")]),
        ("执行层", [("软件开发中心", "七地办公，员工 7,300 余人"),
                    ("业务研发中心", "北京，需求—研发闭环"),
                    ("数据中心", "生产运行与连续性保障")]),
        ("支撑层", [("工银科技", "注册资本约 6 亿元"), ("研究院", "技术与场景研究")]),
    ], label_w="58pt"), pad="16px 18px"),
    "evidence": panel(head("全链路闭环") + nl([
        ("链路", "需求 — 研发 — 架构全链路闭环"),
        ("董事长", "提出 AI-ICBC 演进路径与三大机遇判断"),
        ("行长", "数字金融委员会主任委员，提出「全链条增收」")], rail=True), pad="14px 18px"),
    "impact": panel(head("责任分工") + nl([
        ("副行长团队", "分管条线，与委员会、双部门构成三级闭环"),
        ("执行侧", "软件开发中心七地协同 + 业务研发中心 + 数据中心"),
        ("科技公司", "工银科技；研究院承担技术与场景研究")], rail=True), pad="14px 18px"),
})

# ── 生成 ──────────────────────────────────────────────────────
OUT = ROOT / "out" / "composed"
OUT.mkdir(parents=True, exist_ok=True)
ok, bad = [], []
for key, (layout, kicker, title, slots) in PAGES.items():
    inner = "".join('<div data-slot="%s">%s</div>' % (n, c) for n, c in slots.items())
    body = ('<body><div id="slideContainer" class="slide-container">'
            '<div id="slideContent" class="content-wrapper">'
            '<div class="slide-header"><div class="slide-kicker">%s</div>'
            '<div class="main-title">%s</div></div>'
            '<div class="row row-main" data-layout="%s">%s</div></div></div></body>'
            % (kicker, title, layout, inner))
    soup = BeautifulSoup(body, "html.parser")
    used = sorted(code for code, roots in COMPONENT_MAP.items()
                  if any(soup.select_one("." + r) for r in roots))
    decl = " ".join(c + "=yes" for c in used) or "none"
    body = body.replace("<body>", "<body><!-- components: %s -->" % decl, 1)
    try:
        composed, chosen = compose(body, layout, row_weights=WEIGHTS.get(key))
    except Exception as exc:
        bad.append((key, "compose: %s" % exc))
        continue
    errors = check(composed).errors
    if errors:
        bad.append((key, errors))
        continue
    (OUT / ("body-%s.html" % key)).write_text(composed, encoding="utf-8")
    (OUT / ("page-%s.html" % key)).write_text(wrap(composed, CSS), encoding="utf-8")
    ok.append((key, chosen, decl))

print("OK", len(ok))
for row in ok:
    print("  ", row)
print("BAD", len(bad))
for row in bad:
    print("  ", row[0], row[1] if isinstance(row[1], str) else row[1][:6])

