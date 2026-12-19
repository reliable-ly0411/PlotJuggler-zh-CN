#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Deterministic pinned plugin mappings and C++ macro boundary regression guards."""
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('bundled_generator', ROOT / 'packaging/localization/generate_bundled_ui_translations.py')
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)

class BundledTranslationTest(unittest.TestCase):
    def test_all_catalogs_preserve_plugin_filter_and_action_identifiers(self):
        data = json.loads((ROOT / 'packaging/localization/bundled-ui-translations.json').read_text(encoding='utf-8'))
        for language in ('zh_CN', 'zh_TW'):
            catalog = ET.parse(ROOT / f'pj_app/translations/plotjuggler4_{language}.ts').getroot()
            context = catalog.find("context[name='PJ::BundledPlugins']")
            translations = {message.findtext('source'): message.findtext('translation')
                            for message in context.findall('message')}
            for row in data['exact'] + data['templates'] + data.get('guarded', []):
                with self.subTest(language=language, source=row['source']):
                    translated = translations[row['source']]
                    if row['property'] == 'pickerFilter':
                        self.assertEqual(re.findall(r'\([^)]*\)', row['source']),
                                         re.findall(r'\([^)]*\)', translated))
                    if row['property'] == 'pj_context_actions':
                        self.assertEqual([part.split('=', 1)[0] for part in row['source'].split(';')],
                                         [part.split('=', 1)[0] for part in translated.split(';')])

    def test_generated_source_current(self):
        self.assertEqual(generator.generated(), (ROOT / 'pj_dialog_host/src/bundled_translation_entries.hpp').read_text(encoding='utf-8'))

    def test_scope_and_fixture(self):
        data = json.loads((ROOT / 'packaging/localization/bundled-ui-translations.json').read_text(encoding='utf-8'))
        hashes = {ui['sha256'] for ui in data['uis']}
        self.assertEqual(len(hashes), len(data['uis']))
        digest = hashlib.sha256((ROOT / 'pj_dialog_host/tests/fixtures/csv_1_0_7.ui').read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        self.assertIn(digest, hashes)
        for row in data['exact'] + data['templates'] + data.get('guarded', []):
            self.assertTrue(row['scope'] in hashes or re.fullmatch(r'plugin:[a-z0-9-]+@[0-9.]+', row['scope']))
            self.assertNotIn(row['property'], ['plainText', 'code', 'items', 'currentText'])
            if not row['widget']:
                self.assertEqual((row['scope'], row['property'], row['source']),
                    ('7c826680efbe07cb23b581828e3106ec10db69e9b000ef356981163ecd89fca0', 'text', 'Output:'))
            if row['property'] == 'pickerFilter':
                self.assertEqual(re.findall(r'\([^)]*\)', row['source']), re.findall(r'\([^)]*\)', row['translation']))
            if row['property'] == 'pj_context_actions':
                self.assertEqual([x.split('=', 1)[0] for x in row['source'].split(';')],
                                 [x.split('=', 1)[0] for x in row['translation'].split(';')])

    def test_pinned_toolbox_panels_translate_static_and_runtime_presentation(self):
        data = json.loads((ROOT / 'packaging/localization/bundled-ui-translations.json').read_text(encoding='utf-8'))
        scopes = {(ui['plugin'], ui['version']): ui['sha256'] for ui in data['uis']}
        anomaly = scopes['toolbox-anomaly-detector', '0.2.1']
        exporter = scopes['toolbox-data-exporter', '0.114.1']
        keys = {(r['scope'], r['widget'], r['property'], r['source']) for r in data['exact']}
        self.assertIn((anomaly, 'status_label', 'text', 'Error: unknown exception'), keys)
        self.assertIn((exporter, 'tableWidget', 'headerText', 'Topic'), keys)
        self.assertIn((exporter, 'saveButton', 'pickerTitle', 'Export data'), keys)

    def test_anomaly_empty_states_and_builtin_labels_are_exactly_scoped(self):
        data = json.loads((ROOT / 'packaging/localization/bundled-ui-translations.json').read_text(encoding='utf-8'))
        scope = next(x['sha256'] for x in data['uis'] if x['plugin'] == 'toolbox-anomaly-detector')
        labels = [x for x in data['exact'] if x['property'] == 'listItemText']
        self.assertEqual(len(labels), 13)
        self.assertEqual({(x['scope'], x['widget']) for x in labels}, {(scope, 'function_list')})
        self.assertIn('Threshold (line)', {x['source'] for x in labels})
        exact = {(x['scope'], x['widget'], x['property'], x['source']) for x in data['exact']}
        self.assertIn((scope, 'source_list', 'placeholderText', 'No series loaded'), exact)
        self.assertIn((scope, 'preview_chart', 'chartPlaceholder',
                       'Pick a source series, or drag & drop one from the Datasets tree'), exact)
        template = next(x for x in data['templates']
                        if x['scope'] == scope and x['source'] == 'No series match "%1"')
        self.assertEqual(template['widget'], 'source_list')
        self.assertIn('%1', template['translation'])

    def test_marketplace_display_keeps_category_identity_and_escapes_details(self):
        source = (ROOT / 'pj_marketplace/src/ui/marketplace_window.cpp').read_text(encoding='utf-8')
        self.assertIn('category_item->setData(kCategoryTokenRole, ext.category)', source)
        self.assertIn('data(kCategoryTokenRole).toString(), other.data(kCategoryTokenRole).toString()', source)
        self.assertIn('category_item->setData(kCategoryNameKeyRole, ext.name)', source)
        self.assertIn('detail_title_->setText(PJ::marketplacePluginText(ext->id, ext->version, ext->name))', source)
        self.assertIn('esc(PJ::marketplacePluginText(ext->id, ext->version, ext->description))', source)
        self.assertIn('meta << esc(displayCategory(ext->category))', source)
        self.assertIn('return category;', source)
        # A reference to the final diagnostic is safe only while its owning list lives.
        self.assertRegex(source, r'const QList<ExtensionDiagnostic> diagnostics = ext_mgr_->diagnostics\(\);\s+'
                                 r'const ExtensionDiagnostic& diagnostic = diagnostics\.constLast\(\);')
        self.assertNotRegex(source, r'const ExtensionDiagnostic& \w+ = ext_mgr_->diagnostics\(\)\.')

    def test_literal_macros_never_wrap_runtime_translation(self):
        bad = re.compile(r'(?:QStringLiteral|QLatin1String|QT_TRANSLATE_NOOP)\s*\(\s*(?:QCoreApplication::translate|(?:QObject::)?tr)\s*\(')
        for module in ROOT.glob('pj_*'):
            for source in module.rglob('*.cpp'):
                self.assertIsNone(bad.search(source.read_text(encoding='utf-8')), str(source))

    def test_native_build_remains_explicit(self):
        workflow = (ROOT / '.github/workflows/zh-4x-packages.yml').read_text(encoding='utf-8')
        self.assertIn("github.event_name == 'push' && github.event.created", workflow)
        self.assertIn("'zh-CN-4.x-ci/release-candidate-rc3-final1'", workflow)
        release_doc = (ROOT / 'packaging/localization/README.md').read_text(encoding='utf-8')
        self.assertIn('`zh-CN-4.x-ci/release-candidate-rc3-final1`', release_doc)
        self.assertNotIn("branches: ['zh-CN-4.x-*", workflow)
        condition = "github.event_name == 'workflow_dispatch' || (github.event_name == 'push' && github.event.created)"
        self.assertIn('    if: ' + condition, workflow)
        branches = re.search(r"branches: \[(.*?)\]", workflow).group(1)
        admitted = re.findall(r"'([^']+)'", branches)
        self.assertEqual(set(admitted), {'zh-CN-4.x-ci/release-candidate',
                                        'zh-CN-4.x-ci/release-candidate-rc2-final8',
                                        'zh-CN-4.x-ci/release-candidate-rc3-final1'})
        def runs(event, branch, created):
            trigger = event == 'workflow_dispatch' or (event == 'push' and branch in admitted)
            gate = event == 'workflow_dispatch' or (event == 'push' and created)
            return trigger and gate
        for branch in ['main', 'zh-CN-4.x-dev', 'zh-CN-4.x', 'zh-CN-4.x-ci/other',
                       'zh-CN-4.x-ci/release-candidate-4-1-0-zh-1',
                       *[f'zh-CN-4.x-ci/release-candidate-4-1-0-zh-1-r{i}' for i in range(2, 6)]]:
            self.assertFalse(runs('push', branch, True))
            self.assertFalse(runs('push', branch, False))
            self.assertFalse(runs('pull_request', branch, False))
        for branch in admitted:
            self.assertTrue(runs('push', branch, True))
            self.assertFalse(runs('push', branch, False))
        self.assertTrue(runs('workflow_dispatch', 'zh-CN-4.x-dev', False))


if __name__ == '__main__':
    unittest.main()
