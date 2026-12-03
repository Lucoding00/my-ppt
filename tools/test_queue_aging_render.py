# -*- coding: utf-8 -*-
"""AG 正式 CSS 的 focus / sidebar 渲染与实际几何回归。

    MYPPT_CHROMIUM=/path/to/chromium python -m tools.test_queue_aging_render
    MYPPT_CHROMIUM=/path/to/chromium python -m tools.test_queue_aging_render --out out/queue-aging-tests

需要 Playwright 与 Chromium。默认生成临时文件；指定 --out 可保留页面和截图。
"""
from __future__ import annotations

import argparse
import os
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from tools import validate
from tools.candidates import render
from tools.candidates.blocks import b_callout, b_facts, b_note
from tools.candidates.render_check import ARGS, check_pages
from tools.test_queue_aging import make_variant
from tools.test_r36 import skeletons

GEOMETRY = r"""() => {
  const errors = [];
  for (const root of document.querySelectorAll('.ppt-queue-aging')) {
    const max = Number(root.dataset.scaleMax);
    const swatches = [...root.querySelectorAll('.ppt-queue-aging__swatch')];
    for (const track of root.querySelectorAll('.ppt-queue-aging__track')) {
      const trackWidth = track.getBoundingClientRect().width;
      const segments = [...track.querySelectorAll('.ppt-queue-aging__segment')];
      segments.forEach((seg, i) => {
        const value = Number(seg.dataset.value ?? seg.textContent.trim());
        const actual = seg.getBoundingClientRect().width;
        const target = trackWidth * value / max;
        if (Math.abs(actual - target) > 0.2) errors.push(`宽度 ${actual} ≠ ${target} px`);
        if (getComputedStyle(seg).backgroundColor !== getComputedStyle(swatches[i]).backgroundColor)
          errors.push(`第 ${i + 1} 色段与图例颜色不一致`);
        if (value === 0 && actual !== 0) errors.push(`零值色段仍占 ${actual} px`);
      });
    }
  }
  return errors;
}"""


def build_jobs(out: Path):
    cases = [('playbook', skeletons()['AG'])]
    cases += [(f'{rows}x{buckets}', make_variant(rows, buckets))
              for rows in range(3, 6) for buckets in range(3, 6)]
    cases += [('5x5-no-risk', make_variant(5, 5, no_risk=True)),
              ('5x5-tiny', make_variant(5, 5, tiny=True)),
              ('5x5-tiny-no-risk', make_variant(5, 5, tiny=True, no_risk=True)),
              ('5x5-all-zero', make_variant(5, 5, all_zero=True)),
              ('5x5-all-zero-no-risk', make_variant(5, 5, all_zero=True, no_risk=True))]
    jobs = []
    out.mkdir(parents=True, exist_ok=True)
    for name, html in cases:
        for layout in ('focus', 'sidebar'):
            slots = {'main': html + b_note({'text': '示例数据，仅用于验证布局与读法。'})}
            regions = {'main': '账龄主图'}
            if layout == 'sidebar':
                slots['aside'] = b_facts({'title': '统计口径', 'rows': [
                    ['时点', '月末在办'], ['分组', '处理队列'], ['提示', '按同一件数刻度比较']]})
                regions['aside'] = '口径说明'
            after = b_callout({'mark': '结论', 'text': '按账龄和队列同时识别积压。'})
            body = render.build_body(layout, slots, regions, '运营时效', '比较各队列的积压账龄', after)
            rep = validate.check(body)
            if rep.errors or rep.warns:
                raise AssertionError((name, layout, rep.errors, rep.warns))
            target = out / f'{name}-{layout}.html'
            target.write_text(render.shell(body, name, render.BASE_CSS), encoding='utf-8')
            jobs.append({'id': f'{name}-{layout}', 'file': target,
                         'shot': out / f'{name}-{layout}.png'})
    return jobs


def run(out: Path):
    jobs = build_jobs(out)
    results = check_pages(jobs)
    failures = [(name, result['issues']) for name, result in results.items() if not result['ok']]
    with sync_playwright() as p:
        launch = {'headless': True, 'args': ARGS}
        if os.environ.get('MYPPT_CHROMIUM'):
            launch['executable_path'] = os.environ['MYPPT_CHROMIUM']
        browser = p.chromium.launch(**launch)
        page = browser.new_page(viewport={'width': 1280, 'height': 720})
        for job in jobs:
            page.goto(job['file'].resolve().as_uri())
            page.evaluate('() => document.fonts.ready')
            errors = page.evaluate(GEOMETRY)
            if errors:
                failures.append((job['id'], errors))
        browser.close()
    for name, issues in failures:
        print('FAIL', name, issues[:5])
    print(f'AG 正式样式：{len(jobs) - len({name for name, _ in failures})}/{len(jobs)} 页面通过结构、渲染和几何检查')
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='保留页面和截图的目录')
    args = parser.parse_args()
    if args.out:
        return run(args.out)
    with tempfile.TemporaryDirectory(prefix='myppt-ag-') as tmp:
        return run(Path(tmp))


if __name__ == '__main__':
    raise SystemExit(main())
