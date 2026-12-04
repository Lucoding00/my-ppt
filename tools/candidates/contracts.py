# -*- coding: utf-8 -*-
"""读取并校验候选契约（examples/candidates/{components,layouts}/*.yaml）。

契约是候选的唯一事实来源：渲染器只读契约，评审册只展示契约，
入库时也按契约把槽位、变量和校验规则搬进正式库。
"""
from __future__ import annotations

import re
from math import isfinite
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONTRACT_DIR = ROOT / "examples" / "candidates"
KEY_RE = re.compile(r"^[a-z][a-z0-9-]*$")
ID_RE = {"components": re.compile(r"^C\d+$"), "layouts": re.compile(r"^L\d+$")}

LAYOUT_REQUIRED = ("id", "key", "name", "family", "narrative", "use", "not_for", "rows", "sample")
COMPONENT_REQUIRED = ("id", "key", "name", "family", "relationship", "content_shape",
                      "root", "slots", "not_for", "demo", "css")
DEFAULT_CONTEXTS = ({"layout": "focus", "slot": "main"},
                    {"layout": "compare", "slot": "left"})


class ContractError(ValueError):
    pass


def _require(path: Path, data: dict, fields) -> None:
    missing = [f for f in fields if not data.get(f)]
    if missing:
        raise ContractError(f"{path.name}: 缺少字段 {', '.join(missing)}")


def _rows(path: Path, raw) -> tuple:
    """YAML 的行列表 → myppt.layouts 的 rows 结构。"""
    if not isinstance(raw, (list, tuple)) or not raw:
        raise ContractError(f"{path.name}: rows 应为非空行列表")
    rows = []
    for r, row in enumerate(raw):
        if not isinstance(row, (list, tuple)) or not row:
            raise ContractError(f"{path.name}: 第 {r + 1} 行应为非空单元格列表")
        cells = []
        for cell in row:
            if not isinstance(cell, (list, tuple)) or len(cell) != 2:
                raise ContractError(f"{path.name}: 第 {r + 1} 行的单元格应写成 [槽位, 宽度]")
            slots, weight = cell
            if isinstance(slots, str):
                slots = (slots,)
            elif isinstance(slots, (list, tuple)):
                slots = tuple(slots)
            else:
                raise ContractError(f"{path.name}: 第 {r + 1} 行槽位名无效")
            if not slots or not all(isinstance(s, str) and re.fullmatch(r"[a-z][a-z0-9_]*", s) for s in slots):
                raise ContractError(f"{path.name}: 第 {r + 1} 行槽位名无效")
            try:
                weight = float(weight)
            except (TypeError, ValueError) as exc:
                raise ContractError(f"{path.name}: 第 {r + 1} 行宽度须为正数") from exc
            if not isfinite(weight) or weight <= 0:
                raise ContractError(f"{path.name}: 第 {r + 1} 行宽度须为正数")
            cells.append((slots, weight))
        rows.append(tuple(cells))
    if not rows:
        raise ContractError(f"{path.name}: rows 不能为空")
    return tuple(rows)


