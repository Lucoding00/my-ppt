# -*- coding: utf-8 -*-
"""组件库选拔台：把正式库的组件按「同一套骨架 / 肉眼难分」分族，供勾选保留。

    .venv/bin/python -m tools.selection_board

读取 `assets/component-playbook.md`（正式骨架与说明）与 `assets/components-v2.css`
（正式样式），产出 `examples/component-collection.html`：每张卡是 1280×720 的真实
渲染（缩到 50%），勾选 = 保留、取消 = 同意删除，可复制代号或导出 .txt。

分族原则：DOM 顺序一致、主区重复单元的字段数一致，或两者可以互相替换的，归为一族；
族内编号越靠前越通用。原有 36 个在 O 族，流程与决策 19 个在 N 族，第四批 12 个在 D 族，DN 在 D5，SF 在 S1，AG 在 D6；BF / IP / TC 在 C1。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

OUT = ROOT / "examples" / "component-collection.html"
SITE_OUT = ROOT / "docs" / "site" / "lib" / "component-collection.html"
PLAYBOOK = ROOT / "assets" / "component-playbook.md"
BASE = ROOT / "assets" / "base-shell.css"
COMPONENTS = ROOT / "assets" / "components-v2.css"

OLD = ("BQ BR BT BE BI BD BB BC AV AX AY AS AP AL A B I J N P V FW AD PY BU DC ST SL WT QA "
       "FN GC GT VC QD DL").split()
NEW = ("OC TT SY IO AH IL TF RM RH SM PM CO PA PD OO AK DS PK CN GO GS VR GP RD MT DH LC DF DV PL CH DN SF AG BF IP TC SW PF PE SC").split()

# 族：key / 批次 / 标题 / 说明 / 建议保留 / 成员（越靠前越通用）
FAMILIES = [
    dict(key="O1", kind="old", keep_all=True,
         title="结构图：屋 / 冰 / 画布 / 分层 / 树 / 辐射 / 嵌套 / 对比",
         note="原有 36 个里形状最杂的一类，彼此都不重复；只有 P 双侧对比 ↔ BD 重叠关系图、"
              "PY 层级金字塔 ↔ AP 能力阶梯 ↔ AV 分层拆解在「逐层」上接近，其余建议整体保留。",
         keep=[],
         members="BQ BR BT BE BI BD BB AV AX AY AP AL J N P PY QD DC"),
    dict(key="O2", kind="old", keep_all=True, title="循环：闭环 / 飞轮 / 双循环 / 黄金圈",
         note="四种循环的差别在「有没有交接、有没有先后」，形状能区分，建议全留。",
         keep=[], members="V FW DL GC"),
    dict(key="O3", kind="old", keep_all=True,
         title="流程与时间：流程 / 价值链 / 并行 / 漏斗 / 时间轴 / 甘特",
         note="都不是「一行一条」的清单，横向或纵向推进，与 N3 执行链不撞。",
         keep=[], members="I VC AS FN B GT AD"),
    dict(key="O4", kind="old", keep_all=True,
         title="量化：指标环 / 双条 / 组成条 / 构成条 / 瀑布 / 量表 / 问答",
         note="这一族是「真图表」——长度、颜色、刻度都在表达数值。",
         keep=[], members="A BC BU ST WT SL QA"),

    dict(key="N1", kind="new", title="状态清单：一行一条，名字 + 2–3 列文字 + 右侧状态章",
         note="第三批 100 个里重复度最高的一族，已按你的选择只留 3 个：AH 审批链（层级）、"
              "IL 问题清单（严重度）、PK 过程指标（数值）。其余 26 个字段只是换名字。",
         keep=["AH", "IL", "PK"],
         members="AH IL PK"),
    dict(key="N2", kind="new", title="决策记录：一行一条，四列文字，无状态章",
         note="比上一族更「素」：时间、依据、责任人、影响度换着写。留 2 个："
              "AK 假设校验、DS 决策时限。",
         keep=["AK", "DS"],
         members="AK DS"),
    dict(key="N3", kind="new", title="执行链：横向一排，每一步一列",
         note="同一套骨架（head + row + foot，每列 4 个字段）。OC 每列信息最全，"
              "TT 换成耗时与条长。",
         keep=["OC", "TT"],
         members="OC TT"),
    dict(key="N4", kind="new", title="矩阵：行 × 列，交叉格里放符号或等级",
         note="同一套骨架（head + grid + foot）。RM 放字母（RACI），PM 放优先级等级。",
         keep=["RM", "PM"],
         members="RM PM"),
    dict(key="N5", kind="new", title="带进度或计时的清单：行内多一条进度条 / 时长",
         note="比状态清单多一条「量」的表达。留 TF（队列、剩余时间、会不会超时）。",
         keep=["TF"], members="TF"),
    dict(key="N6", kind="new", title="三列流程：每步三个字段的轻量横排",
         note="比执行链更瘦，适合信息密度低的页面。留 SY（系统落点：动作落在哪个系统）。",
         keep=["SY"], members="SY"),
    dict(key="N7", kind="new", title="两步链：每步只有「动作 + 一句说明」",
         note="最简的链形。IO 用中间的「交接物」把两步串起来，信息量最高。",
         keep=["IO"], members="IO"),
    dict(key="N8", kind="new", title="分支路由：一个判断分出几条路",
         note="CO 是标准版（条件 → 路径），PA 是并行会签版（同一个事项多人同时批）。",
         keep=["CO", "PA"], members="CO PA"),
    dict(key="N9", kind="new", title="阶段格：几列并列，每格一段动作与产出",
         note="PD 是 PDCA 的标准版：计划 / 执行 / 检查 / 处理四格。",
         keep=["PD"], members="PD"),
    dict(key="N10", kind="new", title="评分矩阵：行 × 标准，格内打分数或等级",
         note="RH 是分色热力（风险热力），SM 是打分合计（评分矩阵）。",
         keep=["RH", "SM"], members="RH SM"),
    dict(key="N11", kind="new", title="周期回环：步骤 + 一条回到起点的回路",
         note="OO 是 OODA 四步应急循环，与原有的 V / FW / DL 三张环形图语义错开。",
         keep=["OO"], members="OO"),
    dict(key="N12", kind="new", title="阶段带：横排若干段，带批次、节点或周期",
         note="CN 是放量批次（带百分比与观察项）。",
         keep=["CN"], members="CN"),
    dict(key="D1", kind="new", keep_all=True, title="第四批 · 目标与排名：条 + 目标线 / 名次",
         note="2026-12-03 新入库。GO 带目标线与达成率，GS 是总目标拆到分项，"
              "VR 是按数值降序的排名条，GP 是相对基准的正负差距条。",
         keep=[], members="GO GS VR GP"),
    dict(key="D2", kind="new", keep_all=True, title="第四批 · 分布与构成：五数 / 总量树",
         note="RD 是五数区间分布（波动区间带是它的变体：去掉最小/最大值点）；"
              "MT 是总量 → 一级构成的树。",
         keep=[], members="RD MT"),
    dict(key="D3", kind="new", keep_all=True, title="第四批 · 变化与阶段：热力格 / 生命周期卡",
         note="DH 是 4×4 变化率热力格（按幅度分色）；LC 是按阶段列特征与数值的卡。",
         keep=[], members="DH LC"),
    dict(key="D5", kind="new", title="第五批 · 对比差异：两端读数 + 中间差异带",
         note="只有一个成员。它把「差多少、朝哪个方向」直接画出来：两端各一个读数，中间一条箭头差异带；"
              "与 D1 的条 + 目标线不同，D1 看单个指标与目标的关系，它看两组读数之间的落差与方向。",
         keep=["DN"],
         members="DN"),
    dict(key="S1", kind="new", title="第六批 · 状态机：状态框 + 正向箭头 + 回退带",
         note="只有一个成员，但结构上是新的一类：现有的 I 流程图、CO 条件路由、PA 并行会签全是单向推进，"
              "都画不出「退回去」。它把回退当成一条正式的线画在正向流程下面，线中写触发条件；"
              "状态框还能标停留时长、责任方与占比。",
         keep=["SF"],
         members="SF"),
    dict(key="D6", kind="new", title="信息展示 · 多队列积压账龄：同刻度分段 + 超时风险",
         note="AG 比较多队列积压规模和账龄构成；分段长度共用件数刻度，SLA 已知时再汇总超时风险。"
              "与 ST 的单个构成条、TF 的单张工单时限不是同一种关系。",
         keep=["AG"], members="AG"),
    dict(key="C1", kind="new", keep_all=True, title="因果与反馈：平衡回路 / 影响路径 / 干预对照",
         note="BF 表达带抑制的平衡回路，IP 展示直接与间接影响的汇合，TC 展示可比前提下的干预与对照；"
              "关系须有素材依据，组间差异不自动证明因果。",
         keep=[], members="BF IP TC"),
    dict(key="D4", kind="new", keep_all=True, title="第四批 · 数据与渠道：流向 / 汇聚 / 链路 / 覆盖",
         note="DF 一对多流向，DV 多对一汇聚，PL 是「采集 → 清洗 → 加工 → 供数」链路，"
              "CH 是渠道 × 环节的覆盖矩阵。",
         keep=[], members="DF DV PL CH"),
    dict(key="A1", kind="new", keep_all=True, title="战略分析：SWOT / 波特五力 / PEST",
         note="SW 区分内部优劣势与外部机会威胁，PF 分析行业竞争压力，PE 扫描宏观环境；"
              "三者分析对象不同，示例均须以真实资料核验。",
         keep=[], members="SW PF PE"),
    dict(key="D7", kind="new", keep_all=True, title="多主体对标：对象 × 维度",
         note="SC 按统一口径逐维对比 3–5 个主体；最优标记需根据指标方向和来源判定。",
         keep=[], members="SC"),
]
KICKER = "组件库选拔 · 1280×720 示例页"

STAGE_CSS = """
*,*::before,*::after{box-sizing:border-box}
.sl { position:relative; width:100%; aspect-ratio:16/9; overflow:hidden; background:#fff;
  border:1px solid #D8D4D0; }
.sl > .inner { position:absolute; left:0; top:0; width:1280px; height:720px;
  transform-origin:0 0; }
.sl .slide-container { width:1280px; height:720px; border:none; }
.sl .content-wrapper { padding:36px 44px; gap:24px; }
.sl [data-slot] { justify-content:center; }
.sl [data-slot] > .ppt-metric-ring, .sl [data-slot] > .ppt-cycle { justify-self:center; }
"""


def parse_playbook() -> dict:
    text = PLAYBOOK.read_text(encoding="utf-8")
    out = {}
    pattern = r"^## ([A-Z]{1,3}) (.+?)\n\n(.*?)\n\n```html\n(.*?)\n```"
    for m in re.finditer(pattern, text, re.S | re.M):
        out[m.group(1)] = dict(name=m.group(2).strip(),
                               desc=m.group(3).strip(),
                               html=m.group(4).strip())
    return out


def escape(text: str) -> str:
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def stage(name: str, markup: str) -> str:
    """与正式版式同构的一页：主区照抄 myppt.layouts.compose() 的 band / col 结构。"""
    return (f'<div class="sl"><div class="inner"><div class="slide-container">'
            f'<div class="content-wrapper">'
            f'<div class="slide-header"><div class="slide-kicker">{escape(KICKER)}</div>'
            f'<div class="main-title">{escape(name)}</div></div>'
            f'<div class="row row-main" data-layout="focus" style="flex:1;min-height:0;gap:14px;">'
            f'<div class="row" style="flex:1;min-height:0;gap:14px;">'
            f'<div class="col" style="flex:1;min-height:0;min-width:0;gap:12px;">'
            f'<div data-slot="main" class="col" style="flex:1;min-height:0;min-width:0;gap:12px;">'
            f'{markup}</div></div></div></div></div></div></div></div>')


def card(code: str, sec: dict, fam: dict) -> str:
    desc = sec["desc"]
    rel = desc.split("。")[0]
    use = re.search(r"适用：([^；]+)", desc)
    not_for = re.search(r"不适用：([^。]+)", desc)
    keep = fam.get("keep_all") or code in fam["keep"]
    rows = []
    if use:
        rows.append(f"<dt>适用</dt><dd>{escape(use.group(1).strip())}</dd>")
    if not_for:
        rows.append(f"<dt>不适用</dt><dd>{escape(not_for.group(1).strip())}</dd>")
    meta = f'<dl class="meta">{"".join(rows)}</dl>' if rows else ""
    batch = "old" if code in OLD else "new"
    label = "正式·原有 36" if batch == "old" else "正式·2026-12 新增"
    return f"""
      <article class="card{' keep' if keep else ''}" id="c-{code}" data-code="{code}"
        data-fam="{fam['key']}" data-keep="{1 if keep else 0}" data-batch="{batch}">
        <header class="card-h">
          <label class="pick"><input type="checkbox" aria-label="保留 {code} {escape(sec['name'])}"
            {'checked' if keep else ''}><span class="code">{code}</span>
            <span class="name">{escape(sec['name'])}</span></label>
          <span class="kind">{label}</span>
        </header>
        <p class="rel">{escape(rel)}</p>
        <div class="shot">{stage(sec['name'], sec['html'])}</div>
{('        ' + meta) if meta else ''}
        <details class="code"><summary>HTML 骨架</summary>
          <pre><code>{escape(sec['html'])}</code></pre></details>
      </article>"""


def board_new() -> list:
    """2026-12 新增的组件，用于「只看新增」按钮的计数。"""
    return [c for c in NEW if c not in OLD]


def formal_codes() -> list[str]:
    """拒绝漏列、重复或未注册的组件，避免静态选型页悄然落后正式库。"""
    from collections import Counter
    from tools.validate import COMPONENT_MAP

    codes = OLD + NEW
    members = [code for family in FAMILIES
               for code in (family["members"].split() if isinstance(family["members"], str)
                            else family["members"])]
    duplicate_codes = [code for code, count in Counter(codes).items() if count != 1]
    duplicate_members = [code for code, count in Counter(members).items() if count != 1]
    registered = set(COMPONENT_MAP)
    playbook = set(parse_playbook())
    if (duplicate_codes or duplicate_members or set(codes) != registered or
            set(members) != registered or playbook != registered):
        raise ValueError(
            f"正式组件不同步：注册表/选拔台差异 {sorted(registered ^ set(codes))}；"
            f"注册表/分族差异 {sorted(registered ^ set(members))}；"
            f"注册表/Playbook 差异 {sorted(registered ^ playbook)}；"
            f"重复代号 {sorted(set(duplicate_codes + duplicate_members))}")
    return codes


def build() -> str:
    formal_codes()
    sections = parse_playbook()
    base_css = BASE.read_text(encoding="utf-8-sig")
    comp_css = COMPONENTS.read_text(encoding="utf-8-sig")

    cards, total = [], 0
    for fam in FAMILIES:
        fam["members"] = (fam["members"].split() if isinstance(fam["members"], str)
                          else fam["members"])
        blocks = []
        for code in fam["members"]:
            if code not in sections:
                raise SystemExit(f"playbook 缺少 {code}")
            total += 1
            blocks.append(card(code, sections[code], fam))
        cards.append(f"""
  <section class="fam" id="{fam['key']}" data-fam="{fam['key']}" data-kind="{fam['kind']}">
    <div class="fam-h">
      <div>
        <h2><span class="fk">{fam['key']}</span>{escape(fam['title'])}</h2>
        <p class="note">{escape(fam['note'])}</p>
      </div>
      <div class="fam-tools">
        <span class="cnt"><b>{len(fam['members'])}</b> 个</span>
        <button type="button" data-fam-all="{fam['key']}">本族全选</button>
        <button type="button" data-fam-none="{fam['key']}">本族清空</button>
        <button type="button" data-fam-open="{fam['key']}" aria-pressed="false">只看本族</button>
      </div>
    </div>
    <p class="sug">建议保留：{'整族保留（形状互不重复）' if fam.get('keep_all') else '、'.join(fam['keep'])}</p>
    <div class="grid">{''.join(blocks)}
    </div>
  </section>""")

    index = "".join(f'<a href="#{f["key"]}">{f["key"]} {escape(f["title"])}</a>' for f in FAMILIES)
    page = (TEMPLATE
            .replace("/*BASE_CSS*/", base_css)
            .replace("/*COMPONENT_CSS*/", comp_css)
            .replace("/*STAGE_CSS*/", STAGE_CSS)
            .replace("__FAMILY_COUNT__", str(len(FAMILIES)))
            .replace("__TOTAL__", str(total))
            .replace("__NEW_COUNT__", str(len(board_new())))
            .replace("__INDEX__", index)
            .replace("<!--SECTIONS-->", "".join(cards)))
    return page


TEMPLATE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>组件库选拔台 · __TOTAL__ 个正式组件按样式去重</title>
<style>/*BASE_CSS*/</style>
<style>/*COMPONENT_CSS*/</style>
<style>/*STAGE_CSS*/</style>
<style>
:root { --red:#C00000; --ink:#1D1D1A; --grey:#666; --line:#D8D4D0; }
* { box-sizing:border-box; }
body { display:block; margin:0; padding:0; background:#F3F1EE; color:var(--ink);
  font:15px/1.55 "PingFang SC","Microsoft YaHei","Hiragino Sans GB",sans-serif; }
a { color:var(--red); }
.bar { position:sticky; top:0; z-index:20; background:#fff; border-bottom:1px solid var(--line);
  box-shadow:0 2px 10px #00000012; padding:10px 26px; display:flex; flex-wrap:wrap; gap:8px 12px;
  align-items:center; }
.bar h1 { margin:0; font-size:18px; letter-spacing:.5px; }
.bar .picked { min-width:280px; flex:1 1 320px; height:34px; padding:0 10px;
  border:1px solid var(--line); background:#fff; font:13px/34px Consolas,ui-monospace,monospace; }
.bar button { height:34px; padding:0 12px; border:1px solid var(--line); background:#fff;
  color:var(--ink); font:13px/1 inherit; cursor:pointer; }
.bar button:hover { border-color:var(--red); color:var(--red); }
.bar button.main { background:var(--red); border-color:var(--red); color:#fff; }
.bar button[aria-pressed=true] { background:var(--red); border-color:var(--red); color:#fff; }
.bar .stat { font-size:13px; color:var(--grey); }
.bar .stat b { color:var(--red); font-size:15px; }
.lead { padding:20px 26px 0; color:#3B3733; font-size:14px; }
.lead b { color:var(--red); }
.lead ul { margin:6px 0 0; padding-left:20px; color:var(--grey); }
.lead li { margin:2px 0; }
main { padding:18px 26px 80px; }
nav.idx { display:flex; flex-wrap:wrap; gap:6px; margin:14px 0 4px; }
nav.idx a { padding:3px 9px; border:1px solid var(--line); background:#fff; text-decoration:none;
  font-size:13px; color:var(--ink); }
nav.idx a:hover { border-color:var(--red); color:var(--red); }
.fam { margin:26px 0 0; padding:18px 18px 22px; background:#fff; border:1px solid var(--line);
  scroll-margin-top:64px; }
.fam-h { display:flex; justify-content:space-between; align-items:flex-start; gap:18px; flex-wrap:wrap; }
.fam-h h2 { margin:0; font-size:20px; display:flex; align-items:center; gap:10px; }
.fk { display:inline-block; min-width:44px; padding:2px 8px; background:var(--red); color:#fff;
  font:700 15px/1.4 Arial,sans-serif; text-align:center; }
.fam .note { margin:8px 0 0; max-width:1080px; color:#4A4540; font-size:13.5px; }
.fam-tools { display:flex; flex-wrap:wrap; gap:6px; align-items:center; }
.fam-tools .cnt { font-size:13px; color:var(--grey); margin-right:4px; }
.fam-tools .cnt b { color:var(--red); font-size:16px; }
.fam-tools button { height:30px; padding:0 10px; border:1px solid var(--line); background:#fff;
  font:12.5px/1 inherit; cursor:pointer; }
.fam-tools button:hover { border-color:var(--red); color:var(--red); }
.fam-tools button[aria-pressed=true] { background:var(--red); border-color:var(--red); color:#fff; }
.sug { margin:10px 0 0; font-size:13px; color:var(--grey); }
.sug b { color:var(--red); }
.grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(min(620px,100%),1fr));
  gap:16px; margin-top:14px; }
.card { border:1px solid var(--line); background:#fff; padding:12px 12px 10px; min-width:0; }
.card.keep { border-color:var(--red); box-shadow:0 0 0 1px var(--red) inset; }
.card-h { display:flex; justify-content:space-between; align-items:baseline; gap:8px; }
.card-h .pick { display:flex; align-items:center; gap:8px; cursor:pointer; font-size:15px; }
.card-h input { width:16px; height:16px; accent-color:var(--red); }
.card-h .code { color:var(--red); font:700 15px Arial,sans-serif; }
.card-h .name { font-weight:700; }
.card-h .kind { color:#8C857E; font-size:12px; white-space:nowrap; }
.card .rel { margin:4px 0 8px; color:#4A4540; font-size:13px; min-height:20px; }
.shot { display:flex; justify-content:center; }
.card .meta { display:grid; grid-template-columns:60px 1fr; gap:2px 8px; margin:8px 0 0;
  font-size:12.5px; color:#4A4540; }
.card .meta dt { color:#8C857E; }
.card .meta dd { margin:0; }
.card details.code { margin-top:6px; }
.card details.code summary { cursor:pointer; color:var(--red); font-size:12.5px; }
.card details.code pre { max-height:240px; overflow:auto; margin:6px 0 0; padding:8px 10px;
  background:#FBFBFB; border:1px solid #EDEDED; font:11.5px/1.5 Consolas,ui-monospace,monospace; }
.card.hide, body.onlynew .card[data-batch="old"], body.onlynew .fam[data-kind="old"] { display:none; }
body.only .fam { display:none; }
body.only .fam.on { display:block; }
.print { margin:24px 0 0; padding:16px 18px; background:#fff; border:1px dashed var(--line);
  font-size:13.5px; }
.print h3 { margin:0 0 6px; font-size:15px; }
.print ol { margin:6px 0 0; padding-left:20px; color:#4A4540; }
.print code { background:#F3F1EE; padding:1px 4px; font-size:12.5px; }
@media (max-width:700px) {
  .grid { grid-template-columns:1fr; }
  .bar { padding:8px 12px; }
  main, .lead { padding-left:12px; padding-right:12px; }
}
</style>
</head>
<body>
<div class="bar">
  <h1>组件库选拔台 · __TOTAL__ 个正式组件</h1>
  <span class="stat">勾选 = 保留；不勾 = 可删。<b id="kept">0</b> 保留 / <span id="total">__TOTAL__</span> 总数</span>
  <input class="picked" id="picked" readonly aria-label="保留的组件代号" placeholder="勾选后这里汇总代号">
  <button type="button" class="main" id="copy">复制代号</button>
  <button type="button" id="exportBtn">导出 .txt</button>
  <button type="button" id="sugBtn">只看建议保留</button>
  <button type="button" id="batchBtn">只看 2026-12 新增 __NEW_COUNT__ 个</button>
  <button type="button" id="clearBtn">全部清空</button>
</div>
<div class="lead">
  <p><b>怎么用</b>：这里把正式库里的 __TOTAL__ 个组件按「同一套骨架 / 肉眼难分」分成
  __FAMILY_COUNT__ 族。勾选你想留下的，取消勾选的就是同意删除；改完点「复制代号」把清单发给我，
  我按清单删除组件，并把留下的族写成「适用 / 不适用」，避免以后再撞。</p>
  <ul>
    <li>带<b>红框</b>的是我建议保留的代表（每族 1–3 个）——只是建议，可以改。</li>
    <li>每张卡下面是 1280×720 的真实渲染，缩到 50% 显示；「HTML 骨架」可以展开看结构。</li>
    <li>原有 36 个在 O1–O4，流程与决策 19 个在 N1–N12，第四批 12 个在 D1–D4，DN 在 D5，SF 在 S1，AG 在 D6，BF / IP / TC 在 C1；SW / PF / PE 在 A1，SC 在 D7。</li>
  </ul>
  <nav class="idx" aria-label="跳到各族">__INDEX__</nav>
</div>
<main>
<!--SECTIONS-->
  <div class="print">
    <h3>确认后我会做的事</h3>
    <ol>
      <li>按你的清单删除未保留的组件：CSS、校验器 <code>COMPONENT_MAP</code> / <code>FLOW_SKELETON</code>、
        Prompt 白名单行、Playbook 段落、选型册与总览条目、README 与路线图。</li>
      <li>每族只留 1 个的，把其余写成该组件的变体说明（<code>--mod</code>），并在「不适用」里写清
        什么时候用哪个。</li>
      <li>重新检查校验器、组件骨架、选型册与渲染结果，把正式组件数同步到 README 与路线图。</li>
    </ol>
  </div>
</main>
<script>
const fit = () => {
  for (const sl of document.querySelectorAll('.sl')) {
    sl.firstElementChild.style.transform = 'scale(' + sl.clientWidth / 1280 + ')';
  }
};
addEventListener('resize', fit);
addEventListener('load', fit);
fit();

const KEY = 'my-ppt:selection-board:v1';
const cards = [...document.querySelectorAll('.card')];
const picked = document.getElementById('picked');
const kept = document.getElementById('kept');
const fams = [...document.querySelectorAll('.fam')];
let onlyKey = null, sug = false, onlyNew = false;

let state = null;
try { state = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch {}
if (!state || state.v !== 'v1' || !state.on || typeof state.on !== 'object') {
  state = { v: 'v1', on: {} };
}
// 新增正式组件时沿用既有勾选，同时为新卡初始化建议状态。
for (const c of cards) {
  if (!(c.dataset.code in state.on)) state.on[c.dataset.code] = c.dataset.keep === '1';
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch {} }
function sync() {
  const on = [];
  for (const c of cards) {
    const box = c.querySelector('input');
    box.checked = !!state.on[c.dataset.code];
    c.classList.toggle('keep', box.checked);
    c.classList.toggle('hide', sug && c.dataset.keep !== '1');
    if (box.checked) on.push(c.dataset.code);
  }
  picked.value = on.join(' ');
  kept.textContent = on.length;
  document.body.classList.toggle('only', !!onlyKey);
  document.body.classList.toggle('onlynew', onlyNew);
  for (const f of fams) f.classList.toggle('on', f.dataset.fam === onlyKey);
  save();
}
for (const c of cards) {
  c.querySelector('input').onchange = e => { state.on[c.dataset.code] = e.target.checked; sync(); };
}
document.getElementById('copy').onclick = async () => {
  const btn = document.getElementById('copy');
  try { await navigator.clipboard.writeText(picked.value); btn.textContent = '已复制'; }
  catch { picked.select(); btn.textContent = '请按 Ctrl+C'; }
  setTimeout(() => btn.textContent = '复制代号', 1600);
};
document.getElementById('exportBtn').onclick = () => {
  const rows = cards.filter(c => c.querySelector('input').checked)
    .map(c => c.dataset.code + ' ' + c.querySelector('.name').textContent);
  const head = '# 保留 ' + rows.length + ' 个 / 共 ' + cards.length + ' 个\\n';
  const url = URL.createObjectURL(new Blob([head + rows.join('\\n') + '\\n'],
    { type: 'text/plain;charset=utf-8' }));
  const a = document.createElement('a');
  a.href = url; a.download = 'component-selection.txt'; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 0);
};
document.getElementById('clearBtn').onclick = () => {
  for (const c of cards) state.on[c.dataset.code] = false;
  sync();
};
document.getElementById('sugBtn').onclick = e => {
  sug = !sug;
  e.currentTarget.setAttribute('aria-pressed', sug);
  e.currentTarget.textContent = sug ? '显示全部' : '只看建议保留';
  sync();
};
document.getElementById('batchBtn').onclick = e => {
  onlyNew = !onlyNew;
  e.currentTarget.setAttribute('aria-pressed', onlyNew);
  e.currentTarget.textContent = onlyNew ? '显示全部 __TOTAL__ 个' : `只看 2026-12 新增 ${__NEW_COUNT__} 个`;
  sync();
};
for (const btn of document.querySelectorAll('[data-fam-all]')) {
  btn.onclick = () => {
    for (const c of cards) if (c.dataset.fam === btn.dataset.famAll) state.on[c.dataset.code] = true;
    sync();
  };
}
for (const btn of document.querySelectorAll('[data-fam-none]')) {
  btn.onclick = () => {
    for (const c of cards) if (c.dataset.fam === btn.dataset.famNone) state.on[c.dataset.code] = false;
    sync();
  };
}
for (const btn of document.querySelectorAll('[data-fam-open]')) {
  btn.onclick = () => {
    const key = btn.dataset.famOpen;
    onlyKey = (onlyKey === key) ? null : key;
    for (const b of document.querySelectorAll('[data-fam-open]')) {
      b.setAttribute('aria-pressed', b.dataset.famOpen === onlyKey ? 'true' : 'false');
    }
    if (onlyKey) document.getElementById(key).scrollIntoView({ behavior: 'instant', block: 'start' });
    sync();
  };
}
sync();
</script>
</body>
</html>
"""


def main() -> int:
    page = build()
    for dest in (OUT, SITE_OUT):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
    total = sum(len(f["members"]) for f in FAMILIES)
    print(f"{len(OLD) + len(NEW)} 个正式组件 → {len(FAMILIES)} 族，共 {total} 张卡")
    print(f"同步 {OUT.relative_to(ROOT)} 和 {SITE_OUT.relative_to(ROOT)} ({len(page) / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
