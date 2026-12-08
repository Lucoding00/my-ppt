# -*- coding: utf-8 -*-
"""由选型册生成 docs/site 的自包含静态副本。

    python -m tools.sync_site_catalog

CSS 与脚本内联；仅在本地 out/ 生成的预览链接和不存在的旧说明页不放进副本。
"""
from collections import Counter
from pathlib import Path
import re
import sys

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.validate import COMPONENT_MAP

SOURCE = ROOT / 'examples/component-catalog.html'
DEST = ROOT / 'docs/site/lib/component-catalog.html'


def build():
    source = SOURCE.read_text(encoding='utf-8')
    sections = BeautifulSoup(source, 'html.parser').select('.entry[id]')
    counts = Counter(section['id'] for section in sections)
    missing = set(COMPONENT_MAP) - counts.keys()
    extra = counts.keys() - set(COMPONENT_MAP)
    duplicates = [code for code, count in counts.items() if count != 1]
    if missing or extra or duplicates:
        raise ValueError(f'选型册与正式库不一致：缺少 {sorted(missing)}；多出 {sorted(extra)}；重复 {sorted(duplicates)}')
    css = (ROOT / 'assets/components-v2.css').read_text(encoding='utf-8')
    js = (ROOT / 'assets/bar-trends.js').read_text(encoding='utf-8')
    script = '<script src="../assets/bar-trends.js" defer></script>'
    link = '<link rel="stylesheet" href="../assets/components-v2.css">'
    if source.count(script) != 1 or source.count(link) != 1:
        raise SystemExit('选型册的 CSS 或脚本引用已改变，请更新静态副本生成器')
    result = source.replace(script, f'<script>{js}</script>').replace(link, f'<style>{css}</style>')
    result = result.replace('href="../docs/site/layout-candidates.html"', 'href="../layout-candidates.html"')
    result = re.sub(r'\s*(?:·\s*)?<a\b[^>]*href="\.\./out/[^"]*"[^>]*>.*?</a>',
                    '', result, flags=re.S)
    result = re.sub(r'\s*<a\b[^>]*href="fishbone\.html#fish"[^>]*>.*?</a>',
                    '', result, flags=re.S)
    return result


def main():
    result = build()
    DEST.write_text(result, encoding='utf-8')
    print(f'自包含选型册 → {DEST.relative_to(ROOT)} ({len(result) / 1024:.0f} KB)')


if __name__ == '__main__':
    main()
