# -*- coding: utf-8 -*-
"""契约 → 页面 → 自检 → 评审册。

    python -m tools.candidates.build              # 全部候选
    python -m tools.candidates.build C82 C112     # 只重建指定候选，评审册仍含全部
    python -m tools.candidates.build --no-render  # 只跑结构校验，不开无头浏览器
    python -m tools.candidates.build --publish    # 另把组件总览写一份到 examples/candidates/（入库、随仓库推送）

每个候选先过正式校验器（ERROR 必须为 0），再按 1280×720 渲染查溢出、裁切、
出界、小字号和控制台报错。产物在 out/candidates/，评审册是 index.html。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.candidates import contracts, render
from tools.candidates.gallery import write_gallery
from tools.candidates.overview import write_overview

OUT = ROOT / "out" / "candidates"
ENTRIES = OUT / "entries.json"
REPORT = OUT / "report.json"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _view(contract: dict, kind: str, page: dict) -> dict:
    name = f'{contract["id"]}-{contract["key"]}' + (f'-{page["context"]}' if kind == "components" else "")
    folder = "components" if kind == "components" else "layouts"
    path = OUT / folder / f"{name}.html"
    _write(path, page["page"])
    _write(OUT / folder / f"{name}.body.html", page["body"])
    return {"id": name, "label": f'{page["context"]} 版式' if kind == "components" else "实稿",
            "page": f"{folder}/{name}.html", "shot": f"shots/{name}.png",
            "file": path, "shot_path": OUT / "shots" / f"{name}.png", "report": page["report"]}


def _detail(contract: dict, kind: str) -> list[list[str]]:
    if kind == "components":
        rows = [["关系族", contract["family"]], ["关系", contract["relationship"]],
                ["内容形状", contract["content_shape"]],
                ["槽位", "；".join(f"{k}：{v}" for k, v in contract["slots"].items())]]
        if contract.get("variants"):
            rows.append(["变体", contract["variants"]])
    else:
        rows = [["叙事族", contract["family"]], ["叙事", contract["narrative"]],
                ["槽位", "、".join(render.L.slot_names(contract["rows"]))]]
        if contract.get("density"):
            rows.append(["密度", contract["density"]])
    rows.append(["不适用", contract["not_for"]])
    return rows


def _entry(contract: dict, kind: str, views: list[dict]) -> dict:
    checks, errors, warns, render_bad, checked = [], 0, 0, 0, 0
    for view in views:
        report = view["report"]
        errors += len(report.errors)
        warns += len(report.warns)
        result = view.get("render")
        if result is not None:
            checked += 1
            render_bad += 0 if result["ok"] else 1
        for item in report.errors:
            checks.append({"level": "bad", "text": f"[结构·{view['label']}] {item['rule']} {item['msg']}"})
        for item in report.warns:
            checks.append({"level": "warn", "text": f"[结构·{view['label']}] {item['rule']} {item['msg']}"})
        if result is not None and not result["ok"]:
            checks += [{"level": "bad", "text": f"[渲染·{view['label']}] {issue}"}
                       for issue in result["issues"]]
    checks.insert(0, {"level": "ok" if errors == 0 else "bad",
                      "text": f"结构校验 ERROR {errors} · WARN {warns}"})
    if checked:
        checks.insert(1, {"level": "ok" if render_bad == 0 else "bad",
                          "text": f"渲染检查 {checked - render_bad}/{checked} 个视图通过"})
    summary = contract["relationship"] if kind == "components" else contract["narrative"]
    out_views = [{"label": v["label"], "page": v["page"], "shot": v["shot"]} for v in views]
    if kind == "layouts":
        out_views.append({"label": "版式结构", "page": views[0]["page"] + "#structure", "shot": None})
    return {
        "kind": kind, "id": contract["id"], "key": contract["key"], "name": contract["name"],
        "status": contract.get("status", "candidate"), "formal_code": contract.get("formal_code"),
        "family": contract["family"], "summary": summary,
        "use": contract.get("use") or contract["content_shape"],
        "detail": _detail(contract, kind), "views": out_views, "checks": checks,
        "ok": errors == 0 and render_bad == 0,
        "structure": {"level": "ok" if errors == 0 else "bad",
                      "text": "结构 ✓" if errors == 0 else f"结构 ✗ {errors}"},
        "render": ({"level": "ok", "label": "渲染 ✓"} if checked and render_bad == 0 else
                   {"level": "bad", "label": f"渲染 ✗ {render_bad}"} if checked else
                   {"level": "", "label": "渲染未检"}),
    }


def _failed_entry(contract: dict, kind: str, error: Exception) -> dict:
    return {
        "kind": kind, "id": contract["id"], "key": contract["key"], "name": contract["name"],
        "status": contract.get("status", "candidate"), "formal_code": contract.get("formal_code"),
        "family": contract["family"],
        "summary": contract.get("relationship") or contract.get("narrative", ""),
        "use": "渲染失败：" + str(error), "detail": [["错误", str(error)]],
        "views": [], "checks": [{"level": "bad", "text": f"渲染失败：{error}"}],
        "ok": False, "structure": {"level": "bad", "text": "结构 ✗"},
        "render": {"level": "bad", "label": "渲染 ✗"},
    }


def _retain_current_entries(previous: list[dict], current: dict[str, dict]) -> dict[str, dict]:
    """保留已有检查结果，同时从契约刷新入库状态（局部重建也适用）。"""
    entries = {}
    for entry in previous:
        contract = current.get(entry["id"])
        if contract is not None:
            entries[entry["id"]] = dict(entry, status=contract.get("status", "candidate"),
                                        formal_code=contract.get("formal_code"))
    return entries


def main(argv: list[str]) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    only = {a for a in argv if not a.startswith("--")}
    do_render = "--no-render" not in argv

    all_contracts = {kind: contracts.load(kind) for kind in ("components", "layouts")}
    current = {c["id"]: c for items in all_contracts.values() for c in items}

    entries = {}
    if ENTRIES.exists():
        # 已删除的契约不再保留；局部重建时也要刷新所有旧条目的入库状态。
        entries = _retain_current_entries(json.loads(ENTRIES.read_text(encoding="utf-8")), current)

    views_by_id: dict[str, list[dict]] = {}
    failed = {}
    for kind in ("components", "layouts"):
        for contract in all_contracts[kind]:
            if only and contract["id"] not in only:
                continue
            try:
                pages = (render.render_component(contract) if kind == "components"
                         else [render.render_layout(contract)])
                views_by_id[contract["id"]] = [_view(contract, kind, page) for page in pages]
            except Exception as exc:                      # 一个候选坏掉不挡住其余
                failed[contract["id"]] = (contract, kind, exc)

    jobs = [{"id": v["id"], "file": v["file"], "shot": v["shot_path"]}
            for views in views_by_id.values() for v in views]
    results = {}
    if do_render and jobs:
        try:
            from tools.candidates.render_check import check_pages
            results = check_pages(jobs)
        except ImportError:
            print("未安装 playwright，跳过渲染检查（pip install playwright && playwright install chromium）")
    for views in views_by_id.values():
        for view in views:
            view["render"] = results.get(view["id"])

    for contract_id, views in views_by_id.items():
        kind = "components" if contract_id.startswith("C") else "layouts"
        contract = next(c for c in all_contracts[kind] if c["id"] == contract_id)
        entries[contract_id] = _entry(contract, kind, views)
    for contract_id, (contract, kind, exc) in failed.items():
        entries[contract_id] = _failed_entry(contract, kind, exc)

    def _order_key(entry):
        digits = "".join(ch for ch in entry["id"] if ch.isdigit())
        return (entry["kind"] != "components", int(digits) if digits else 0, entry["id"])

    ordered = sorted(entries.values(), key=_order_key)
    _write(ENTRIES, json.dumps(ordered, ensure_ascii=False, indent=1))
    _write(REPORT, json.dumps({
        "render_checked": bool(results),
        "pages": {v["id"]: {"structure": v["report"].items, "render": v.get("render")}
                  for views in views_by_id.values() for v in views},
    }, ensure_ascii=False, indent=1))
    index = write_gallery(ordered, OUT)
    overview = write_overview(OUT / "components-overview.html")
    published = None
    if "--publish" in argv:
        if all_contracts["components"]:
            published = write_overview(ROOT / "examples" / "candidates" / "components-overview.html", links=False)
        else:
            # 候选池清空后，仓库里那份是入库前的存档，不用空页覆盖
            print("组件候选池为空：保留 examples/candidates/components-overview.html 存档，不覆盖")

    width = max((len(e["name"]) for e in ordered), default=8)
    for entry in ordered:
        if entry["id"] in views_by_id or entry["id"] in failed:
            mark = "通过" if entry["ok"] else "不通过"
            print(f'{entry["id"]:<4} {entry["name"]:<{width}}  {entry["structure"]["text"]:<8} '
                  f'{entry["render"]["label"]:<8} {mark}')
            for line in entry["checks"]:
                if line["level"] == "bad":
                    print(f'      ✗ {line["text"]}')
    passed = sum(1 for e in ordered if e["ok"])
    print(f"\n{len(ordered)} 份契约，自检通过 {passed} 份 → {index}")
    print(f"组件候选总览（单文件，可直接发给别人）→ {overview}")
    if published:
        print(f"已同步入库副本 → {published}")
    return 0 if passed == len(ordered) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
