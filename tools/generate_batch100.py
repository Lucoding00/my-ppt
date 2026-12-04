# -*- coding: utf-8 -*-
"""生成 C447–C546 候选契约（不修改正式组件库）。

    python -m tools.generate_batch100

节点位置是定性布局，非数值或时间；时间带使用单独的、按数据比例计算的坐标。
候选阶段按形状提示可能合并，是否形成独立正式组件要由用户评审后再决定。
"""
from __future__ import annotations

import html
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from tools.batch100_designs import GROUPS, HISTORY_NEAR, TITLES
from tools.batch100_specials import SPECIAL_TYPES, render_special, special_css
from tools.batch100_timelines import TIMELINES

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'examples/candidates/components'
COLUMNS = {'A': 12, 'B': 31, 'C': 50, 'D': 69, 'E': 88}
ROWS = {'0': 23, '1': 51, '2': 79}
KINDS = {'*': 'major', '!': 'accent', '^': 'gate', '?': 'unknown', '@': 'round'}
LINKS = {'>': 'normal', '!': 'strong', '~': 'conditional', 'x': 'block', '=': 'both'}
NODE_RE = re.compile(r'^([A-E][0-2])=([*!^?@]?)([^~;]+)(?:~([^;]+))?$')
LINK_RE = re.compile(r'^([A-E][0-2])([>!~x=])([A-E][0-2])$')
ZONE_RE = re.compile(r'^(\d+),(\d+),(\d+),(\d+)=(.+)$')


class Literal(str):
    pass


class Dumper(yaml.SafeDumper):
    pass