def _check_layout(path: Path, data: dict) -> dict:
    _require(path, data, LAYOUT_REQUIRED)
    if not ID_RE["layouts"].match(str(data["id"])):
        raise ContractError(f"{path.name}: 版式 id 应为 L+数字")
    if not KEY_RE.match(str(data["key"])):
        raise ContractError(f"{path.name}: key 应为小写字母与连字符")
    from myppt.layouts import APPROVED_LAYOUT_IDS, LAYOUTS, LAYOUT_ROW_WEIGHTS, COMPACT_ROWS
    status = data.get("status", "candidate")
    if status not in ("candidate", "formal"):
        raise ContractError(f"{path.name}: status 应为 candidate 或 formal")
    if status == "formal":
        if (APPROVED_LAYOUT_IDS.get(data["id"]) != data["key"] or
                data.get("formal_code") != data["key"] or data["key"] not in LAYOUTS):
            raise ContractError(f"{path.name}: 已入库版式的编号与正式 key 不一致")
    elif (data["key"] in LAYOUTS or data["id"] in APPROVED_LAYOUT_IDS or
          data["key"].upper() in APPROVED_LAYOUT_IDS or data.get("formal_code") is not None):
        raise ContractError(f"{path.name}: 候选不能覆盖已入库版式或声明 formal_code")
    rows = _rows(path, data["rows"])
    names = [name for row in rows for cell, _ in row for name in cell]
    if len(names) != len(set(names)):
        raise ContractError(f"{path.name}: 槽位重复 {names}")
    sample = data["sample"]
    if not sample.get("topic") or not sample.get("title") or not sample.get("slots"):
        raise ContractError(f"{path.name}: sample 需要 topic / title / slots")
    if set(sample["slots"]) != set(names):
        raise ContractError(f"{path.name}: sample.slots {sorted(sample['slots'])} "
                            f"与 rows 槽位 {sorted(names)} 不一致")
    compact = [int(i) for i in data.get("compact", [])]
    if any(not 0 <= i < len(rows) for i in compact):
        raise ContractError(f"{path.name}: compact 行号越界")
    row_weights = data.get("row_weights")
    if row_weights is not None:
        if not isinstance(row_weights, (list, tuple)) or any(isinstance(weight, bool) for weight in row_weights):
            raise ContractError(f"{path.name}: row_weights 须为正数列表")
        try:
            row_weights = tuple(float(weight) for weight in row_weights)
        except (TypeError, ValueError) as exc:
            raise ContractError(f"{path.name}: row_weights 须为正数列表") from exc
        if (len(row_weights) != len(rows) or compact or
                any(not isfinite(weight) or weight <= 0 for weight in row_weights)):
            raise ContractError(f"{path.name}: row_weights 须与行数一致、全部为正，且不能和 compact 同用")
    if status == "formal":
        key = data["key"]
        formal_compact = {index for name, index in COMPACT_ROWS if name == key}
        if (rows != LAYOUTS[key][1] or row_weights != LAYOUT_ROW_WEIGHTS.get(key) or
                set(compact) != formal_compact):
            raise ContractError(f"{path.name}: 已入库契约必须与正式槽位及权重一致")
    regions = data.get("regions") or {}
    unknown = sorted(set(regions) - set(names))
    if unknown:
        raise ContractError(f"{path.name}: regions 出现未知槽位 {unknown}")
    data = dict(data, status=status, rows=rows, compact=compact, row_weights=row_weights, regions=regions, path=path)
    return data


def _check_component(path: Path, data: dict, layouts: dict) -> dict:
    _require(path, data, COMPONENT_REQUIRED)
    if not ID_RE["components"].match(str(data["id"])):
        raise ContractError(f"{path.name}: 组件 id 应为 C+数字")
    if not KEY_RE.match(str(data["key"])):
        raise ContractError(f"{path.name}: key 应为小写字母与连字符")
    root = str(data["root"])
    if not root.startswith("ppt-"):
        raise ContractError(f"{path.name}: root 应以 ppt- 开头")
    status = data.get("status", "candidate")
    formal_code = data.get("formal_code")
    if status not in ("candidate", "formal"):
        raise ContractError(f"{path.name}: status 应为 candidate 或 formal")
    if status == "formal":
        from tools import validate
        if not isinstance(formal_code, str) or root not in validate.COMPONENT_MAP.get(formal_code, []):
            raise ContractError(f"{path.name}: formal_code 须与正式注册中的 root 一致")
    elif formal_code is not None:
        raise ContractError(f"{path.name}: 候选不能声明 formal_code")
    demo = data["demo"]
    if not demo.get("topic") or not demo.get("title") or not demo.get("html"):
        raise ContractError(f"{path.name}: demo 需要 topic / title / html")
    if f'class="{root}' not in demo["html"]:
        raise ContractError(f"{path.name}: demo.html 里找不到根类名 {root}")
    contexts = []
    for ctx in data.get("contexts") or DEFAULT_CONTEXTS:
        layout, slot = ctx["layout"], ctx["slot"]
        if layout not in layouts:
            raise ContractError(f"{path.name}: contexts 用了未知版式 {layout}")
        if slot not in layouts[layout]:
            raise ContractError(f"{path.name}: 版式 {layout} 没有槽位 {slot}")
        contexts.append({"layout": layout, "slot": slot})
    if len(contexts) < 2:
        raise ContractError(f"{path.name}: 组件至少要在 2 个版式里落地")
    data = dict(data, status=status, contexts=contexts, path=path)
    return data


def _layout_slots() -> dict:
    import sys
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from myppt.layouts import LAYOUTS, slot_names
    return {key: slot_names(rows) for key, (_, rows) in LAYOUTS.items()}


def load(kind: str) -> list[dict]:
    if kind not in ID_RE:
        raise ValueError(f"未知契约类型 {kind}")
    layouts = _layout_slots()
    items, seen = [], set()
    def _id_key(path):
        digits = "".join(ch for ch in path.name.split("-", 1)[0] if ch.isdigit())
        return (int(digits) if digits else 0, path.name)

    for path in sorted((CONTRACT_DIR / kind).glob("*.yaml"), key=_id_key):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ContractError(f"{path.name}: 契约必须是映射")
        item = _check_component(path, data, layouts) if kind == "components" else _check_layout(path, data)
        for field in ("id", "key"):
            if item[field] in seen:
                raise ContractError(f"{path.name}: {field} {item[field]} 重复")
            seen.add(item[field])
        items.append(item)
    return items
