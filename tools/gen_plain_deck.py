# -*- coding: utf-8 -*-
"""Plain Markdown inputs -> registered layouts/components -> validated, offline HTML deck.

The prose inputs remain free of layout and component configuration. This is a
content-aware, deterministic compiler for the current ten-page brief; it does
not call a model API, fabricate missing quantities, or reuse previously rendered
pages. Every bullet must be consumed, and the original page is included in a
collapsible source panel in the merged deliverable.

    python -m tools.gen_plain_deck --in inputs/v2 --out out/composed
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from bs4 import BeautifulSoup
from myppt.layouts import compose, LAYOUTS
from tools.validate import COMPONENT_MAP, check

ROOT = Path(__file__).resolve().parent.parent
ESC = html.escape
FONT = '"Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", sans-serif'
FILL = 'flex:1 1 auto;min-height:0;min-width:0;'


@dataclass
class PageInput:
    filename: str
    title: str
    summary: str
    bullets: dict[str, str]
    data: list[str]
    page: int
    total: int
    raw: str
    used: set[str] = field(default_factory=set)

    def take(self, key: str) -> str:
        if key not in self.bullets:
            raise ValueError(f'{self.filename}: missing content field {key}')
        self.used.add(key)
        return self.bullets[key]

    def rows(self, *keys: str) -> list[tuple[str, str]]:
        return [(key, self.take(key)) for key in keys]

    @property
    def data_text(self) -> str:
        return '\n'.join(self.data)

    def match(self, pattern: str, source: str | None = None, group: int = 1) -> str:
        m = re.search(pattern, self.data_text if source is None else source)
        if not m:
            raise ValueError(f'{self.filename}: source data no longer matches {pattern}')
        return m.group(group)


def parse_input(text: str, filename: str = 'page.md') -> PageInput:
    text = text.lstrip('\ufeff').replace('\r\n', '\n').strip() + '\n'
    pattern = re.compile(
        r'\A## (?P<title>[^\n]+)\n\n一句话总结：(?P<summary>[^\n]+)\n\n'
        r'(?P<bullets>(?:- [^\n]+\n)+)\n【本页图表数据】\n(?P<data>.+?)\n\n'
        r'【第 (?P<page>\d+) 页 / 共 (?P<total>\d+) 页】\n\Z', re.S)
    m = pattern.fullmatch(text)
    if not m:
        raise ValueError(f'{filename}: expected title / summary / bullets / chart data / page number')
    bullets = {}
    for line in m['bullets'].splitlines():
        if '：' not in line[2:]:
            raise ValueError(f'{filename}: each bullet needs a label and a full-width colon')
        key, value = line[2:].split('：', 1)
        if key in bullets or not value.strip():
            raise ValueError(f'{filename}: duplicate or empty bullet {key}')
        bullets[key.strip()] = value.strip()
    page, total = int(m['page']), int(m['total'])
    if not 1 <= page <= total:
        raise ValueError(f'{filename}: invalid page number')
    if len(m['title']) > 22:
        raise ValueError(f'{filename}: title exceeds the registered shell limit of 22 characters')
    return PageInput(filename, m['title'], m['summary'], bullets,
                     [s.strip() for s in m['data'].splitlines() if s.strip()],
                     page, total, text)


# Registered primitives: complete skeletons, no new page component classes.
def heading(text: str) -> str:
    return f'<div class="section-title" style="margin-bottom:12px;">{ESC(text)}</div>'


def panel(content: str, title: str = '', padding: str = '20px 22px') -> str:
    return ('<div class="layout-panel" style="' + FILL +
            'display:flex;flex-direction:column;padding:' + padding + ';">' +
            (heading(title) if title else '') + content + '</div>')


def note(text: str) -> str:
    return '<div class="ppt-note" style="margin-top:10px;">' + ESC(text) + '</div>'


def callout(text: str, strong: bool = False) -> str:
    return ('<div class="ppt-callout' + (' ppt-callout--strong' if strong else '') +
            '" style="margin-top:12px;"><span>' + ESC(text) + '</span></div>')


def numlist(rows: list[tuple[str, str]], rail: bool = False, cols: bool = False,
            compact: bool = False) -> str:
    cls = 'ppt-numlist' + (' ppt-numlist--rail' if rail else '') + (' ppt-numlist--cols' if cols else '')
    items = []
    for i, (name, desc) in enumerate(rows, 1):
        no_style = ' style="width:24px;font-size:11px;border-width:1px;"' if compact else ''
        item_style = (' style="padding:4px 0;gap:8px;flex:1 1 28%;min-height:0;"' if cols else ' style="padding:4px 0;gap:8px;"') if compact else ''
        name_style = ' style="font-size:14px;"' if compact else ''
        items.append(f'<div class="ppt-numlist__item"{item_style}>'
                     f'<div class="ppt-numlist__no"{no_style}>{i:02d}</div>'
                     '<div class="ppt-numlist__body">'
                     f'<div class="ppt-numlist__name"{name_style}>{ESC(name)}</div>'
                     + (f'<div class="ppt-numlist__desc">{ESC(desc)}</div>' if desc else '') +
                     '</div></div>')
    return f'<div class="{cls}">' + ''.join(items) + '</div>'


def numwall(rows: list[tuple[str, str, str]], strip: bool = False,
            vertical: bool = False, large: bool = False) -> str:
    cls = 'ppt-numwall' + (' ppt-numwall--strip' if strip else '')
    st = 'flex-direction:column;gap:12px;' if vertical else ''
    items = []
    for i, (value, unit, label) in enumerate(rows):
        item_style = ' style="padding:0;border:0;"' if vertical else ''
        value_style = ' style="font-size:48px;"' if large else ''
        items.append(f'<div class="ppt-numwall__item"{item_style}>'
                     f'<div class="ppt-numwall__num"{value_style}>{ESC(value)}'
                     f'<span class="ppt-numwall__unit">{ESC(unit)}</span></div>'
                     f'<div class="ppt-numwall__label">{ESC(label)}</div></div>')
    return f'<div class="{cls}" style="{st}">' + ''.join(items) + '</div>'


def timeline(rows: list[tuple[str, str, str]]) -> str:
    items = []
    for i, (date, name, desc) in enumerate(rows, 1):
        items.append(f'<div class="ppt-data-timeline__item" style="{FILL}">'
                     f'<span class="ppt-data-timeline__node">{i}</span>'
                     '<div class="ppt-data-timeline__body">'
                     f'<div class="ppt-data-timeline__time">{ESC(date)}</div>'
                     f'<div class="ppt-data-timeline__title">{ESC(name)}</div>'
                     f'<div class="ppt-data-timeline__desc">{ESC(desc)}</div></div></div>')
    return f'<div class="ppt-data-timeline" style="{FILL}">' + ''.join(items) + '</div>'


def arch(layers: list[tuple[str, list[tuple[str, str]]]], label_width: str = '58pt') -> str:
    result = []
    for label, cells in layers:
        content = ''.join('<div class="ppt-arch__cell"><div class="ppt-arch__name">'
                          + ESC(name) + '</div><div class="ppt-arch__desc">'
                          + ESC(desc) + '</div></div>' for name, desc in cells)
        result.append('<div class="ppt-arch__layer"><div class="ppt-arch__label">'
                      + ESC(label) + '</div><div class="ppt-arch__cells">' + content + '</div></div>')
    return f'<div class="ppt-arch" style="{FILL}--arch-label-w:{label_width};">' + \
           '<div class="ppt-arch__main">' + ''.join(result) + '</div></div>'


def tree(root: str, leaves: list[tuple[str, str]]) -> str:
    parts = []
    for name, desc in leaves:
        parts.append('<div class="ppt-tree__leaf"><div class="ppt-tree__box">'
                     '<div class="ppt-tree__name">' + ESC(name) + '</div>'
                     '<div class="ppt-tree__desc">' + ESC(desc) + '</div></div></div>')
    return ('<div class="ppt-tree" style="flex:0 0 auto;margin:0 0 12px;--stem:7pt;">'
            '<div class="ppt-tree__root">' + ESC(root) + '</div><div class="ppt-tree__stem"></div>'
            '<div class="ppt-tree__branches">' + ''.join(parts) + '</div></div>')


def steps(rows: list[tuple[str, str]]) -> str:
    return f'<div class="ppt-capability-steps" style="{FILL}">' + ''.join(
        '<div class="ppt-capability-steps__step" style="display:flex;flex-direction:column;">'
        '<span class="ppt-capability-steps__stage">' + ESC(name) + '</span>'
        '<span class="ppt-capability-steps__gain">' + ESC(desc) + '</span></div>'
        for name, desc in rows) + '</div>'


def flow(names: list[str]) -> str:
    return '<div class="ppt-flow" style="flex:0 0 auto;margin:14px 0;">' + ''.join(
        '<div class="ppt-flow__node"><span class="ppt-flow__step">' + str(i) + '</span>'
        '<div class="ppt-flow__title">' + ESC(name) + '</div></div>'
        for i, name in enumerate(names, 1)) + '</div>'


# No quantitative scale is supplied for the budget. ECharts draws equal-size
# qualitative rows, not bars, pie sectors, or invented numeric rank weights.
def ordinal_chart(doc: PageInput, rows: list[tuple[str, str]]) -> tuple[str, str]:
    cid = f'budgetOrder{doc.page:02d}'
    payload = []
    for name, text in rows:
        rank, sep, detail = text.partition('；')
        payload.append({'name': name, 'rank': rank, 'detail': detail if sep else ''})
    fallback = numlist(rows)
    chart = (f'<div class="chart-box" style="{FILL}">'
             f'<div class="chart-dom" id="{cid}" role="img" '
             'aria-label="预算方向序位示意，仅表达原文相对次序，不表示金额或精确占比" '
             f'style="display:flex;flex-direction:column;">{fallback}</div>'
             '<div class="text-xs" style="padding-top:10px;">数据来源：'
             + ESC('inputs/v2/' + doc.filename) + '。等宽排列仅表示原文序位，不表示金额或比例。</div></div>')
    data_json = json.dumps(payload, ensure_ascii=False).replace('<', '\\u003c')
    script = '''<script>
(function(){
  function mount(){
    var el=document.getElementById(CID); if(!el || !window.echarts) return;
    var data=DATA;
    el.innerHTML='';
    var chart=echarts.init(el,null,{renderer:'canvas'});
    window.charts=window.charts||[]; window.charts.push(chart);
    function draw(){
      var w=chart.getWidth(), h=chart.getHeight(), gap=12, row=(h-gap*3)/4, graphics=[];
      data.forEach(function(item,i){
        var y=i*(row+gap), accent=i===0;
        graphics.push({type:'rect',shape:{x:0,y:y,width:w,height:row,r:2},
          style:{fill:accent?'#FFF5F3':'#FFFFFF',stroke:'#C2C2C2',lineWidth:1}});
        graphics.push({type:'rect',shape:{x:0,y:y,width:4,height:row},style:{fill:accent?'#C00000':'#C2C2C2'}});
        graphics.push({type:'text',style:{x:22,y:y+row*.28,text:item.name,fill:'#1D1D1A',
          fontFamily:'Microsoft YaHei, PingFang SC, sans-serif',fontSize:19,fontWeight:700,textVerticalAlign:'middle'}});
        graphics.push({type:'text',style:{x:w-22,y:y+row*.28,text:item.rank,fill:accent?'#C00000':'#666666',
          fontFamily:'Microsoft YaHei, PingFang SC, sans-serif',fontSize:15,fontWeight:700,textAlign:'right',textVerticalAlign:'middle'}});
        graphics.push({type:'text',style:{x:22,y:y+row*.59,width:w-44,text:item.detail,fill:'#666666',
          fontFamily:'Microsoft YaHei, PingFang SC, sans-serif',fontSize:14,lineHeight:21,overflow:'break',textVerticalAlign:'top'}});
      });
      chart.setOption({animation:false,graphic:graphics},true);
    }
    draw(); chart.on('finished',function(){el.dataset.rendered='true';});
    el.dataset.rendered='true';
    if(window.ResizeObserver){ new ResizeObserver(function(){chart.resize();draw();}).observe(el); }
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
})();
</script>'''.replace('CID', json.dumps(cid)).replace('DATA', data_json)
    return chart, script


@dataclass
class PagePlan:
    layout: str
    kicker: str
    slots: dict[str, str]
    weights: tuple[float, ...] | None = None
    scripts: str = ''


def customer_page(d: PageInput) -> PagePlan:
    established, listed = d.take('成立'), d.take('上市')
    dates = re.findall(r'\d{4} 年 \d{1,2} 月 \d{1,2} 日', established + '；' + listed)
    if len(dates) != 3:
        raise ValueError('Customer timeline requires the three complete source dates')
    metrics = [
        (d.match(r'对公客户\s+([\d,]+)\s*万户'), '万户', '对公客户 · ' + d.match(r'客户规模（([^）]+)）')),
        (d.match(r'2025 年末对公客户\s+([\d,]+)\s*万户'), '万户', '对公客户 · 2025 年末'),
        (d.match(r'半年净增对公客户\s+([\d,]+)\s*万户'), '万户', '半年净增对公客户'),
        ('约' + d.match(r'个人客户约\s*([\d.]+)\s*亿户'), '亿户', '个人客户'),
    ]
    detail = numlist(d.rows('定位', '产品矩阵', '客户分层', '服务理念'), rail=True)
    detail += callout(d.take('结论'))
    tl = timeline([(dates[0], '成立', '国有大型商业银行起步'),
                   (dates[1], '股份制改制', '整体改制为股份有限公司'),
                   (dates[2], 'A+H 两地上市', '两地同日挂牌，A 股代码 ' + d.match(r'A 股代码\s*(\d+)', listed))])
    return PagePlan('briefing', '客户基础', {'metrics': numwall(metrics, strip=True),
        'detail': panel(detail, '客户与业务基础'), 'context': panel(tl, '沿革与上市')})


def scale_page(d: PageInput) -> PagePlan:
    asset = d.take('资产规模')
    people = d.take('人力资源')
    metrics = [
        ('超' + d.match(r'超\s*([\d.]+)\s*万亿元', asset), '万亿元量级', '总资产 · 截至 6 月末 / 年份未注明'),
        ('约' + d.match(r'约\s*([\d.]+)\s*万人', people), '万人', '金融科技人员 · 2024 口径；人才储备同业领先'),
        ('约' + d.match(r'约\s*([\d.]+)%', people), '%', '占全行员工 · 2024 口径'),
        (d.match(r'注册资本：\s*([\d.]+)\s*亿元'), '亿元', '华商银行注册资本'),
    ]
    left = numlist(d.rows('网络布局', '控股机构', '行业赛道'))
    left += note(asset)
    right = numlist(d.rows('市场地位', '关键动态', '社会声誉'))
    right += callout(d.take('结论'))
    return PagePlan('overview', '经营实力', {'overview':panel(numwall(metrics), padding='10px 22px'),
                    'left':panel(left,'服务网络与行业角色'), 'right':panel(right,'竞争地位与社会声誉')}, (1.05,2.5))


def quality_page(d: PageInput) -> PagePlan:
    asset, quality, charge = d.take('总资产'), d.take('资产质量'), d.take('核销力度')
    value = '约' + d.match(r'约\s*([\d.]+)%', quality) + '%'
    ring = ('<div class="ppt-metric-ring ppt-metric-ring--down" style="--ring-size:192px;">'
            '<div class="ppt-metric-ring__dial"><span class="ppt-metric-ring__label">不良贷款率</span>'
            '<span class="ppt-metric-ring__value">' + ESC(value) + '</span></div>'
            '<div class="ppt-metric-ring__caption">不良贷款率稳步下降</div></div>')
    metric = numwall([('超'+d.match(r'超\s*([\d.]+)\s*万亿元',asset),'万亿元量级',asset),
                      ('数百','亿元',charge)], vertical=True)
    main = '<div class="row" style="'+FILL+'align-items:center;gap:28px;">'+ring+metric+'</div>'
    main += callout(d.take('结论'))
    main += note('数据来源：inputs/v2/'+d.filename+'；原文未提供历史序列及拨备指标的精确值。')
    provisions = numlist(d.rows('拨备覆盖','拨贷水平'))
    revenue = d.take('条线营收')
    names = revenue.split('四大条线')[0].split('、')
    revenues = numlist([(name,'营收正增长') for name in names], cols=True)
    revenues += note('仅表示增长方向；原文未披露各条线的营收增幅。')
    return PagePlan('feature','资产质量',{'feature':panel(main,'规模增长与资产质量改善'),
        'evidence':panel(provisions,'风险抵补能力'), 'impact':panel(revenues,'四大条线 · 全部正增长')})


def budget_page(d: PageInput) -> PagePlan:
    rows = d.rows('金融科技','渠道建设','基础设施','专项预算')
    chart, script = ordinal_chart(d,rows)
    side = numwall([('百亿级','','2025 年度新增固定资产投资预算')],strip=True)
    side += numlist(d.rows('区域战略','建设节点'))
    side += callout(d.take('结论'))
    side += note(d.take('口径'))
    return PagePlan('sidebar','投资预算',{'main':panel(chart,'预算投向 · 原文序位与量级'),
        'aside':panel(side,'建设重点与决策口径',padding='16px 18px')},scripts=script)


def businesses_page(d: PageInput) -> PagePlan:
    keys=['公司金融','个人金融','金融市场','普惠 · 乡村振兴','养老 · 绿色金融','跨境 · 国际化']
    icons=['catalog','share','analysis','policy','quality','appgrid']
    slots={}
    conclusion=d.take('结论')
    for i,(slot,key,icon) in enumerate(zip(['one','two','three','four','five','six'],keys,icons),1):
        text=d.take(key)
        top=('<div class="row" style="align-items:center;gap:12px;margin-bottom:14px;">'
             f'<div class="ppt-icon ppt-icon--{icon} ppt-icon--ink" style="--icon-size:30px;" aria-hidden="true"></div>'
             f'<div class="section-title" style="font-size:18px;border:0;padding:0;">{ESC(key)}</div>'
             f'<span class="text-xs" style="margin-left:auto;">{i:02d}</span></div>')
        if i in (1,2):
            value=d.match(r'(?:约|超)\s*([\d,.]+)\s*(?:万|亿)',text)
            unit='万户' if i==1 else '亿户'
            label='对公客户' if i==1 else '个人客户'
            big=numwall([(('约' if i==1 else '超')+value,unit,label)])
        elif i in (4,5):
            big=numwall([('数万','亿元量级','小微与涉农贷款' if i==4 else '绿色贷款余额')])
        else:
            big=''
        content=top+big+'<div class="ppt-quote" style="margin-top:12px;">'
        content+='<div class="ppt-quote__text">'+ESC(text)+'</div></div>'
        if i==6: content+=note(conclusion)
        slots[slot]=panel(content,padding='18px 20px')
    return PagePlan('sixup','业务板块',slots)


def strategy_page(d: PageInput) -> PagePlan:
    region=d.rows('区域布局','示范分行')
    region.append(('实施口径',d.data[-1].removeprefix('口径说明：').split('；')[0]))
    groups=[('区域战略',region),
            ('运营新布局',d.rows('数据运营','生态拓展','落地协同')),
            ('风险战略',d.rows('风险理念','风险处置','风险抵补'))]
    pillars=[]
    for name,rows in groups:
        parts=''.join('<span style="flex:1 1 auto;min-height:0;"><b style="display:block;margin-bottom:5px;">'+ESC(k)+'</b>'+ESC(v)+'</span>' for k,v in rows)
        pillars.append('<div class="ppt-house__pillar" style="justify-content:flex-start;gap:20px;padding:24px 22px;"><b style="font-size:22px;">'+ESC(name)+'</b>'+parts+'</div>')
    house=(f'<div class="ppt-house" style="{FILL}justify-content:flex-start;">'
        '<div class="ppt-house__roof"><b>业务拓展与数字化转型</b><small>区域、运营、风险三项支撑协同</small></div>'
        f'<div class="ppt-house__pillars" style="{FILL}">'+''.join(pillars)+'</div>'
        '<div class="ppt-house__base"><b>共同支撑</b><span>'+ESC(d.take('结论'))+'</span></div></div>')
    house+=note(d.take('口径'))
    return PagePlan('focus','战略支撑',{'main':panel(house,padding='0')})


def technology_page(d: PageInput) -> PagePlan:
    top=steps(d.rows('e-ICBC','d-ICBC','AI-ICBC'))
    left=numlist(d.rows('算力底座','算法与模型','数据能力','投入与人才'))
    conclusion=d.take('结论')
    metrics=[(d.match(r'(\d+)\s*余个领域',conclusion)+'余','个','覆盖业务领域'),
             (d.match(r'(\d+)\s*余个场景',conclusion)+'余','个','大模型赋能场景'),
             ('超'+d.match(r'超\s*(\d+)\s*亿次',conclusion),'亿次','累计调用量')]
    right=numwall(metrics,strip=True)+numlist(d.rows('新技术应用','安全运营'))
    right+=note('不同指标分别披露，不作统一尺度比较。三个演进阶段的起止年份未在原文给出。')
    return PagePlan('overview','科技强行',{'overview':panel(top,padding='4px 0'),
        'left':panel(left,'算力、模型与数据底座'), 'right':panel(right,'应用成效与安全运营')},(0.95,2.65))


def governance_page(d: PageInput) -> PagePlan:
    layers=[('规划把关',[('数字金融委员会',d.take('数字金融委员会'))]),
            ('项目评审',[('金融科技推进与评审委员会',d.take('金融科技推进与评审委员会'))]),
            ('架构评审',[('金融科技架构评审会',d.take('金融科技架构评审会'))])]
    main=arch(layers,'66pt')+note('按审议职责归类，不代表三者之间已确认的行政隶属关系。')
    side=numlist(d.rows('数业融合','创新机制','风险管控','工作机制'))+callout(d.take('结论'))
    return PagePlan('sidebar','治理机制',{'main':panel(main,'三类审议机制 · 各守一道关'),
                                        'aside':panel(side,'融合、创新与安全',padding='18px 20px')})


def organization_page(d: PageInput) -> PagePlan:
    total=d.take('总行架构')
    departments=d.take('部门划分').removesuffix('等').split('、')
    main=tree('总行组织框架',[(d.match(r'共有\s*(\d+)\s*个总行部门',total)+' 个','总行部门'),
                            (d.match(r'与\s*(\d+)\s*个总行直属机构',total)+' 个','总行直属机构')])
    main+=heading('总行部门节选')+numlist([(n,'') for n in departments],cols=True,compact=True)
    support=d.take('科技支撑')
    stats=[(d.match(r'在\s*(\d+)\s*个城市',support),'个城市','软件开发中心办公布局'),
           ('约'+d.match(r'约\s*([\d,]+)\s*人',support),'人','软件开发中心员工'),
           ('约'+d.match(r'注册资本约\s*([\d.]+)\s*亿元',support),'亿元','工银科技注册资本')]
    changes=numlist(d.rows('新设部门','数据管理调整','工会机构调整'),rail=True,compact=True)
    tech=numlist(d.rows('科技组织'))+note(d.take('结论'))
    return PagePlan('map-side-two-proofs','组织架构',{'main':panel(main,'总行机构与业务覆盖',padding='14px 18px'),
        'aside':panel(numwall(stats,vertical=True),'科技机构量级',padding='16px 18px'),
        'proof1':panel(changes,'架构变动',padding='12px 18px'),
        'proof2':panel(tech,'科技条线格局',padding='12px 18px')},(2.4,1.2))


def tech_organization_page(d: PageInput) -> PagePlan:
    decisions=d.take('决策层 · 数字金融委员会')
    fintech=d.take('管控层 · 金融科技部')
    data=d.take('管控层 · 数据管理部')
    software=d.take('执行层 · 软件开发中心')
    research=d.take('执行层 · 业务研发中心')
    datacenter=d.take('执行层 · 数据中心')
    company=d.take('科技组织 · 公司与研究院')
    layers=[('决策',[('数字金融委员会',decisions)]),
            ('管控',[('金融科技部',fintech),('数据管理部',data)]),
            ('执行',[('软件开发中心',software),('业务研发中心',research),('数据中心',datacenter)]),
            ('组织单元',[('工银科技','注册资本约 '+d.match(r'注册资本约\s*([\d.]+)\s*亿元',company)+' 亿元'),
                       ('研究院','纳入科技条线组织格局')])]
    main=arch(layers,'50pt')+note('按原文职责组织展示；工银科技注册资本不对应研究院。')
    leaders=numlist(d.rows('董事长','行长','副行长团队 · 高级业务总监'))
    chain=d.take('全链路')
    end=flow(['需求','研发','架构'])+note(chain)+callout(d.take('结论'))
    return PagePlan('feature','科技组织',{'feature':panel(main,'决策、管控与执行分工',padding='16px 18px'),
        'evidence':panel(leaders,'管理层责任',padding='16px 18px'),
        'impact':panel(end,'全链路衔接',padding='16px 18px')})


def plan_page(d: PageInput) -> PagePlan:
    """Select from actual content fields, not from a fixed page-number lookup."""
    keys=set(d.bullets)
    routes=[({'成立','上市'},customer_page),
            ({'金融科技','渠道建设','专项预算'},budget_page),
            ({'公司金融','个人金融','普惠 · 乡村振兴'},businesses_page),
            ({'区域布局','风险处置','数据运营'},strategy_page),
            ({'e-ICBC','d-ICBC','AI-ICBC'},technology_page),
            ({'数字金融委员会','金融科技架构评审会'},governance_page),
            ({'总行架构','部门划分'},organization_page),
            ({'决策层 · 数字金融委员会','管控层 · 金融科技部'},tech_organization_page),
            ({'资产质量','拨备覆盖'},quality_page),
            ({'资产规模','控股机构','社会声誉'},scale_page)]
    candidates=[fn for required,fn in routes if required<=keys]
    if len(candidates)!=1:
        raise ValueError(f'{d.filename}: no unambiguous supported content profile')
    result=candidates[0](d)
    if keys-d.used:
        raise ValueError(f'{d.filename}: unrepresented bullets: {sorted(keys-d.used)}')
    return result


def build_body(d: PageInput) -> tuple[str, dict]:
    d.used.clear()
    plan=plan_page(d)
    inner=''.join('<div data-slot="'+ESC(name)+'">'+content+'</div>' for name,content in plan.slots.items())
    body=('<body><div class="slide-container" id="slideContainer" data-page="'+str(d.page)+'">'
          '<div class="content-wrapper" id="slideContent"><div class="slide-header">'
          '<div class="slide-kicker">'+ESC(plan.kicker)+'</div>'
          '<div class="main-title">'+ESC(d.title)+'</div>'
          '<div class="text-sm" style="color:#666666;">'+ESC(d.summary)+'</div></div>'
          '<div class="row row-main" data-layout="'+plan.layout+'">'+inner+'</div>'
          +plan.scripts+'</div></div></body>')
    soup=BeautifulSoup(body,'html.parser')
    used=sorted(code for code,roots in COMPONENT_MAP.items() if any(soup.select_one('.'+root) for root in roots))
    decl=' '.join(code+'=yes' for code in used) or 'none'
    body=body.replace('<body>','<body><!-- components: '+decl+' -->',1)
    composed,chosen=compose(body,plan.layout,row_weights=plan.weights)
    report=check(composed)
    if report.errors:
        raise ValueError(json.dumps({'file':d.filename,'errors':report.errors},ensure_ascii=False))
    metadata={'file':d.filename,'page':d.page,'title':d.title,'kicker':plan.kicker,'layout':chosen,
              'components':used,'bullet_count':len(d.bullets),'consumed_bullets':sorted(d.used),
              'source_sha256':hashlib.sha256(d.raw.encode('utf-8')).hexdigest(),
              'errors':report.errors,'warnings':report.warns,'chart_count':len(soup.select('.chart-dom'))}
    return composed,metadata


SLIDE_CSS = r'''
/* Presentation skin: reuse registered structures, only typography and color. */
.slide-container{font-family:"Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif;color:#1D1D1A}
.slide-container .content-wrapper{padding:30px 44px 22px;gap:14px}
.slide-container .slide-header{gap:6px;border-bottom:1px solid #C2C2C2;padding-bottom:12px}
.slide-container .slide-kicker{font-size:12px;letter-spacing:.18em;color:#C00000}
.slide-container .main-title{font-size:29px;letter-spacing:0;line-height:1.3}
.slide-container .slide-header>.text-sm{font-size:14px;line-height:1.5}
.slide-container [data-layout] .layout-panel{background:#FBFBFB;color:#1D1D1A}
.slide-container .section-title{font-size:15px;color:#1D1D1A;letter-spacing:.02em;border-bottom:1px solid #C2C2C2;padding-bottom:9px;flex:0 0 auto}
.slide-container .ppt-numlist__name{font-size:15px}
.slide-container .ppt-numlist__desc{font-size:14px;line-height:1.5;color:#666666}
.slide-container .ppt-numlist__no{width:28px;border-width:1px;font-size:12px}
.slide-container .ppt-numlist__item{gap:12px}
.slide-container .ppt-numlist--rail .ppt-numlist__name{font-size:15px;flex-basis:84px;color:#1D1D1A}
.slide-container .ppt-numlist--rail .ppt-numlist__body{gap:12px}
.slide-container .ppt-numlist--rail .ppt-numlist__desc{font-size:14px}
.slide-container .ppt-numwall__num{font-size:42px;color:#C00000}
.slide-container .ppt-numwall__unit{font-size:12px;margin-left:5px}
.slide-container .ppt-numwall__label{font-size:13px;line-height:1.55}
.slide-container .ppt-numwall--strip{padding:16px 20px;border-bottom-width:2px}
.slide-container .ppt-numwall--strip .ppt-numwall__num{font-size:36px}
.slide-container .ppt-numwall--strip .ppt-numwall__label{font-size:13px}
.slide-container .ppt-callout{font-size:13px;font-weight:500;line-height:1.6;padding:10px 14px;background:#FFF5F3;flex:0 0 auto}
.slide-container .ppt-note{font-size:11px;line-height:1.5;flex:0 0 auto}
.slide-container .ppt-data-timeline__time{font-size:14px}
.slide-container .ppt-data-timeline__title{font-size:17px}
.slide-container .ppt-data-timeline__desc{font-size:14px;line-height:1.5}
.slide-container .ppt-metric-ring__dial{font-family:inherit}
.slide-container .ppt-arch__label{font-size:14px}
.slide-container .ppt-arch__name{font-size:15px;line-height:1.45}
.slide-container .ppt-arch__desc{font-size:13px;line-height:1.55}
.slide-container .ppt-arch__cell{padding:10px 12px;background:#FFFFFF}
.slide-container .ppt-tree__name{font-size:23px;color:#C00000}
.slide-container .ppt-tree__desc{font-size:13px}
.slide-container .ppt-tree__root{font-size:14px;padding:6px 20px}
.slide-container .ppt-tree__box{padding:7px 12px}
.slide-container [data-layout="sixup"]>.row{border-top:1px solid #C2C2C2}
.slide-container [data-layout="sixup"] .layout-panel{background:#FFFFFF}
.slide-container [data-layout="sixup"] [data-slot]+[data-slot]{border-color:#C2C2C2}
.slide-container [data-layout="sixup"] .ppt-numwall__num{font-size:34px}
.slide-container [data-layout="sixup"] .ppt-quote__text{font-size:14px;line-height:1.65}
.slide-container [data-layout="sixup"] .ppt-quote{padding-left:12px}
.slide-container [data-layout="feature"] [data-slot="evidence"] .layout-panel{justify-content:flex-start}
.slide-container .ppt-house__pillar{background:#FBFBFB}
.slide-container .ppt-house__pillar>span{font-size:13px;line-height:1.6}
.slide-container .ppt-house__pillar>span>b{font-size:14px}
.slide-container .ppt-house__roof{background:#C00000;padding:14px 30px}
.slide-container .ppt-house__base{padding:12px 18px}
.slide-container .ppt-house__base span{line-height:1.6;font-size:13px}
.slide-container .ppt-flow__title{font-size:15px}
.slide-container .ppt-capability-steps__step{padding:16px 18px}
.slide-container .ppt-capability-steps__stage{font-size:23px}
.slide-container .ppt-capability-steps__gain{font-size:15px;line-height:1.5}
'''

VIEWER_CSS = r'''
:root{color-scheme:light;--deck-red:#C00000;--deck-ink:#1D1D1A;--deck-line:#D8D8D5}
html{scroll-behavior:smooth;scroll-padding-top:0}
body.deck-viewer{display:block;background:#F2F2F0;padding:0;margin:0;color:var(--deck-ink);font-family:"Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif;font-weight:400}
.deck-bar{position:sticky;top:0;z-index:20;background:#FFFFFF;border-bottom:1px solid var(--deck-line);padding:15px max(24px,calc((100% - 1280px)/2));display:flex;align-items:center;gap:18px}
.deck-brand{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;white-space:nowrap}
.deck-mark{display:block;width:8px;height:22px;background:var(--deck-red)}
.deck-version{font-size:11px;border:1px solid var(--deck-line);padding:3px 7px;letter-spacing:.08em;color:#666666}
.deck-controls{display:flex;align-items:center;gap:10px;margin-left:auto}
.deck-controls button,.deck-controls select{font:inherit;font-size:12px;color:var(--deck-ink);border:1px solid #C2C2C2;border-radius:3px;background:#FFFFFF;padding:7px 12px;cursor:pointer}
.deck-controls button:hover{border-color:var(--deck-red);color:var(--deck-red)}
.deck-controls select{max-width:240px}
.deck-status{color:#666666;font-size:12px;font-variant-numeric:tabular-nums;white-space:nowrap}
.deck-intro{max-width:1280px;margin:0 auto;padding:36px 0 24px}
.deck-eyebrow{font-size:11px;letter-spacing:.2em;color:#C00000;font-weight:700;margin-bottom:10px}
.deck-intro h1{font-size:27px;line-height:1.5;font-weight:700;margin:0 0 9px;letter-spacing:-.02em}
.deck-intro p{font-size:13px;color:#666666;line-height:1.7;margin:0}
.deck-nav{display:flex;gap:8px;margin-top:22px;overflow-x:auto;padding-bottom:5px}
.deck-nav a{display:flex;gap:8px;align-items:center;flex:1 0 auto;text-decoration:none;color:#666666;font-size:12px;border:1px solid var(--deck-line);padding:9px 12px;background:#FFFFFF;border-radius:3px}
.deck-nav a b{font-size:12px;font-weight:600;color:#1D1D1A}
.deck-nav a:hover,.deck-nav a[aria-current="page"]{color:#C00000;border-color:#C00000;background:#FFF5F3}
.deck-pages{max-width:1280px;margin:0 auto}
.deck-page{margin:0 0 38px;scroll-margin-top:84px}
.deck-page-heading{display:flex;align-items:baseline;gap:12px;padding:0 2px 8px;font-size:12px;color:#666666}
.deck-page-heading strong{font-size:13px;color:#1D1D1A;font-variant-numeric:tabular-nums}
.deck-page-heading span:last-child{margin-left:auto;font-size:11px;letter-spacing:.03em}
.slide-viewport{width:100%;aspect-ratio:16/9;position:relative;background:#FFFFFF;box-shadow:0 3px 16px #1D1D1A0A;overflow:hidden}
.slide-viewport>.slide-container{position:absolute;left:0;top:0;transform-origin:top left;border:0}
.deck-source{border:1px solid var(--deck-line);border-top:0;background:#FAFAF8}
.deck-source summary{cursor:pointer;padding:10px 15px;font-size:11px;color:#777777;user-select:none}
.deck-source[open] summary{border-bottom:1px solid var(--deck-line);color:#1D1D1A}
.deck-source pre{font-family:inherit;white-space:pre-wrap;overflow-wrap:anywhere;font-size:13px;line-height:1.85;padding:20px 24px;margin:0;color:#444444}
.deck-end{border-top:1px solid var(--deck-line);padding:22px 0 36px;font-size:12px;color:#777777;display:flex;justify-content:space-between;gap:20px}
.deck-viewer.actual-size .deck-pages{max-width:none;width:1280px;margin-left:24px}
.deck-viewer.actual-size .slide-viewport{width:1280px}
@media(max-width:1340px){.deck-intro,.deck-pages{margin-left:24px;margin-right:24px}.deck-end{margin-left:24px;margin-right:24px}}
@media(max-width:700px){.deck-bar{padding:12px 14px;gap:8px;flex-wrap:wrap}.deck-brand{font-size:12px}.deck-version{font-size:10px}.deck-controls{gap:6px}.deck-controls select{max-width:110px}.deck-controls button{padding:6px 8px}.deck-status{display:none}.deck-intro{padding:24px 0 18px}.deck-intro h1{font-size:22px}.deck-intro,.deck-pages{margin-left:12px;margin-right:12px}.deck-page{margin-bottom:24px}.deck-page-heading span:last-child{display:none}.deck-nav a{padding:8px 10px}.deck-source pre{font-size:12px;padding:16px}.deck-end{margin-left:12px;margin-right:12px;font-size:11px;display:block}}
@media print{@page{size:1280px 720px;margin:0}html,body.deck-viewer{margin:0;padding:0;background:#FFFFFF}.deck-bar,.deck-intro,.deck-page-heading,.deck-source,.deck-end{display:none!important}.deck-pages{margin:0!important;width:1280px!important;max-width:none!important}.deck-page{margin:0!important;break-after:page;page-break-after:always}.deck-page:last-child{break-after:auto}.slide-viewport{width:1280px!important;height:720px!important;aspect-ratio:auto;box-shadow:none}.slide-viewport>.slide-container{transform:none!important}}
'''

VIEWER_JS = r'''
(function(){
  const pages=Array.from(document.querySelectorAll('.deck-page'));
  const select=document.getElementById('pageSelect');
  const status=document.getElementById('pageStatus');
  const links=Array.from(document.querySelectorAll('.deck-nav a'));
  let current=0,sourceOpen=false;
  function scale(){document.querySelectorAll('.slide-viewport').forEach(function(view){
    const slide=view.querySelector('.slide-container');if(slide)slide.style.transform='scale('+(view.clientWidth/1280)+')';
  });}
  function activate(index){current=index; if(select)select.value=String(index);
    if(status)status.textContent=String(index+1).padStart(2,'0')+' / '+String(pages.length).padStart(2,'0');
    links.forEach((a,i)=>{if(i===index)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
  }
  function jump(index){index=Math.max(0,Math.min(pages.length-1,index));pages[index].scrollIntoView({behavior:'smooth',block:'start'});activate(index);}
  if(select)select.addEventListener('change',()=>jump(Number(select.value)));
  links.forEach((a,i)=>a.addEventListener('click',function(event){event.preventDefault();jump(i);}));
  document.getElementById('sizeToggle')?.addEventListener('click',function(){
    document.body.classList.toggle('actual-size');this.textContent=document.body.classList.contains('actual-size')?'适应宽度':'原始尺寸';scale();
  });
  document.getElementById('sourceToggle')?.addEventListener('click',function(){
    sourceOpen=!sourceOpen;document.querySelectorAll('.deck-source').forEach(x=>x.open=sourceOpen);this.textContent=sourceOpen?'收起原稿':'查看原稿';
  });
  document.addEventListener('keydown',function(e){if(/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName))return;
    if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();jump(current+1);}
    if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();jump(current-1);}
  });
  let ticking=false;window.addEventListener('scroll',function(){if(ticking)return;ticking=true;requestAnimationFrame(function(){
    let best=0,distance=Infinity;pages.forEach((p,i)=>{const r=p.getBoundingClientRect(),d=Math.abs(r.top-100);if(d<distance){distance=d;best=i;}});activate(best);ticking=false;
  });},{passive:true});
  if(window.ResizeObserver)new ResizeObserver(scale).observe(document.querySelector('.deck-pages'));
  window.addEventListener('resize',scale);scale();activate(0);
  window.deckReady=true;
})();
'''


def page_css() -> str:
    return (ROOT/'assets/base-shell.css').read_text(encoding='utf-8-sig')+'\n'+\
           (ROOT/'assets/components-v2.css').read_text(encoding='utf-8-sig')+'\n'+SLIDE_CSS


def vendor_script() -> str:
    p=ROOT/'assets/vendor/echarts.min.js'
    if not p.is_file():
        raise FileNotFoundError('Offline chart dependency missing: assets/vendor/echarts.min.js')
    return '<script>'+p.read_text(encoding='utf-8').replace('</script','<\\/script')+'</script>'


def standalone(body: str, title: str, css: str, vendor: str) -> str:
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>'+ESC(title)+'</title><style>'+css+'</style>'+vendor+'</head>'+body)


def merge_deck(pages: list[tuple[PageInput,str,dict]], css: str, vendor: str) -> str:
    nav=''.join(f'<a href="#page{d.page:02d}" title="{ESC(d.title,quote=True)}"><b>{d.page:02d}</b>{ESC(m["kicker"])}</a>' for d,_,m in pages)
    options=''.join(f'<option value="{i}">{d.page:02d} · {ESC(d.title)}</option>' for i,(d,_,_) in enumerate(pages))
    header=('<header class="deck-bar"><div class="deck-brand"><span class="deck-mark" aria-hidden="true"></span>企业研究简报'
            '<span class="deck-version">V2</span></div><div class="deck-controls">'
            f'<span class="deck-status" id="pageStatus">01 / {len(pages):02d}</span>'
            '<select id="pageSelect" aria-label="跳转页面">'+options+'</select>'
            '<button id="sourceToggle" type="button">查看原稿</button>'
            '<button id="sizeToggle" type="button">原始尺寸</button></div></header>'
            '<section class="deck-intro"><div class="deck-eyebrow">BUSINESS &amp; TECHNOLOGY BRIEF</div>'
            '<h1>工商银行 · 业务与科技全景</h1><p>按 V2 正文重新生成 · 10 页完整合并 · 样式与 ECharts 脚本已内嵌，可离线查看</p>'
            '<nav class="deck-nav" aria-label="页面目录">'+nav+'</nav></section>')
    sections=[]
    for d,body,meta in pages:
        soup=BeautifulSoup(body,'html.parser')
        slide=soup.select_one('.slide-container')
        slide['id']=f'slideContainerP{d.page:02d}'
        slide.select_one('.content-wrapper')['id']=f'slideContentP{d.page:02d}'
        sections.append(f'<article class="deck-page" id="page{d.page:02d}" aria-label="{ESC(d.title,quote=True)}">'
            f'<div class="deck-page-heading"><strong>{d.page:02d} / {d.total:02d}</strong><span>{ESC(d.title)}</span>'
            f'<span>{ESC(meta["layout"])} · 1280 × 720</span></div>'
            '<div class="slide-viewport">'+str(slide)+'</div>'
            '<details class="deck-source"><summary>本页输入与数据口径 · '+ESC(d.filename)+'</summary><pre>'
            +ESC(d.raw)+'</pre></details></article>')
    end='<footer class="deck-end"><span>内容来自 inputs/v2；沿用输入中的统计口径，未补造精确数值。</span><span>MY-PPT / V2 · 10 PAGES</span></footer>'
    return ('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="description" content="基于 V2 正文重新生成的 10 页企业研究简报，离线单文件 HTML。">'
            '<title>工商银行 · V2 十页合并简报</title><style>'+css+'\n'+VIEWER_CSS+'</style>'+vendor+
            '</head><body class="deck-viewer">'+header+'<main class="deck-pages">'+''.join(sections)+end+'</main>'
            '<script>'+VIEWER_JS+'</script></body></html>')


def generate_deck(indir: Path, outdir: Path) -> dict:
    sources=sorted(indir.glob('p[0-9][0-9].md'))
    if not sources:raise ValueError('No pXX.md inputs found')
    docs=[parse_input(p.read_text(encoding='utf-8-sig'),p.name) for p in sources]
    if [d.page for d in docs]!=list(range(1,len(docs)+1)) or any(d.total!=len(docs) for d in docs):
        raise ValueError('Input pages must form one complete, ordered deck')
    css,vendor=page_css(),vendor_script()
    generated=[]
    for d in docs:
        body,metadata=build_body(d)
        generated.append((d,body,metadata))
    deck=merge_deck(generated,css,vendor)
    soup=BeautifulSoup(deck,'html.parser')
    ids=[t['id'] for t in soup.select('[id]')]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate IDs in merged deck')
    if soup.select('script[src],link[href],img[src^="http"],iframe'):
        raise ValueError('Merged deck must not depend on remote assets or iframes')
    outdir.mkdir(parents=True,exist_ok=True)
    old=outdir/'deck.html'
    backup=outdir/'deck-before-plain-v2.html'
    if old.exists() and not backup.exists():backup.write_bytes(old.read_bytes())
    for d,body,metadata in generated:
        stem=Path(d.filename).stem
        (outdir/f'body-{stem}.html').write_bytes(body.encode('utf-8'))
        (outdir/f'page-{stem}.html').write_bytes(standalone(body,d.title,css,vendor).encode('utf-8'))
    old.write_bytes(deck.encode('utf-8'))
    report={'input_dir':str(indir),'output_dir':str(outdir),'mode':'plain-markdown / deterministic content compiler',
            'pages':len(generated),'valid_pages':len(generated),'errors':0,
            'layout_library_count':len(LAYOUTS),'component_library_count':len(COMPONENT_MAP),
            'unique_ids':True,'offline_embedded_assets':True,
            'echarts_sha256':hashlib.sha256((ROOT/'assets/vendor/echarts.min.js').read_bytes()).hexdigest(),
            'deck_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),
            'page_reports':[m for _,_,m in generated]}
    (outdir/'generation-report.json').write_bytes(json.dumps(report,ensure_ascii=False,indent=2).encode('utf-8'))
    print(f'OK {len(generated)} / BAD 0')
    for _,_,m in generated:print(f'  {m["file"]}: {m["layout"]}; components={m["components"]}; bullets={m["bullet_count"]}; warnings={len(m["warnings"])}')
    print(f'DECK {old} ({old.stat().st_size} bytes)')
    return report


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--in',dest='indir',default='inputs/v2')
    ap.add_argument('--out',dest='outdir',default='out/composed')
    args=ap.parse_args()
    generate_deck(Path(args.indir),Path(args.outdir))


if __name__=='__main__':
    main()
