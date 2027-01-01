# SPDX-License-Identifier: MPL-2.0
"""Stdlib coverage unit checks for the actual catalog glyph policy."""
import importlib.util
from io import StringIO
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('cjk', ROOT / 'scripts/check_cjk_font_coverage.py')
CJK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CJK)
spec = importlib.util.spec_from_file_location('cjk', ROOT / 'scripts/make_cjk_font_subset.py')
cjk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cjk)


class CjkCoverageTest(unittest.TestCase):
    def test_actual_symbols_are_checked_without_requiring_placeholder_ranges(self):
        text = '中文▸：\n\t\u200e'
        covered = set(map(ord, '中文▸：'))
        CJK.check_coverage(text, covered)
        self.assertNotIn(0xFF00, CJK.required_codepoints(text))
        with self.assertRaisesRegex(ValueError, r'U\+25B8'):
            CJK.check_coverage(text, covered - {0x25B8})

    def test_unassigned_character_actually_present_is_rejected(self):
        with self.assertRaisesRegex(ValueError, r'U\+0378'):
            CJK.check_coverage('中文\u0378', set(map(ord, '中文')))

    def test_only_active_translations_contribute(self):
        catalog = StringIO("""<TS>
          <message><translation>現行▸</translation></message>
          <message><translation type="unfinished">U</translation></message>
          <message><translation type="vanished">V</translation></message>
          <message><translation type="obsolete">O</translation></message>
          <message><translation><numerusform>甲</numerusform><numerusform>乙</numerusform></translation></message>
        </TS>""")
        self.assertEqual(CJK.active_catalog_text(catalog), '現行▸甲乙')
        catalog.seek(0)
        with patch.object(cjk, 'CATALOGS', [catalog]):
            self.assertEqual(cjk.catalog_text(), cjk.ENDONYMS + cjk.PROBE_GLYPHS + '紅現行▸甲乙')

    def test_empty_qm_fails(self):
        with patch.object(Path, 'read_bytes', return_value=cjk._QM_MAGIC):
            with self.assertRaisesRegex(ValueError, 'Missing Qt'):
                cjk.qm_translations(Path('empty.qm'))


@unittest.skipUnless(importlib.util.find_spec('fontTools'), 'optional fontTools not installed')
class FontCoverageTest(unittest.TestCase):
    def test_actual_catalogs(self):
        cjk.check_bundled_fonts(cjk.catalog_text(cjk.default_qt_qms()))

    def test_traditional_sample_hanzi_covered(self):
        self.assertTrue({ord(c) for c in '創擊補'} <= cjk.cmap(cjk.OUTPUT))

    def test_endonyms_and_gb2312_level1_covered(self):
        cjk.check_coverage(cjk.ENDONYMS, [cjk.LATIN, cjk.OUTPUT, cjk.SYMBOL_OUTPUT])
        self.assertTrue(cjk.required_codepoints(cjk.gb2312_level1()) <= cjk.cmap(cjk.OUTPUT))

    def test_qtbase_catalogs_covered_when_present(self):
        qms = cjk.default_qt_qms()
        if not qms:
            self.skipTest('pinned Qt .qm catalogs are not installed')
        self.assertEqual(len(qms), 2)
        for qm in qms:
            text = cjk.qm_translations(qm)
            self.assertGreater(len(text), 1000)
            cjk.check_coverage(text, [cjk.LATIN, cjk.OUTPUT, cjk.SYMBOL_OUTPUT])
        # Guard glyphs previously missing from the subset (QFontDatabase / QColorDialog / QFileDialog).
        self.assertTrue({ord(c) for c in '伽寮飽腦'} <= cjk.cmap(cjk.OUTPUT))

    def test_menu_separator_uses_bundled_symbol(self):
        self.assertIn(ord('▸'), cjk.cmap(cjk.SYMBOL_OUTPUT))
        cjk.check_coverage('外掛程式設定 ▸ Preferences', [cjk.LATIN, cjk.OUTPUT, cjk.SYMBOL_OUTPUT])

    def test_missing_catalog_character_fails(self):
        with self.assertRaisesRegex(ValueError, 'U\\+0378'):
            cjk.check_coverage('\u0378', [cjk.LATIN, cjk.OUTPUT, cjk.SYMBOL_OUTPUT])

    def test_no_blanket_punctuation_range_requirement(self):
        # U+FF00 is unassigned, and is not demanded merely by a broad range.
        self.assertNotIn(0xFF00, cjk.required_codepoints(cjk.catalog_text()))
        cjk.check_coverage('中文\n\t', [cjk.OUTPUT])


if __name__ == '__main__':
    unittest.main()
