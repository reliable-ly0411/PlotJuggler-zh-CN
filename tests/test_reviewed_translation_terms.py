#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Guard reviewed UI wording by its full Qt lookup key, including plural form."""
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

from check_translations_4x import catalog_messages, check_translation

ROOT = Path(__file__).resolve().parents[1]


class ReviewedTranslationTermsTest(unittest.TestCase):
    def test_reviewed_contextual_wording(self):
        fixture = json.loads((ROOT / 'pj_app/translations/reviewed_zh_CN.json').read_text(encoding='utf-8'))
        self.assertEqual(fixture['schema'], 1)
        self.assertEqual(fixture['language'], 'zh_CN')
        entries = fixture['entries']
        self.assertTrue(entries)
        keys = [(x['context'], x['source'], x['comment'], x['numerus']) for x in entries]
        self.assertEqual(len(keys), len(set(keys)), 'ambiguous reviewed lookup key')
        messages = catalog_messages(ET.parse(ROOT / 'pj_app/translations/plotjuggler4_zh_CN.ts').getroot())
        for entry, key in zip(entries, keys):
            with self.subTest(context=key[0], source=key[1]):
                self.assertIn(key, messages, 'source changed: review the wording contract, do not silently drop it')
                translated = messages[key].find('translation')
                self.assertIsNotNone(translated)
                self.assertNotIn(translated.get('type'), ('unfinished', 'obsolete', 'vanished'))
                forms = translated.findall('numerusform') if entry['numerus'] else [translated]
                self.assertEqual([''.join(form.itertext()) for form in forms], entry['translations'])
                for value in entry['translations']:
                    self.assertFalse(check_translation(entry['source'], value))

    def test_stream_pause_keeps_receiving_data(self):
        for locale, pause, resume in (
                ('zh_CN', '暂停实时显示（继续接收数据）', '恢复实时显示'),
                ('zh_TW', '暫停即時顯示（仍會接收資料）', '恢復即時顯示')):
            path = ROOT / f'pj_app/translations/plotjuggler4_{locale}.ts'
            messages = catalog_messages(ET.parse(path).getroot())
            # Designer sets the initial tooltip; the controller restores it on resume.
            for context, source, expected in (
                    ('LeftPanel', 'Pause streaming', pause),
                    ('PJ::LeftPanel', 'Pause streaming', pause),
                    ('PJ::LeftPanel', 'Resume streaming', resume)):
                with self.subTest(locale=locale, context=context, source=source):
                    self.assertEqual(messages[context, source, '', False].findtext('translation'), expected)

    def test_traditional_action_and_diagnostic_meanings(self):
        path = ROOT / 'pj_app/translations/plotjuggler4_zh_TW.ts'
        messages = catalog_messages(ET.parse(path).getroot())
        refresh = '重新整理衍生標記'
        hint = ('Automatic re-runs a changed marker rule on its own, at the reload rate below. Manual only flags '
                'it as needing a refresh, reachable from the dataset\'s "Refresh derived" action.')
        for context, source, expected in (
                ('PJ::CurveListPanel', 'Refresh derived', refresh),
                ('PreferencesContent', hint, '自動模式依下方的重新載入頻率自動重新執行已變更的標記規則。'
                 f'手動模式僅將其標記為需要重新整理，可透過資料集的「{refresh}」操作進行重新整理。'),
                ('PJ::SourcePromotionHost', 'promoted', '已轉為檔案資料來源'),
                ('PJ::MainWindow', "Failed to publish the source-promotion service for '%1': %2",
                 '無法為「%1」發佈資料來源轉換服務：%2'),
                ('DatasetMergeActions', 'canonical %1', '%1（標準格式）'),
                ('PJ::MainWindow', 'Show point in plot', '顯示游標所在資料點的數值'),
                ('PJ::Scene3DConfigPanel', 'Meshes opacity', '模型網格不透明度'),
                ('PJ::Scene3DConfigPanel', 'Show/hide visual meshes', '顯示或隱藏模型外觀網格'),
                ('PJ::ExtensionManager', 'Not available for this platform (%1)', '此擴充功能不支援目前平台（%1）')):
            with self.subTest(context=context, source=source):
                self.assertEqual(messages[context, source, '', False].findtext('translation'), expected)
                self.assertFalse(check_translation(source, expected))

    def test_accessible_names_match_controls_and_visible_labels(self):
        for locale, frame, camera, time, position in (
                ('zh_CN', '固定坐标系', '相机模式', '当前时间', '播放位置'),
                ('zh_TW', '固定座標系', '相機模式', '目前時間', '播放位置')):
            path = ROOT / f'pj_app/translations/plotjuggler4_{locale}.ts'
            messages = catalog_messages(ET.parse(path).getroot())

            def translated(context, source):
                return messages[context, source, '', False].findtext('translation')

            # Camera model selects Orbit, Fly, etc. The timeline edit and scrubber have distinct names.
            for context, source, expected in (
                    ('PJ::Scene3DDockWidget', 'Fixed frame', frame),
                    ('PJ::Scene3DDockWidget', 'Camera model', camera),
                    ('TimelineWidget', 'Current time', time),
                    ('TimelineWidget', 'Playback position', position),
                    ('PJ::TabbedPlotWidget', 'Close tab', translated('QObject', 'Close Tab')),
                    ('PJ::Search', 'Filter', translated('PJ::Search', 'Filter...').rstrip('…'))):
                with self.subTest(locale=locale, context=context, source=source):
                    self.assertEqual(translated(context, source), expected)
            for layer in ('PosesInFrameLayer', 'SceneEntitiesLayer'):
                context = f'pj::scene3d::{layer}'
                with self.subTest(locale=locale, context=context):
                    self.assertEqual(translated(context, 'Override color'),
                                     translated(context, 'Override color:').rstrip('：'))

    def test_xacro_diagnostic_preserves_command_topic_and_reason(self):
        command = '`xacro robot.urdf.xacro name:=value > robot.urdf`'
        source = ('Unsupported format: xacro (%1). Only a fully expanded URDF can be loaded: run '
                  f'{command} with the arguments your launch file passes. A recorded /robot_description '
                  'normally holds the expanded robot.')
        for locale in ('zh_CN', 'zh_TW'):
            path = ROOT / f'pj_app/translations/plotjuggler4_{locale}.ts'
            messages = catalog_messages(ET.parse(path).getroot())
            for key, tokens in ((source, ('%1', command, '/robot_description', 'URDF')),
                                ('the file name ends in .xacro', ('.xacro',)),
                                ('found <%1>', ('<%1>',))):
                with self.subTest(locale=locale, source=key):
                    text = messages['pj::scene3d::UrdfParser', key, '', False].findtext('translation')
                    for token in tokens:
                        self.assertEqual(text.count(token), 1, token)

    def test_marketplace_registry_is_an_extension_catalog(self):
        for locale, word in (('zh_CN', '扩展清单'), ('zh_TW', '擴充功能清單')):
            catalog = ET.parse(ROOT / f'pj_app/translations/plotjuggler4_{locale}.ts').getroot()
            messages = catalog_messages(catalog)
            registry = {
                key: msg for key, msg in messages.items()
                if 'registry' in key[1].lower()
                and ('Marketplace' in key[0] or key[0] == 'PreferencesContent')
            }
            self.assertIn(('PJ::MarketplaceWindow', 'Loading registry...', '', False), registry)
            for key, message in registry.items():
                with self.subTest(locale=locale, context=key[0], source=key[1]):
                    self.assertIn(word, message.findtext('translation'))
                    self.assertNotRegex(message.findtext('translation'), '注册表|註冊表')

    def test_log_toggle_names_the_same_action_before_and_after_a_click(self):
        for locale, show, hide in [
                ('zh_CN', '以灰色显示播放位置之后的记录', '隐藏播放位置之后的记录'),
                ('zh_TW', '以灰色顯示播放位置之後的記錄', '隱藏播放位置之後的記錄')]:
            path = ROOT / f'pj_app/translations/plotjuggler4_{locale}.ts'
            messages = catalog_messages(ET.parse(path).getroot())
            # Designer supplies the initial action. The controller owns both states.
            for context, source, expected in [
                    ('LogView', 'Show the entries after the playhead, greyed', show),
                    ('PJ::LogView', 'Show the entries after the playhead, greyed', show),
                    ('PJ::LogView', 'Hide the entries after the playhead', hide)]:
                with self.subTest(locale=locale, context=context, source=source):
                    self.assertEqual(messages[context, source, '', False].findtext('translation'), expected)

    def test_traditional_chart_zoom_actions_fit_data_ranges(self):
        catalog = ET.parse(ROOT / 'pj_app/translations/plotjuggler4_zh_TW.ts').getroot()
        messages = catalog_messages(catalog)
        for source, expected in (
            ('Zoom Out Horizontally', '水平縮放至完整範圍'),
            ('Zoom Out Vertically', '垂直縮放至可見資料範圍'),
        ):
            with self.subTest(source=source):
                message = messages['PJ::PlotWidget', source, '', False]
                self.assertEqual(message.findtext('translation'), expected)


if __name__ == '__main__':
    unittest.main()
