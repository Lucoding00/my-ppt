# -*- coding: utf-8 -*-
"""R36 骨架回归：直接用仓库里的 Playbook 骨架，不依赖进程外的契约。

    .venv/bin/python tools/test_r36.py

分两部分：
1. 正向 —— 现行已注册的流程、数据与信息组件骨架原样通过正式校验器。
2. 负向 —— 对骨架做结构破坏（少一步、缺头尾、矩阵缺格等），必须且只能报 R36。

骨架从 `assets/component-playbook.md` 读，改 Playbook 后自动跟着变。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bs4 import BeautifulSoup
from tools import validate
from tools.candidates import render

PLAYBOOK = ROOT / "assets" / "component-playbook.md"


def skeletons() -> dict[str, str]:
    """代号 → Playbook 里的 HTML 骨架（与 validate.FLOW_CODE 的根类一一对应）。"""
    text = PLAYBOOK.read_text(encoding="utf-8")
    pattern = r"^## ([A-Z]{1,2}) .+?\n\n(.*?)\n\n```html\n(.*?)\n```\n"
    return {m.group(1): m.group(3) for m in re.finditer(pattern, text, flags=re.S | re.M)}


def body_of(html: str) -> str:
    return render.build_body("focus", {"main": html}, {"main": "组件"}, "R36 回归", "骨架用例")


def errors(html: str) -> list[tuple[str, str]]:
    rep = validate.check(body_of(html))
    return [(i["rule"], i["msg"]) for i in rep.errors]


def soup_of(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "html.parser")


def drop(node) -> None:
    node.decompose()


def add_clone(soup: BeautifulSoup, parent, selector: str) -> None:
    parent.append(BeautifulSoup(str(soup.select_one(selector)), "html.parser"))


CASES: list[tuple[str, str, object, bool]] = []


def case(name: str, code: str, mutate, expect_r36: bool = True,
         also: tuple[str, ...] = ()) -> None:
    """expect_r36=False 表示这个用法应当照样通过；also 是允许同时出现的别的规则。"""
    CASES.append((name, code, mutate, (expect_r36, also)))


# ------------------------------------------------ 正向：当前 FLOW_SKELETON 的全部骨架
def main() -> int:
    sk = skeletons()
    ok = True
    missing = [c for c in validate.FLOW_CODE.values() if c not in sk]
    if missing:
        print("✗ Playbook 里缺这些骨架：", missing)
        return 1
    # sk 的键是代号（Playbook 标题），不是根类
    by_code = {code: html for code, html in sk.items() if code in set(validate.FLOW_CODE.values())}
    for code in sorted(by_code):
        errs = errors(by_code[code])
        if errs:
            ok = False
            print("✗ 原样用例", code, errs[:2])
    print(f"✓ 正向：{len(by_code)} 个注册骨架原样通过")

    # ------------------------------------------------ 负向用例
    case("OC 步骤只剩 2 个", "OC", lambda s: [drop(n) for n in s.select(".ppt-owner-chain__step")[2:]])
    case("OC 步骤加到 6 个仍通过", "OC",
         lambda s: add_clone(s, s.select_one(".ppt-owner-chain__row"), ".ppt-owner-chain__step"),
         expect_r36=False)
    case("OC 缺 __foot", "OC", lambda s: drop(s.select_one(".ppt-owner-chain__foot")))
    case("OC 头尾顺序颠倒", "OC",
         lambda s: s.select_one(".ppt-owner-chain").insert(0, s.select_one(".ppt-owner-chain__foot")))
    case("IL 条目只剩 2 个", "IL", lambda s: [drop(n) for n in s.select(".ppt-issue-list__item")[2:]])
    case("RM 只剩 2 条活动", "RM", lambda s: [drop(n) for n in s.select(".ppt-raci-matrix__row")[3:]])
    case("RM 数据行少一格", "RM",
         lambda s: drop(s.select(".ppt-raci-matrix__row")[1].select(".ppt-raci-matrix__cell")[-1]))
    case("RM 删掉表头行", "RM", lambda s: drop(s.select_one(".ppt-raci-matrix__row--head")))
    case("RM 多一行（5 条活动）仍通过", "RM",
         lambda s: add_clone(s, s.select_one(".ppt-raci-matrix__grid"), ".ppt-raci-matrix__row:not(.ppt-raci-matrix__row--head)"),
         expect_r36=False)
    case("SM 两个合计行", "SM",
         lambda s: add_clone(s, s.select_one(".ppt-score-matrix__grid"), ".ppt-score-matrix__row--total"))
    case("IO 少一个交接物", "IO", lambda s: drop(s.select_one(".ppt-io-chain__out")))
    case("PD 五个象限", "PD",
         lambda s: add_clone(s, s.select_one(".ppt-pdca__grid"), ".ppt-pdca__q"))
    case("PD 两个 --tl", "PD",
         lambda s: s.select(".ppt-pdca__q")[1].__setitem__("class", ["ppt-pdca__q", "ppt-pdca__q--tl"]))
    case("CO 缺 __check", "CO", lambda s: drop(s.select_one(".ppt-conditional-route__check")))
    case("RH 数据行少一格", "RH",
         lambda s: drop(s.select(".ppt-risk-heat__row")[1].select(".ppt-risk-heat__cell")[-1]))
    case("CH 泳道少一个环节", "CH",
         lambda s: drop(s.select(".ppt-channel-partner__row")[1].select(".ppt-channel-partner__stage")[-1]))
    case("DH 少一行", "DH",
         lambda s: drop(s.select(".ppt-delta-heat__row")[-1]))
    case("GS 缺 __root 总目标", "GS", lambda s: drop(s.select_one(".ppt-goal-split__root")))
    case("DF 缺 __src 数据源", "DF", lambda s: drop(s.select_one(".ppt-data-flow__src")))
    case("AG 队列只剩 2 行", "AG",
         lambda s: drop(s.select(".ppt-queue-aging__row")[-1]), also=("R42",))
    case("AG 缺 __head", "AG", lambda s: drop(s.select_one(".ppt-queue-aging__head")))
    case("SF 只有 2 个状态", "SF",
         lambda s: [drop(n) for n in s.select(".ppt-state-machine__node")[2:]], also=("R41",))
    case("SF 去掉全部回退带", "SF",
         lambda s: [drop(n) for n in s.select(".ppt-state-machine__back")])
    case("SF 少一条正向箭头", "SF",
         lambda s: drop(s.select(".ppt-state-machine__arrow")[-1]), also=("R41",))
    case("SF 回退带没写条件", "SF",
         lambda s: drop(s.select_one(".ppt-state-machine__back span")), also=("R41",))
    case("SF 状态没有 --c 列号", "SF",
         lambda s: s.select(".ppt-state-machine__node")[1].__setitem__("style", ""),
         also=("R41",))
    case("SF 只有 1 条回退仍通过", "SF",
         lambda s: drop(s.select(".ppt-state-machine__back")[-1]), expect_r36=False)

    for name, code, mutate, spec in CASES:
        html = by_code[code]
        soup = soup_of(html)
        mutate(soup)
        errs = errors(str(soup))
        expect, also = spec if isinstance(spec, tuple) else (spec, ())
        want = {"R36", *also}
        r36 = [e for e in errs if e[0] == "R36"]
        others = [e for e in errs if e[0] not in want]
        hit = [e for e in errs if e[0] in want]
        good = (len(hit) >= 1 and not others) if expect else (not errs)
        ok &= good
        print(("✓" if good else "✗"), name, "→",
              "；".join(m for _, m in r36) if r36 else ("无错误" if not errs else errs[:2]),
              ("| 其它: " + str(others)) if others else "")
    print("ALL OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
