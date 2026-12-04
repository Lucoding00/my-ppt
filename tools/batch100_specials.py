# -*- coding: utf-8 -*-
"""本批中的专用视觉小样。

不是把业务名称换到同一张关系图里：逻辑门、证据对照、筛选偏差、
因果环、职责嵌套、资源瓶颈、控制防线、数据脱敏和对话交接分别使用
不同的局部结构。数值和事件均为虚构示意；图形不代替正式图表。
"""
from __future__ import annotations

import html

from bs4 import BeautifulSoup

SPECIAL_TYPES = {
    447: '逻辑门', 448: '逻辑门', 450: '否决路径', 451: '规则优先级',
    452: '例外覆盖', 457: '正反证据', 458: '事实与假设', 462: '证据映射',
    464: '样本边界', 473: '因果回路', 474: '因果回路', 492: '职责嵌套',
    508: '共享资源池', 515: '瓶颈汇合', 517: '防线剖面', 529: '质量分流',
    532: '口径对照', 535: '字段脱敏', 538: '服务接续', 540: '对话确认',
}


def special_css(root: str) -> str:
    p = '.' + root
    return f'''
{p}__special {{ display:flex; flex:0 0 auto; width:100%; height:230px; min-width:0; align-items:center; justify-content:center; gap:10px; padding:13px; border:1px solid #E5E2DE; background:#F8F7F5; }}
{p}__special--stack {{ flex-direction:column; align-items:stretch; gap:8px; }}
{p}__special--logic {{ gap:8px; }}
{p}__special--balance {{ flex-direction:column; gap:9px; }}
{p}__special--sample {{ gap:16px; }}
{p}__special--nest {{ align-items:stretch; }}
{p}__special--loop {{ position:relative; display:block; }}
{p}__special--matrix {{ flex-direction:column; align-items:stretch; gap:3px; }}
{p}__special--pool {{ gap:8px; }}
{p}__special--funnel {{ gap:12px; }}
{p}__special--wall {{ gap:7px; }}
{p}__special--sieve {{ gap:12px; }}
{p}__special--contrast {{ gap:10px; }}
{p}__special--mask {{ gap:10px; }}
{p}__special--handoff {{ gap:10px; }}
{p}__special--chat {{ flex-direction:column; gap:9px; }}
{p}__tile {{ display:flex; flex:1 1 0; min-width:0; min-height:0; flex-direction:column; justify-content:center; align-items:center; gap:4px; padding:9px; border:1px solid #AAA6A1; background:#FFFFFF; color:#242323; text-align:center; }}
{p}__tile b {{ font-size:15px; line-height:1.2; }}
{p}__tile span {{ font-size:12px; line-height:1.3; color:#666666; }}
{p}__tile--red {{ border-color:#C00000; background:#C00000; color:#FFFFFF; }}
{p}__tile--red span, {p}__tile--dark span {{ color:#FFFFFF; }}
{p}__tile--dark {{ border-color:#262524; background:#262524; color:#FFFFFF; }}
{p}__tile--dashed {{ border-style:dashed; background:#FFFFFF; }}
{p}__tile--soft {{ border-color:#D9B1AB; background:#FFF5F3; }}
{p}__tile--soft b {{ color:#A71922; }}
{p}__tile--bubble {{ border-radius:16px 16px 16px 3px; }}
{p}__op {{ flex:0 0 auto; color:#B32127; font-size:19px; font-weight:700; white-space:nowrap; }}
{p}__row {{ display:flex; flex:1 1 0; min-height:0; min-width:0; width:100%; align-items:stretch; gap:8px; }}
{p}__row > {p}__op {{ align-self:center; }}
{p}__step {{ display:flex; flex:0 0 60px; justify-content:center; align-items:center; border-right:3px solid #C00000; background:#F2E7E4; color:#A71922; font-size:14px; font-weight:700; }}
{p}__rule {{ display:flex; flex:1 1 0; min-width:0; align-items:center; gap:8px; padding:7px 10px; background:#FFFFFF; border:1px solid #D7D2CC; }}
{p}__rule b {{ flex:0 0 auto; font-size:14px; }}
{p}__rule span {{ color:#666666; font-size:12px; }}
{p}__banner {{ width:100%; padding:8px 12px; border-left:4px solid #C00000; background:#FFF2EF; color:#9D1C23; font-size:13px; font-weight:700; }}
{p}__balancebeam {{ position:relative; flex:0 0 21px; width:70%; border-top:3px solid #8B8680; }}
{p}__balancebeam::after {{ content:""; position:absolute; top:0; left:50%; transform:translateX(-50%); width:0; height:0; border-left:11px solid transparent; border-right:11px solid transparent; border-bottom:16px solid #8B8680; }}
{p}__samplearea {{ display:flex; flex:2 1 0; min-width:0; align-self:stretch; flex-direction:column; gap:8px; padding:10px; border:2px solid #9B9690; background:#FFFFFF; }}
{p}__samplearea > b {{ font-size:13px; }}
{p}__sample-parts {{ display:flex; flex:1 1 auto; min-height:0; gap:7px; }}
{p}__sample-parts > div {{ display:flex; flex:1 1 0; min-width:0; flex-direction:column; align-items:center; justify-content:center; gap:4px; padding:6px; font-size:14px; font-weight:700; text-align:center; }}
{p}__sample-in {{ background:#262524; color:#FFFFFF; }}
{p}__sample-out {{ background:repeating-linear-gradient(135deg,#F8EFEC 0,#F8EFEC 7px,#EBDAD5 7px,#EBDAD5 9px); border:1px dashed #B65B53; color:#9D1C23; }}
{p}__sample-parts small {{ font-size:12px; font-weight:400; }}
{p}__nest {{ display:flex; flex:1 1 auto; min-width:0; align-self:stretch; flex-direction:column; gap:8px; padding:9px 12px; border:2px solid #625C57; background:#FFFFFF; }}
{p}__nest-title {{ color:#242323; font-size:14px; line-height:1.2; }}
{p}__nest-title span {{ margin-left:8px; color:#77716B; font-size:12px; font-weight:400; }}
{p}__nest-children {{ display:flex; flex:1 1 auto; min-height:0; gap:10px; }}
{p}__nest-child {{ display:flex; flex:1 1 0; min-width:0; flex-direction:column; justify-content:center; gap:8px; padding:10px 12px; border:1px solid #B85D56; background:#FFF7F5; }}
{p}__nest-child b {{ color:#9D1C23; font-size:14px; }}
{p}__nest-action {{ padding:8px 10px; border:1px solid #D8CBC5; background:#FFFFFF; color:#4D4843; font-size:13px; }}
{p}__loop-node {{ position:absolute; z-index:2; display:flex; width:27%; height:48px; flex-direction:column; align-items:center; justify-content:center; border:1px solid #AAA6A1; background:#FFFFFF; text-align:center; }}
{p}__loop-node b {{ font-size:14px; }}
{p}__loop-node span {{ color:#666666; font-size:12px; }}
{p}__loop-node--tl {{ left:9%; top:22%; transform:translateY(-50%); }}
{p}__loop-node--tr {{ right:9%; top:22%; transform:translateY(-50%); }}
{p}__loop-node--bl {{ left:9%; top:78%; transform:translateY(-50%); }}
{p}__loop-node--br {{ right:9%; top:78%; transform:translateY(-50%); }}
{p}__loop-core {{ position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); display:flex; width:100px; height:72px; flex-direction:column; align-items:center; justify-content:center; border-radius:50%; border:2px solid #C00000; background:#FFF5F3; color:#A71922; }}
{p}__loop-core b {{ font-size:24px; line-height:1; }}
{p}__loop-core span {{ font-size:12px; font-weight:700; }}
{p}__loop-edge {{ position:absolute; color:#8B8680; }}
{p}__loop-edge::after {{ content:""; position:absolute; width:0; height:0; }}
{p}__loop-edge--top {{ left:36%; right:36%; top:22%; border-top:2px solid #8B8680; }}
{p}__loop-edge--top::after {{ left:55%; top:-5px; border-top:4px solid transparent; border-bottom:4px solid transparent; border-left:7px solid #8B8680; }}
{p}__loop-edge--right {{ right:22.5%; top:32%; bottom:32%; border-left:2px solid #8B8680; }}
{p}__loop-edge--right::after {{ top:55%; left:-5px; border-left:4px solid transparent; border-right:4px solid transparent; border-top:7px solid #8B8680; }}
{p}__loop-edge--bottom {{ left:36%; right:36%; top:78%; border-top:2px solid #8B8680; }}
{p}__loop-edge--bottom::after {{ left:45%; top:-5px; border-top:4px solid transparent; border-bottom:4px solid transparent; border-right:7px solid #8B8680; }}
{p}__loop-edge--top::before, {p}__loop-edge--right::before, {p}__loop-edge--bottom::before {{ content:"+"; position:absolute; z-index:1; color:#5E5853; font-size:13px; font-weight:700; line-height:1; }}
{p}__loop-edge--top::before {{ left:42%; top:-15px; }}
{p}__loop-edge--right::before {{ left:7px; top:32%; }}
{p}__loop-edge--bottom::before {{ left:55%; top:3px; }}
{p}__loop-edge--left {{ left:22.5%; top:32%; bottom:32%; border-left:2px solid #8B8680; }}
{p}__loop-edge--left::after {{ top:45%; left:-5px; border-left:4px solid transparent; border-right:4px solid transparent; border-bottom:7px solid #8B8680; }}
{p}__loop-edge--inhibit {{ border-left:2px dashed #C00000; }}
{p}__loop-edge--inhibit::after {{ top:45%; left:-6px; width:10px; height:0; border:0; border-top:3px solid #C00000; }}
{p}__loop-sign {{ position:absolute; left:26%; top:48%; color:#A71922; font-size:13px; font-weight:700; }}
{p}__matrix-row {{ display:grid; flex:1 1 0; min-height:0; grid-template-columns:1.2fr repeat(3,1fr); gap:4px; }}
{p}__matrix-cell {{ display:flex; min-width:0; align-items:center; justify-content:center; padding:3px 5px; border:1px solid #DDD8D2; background:#FFFFFF; color:#625C57; font-size:13px; text-align:center; }}
{p}__matrix-cell--head {{ border-color:#666666; background:#666666; color:#FFFFFF; font-weight:700; }}
{p}__matrix-cell--yes {{ border-color:#BF817D; background:#FFF1EE; color:#A71922; font-weight:700; }}
{p}__matrix-cell--missing {{ border-style:dashed; background:#F8F7F5; color:#9A4B4C; }}
{p}__pool {{ display:flex; flex:1 1 0; height:135px; flex-direction:column; align-items:center; justify-content:center; gap:7px; border:2px dashed #A71922; border-radius:50% / 22%; background:#FFF5F3; color:#A71922; text-align:center; }}
{p}__pool b {{ font-size:17px; }}
{p}__pool span {{ color:#666666; font-size:12px; }}
{p}__narrow {{ position:relative; display:flex; flex:1 1 0; height:150px; align-items:center; justify-content:center; color:#FFFFFF; text-align:center; }}
{p}__narrow::before {{ content:""; position:absolute; inset:0; background:#A71922; clip-path:polygon(0 0,100% 32%,100% 68%,0 100%); }}
{p}__narrow b {{ position:relative; z-index:1; padding:5px; font-size:15px; }}
{p}__wall {{ display:flex; flex:1 1 0; height:135px; min-width:0; flex-direction:column; align-items:center; justify-content:center; gap:7px; border-left:7px solid #C00000; border-right:1px solid #DAB0AB; background:#FFF5F3; text-align:center; }}
{p}__wall b {{ color:#9D1C23; font-size:14px; }}
{p}__wall span {{ color:#666666; font-size:12px; }}
{p}__sieve {{ display:flex; flex:0 0 100px; height:160px; align-items:center; justify-content:center; border:2px solid #A71922; background:repeating-linear-gradient(0deg,#FFF7F5 0,#FFF7F5 10px,#E9C3BC 10px,#E9C3BC 12px); }}
{p}__sieve b {{ padding:7px; background:#FFFFFF; color:#A71922; font-size:14px; }}
{p}__double {{ display:flex; flex:1 1 0; min-width:0; align-self:stretch; flex-direction:column; gap:8px; }}
{p}__double > {p}__tile {{ flex:1 1 0; }}
{p}__forbid {{ display:flex; flex:0 0 80px; flex-direction:column; align-items:center; justify-content:center; gap:3px; color:#A71922; text-align:center; }}
{p}__forbid b {{ font-size:28px; }}
{p}__forbid span {{ font-size:12px; font-weight:700; }}
{p}__masked {{ font-family:Consolas,monospace; letter-spacing:.03em; font-size:19px; }}
{p}__carrier {{ display:flex; flex:1 1 0; min-width:0; flex-direction:column; align-items:center; gap:7px; }}
{p}__carrier > {p}__tile {{ width:100%; flex:none; }}
{p}__carrier span {{ font-size:12px; color:#666666; }}
{p}__context {{ padding:8px; border:1px dashed #A71922; background:#FFFFFF; color:#A71922; font-size:13px; font-weight:700; text-align:center; }}
{p}__return {{ display:flex; width:78%; justify-content:center; align-items:center; padding:5px 8px; border:1px dashed #A71922; color:#A71922; font-size:13px; font-weight:700; }}
'''