def represent_literal(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|')


Dumper.add_representer(Literal, represent_literal)


def parse_scene(nodes: str, links: str):
    points = {}
    for part in nodes.split(';'):
        match = NODE_RE.fullmatch(part.strip())
        if not match:
            raise ValueError(f'无效节点：{part}')
        slot, mark, name, sub = match.groups()
        if slot in points or not name.strip():
            raise ValueError(f'节点重复或为空：{part}')
        points[slot] = {'name': name.strip(), 'sub': (sub or '').strip(),
                        'kind': KINDS.get(mark, 'normal'),
                        'x': COLUMNS[slot[0]], 'y': ROWS[slot[1]]}
    connections = []
    for part in links.split(';'):
        match = LINK_RE.fullmatch(part.strip())
        if not match:
            raise ValueError(f'无效连线：{part}')
        start, mark, end = match.groups()
        if start not in points or end not in points or start == end:
            raise ValueError(f'连线端点不存在：{part}')
        connections.append((start, end, LINKS[mark]))
    if not connections:
        raise ValueError('关系图至少需要一条连线')
    return points, connections


def parse_zones(zones: str):
    out = []
    for part in filter(None, zones.split(';')):
        m = ZONE_RE.fullmatch(part.strip())
        if not m:
            raise ValueError(f'无效范围：{part}')
        x, y, width, height = map(int, m.groups()[:4])
        if x < 0 or y < 0 or width < 1 or height < 1 or x + width > 100 or y + height > 100:
            raise ValueError(f'范围越界：{part}')
        out.append((x, y, width, height, m.group(5)))
    return out


def component_css(root: str, family: str) -> str:
    # 每份契约保留独立 CSS；该组件示例不依赖其他候选。
    p = '.' + root
    family_style = {
        '证据与判断': f'{p}__node:not({p}__node--accent):not({p}__node--major) {{ border-left-width:4px; }}',
        '因果与反馈': f'{p}__node--round {{ border-radius:28px; border-width:2px; }}',
        '范围与边界': f'{p}__stage {{ background:#FFFFFF; }}',
        '系统与连接': f'{p}__node--round {{ border-radius:30px; border-width:2px; }}',
        '资源与匹配': f'{p}__node:not({p}__node--accent):not({p}__node--major) {{ border-top:3px solid #7C756D; }}',
        '风险与恢复': f'{p}__stage {{ background:#FBF7F6; }}',
        '数据与核验': f'{p}__node:not({p}__node--accent):not({p}__node--major) {{ border-left:4px solid #9A9894; }}',
        '服务与协作': f'{p}__node--round {{ border-radius:28px; border-width:2px; }}',
    }.get(family, '')
    return f'''{p} {{ display:flex; flex:1 1 auto; min-width:0; min-height:0; flex-direction:column; justify-content:center; gap:8px; color:#1D1D1A; font-size:14px; line-height:1.3; }}
{p} *, {p} *::before, {p} *::after {{ box-sizing:border-box; }}
{p}__head, {p}__foot {{ display:flex; flex:0 0 auto; align-items:center; gap:10px; min-width:0; padding:8px 11px; border:1px solid #C2C2C2; background:#FBFBFB; }}
{p}__head b, {p}__foot b {{ flex:0 0 auto; color:#C00000; font-size:14px; white-space:nowrap; }}
{p}__head span, {p}__foot span {{ min-width:0; color:#666666; font-size:12px; }}
{p}__stage {{ position:relative; flex:0 0 auto; width:100%; aspect-ratio:18 / 5; background:#F8F7F5; border:1px solid #E5E2DE; }}
{p}__zone {{ position:absolute; z-index:0; left:var(--zx); top:var(--zy); width:var(--zw); height:var(--zh); border:1px dashed #B8A79A; background:rgba(226,215,202,.18); }}
{p}__zone b {{ position:absolute; left:4px; top:-12px; padding:0 4px; background:#FFFFFF; color:#75645B; font-size:12px; font-weight:700; }}
{p}__node {{ position:absolute; z-index:2; left:var(--x); top:var(--y); transform:translate(-50%,-50%); display:flex; width:17%; min-width:0; flex-direction:column; align-items:center; justify-content:center; gap:2px; padding:7px 5px; border:1px solid #AAA6A1; background:#FFFFFF; text-align:center; }}
{p}__node b {{ display:block; color:#1D1D1A; font-size:14px; line-height:1.2; }}
{p}__node span {{ display:block; color:#666666; font-size:12px; line-height:1.2; }}
{p}__node--major {{ border-color:#1D1D1A; background:#1D1D1A; }}
{p}__node--major b {{ color:#FFFFFF; }}
{p}__node--major span {{ color:#E4E0DB; }}
{p}__node--accent {{ border-color:#C00000; background:#C00000; }}
{p}__node--accent b, {p}__node--accent span {{ color:#FFFFFF; }}
{p}__node--gate {{ border:2px solid #C00000; border-radius:30px; background:#FFF5F3; }}
{p}__node--gate b {{ color:#A71922; }}
{p}__node--unknown {{ border-style:dashed; border-color:#8C8C8C; background:#F5F5F5; }}
{p}__node--round {{ border-radius:28px; background:#FFFFFF; }}
{p}__edge {{ position:absolute; z-index:1; left:var(--x); top:var(--y); width:var(--w); height:0; border-top:2px solid #8C8985; transform:rotate(var(--r)); transform-origin:0 0; }}
{p}__edge::after {{ content:""; position:absolute; top:-5px; left:50%; width:0; height:0; border-top:4px solid transparent; border-bottom:4px solid transparent; border-left:7px solid #8C8985; }}
{p}__edge--strong {{ border-top:3px solid #C00000; }}
{p}__edge--strong::after {{ top:-6px; border-left-color:#C00000; }}
{p}__edge--conditional {{ border-top-style:dashed; }}
{p}__edge--block {{ border-top:2px dashed #C00000; }}
{p}__edge--block::after {{ top:-7px; width:0; height:12px; border:0; border-left:3px solid #C00000; }}
{p}__edge--both::before {{ content:""; position:absolute; top:-5px; left:38%; width:0; height:0; border-top:4px solid transparent; border-bottom:4px solid transparent; border-right:7px solid #8C8985; }}
{p}__timeline {{ display:flex; flex:1 1 auto; min-height:0; flex-direction:column; justify-content:center; gap:9px; padding:10px; border:1px solid #E5E2DE; background:#F8F7F5; }}
{p}__axis, {p}__trow {{ display:flex; min-width:0; align-items:center; gap:12px; }}
{p}__tlabel {{ display:block; flex:0 0 98px; color:#5E5853; font-size:13px; font-weight:700; }}
{p}__scale {{ display:flex; flex:1 1 auto; justify-content:space-between; min-width:0; padding-bottom:4px; border-bottom:2px solid #77726C; font-size:12px; color:#625C57; }}
{p}__rail {{ position:relative; flex:1 1 auto; min-width:0; height:40px; background:repeating-linear-gradient(to right,#ECEAE6 0,#ECEAE6 1px,transparent 1px,transparent 20%); border-bottom:1px solid #D5D1CC; }}
{p}__segment {{ position:absolute; top:5px; left:var(--start); width:var(--span); height:30px; display:flex; align-items:center; justify-content:center; border:1px solid #AAA6A1; background:#F2F1EF; color:#393632; font-size:12px; font-weight:700; white-space:nowrap; }}
{p}__segment--dark {{ color:#FFFFFF; border-color:#252525; background:#252525; }}
{p}__segment--red {{ color:#FFFFFF; border-color:#C00000; background:#C00000; }}
{p}__segment--dashed {{ border-style:dashed; background:#FFFFFF; color:#666666; }}
{p}__point {{ position:absolute; left:var(--x); top:22px; width:13px; height:13px; transform:translate(-50%,-50%); border:2px solid #77726C; border-radius:50%; background:#FFFFFF; }}
{p}__point--dark {{ border-color:#252525; background:#252525; }}
{p}__point--red {{ border-color:#C00000; background:#C00000; }}
{p}__point b {{ position:absolute; left:50%; bottom:14px; transform:translateX(-50%); white-space:nowrap; color:#5E5853; font-size:12px; }}
{p}__point--red b {{ color:#A71922; }}
{family_style}
'''


def node_summary(points, connections, zones):
    names = {slot: n['name'] + (f'（{n["sub"]}）' if n['sub'] else '')
             for slot, n in points.items()}
    link_text = {'normal': '指向', 'strong': '重点指向', 'conditional': '条件或待确认地指向',
                 'both': '双向连接'}
    # 阻断符位于整条连线上，而非表示起点这个对象本身在主动阻断终点。
    pieces = [f'{names[start]}到{names[end]}的连接被阻断' if kind == 'block'
              else f'{names[start]}{link_text[kind]}{names[end]}'
              for start, end, kind in connections]
    if zones:
        pieces.insert(0, '范围：' + '、'.join(z[-1] for z in zones))
    return '；'.join(pieces) + '。'


def component_graph(root: str, name: str, relationship: str, nodes: str, links: str, zones: str):
    points, connections = parse_scene(nodes, links)
    boxes = parse_zones(zones)
    label = node_summary(points, connections, boxes)
    p = root
    out = [f'<div class="{p}">',
           f'<div class="{p}__head"><b>{html.escape(name)}</b><span>{html.escape(relationship)}</span></div>',
           f'<div class="{p}__stage" role="img" aria-label="{html.escape(label, quote=True)}">']
    for x, y, w, h, title in boxes:
        out.append(f'<div class="{p}__zone" style="--zx:{x}%;--zy:{y}%;--zw:{w}%;--zh:{h}%"><b>{html.escape(title)}</b></div>')
    for start, end, kind in connections:
        src, dst = points[start], points[end]
        # 画布保持 18:5；百分比宽度与旋转角都由同一参考坐标计算。
        dx = (dst['x'] - src['x']) * 18
        dy = (dst['y'] - src['y']) * 5
        angle = math.degrees(math.atan2(dy, dx))
        width = math.hypot(dx, dy) / 18
        modifier = f' {p}__edge--{kind}' if kind != 'normal' else ''
        out.append(f'<i class="{p}__edge{modifier}" aria-hidden="true" '
                   f'style="--x:{src["x"]}%;--y:{src["y"]}%;--w:{width:.4f}%;--r:{angle:.4f}deg"></i>')
    for node in points.values():
        sub = f'<span>{html.escape(node["sub"])}</span>' if node['sub'] else ''
        modifier = f' {p}__node--{node["kind"]}' if node['kind'] != 'normal' else ''
        out.append(f'<div class="{p}__node{modifier}" '
                   f'style="--x:{node["x"]}%;--y:{node["y"]}%"><b>{html.escape(node["name"])}</b>{sub}</div>')
    out.append('</div>')
    out.append(f'<div class="{p}__foot"><b>图例</b><span>实线：指向　红线：重点　虚线：条件或待核　红色短竖：阻断　线长不代表数值或时间</span></div>')
    out.append('</div>')
    return '\n'.join(out), points, connections


def component_timeline(root: str, name: str, relationship: str, data: dict) -> str:
    p = root
    out = [f'<div class="{p}">',
           f'<div class="{p}__head"><b>{html.escape(name)}</b><span>{html.escape(relationship)}</span></div>',
           f'<div class="{p}__timeline" role="img" aria-label="{html.escape(data["reading"], quote=True)}">',
           f'<div class="{p}__axis"><span class="{p}__tlabel">{html.escape(data["axis"])}</span>'
           f'<div class="{p}__scale">' + ''.join(f'<b>{n}</b>' for n in range(0, 11, 2)) + '</div></div>']
    for kind, label, entries in data['rows']:
        out.append(f'<div class="{p}__trow"><b class="{p}__tlabel">{html.escape(label)}</b><div class="{p}__rail">')
        if kind == 'track':
            for start, end, text, style in entries:
                if not 0 <= start < end <= 10 or style not in ('light', 'dark', 'red', 'dashed'):
                    raise ValueError(f'无效时间区间 {start}–{end} {style}')
                modifier = f' {p}__segment--{style}' if style != 'light' else ''
                out.append(f'<span class="{p}__segment{modifier}" style="--start:{start * 10}%;--span:{(end - start) * 10}%">{html.escape(text)}</span>')
        elif kind == 'point':
            for time, text, style in entries:
                if not 0 <= time <= 10 or style not in ('light', 'dark', 'red'):
                    raise ValueError(f'无效时间点 {time} {style}')
                modifier = f' {p}__point--{style}' if style != 'light' else ''
                out.append(f'<span class="{p}__point{modifier}" style="--x:{time * 10}%"><b>{html.escape(text)}</b></span>')
        else:
            raise ValueError(f'未知时间轨 {kind}')
        out.append('</div></div>')
    out.append('</div>')
    out.append(f'<div class="{p}__foot"><b>读法</b><span>{html.escape(data["reading"])}</span></div>')
    out.append('</div>')
    return '\n'.join(out)


def make_contract(number: int, family: str, spec: tuple, similar=()) -> dict:
    if len(spec) not in (5, 6):
        raise ValueError(f'C{number}: 应为 5 或 6 项')
    name, relationship, near, nodes, links = spec[:5]
    zones = spec[5] if len(spec) == 6 else ''
    root = f'ppt-c{number}'
    title = TITLES.get(number, relationship)
    if len(title) > 22:
        raise ValueError(f'C{number} 主标题超过 22 字，需单独提炼：{title}')
    graphic, points, connections = component_graph(root, name, relationship, nodes, links, zones)
    if number in SPECIAL_TYPES:
        graphic, visual, legend = render_special(number, root, name, relationship)
        shape = f'专用局部结构：{visual}；以示例文字和关系展示，不表示实际业务数据。'
        not_for = (f'与 {near} 对照，已有能力足够时应复用或合并；'
                   '示例图形不能顶替输入中明确要求的图表。')
        slots = {'head': '关系与读法', 'body': f'{visual}的对象与关系', 'foot': '读法与边界'}
    elif number in TIMELINES:
        graphic = component_timeline(root, name, relationship, TIMELINES[number])
        shape = '共用 0–10 天时间轴，事件点与区间带依时间数据等比例排列。'
        not_for = (f'没有明确起止时间或时点的素材不宜使用；与 {near} 对照，已有能力足够时应复用。'
                   '素材含【本页图表数据】时仍须保留图表占位。')
        legend = '区间与时点共用时间尺度；数值、时点均为示例。'
        slots = {'head': '关系与读法', 'axis': '共用时间轴与单位', 'track': '时段或事件点', 'foot': '读法与边界'}
        visual = '时间区间与事件点'
    else:
        shape = (f'{len(points)} 个关系节点、{len(connections)} 条带方向或条件的连接'
                 + (f'、{len(parse_zones(zones))} 个范围轮廓。' if zones else '。'))
        not_for = (f'与 {near} 对照，已有能力足够时应复用或合并；'
                   '节点位置和线长不是数量或时间，不能顶替明确的图表数据。')
        legend = '实线为指向、红线为重点、虚线为条件、短竖为阻断；位置与线长不代表数量。'
        slots = {'head': '关系与读法', 'stage': '局部关系画布', 'node': '对象与状态',
                 'edge': '方向、条件或阻断', 'foot': '图例与读法边界'}
        if zones:
            slots['zone'] = '范围轮廓与名称'
        visual = '范围与连接' if zones else '节点与连接'
    history = HISTORY_NEAR.get(number, '')
    if history:
        not_for += ' 历史对照：' + history
    similar_ids = list(similar)
    if similar_ids:
        not_for += f' 与本批 {"、".join(similar_ids)} 的关系骨架可能接近，需结合语义与方向判断是否合并。'
    return {
        'id': f'C{number}', 'status': 'candidate', 'key': f'relation-{number}',
        'name': name, 'family': family, 'relationship': relationship,
        'content_shape': shape, 'root': root, 'near': near, 'history_near': history, 'visual_type': visual,
        'similar_candidates': similar_ids,
        'use': f'需要表达“{relationship.rstrip("。 ")}”这一局部关系时。',
        'not_for': not_for,
        'variants': ('可按素材调整时间点与区间；所有长度必须与同一尺度一致。' if number in TIMELINES else
                     '对象与说明按素材调整；示意尺寸不表示数量。' if number in SPECIAL_TYPES else
                     '对象、条件、方向按素材调整；示例为定性关系，线长与位置不表示数量或时间。'),
        'contexts': [{'layout': 'focus', 'slot': 'main'}, {'layout': 'sidebar', 'slot': 'main'}],
        'slots': slots,
        'demo': {'topic': family, 'title': title, 'takeaway': relationship,
                 'note': '说明：示例内容为虚构情境，只用于评审结构，实际使用以素材和业务口径为准。',
                 'companion': {'aside': [{'facts': {'title': '读法与边界', 'rows': [
                     ['关系', relationship], ['邻近', near], ['图例', legend]]}},
                     {'note': {'text': '候选待评；与现有组件相近时可考虑合并，不自动入库。'}}]},
                 'html': Literal(graphic)},
        'css': Literal(component_css(root, family) + (special_css(root) if number in SPECIAL_TYPES else '')),
    }


def all_specs():
    return [(family, spec) for family, items in GROUPS for spec in items]


def _directed_graph(points, edges):
    """仅保留方向和连接；忽略文字、颜色和线型以做保守的骨架初筛。"""
    outgoing = {slot: set() for slot in points}
    incoming = {slot: set() for slot in points}
    for start, end, kind in edges:
        outgoing[start].add(end)
        incoming[end].add(start)
        if kind == 'both':
            outgoing[end].add(start)
            incoming[start].add(end)
    return outgoing, incoming


def _same_topology(left, right):
    """小型有向图同构：忽略节点位置，只提示可复用结构，不判定语义相同。"""
    out_a, in_a = left
    out_b, in_b = right
    degree_a = {n: (len(in_a[n]), len(out_a[n])) for n in out_a}
    degree_b = {n: (len(in_b[n]), len(out_b[n])) for n in out_b}
    if Counter(degree_a.values()) != Counter(degree_b.values()):
        return False
    paired, available = {}, set(out_b)

    def match():
        if len(paired) == len(out_a):
            return True
        choices = {
            a: [b for b in available if degree_a[a] == degree_b[b] and all(
                (x in out_a[a]) == (y in out_b[b]) and (x in in_a[a]) == (y in in_b[b])
                for x, y in paired.items())]
            for a in out_a if a not in paired
        }
        a = min(choices, key=lambda node: len(choices[node]))
        for b in choices[a]:
            paired[a] = b
            available.remove(b)
            if match():
                return True
            available.add(b)
            del paired[a]
        return False

    return match()


def similar_shapes(specs):
    """提示同占位连线、有向连接同构及特殊结构同类；并非完整语义去重。"""
    groups, generic, related = defaultdict(list), [], defaultdict(set)
    for offset, (_family, spec) in enumerate(specs):
        number = 447 + offset
        id_ = f'C{number}'
        if number in TIMELINES:
            groups[('timeline', '共轴时间带')].append(id_)
        elif number in SPECIAL_TYPES:
            groups[('special', SPECIAL_TYPES[number])].append(id_)
        else:
            points, edges = parse_scene(spec[3], spec[4])
            zones = spec[5] if len(spec) == 6 else ''
            # 同占位结构忽略箭头方向，避免反向图只改名称而漏报。
            placement = (tuple(sorted(points)),
                         tuple(sorted(tuple(sorted((a, b))) for a, b, _ in edges)))
            generic.append((id_, bool(zones), placement, _directed_graph(points, edges)))
    for group in groups.values():
        if len(group) > 1:
            for id_ in group:
                related[id_].update(other for other in group if other != id_)
    for i, (a, zones_a, placement_a, graph_a) in enumerate(generic):
        for b, zones_b, placement_b, graph_b in generic[i + 1:]:
            if zones_a == zones_b and (placement_a == placement_b or _same_topology(graph_a, graph_b)):
                related[a].add(b)
                related[b].add(a)
    return {id_: sorted(others, key=lambda value: int(value[1:])) for id_, others in related.items()}


def build():
    specs = all_specs()
    if len(specs) != 100:
        raise ValueError(f'必须有 100 个候选，当前 {len(specs)}')
    if len({spec[0] for _, spec in specs}) != 100:
        raise ValueError('候选名称重复')
    parallels = similar_shapes(specs)
    DEST.mkdir(parents=True, exist_ok=True)
    for offset, (family, spec) in enumerate(specs):
        number = 447 + offset
        contract = make_contract(number, family, spec, parallels.get(f'C{number}', ()))
        text = yaml.dump(contract, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=100)
        (DEST / f'C{number}-relation-{number}.yaml').write_text(text, encoding='utf-8')
    print(f'写入 {len(specs)} 份候选契约：C447–C546；其中 {len(parallels)} 项标记本批近形，未修改正式库')


if __name__ == '__main__':
    build()
