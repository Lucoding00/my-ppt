# -*- coding: utf-8 -*-
"""正式版式单文件展示册回归；不调用模型、网络或浏览器。

    python -m unittest tools.test_layout_gallery -v
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup
from myppt import layouts as L
from tools import layout_gallery as gallery, validate

ROOT = Path(__file__).resolve().parents[1]


class FormalLayoutGalleryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='formal-layout-gallery-test-')
        cls.dest = Path(cls.temp.name)
        cls.protected = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                         for name in ('myppt/layouts.py', 'assets/components-v2.css',
                                      'assets/component-playbook.md', 'tools/validate.py')}
        with patch.object(gallery, 'DEST', cls.dest), contextlib.redirect_stdout(io.StringIO()):
            cls.html = gallery.build()
        cls.entries = json.loads(re.search(r'^const layouts=(.*?);\n', cls.html, re.M).group(1))
        cls.resources = json.loads(re.search(r'^const resources=(.*?);\n', cls.html, re.M).group(1))

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_exact_coverage_of_all_formal_layouts(self):
        self.assertEqual(len(self.entries), 37)
        self.assertEqual({item['key'] for item in self.entries}, set(L.LAYOUTS))
        self.assertEqual([item['serial'] for item in self.entries], list(range(1, 38)))
        self.assertEqual(len({item['key'] for item in self.entries}), len(self.entries))

    def test_all_eight_new_skeletons_have_examples(self):
        new = {item['key'] for item in self.entries if item['newSkeleton']}
        self.assertEqual(new, gallery.NEW_SKELETONS)
        self.assertEqual(len(new), 8)
        for item in self.entries:
            if item['newSkeleton']:
                self.assertFalse(item['binding'])
                self.assertFalse(item['alias'], 'Do not reuse candidate IDs L44–L63')

    def test_only_four_signature_layouts_bind_components(self):
        bound = {item['key'] for item in self.entries if item['binding']}
        self.assertEqual(bound, set(L.MAIN_COMPONENTS))
        self.assertEqual(len(bound), 4)
        aliases = {item['alias']: item['key'] for item in self.entries if item['alias']}
        self.assertEqual(aliases, L.APPROVED_LAYOUT_IDS)

    def test_every_sample_passes_unmodified_production_validator(self):
        for item in self.entries:
            with self.subTest(layout=item['key']):
                self.assertEqual(validate.check(item['body']).errors, [])
                doc = BeautifulSoup(item['body'], 'html.parser')
                self.assertEqual(doc.select_one('[data-layout]')['data-layout'], item['key'])
                self.assertEqual([el['data-slot'] for el in doc.select('[data-slot]')],
                                 L.slot_names(L.LAYOUTS[item['key']][1]))
                self.assertIn('示例', doc.get_text())

    def test_single_file_contains_every_body_and_complete_css(self):
        doc = BeautifulSoup(self.html, 'html.parser')
        self.assertFalse(doc.select('script[src],link[href],iframe[src],img[src^="http"]'))
        self.assertIn((ROOT/'assets/components-v2.css').read_text(encoding='utf-8-sig'),
                      self.resources['css'])
        self.assertIn('iframe.srcdoc=source(', self.html)
        self.assertNotIn('iframe.src=item.key', self.html)
        self.assertEqual(self.resources['count'], len(L.LAYOUTS))
        for item in self.entries:
            self.assertTrue(item['body'])
            self.assertTrue((self.dest/(item['key']+'.html')).is_file())

    def test_charts_use_embedded_echarts_and_disclose_demo_scope(self):
        chart_pages = {item['key'] for item in self.entries if item['hasChart']}
        self.assertEqual(chart_pages, {'data-table', 'axis-matrix'})
        self.assertIn('echarts', self.resources['vendor'])
        for item in self.entries:
            if item['hasChart']:
                self.assertIn('window.charts.push(chart)', item['body'])
                self.assertIn('数据来源', item['body'])
        self.assertNotIn('ppt-rankbar', gallery.budget_ranks())
        self.assertNotIn('--w:', gallery.budget_ranks())

    def test_gallery_defaults_to_all_and_has_local_interactions(self):
        self.assertIn("family='全部'", self.html)
        self.assertIn('onlyNew=false', self.html)
        self.assertIn('onlySelected=false', self.html)
        for control in ('search', 'filters', 'newOnly', 'selectionFilter', 'copySelection',
                        'viewTitle', 'toggle', 'copyKey', 'prev', 'next', 'closeBtn'):
            self.assertIn(control, self.html)
        self.assertIn("localStorage.getItem", self.html)
        self.assertIn("try{", self.html)
        self.assertIn("sandbox','allow-scripts'", self.html)

    def test_single_file_mode_does_not_create_per_layout_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'not-created'
            with patch.object(gallery, 'DEST', dest), contextlib.redirect_stdout(io.StringIO()):
                single = gallery.build(export_pages=False)
            self.assertEqual(single, self.html)
            self.assertFalse(dest.exists())

    def test_original_library_assets_are_unchanged(self):
        for name, digest in self.protected.items():
            self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(), digest)
        self.assertEqual(len(validate.COMPONENT_MAP), 77)


class PlaceholderLayoutGalleryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with contextlib.redirect_stdout(io.StringIO()):
            cls.html = gallery.build_placeholders()
        cls.entries = json.loads(re.search(r'^const layouts=(.*?);\n', cls.html, re.M).group(1))
        cls.resources = json.loads(re.search(r'^const resources=(.*?);\n', cls.html, re.M).group(1))

    def test_public_preview_is_placeholder_only(self):
        self.assertEqual(self.resources['kind'], 'placeholders')
        self.assertEqual(self.resources['componentInstances'], 0)
        self.assertNotIn('vendor', self.resources)
        self.assertNotIn('.ppt-', self.resources['css'])
        doc = BeautifulSoup(self.html, 'html.parser')
        self.assertFalse(doc.select('button[data-mode],#toggle,#viewComponents'))
        self.assertIn('纯占位', doc.title.get_text())
        self.assertIn('已填充组件', doc.get_text())

    def test_all_37_bodies_are_empty_named_slots(self):
        self.assertEqual(len(self.entries), 37)
        self.assertEqual({item['key'] for item in self.entries}, set(L.LAYOUTS))
        for item in self.entries:
            with self.subTest(layout=item['key']):
                self.assertFalse(item['components'])
                self.assertFalse(item['hasChart'])
                doc = BeautifulSoup(item['body'], 'html.parser')
                self.assertFalse(doc.select('script,svg,img,canvas,table'))
                self.assertFalse(any(c.startswith('ppt-') for el in doc.select('[class]') for c in el['class']))
                self.assertEqual(doc.select_one('.ph-title').get_text(), '标题占位')
                self.assertEqual([el['data-slot'] for el in doc.select('[data-slot]')], L.slot_names(L.LAYOUTS[item['key']][1]))
                for slot in doc.select('[data-slot]'):
                    self.assertEqual([el.name for el in slot.find_all(recursive=False)], ['span','code'])
                    self.assertTrue(slot.select_one('.ph-slot-label').get_text().endswith('占位'))
                    self.assertEqual(slot.code.get_text(), slot['data-slot'])

    def test_geometry_uses_formal_rows_columns_and_weights(self):
        for item in self.entries:
            key=item['key'];doc=BeautifulSoup(item['body'],'html.parser')
            rows=doc.select('.ph-main > .ph-row')
            definition=L.LAYOUTS[key][1]
            self.assertEqual(len(rows),len(definition))
            weights=L.LAYOUT_ROW_WEIGHTS.get(key)
            for i,(row,cells) in enumerate(zip(rows,definition)):
                self.assertEqual(float(row['data-row-weight']),float(weights[i] if weights else 1))
                self.assertEqual(row['data-compact']=='true',(key,i) in L.COMPACT_ROWS)
                columns=row.find_all(recursive=False)
                self.assertEqual(len(columns),len(cells))
                for col,(cell,weight) in zip(columns,cells):
                    self.assertEqual(float(re.search(r'flex:([^;]+);',col['style']).group(1)),float(weight))
                    actual=[col['data-slot']] if col.has_attr('data-slot') else [s['data-slot'] for s in col.select('[data-slot]')]
                    self.assertEqual(actual,[cell] if isinstance(cell,str) else list(cell))

    def test_no_business_examples_or_external_dependencies(self):
        for text in ['1,560','AI-ICBC','工商银行','金融科技人员','公司金融']:
            self.assertNotIn(text,self.html)
        doc=BeautifulSoup(self.html,'html.parser')
        self.assertFalse(doc.select('script[src],link[href],iframe[src],img[src^="http"]'))
        self.assertNotIn('echarts.init',self.html)

    def test_placeholder_builder_does_not_load_component_fixtures(self):
        with patch.object(gallery,'samples',side_effect=AssertionError('content samples are not needed')), \
             patch.object(gallery,'approved_samples',side_effect=AssertionError('content samples are not needed')), \
             patch.object(gallery,'skeleton_samples',side_effect=AssertionError('content samples are not needed')), \
             patch.object(gallery,'fixture',side_effect=AssertionError('components are not needed')), \
             contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gallery.build_placeholders(),self.html)

    def test_default_produces_no_auxiliary_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'not-created'
            with patch.object(gallery,'PLACEHOLDER_DEST',dest), contextlib.redirect_stdout(io.StringIO()):
                gallery.build_placeholders()
            self.assertFalse(dest.exists())

    def test_publisher_writes_root_entry_and_identical_site_copy(self):
        for export_pages in (False, True):
            with self.subTest(export_pages=export_pages), tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp)
                with patch.object(gallery,'ROOT',root), \
                     patch.object(gallery,'build_placeholders',return_value=self.html) as build, \
                     contextlib.redirect_stdout(io.StringIO()):
                    paths=gallery.publish_placeholders(export_pages=export_pages)
                build.assert_called_once_with(export_pages=export_pages)
                self.assertEqual([p.relative_to(root).as_posix() for p in paths],
                                 ['formal-layouts.html','docs/site/formal-layouts.html'])
                for path in paths:
                    self.assertEqual(path.read_bytes(),self.html.encode('utf-8'))
                self.assertEqual(set(root.rglob('*.html')),set(paths))

    def test_published_copies_and_prominent_readme_entry_are_current(self):
        for name in ('formal-layouts.html','docs/site/formal-layouts.html'):
            self.assertEqual((ROOT/name).read_bytes(),self.html.encode('utf-8'))
        readme=(ROOT/'README.md').read_text(encoding='utf-8')
        link='## [打开正式版式库 · 37 种纯占位版式](formal-layouts.html)'
        self.assertIn(link,readme)
        self.assertLess(readme.index(link),readme.index('## 目录'))
        index=BeautifulSoup((ROOT/'docs/site/index.html').read_text(encoding='utf-8'),'html.parser')
        self.assertEqual(index.select_one('a[href]')['href'],'formal-layouts.html')

    def test_optional_exports_are_also_component_free(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)
            with patch.object(gallery,'PLACEHOLDER_DEST',dest), contextlib.redirect_stdout(io.StringIO()):
                gallery.build_placeholders(export_pages=True)
            self.assertEqual(len(list(dest.glob('*.html'))),38)
            for key in L.LAYOUTS:
                doc=BeautifulSoup((dest/(key+'.html')).read_text(encoding='utf-8'),'html.parser')
                self.assertFalse(doc.select('script,svg,canvas,img'))
                self.assertEqual(doc.select_one('[data-layout]')['data-layout'],key)


if __name__ == '__main__':
    unittest.main(verbosity=2)
