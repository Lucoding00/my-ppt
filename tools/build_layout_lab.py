# -*- coding: utf-8 -*-
"""生成可离线使用的版式候选试验台，并实测每个槽位与正式组件的示例适配。

    python -m tools.build_layout_lab

需要 PyYAML、Playwright 与 Chromium。读取已确认和待评的版式契约及正式组件样例，
不调用模型，也不会覆盖组件历史总览。检查范围为内置示例，不能代替实际素材的
语义、内容长度和最终页面核验。
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import tempfile
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

from myppt import layouts as L
from tools import validate
from tools.candidates import contracts, render
from tools.candidates.causal_geometry import GEOMETRY as CAUSAL_GEOMETRY, PAIRS
from tools.candidates.layout_fixtures import formal_components, primitives
from tools.candidates.layout_fit import SAMPLE_FIT
from tools.candidates.queue_geometry import GEOMETRY as QUEUE_GEOMETRY
from tools.candidates.render_check import ARGS, PROBE, summarize

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "tools/layout-lab.template.html"
OUTPUT = ROOT / "docs/site/layout-candidates.html"
MANIFEST = ROOT / "examples/candidates/layout-compatibility.json"


def source_fingerprint() -> str:
    """使兼容结果随契约、骨架、样式、校验和预览壳变化而过期。"""
    paths = [
        ROOT / name for name in (
            "assets/base-shell.css", "assets/components-v2.css", "assets/component-playbook.md",
            "examples/component-catalog.html", "myppt/layouts.py", "tools/validate.py",
            "tools/selection_board.py", "tools/candidates/contracts.py", "tools/candidates/blocks.py",
            "tools/candidates/layout_fixtures.py", "tools/candidates/layout_fit.py", "tools/candidates/render.py",
            "tools/candidates/render_check.py", "tools/candidates/causal_geometry.py",
            "tools/candidates/queue_geometry.py", "tools/build_layout_lab.py", "tools/layout-lab.template.html",
        )
    ] + sorted((ROOT / "examples/candidates/layouts").glob("*.yaml"))
    digest = hashlib.sha256()
    for path in sorted(paths):
        digest.update(str(path.relative_to(ROOT)).encode("utf-8") + b"\0")
        digest.update(path.read_bytes() + b"\0")
    return digest.hexdigest()


def slot_defaults(contract: dict) -> dict[str, str]:
    defaults = {}
    for name, blocks in contract["sample"]["slots"].items():
        if len(blocks) != 1 or set(blocks[0]) != {"fixture"}:
            raise ValueError(f'{contract["id"]}/{name} 须使用一个可替换 fixture')
        defaults[name] = blocks[0]["fixture"]["ref"]
    return defaults


def categorise(book: dict) -> dict:
    soup = BeautifulSoup((ROOT / "examples/component-catalog.html").read_text(encoding="utf-8"), "html.parser")
    categories = {entry["id"]: entry.get("data-category", "其他") for entry in soup.select(".entry[id]")}
    if set(categories) != set(book):
        raise ValueError("正式选型册与组件 Playbook 不一致")
    return {code: dict(item, category=categories[code]) for code, item in sorted(book.items())}


def extra_geometry(page, code: str) -> list[str]:
    if code in ("BF", "IP", "TC"):
        return page.evaluate(CAUSAL_GEOMETRY, {
            "root": validate.COMPONENT_MAP[code][0], "pairs": PAIRS.get(code, {}), "loop": code == "BF",
        })
    if code == "AG":
        return page.evaluate(QUEUE_GEOMETRY)
    return []


def _slot_geometry(page) -> dict:
    return page.evaluate("""() => Object.fromEntries([...document.querySelectorAll('[data-slot]')].map(el => {
      const r=el.getBoundingClientRect();
      return [el.dataset.slot, [Math.round(r.width),Math.round(r.height)]];
    }))""")


def build() -> dict:
    candidates = contracts.load("layouts")
    if not candidates:
        raise ValueError("没有版式候选契约")
    book = categorise(formal_components())
    auxiliary = primitives()
    refs = {**auxiliary, **book}
    for code, component in book.items():
        body = render.build_body("focus", {"main": component["html"]}, {"main": "正式组件"},
                                 "版式实验", component["name"])
        errors = validate.check(body).errors
        if errors:
            raise ValueError(f"正式组件 {code} 的 Playbook 示例结构有误：{errors}")

    payload = {"layouts": [], "components": book, "primitives": auxiliary,
               "rules": {"maxTypes": validate.MAX_TOTAL, "maxStructure": 2,
                         "structural": sorted(validate.STRUCT_LETTERS & set(book))},
               "css": render.BASE_CSS + "\n" + render.SHELL_CSS}
    matrix, tested, passed = {}, 0, 0
    with tempfile.TemporaryDirectory(prefix="myppt-layout-lab-") as tmp, sync_playwright() as p:
        opts = {"headless": True, "args": ARGS}
        if os.environ.get("MYPPT_CHROMIUM"):
            opts["executable_path"] = os.environ["MYPPT_CHROMIUM"]
        browser = p.chromium.launch(**opts)
        browser_version = browser.version
        try:
            page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
            console = []
            page.on("pageerror", lambda err: console.append(str(err)))
            page.on("console", lambda msg: console.append(f"{msg.type}: {msg.text}")
                    if msg.type in ("warning", "error") else None)
            for candidate in candidates:
                cid = candidate["id"]
                defaults = slot_defaults(candidate)
                formal = [ref for ref in defaults.values() if not ref.startswith('$')]
                if (not 1 <= len(formal) <= validate.MAX_TOTAL or len(set(formal)) != len(formal) or
                        len(set(formal) & validate.STRUCT_LETTERS) > 2):
                    raise ValueError(f"{cid}: 默认组合须符合 R07，且不重复放同一个组件")
                rendered = render.render_layout(candidate)
                if rendered["report"].errors or rendered["report"].warns:
                    raise ValueError(f"{cid} 默认示例结构未通过：{rendered['report'].errors} {rendered['report'].warns}")
                target = Path(tmp) / f"{cid}.html"
                target.write_text(rendered["page"], encoding="utf-8")
                console.clear()
                page.goto(target.as_uri())
                page.evaluate("() => document.fonts.ready")
                result = summarize(page.evaluate(PROBE), console)
                result["issues"].extend(page.evaluate(SAMPLE_FIT))
                for ref in defaults.values():
                    if not ref.startswith('$'):
                        result["issues"].extend(extra_geometry(page, ref))
                if result["issues"]:
                    raise ValueError(f"{cid} 默认示例渲染未通过：{result['issues']}")
                image = "data:image/png;base64," + base64.b64encode(page.screenshot(type="png")).decode("ascii")
                sizes = _slot_geometry(page)
                names = L.slot_names(candidate["rows"])
                page.evaluate("""html => document.querySelectorAll('[data-slot]').forEach(el => el.innerHTML=html)""",
                              auxiliary["$note"]["html"])
                baseline = summarize(page.evaluate(PROBE), console)
                if not baseline["ok"]:
                    raise ValueError(f"{cid} 简短占位布局不合规：{baseline['issues']}")
                by_slot = {}
                for name in names:
                    allowed, failures = [], 0
                    for ref, item in refs.items():
                        page.evaluate("""([name,html]) => {
                          document.querySelector(`[data-slot="${name}"]`).innerHTML=html;
                        }""", [name, item["html"]])
                        result = summarize(page.evaluate(PROBE), console)
                        if result["ok"]:
                            result["issues"].extend(page.evaluate(SAMPLE_FIT))
                        if not result["issues"] and not ref.startswith('$'):
                            result["issues"].extend(extra_geometry(page, ref))
                        tested += 1
                        if not result["issues"]:
                            allowed.append(ref)
                            passed += 1
                        else:
                            failures += 1
                        page.evaluate("""([name,html]) => {
                          document.querySelector(`[data-slot="${name}"]`).innerHTML=html;
                        }""", [name, auxiliary["$note"]["html"]])
                    if defaults[name] not in allowed:
                        raise ValueError(f"{cid}/{name} 的默认样例 {defaults[name]} 未通过单槽检查")
                    if len(allowed) < 2:
                        raise ValueError(f"{cid}/{name} 可替换选项不足 2 个")
                    by_slot[name] = {"size": sizes[name], "allowed": allowed, "excluded": failures}
                matrix[cid] = by_slot
                payload["layouts"].append({
                    "id": cid, "key": candidate["key"], "name": candidate["name"],
                    "status": candidate["status"], "formalCode": candidate.get("formal_code"),
                    "family": candidate["family"], "narrative": candidate["narrative"],
                    "use": candidate["use"], "notFor": candidate["not_for"],
                    "similar": candidate.get("similar", ""),
                    "slots": [{"name": name, "label": candidate["regions"].get(name, name),
                               "default": defaults[name], **by_slot[name]} for name in names],
                    "body": rendered["body"], "image": image,
                })
                total = sum(len(s["allowed"]) for s in by_slot.values())
                print(f"{cid} {candidate['name']}：{len(names)} 槽、{total} 个示例适配通过", flush=True)
        finally:
            browser.close()

    covered = sorted({ref for layout in matrix.values() for slot in layout.values()
                      for ref in slot["allowed"] if not ref.startswith('$')})
    unplaced = sorted(set(book) - set(covered))
    fingerprint = source_fingerprint()
    manifest = {"version": 1, "source_fingerprint": fingerprint, "viewport": [1280, 720],
                "environment": {"browser": f"Chromium {browser_version}", "fonts": "system fallback; not embedded"},
                "layouts": len(candidates),
                "approved_layouts": sum(item['status'] == 'formal' for item in candidates),
                "candidate_layouts": sum(item['status'] == 'candidate' for item in candidates),
                "formal_components": len(book), "tested_single_slots": tested, "passed_single_slots": passed,
                "covered_components": covered, "unplaced_components": unplaced, "slots": matrix}
    payload["summary"] = {key: manifest[key] for key in (
        "layouts", "approved_layouts", "candidate_layouts", "formal_components", "tested_single_slots", "passed_single_slots",
        "covered_components", "unplaced_components", "source_fingerprint", "environment")}
    template = TEMPLATE.read_text(encoding="utf-8")
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    if template.count("/*LAYOUT_LAB_DATA*/null") != 1:
        raise ValueError("版式试验台模板缺少唯一 DATA 占位")
    html = template.replace("/*LAYOUT_LAB_DATA*/null", encoded)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html, encoding="utf-8")
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n单槽实测 {tested} 次，{passed} 次通过；{len(covered)}/{len(book)} 个组件至少有一处适配。")
    if unplaced:
        print("未找到通过的示例槽位：" + "、".join(unplaced))
    print(f"版式试验台 → {OUTPUT.relative_to(ROOT)} ({len(html)//1024} KB)")
    return manifest


if __name__ == "__main__":
    build()