def render_special(number: int, root: str, name: str, relationship: str):
    """返回 (局部 HTML, 视觉类型, 图例)；仅被 SPECIAL_TYPES 收录的编号调用。"""
    if number not in SPECIAL_TYPES:
        raise KeyError(number)
    p = root
    esc = html.escape

    def tile(title, sub='', mod=''):
        extra = f' {p}__tile--{mod}' if mod else ''
        return (f'<div class="{p}__tile{extra}"><b>{esc(title)}</b>'
                + (f'<span>{esc(sub)}</span>' if sub else '') + '</div>')

    def op(text='→'):
        return f'<span class="{p}__op" aria-hidden="true">{esc(text)}</span>'

    def row(*parts):
        return f'<div class="{p}__row">' + ''.join(parts) + '</div>'

    def rule(title, sub=''):
        return f'<div class="{p}__rule"><b>{esc(title)}</b><span>{esc(sub)}</span></div>'

    def step(text):
        return f'<div class="{p}__step">{esc(text)}</div>'

    def matrix(rows):
        out = []
        for r, values in enumerate(rows):
            cells = []
            for c, (value, kind) in enumerate(values):
                modifier = f' {p}__matrix-cell--{kind}' if kind else ''
                cells.append(f'<div class="{p}__matrix-cell{modifier}">{esc(value)}</div>')
            out.append(f'<div class="{p}__matrix-row">' + ''.join(cells) + '</div>')
        return ''.join(out)

    style, content, reading = 'stack', '', ''
    if number in (447, 448):
        style = 'logic'
        a, b, symbol, explain, result = (('资料', '额度', 'AND', '两项均满足', '允许办理') if number == 447 else
                                          ('身份证', '护照', 'OR', '任一有效', '身份确认'))
        content = tile(a, '条件一') + op('＋' if number == 447 else '或') + tile(b, '条件二') + op() + tile(symbol, explain, 'soft') + op() + tile(result, '进入下一步', 'red')
        reading = '判断门明确区分全部满足与任一满足；条件必须依据实际规则。'
    elif number == 450:
        content = (row(tile('业务同意', '常规会签'), op('＋'), tile('运营同意', '常规会签'), op(), tile('会签结果', '无否决才可放行', 'soft'))
                   + row(tile('安全否决', '独立否决权', 'red'), op('⊣'), tile('会签放行', '被阻断', 'dashed'), op(), tile('中止办理', '触发否决', 'dark')))
        reading = '红色否决路径可单独阻断常规会签；不把否决当作普通反对票。'
    elif number == 451:
        content = (row(step('优先 1'), rule('规则一', '先判断'), op('命中 →'), tile('高优先处理', '命中时停止', 'red'))
                   + row(step('优先 2'), rule('规则二', '规则一未命中再判断'), op('命中 →'), tile('次优先处理', '命中时停止'))
                   + row(step('兜底'), rule('默认处理', '前两条均未命中'), op('→'), tile('默认结果', '没有匹配规则', 'dashed')))
        reading = '从上到下依次判断；命中即停止，未命中才继续。'
    elif number == 452:
        content = (row(step('常规'), tile('一般申请', '进入规则'), op(), tile('常规结果', '默认结果'))
                   + row(step('例外'), tile('例外条件', '仅在命中时'), op('覆盖 →'), tile('例外结果', '取代默认结果', 'red'))
                   + f'<div class="{p}__banner">最终采用：命中例外时用例外结果，否则保留常规结果。</div>')
        reading = '覆盖只在例外命中时发生，未命中保留默认结果。'
    elif number == 457:
        style = 'balance'
        content = (tile('待判断主张', '证据冲突时保持暂定', 'soft')
                   + f'<div class="{p}__balancebeam" aria-hidden="true"></div>'
                   + row(tile('支持证据', '交易日志指向改善'), tile('反例证据', '客户反馈仍有问题', 'red'))
                   + f'<div class="{p}__banner">反例尚未解释：暂不下最终结论。</div>')
        reading = '两侧并列不代表证据权重相等；反例需要单独解释。'
    elif number == 458:
        content = (row(tile('事实', '交易记录已核实', 'dark'), op('＋'), tile('假设', '行为原因待验证', 'dashed'))
                   + row(tile('可以引用', '事实本身', 'soft'), op('→'), tile('暂定推断', '依赖假设成立', 'soft'), op('→'), tile('继续验证', '不能当作既定事实', 'red')))
        reading = '虚线表示尚未验证的假设；基于它形成的推断仍是暂定。'
    elif number == 462:
        style = 'matrix'
        content = matrix([
            [('判断', 'head'), ('证据', 'head'), ('对应来源', 'head'), ('状态', 'head')],
            [('覆盖', ''), ('抽样记录', ''), ('来源一', ''), ('已对应', 'yes')],
            [('效率', ''), ('耗时记录', ''), ('来源二', ''), ('已对应', 'yes')],
            [('安全', ''), ('证据缺口', 'missing'), ('待补充', 'missing'), ('不能定论', 'missing')],
        ])
        reading = '没有证据的判断保留缺口，不能以空白冒充零或通过。'
    elif number == 464:
        style = 'sample'
        content = (f'<div class="{p}__samplearea"><b>总体对象 · 全部客户</b>'
                   f'<div class="{p}__sample-parts"><div class="{p}__sample-in">观察样本<small>仅活跃客户</small></div>'
                   f'<div class="{p}__sample-out">未纳入<small>非活跃客户</small></div></div></div>'
                   + op() + tile('结论边界', '只对样本有直接依据；外推总体需补证', 'soft'))
        reading = '样本和未纳入区域仅表示范围；面积不代表人数比例。'
    elif number in (473, 474):
        style = 'loop'
        labels = (('体验提升', '使用增加', '匹配改善', '数据改善') if number == 473 else
                  ('目标偏离', '监测发现', '偏离减小', '纠偏动作'))
        def node(position, title, desc):
            return f'<div class="{p}__loop-node {p}__loop-node--{position}"><b>{title}</b><span>{desc}</span></div>'
        content = (node('tl', labels[0], '起点') + node('tr', labels[1], '传导')
                   + node('bl', labels[2], '反馈') + node('br', labels[3], '作用')
                   + ''.join(f'<i class="{p}__loop-edge {p}__loop-edge--{side}'
                             + (f' {p}__loop-edge--inhibit' if side == 'left' and number == 474 else '')
                             + '"></i>' for side in ('top', 'right', 'bottom', 'left'))
                   + f'<div class="{p}__loop-core"><b>{"R" if number == 473 else "B"}</b><span>{"强化回路" if number == 473 else "平衡回路"}</span></div>'
                   + f'<span class="{p}__loop-sign">{"＋ 强化" if number == 473 else "－ 抑制"}</span>')
        reading = ('结果促进原有变化；正向强化并不表示结果一定有利。' if number == 473 else
                   '纠偏压低原有偏离；红色阻断端表示抑制而非动作消失。')
    elif number == 492:
        style = 'nest'
        content = (f'<div class="{p}__nest"><b class="{p}__nest-title">总职责<span>统一归口</span></b>'
                   f'<div class="{p}__nest-children">'
                   f'<div class="{p}__nest-child"><b>子职责一 · 监督</b><div class="{p}__nest-action">执行动作 · 检查</div></div>'
                   f'<div class="{p}__nest-child"><b>子职责二 · 执行</b><div class="{p}__nest-action">执行动作 · 处理</div></div>'
                   '</div></div>')
        reading = '外框包含两项子职责；每项动作归属于其所在子职责。面积不表示数量。'
    elif number == 508:
        style = 'pool'
        content = (tile('团队甲', '专属资源甲', 'dark') + op('←')
                   + f'<div class="{p}__pool"><b>共享资源池</b><span>两个团队共同使用</span></div>'
                   + op('→') + tile('团队乙', '专属资源乙', 'dark'))
        reading = '左右为专属资源；中间是两方共享的同一资源池。'
    elif number == 515:
        style = 'funnel'
        content = (f'<div class="{p}__double">' + tile('任务一', '申请') + tile('任务二', '申请') + tile('任务三', '申请') + '</div>'
                   + op() + f'<div class="{p}__narrow"><b>共享瓶颈<br>容量有限</b></div>' + op()
                   + tile('协调顺序', '按规则依次分配', 'dark'))
        reading = '瓶颈形状仅表达共同约束，宽度不表示数量或吞吐量。'
    elif number == 517:
        style = 'wall'
        content = (tile('威胁', '入口', 'red') + op()
                   + ''.join(f'<div class="{p}__wall"><b>防线 {i}</b><span>{label}</span></div>' + op() for i, label in enumerate(('识别', '拦截', '隔离'), 1))
                   + tile('目标', '受保护对象', 'dark'))
        reading = '防线依次设置；未证明防线有效时不能假定威胁已被拦截。'
    elif number == 529:
        style = 'sieve'
        content = (tile('输入数据', '待质量检查', 'dark') + op()
                   + f'<div class="{p}__sieve"><b>质量门</b></div>' + op()
                   + f'<div class="{p}__double">' + tile('合格记录', '进入使用', 'soft') + tile('异常记录', '单独修复', 'red') + '</div>')
        reading = '通过与异常两路分流；示意网格不表达记录数量或通过率。'
    elif number == 532:
        style = 'contrast'
        content = (tile('原始数据', '同一来源', 'dark') + op()
                   + f'<div class="{p}__double">' + tile('口径甲', '规则一 · 结果甲') + tile('口径乙', '规则二 · 结果乙') + '</div>'
                   + f'<div class="{p}__forbid"><b>×</b><span>不可直接比较</span></div>')
        reading = '不同口径的结果不宜直接比较；必须先核对范围和定义。'
    elif number == 535:
        style = 'mask'
        content = (tile('原始字段', '示例编号 AB-39-07', 'dark') + op()
                   + tile('脱敏规则', '保留前缀，隐藏后段', 'soft') + op()
                   + tile('共享字段', '示例结果 AB-**-**', 'red'))
        reading = '编号及规则均为虚构示例；共享前仍需核验授权范围。'
    elif number == 538:
        style = 'handoff'
        content = (tile('自助服务', '客户已填写申请', 'bubble') + op()
                   + f'<div class="{p}__carrier">' + tile('转人工', '自助遇到阻塞', 'soft')
                   + f'<div class="{p}__context">已有上下文随转接携带</div></div>' + op()
                   + tile('人工服务', '接续处理，无需重填', 'dark'))
        reading = '转接时需同步已有信息；不要把“换渠道”误当作“重新发起”。'
    elif number == 540:
        style = 'chat'
        content = (row(tile('需求方', '提出问题', 'bubble'), op(), tile('服务方', '给出答复', 'bubble'), op(), tile('需求方', '确认是否解决', 'soft'))
                   + f'<div class="{p}__return">未解决 ↶ 返回服务方补充答复</div>')
        reading = '答复不等于解决；未解决时按反馈回到补充说明。'
    else:
        raise AssertionError(number)
    words = '、'.join(BeautifulSoup(content, 'html.parser').stripped_strings)
    label = f'{relationship} 图示内容：{words}。{reading}'
    graphic = (f'<div class="{p}"><div class="{p}__head"><b>{esc(name)}</b><span>{esc(relationship)}</span></div>'
               f'<div class="{p}__special {p}__special--{style}" role="img" aria-label="{esc(label, quote=True)}">{content}</div>'
               f'<div class="{p}__foot"><b>读法</b><span>{esc(reading)}</span></div></div>')
    return graphic, SPECIAL_TYPES[number], reading
