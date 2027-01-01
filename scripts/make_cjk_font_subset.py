#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
r"""Regenerate the Chinese UI font embedded in the browser build.

The browser has no system font fallback, so the WebAssembly build embeds a
subset of Noto Sans SC: every character used by the zh_CN and zh_TW catalogs
(including Qt's merged qtbase_zh_CN.qm and qtbase_zh_TW.qm catalogs), the
hardcoded language-selector endonyms, the 3,755 common GB2312 level-1 hanzi
(so Chinese series and file names render too), and CJK punctuation. It also
embeds a subset of Noto Sans Symbols 2 for the menu separator glyph. Rerun
after a catalog refresh adds new characters:

  python3 scripts/make_cjk_font_subset.py /path/to/NotoSansSC-Regular.otf \
      --qm build/translations/plotjuggler4_zh_CN.qm \
      --qm build/translations/plotjuggler4_zh_TW.qm

Use --check instead of the source file for a read-only check. Generation
requires both catalogs (or pinned qtbase catalogs under .qt). The CJK source
is pinned in resources/fonts/NotoSansSC/README.md. By default the verified
Symbols subset is reused. To regenerate it in the same pass, also supply
--symbols-source /path/to/NotoSansSymbols2-Regular.ttf from the pinned release.

For the independently pinned U+25B8 fallback, supply the official v2.008 ZIP manually:
  python3 scripts/make_cjk_font_subset.py --symbols-release /path/to/NotoSansSymbols2-v2.008.zip
  python3 scripts/make_cjk_font_subset.py --symbols-release /path/to/NotoSansSymbols2-v2.008.zip --check

Symbols generation requires FontTools 4.61.1 and never downloads a font.
https://github.com/notofonts/symbols/releases/tag/NotoSansSymbols2-v2.008
"""
from __future__ import annotations

import argparse
from hashlib import sha256
from io import BytesIO
import re
import struct
import unicodedata
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = [ROOT / f'pj_app/translations/plotjuggler4_{language}.ts' for language in ('zh_CN', 'zh_TW')]
OUTPUT = ROOT / 'resources/fonts/NotoSansSC/NotoSansSC-Subset.otf'
SYMBOL_OUTPUT = ROOT / 'resources/fonts/NotoSansSymbols2/NotoSansSymbols2-Subset.ttf'
LATIN = ROOT / 'resources/fonts/PlotJugglerSans/PlotJugglerSans-Regular.ttf'
SC_DONOR_SHA256 = 'faa6c9df652116dde789d351359f3d7e5d2285a2b2a1f04a2d7244df706d5ea9'
ENDONYMS = '中文简体繁體'
# Keep the WASM shaping probe's sample glyphs (pj_app/tests/wasm_acceptance_probes.inc) covered even when catalog
# wording avoids a character (e.g. Taiwan Traditional prefers 建立/按一下 over 創建/點擊).
PROBE_GLYPHS = '简体中文点击补丁创建繁體中文點擊補丁創建▸'
_QM_MAGIC = b'\x3c\xb8\x64\x18\xca\xef\x9c\x95\xcd\x21\x1c\xbf\x60\xa1\xbd\xdd'
_QM_TAG_MESSAGES = 0x69
_QM_ENTRY_END = 0x01
_QM_ENTRY_TRANSLATION = 0x03


SYMBOL_ARCHIVE_SHA256 = '346c930bbe8eb946701a05c54e9c11a2094dee1d93c387bf1771c0a3e335688f'
SYMBOL_DONOR = 'NotoSansSymbols2/googlefonts/ttf/NotoSansSymbols2-Regular.ttf'
SYMBOL_DONOR_SHA256 = '7d5fb73b7ca67a6798101741f5d280a3d016a56a197afcd4199dbb57b4b82a21'
SYMBOL_OUTPUT_SHA256 = 'af2c02d3aea7811b6096164cf83fb58a97182aeb71d3540070f154f79b7ea8b1'
SYMBOL_FONTTOOLS = '4.61.1'


def require_hash(data: bytes, expected: str, label: str) -> None:
    if sha256(data).hexdigest() != expected:
        raise ValueError(f'{label} does not match the pinned SHA-256')


def read_symbols_donor(archive: Path) -> bytes:
    zip_bytes = archive.read_bytes()
    require_hash(zip_bytes, SYMBOL_ARCHIVE_SHA256, 'Official Symbols ZIP')
    with ZipFile(BytesIO(zip_bytes)) as release:
        donor = release.read(SYMBOL_DONOR)
    require_hash(donor, SYMBOL_DONOR_SHA256, 'Official Symbols Regular TTF')
    return donor


def require_symbols_tool_version(actual: str) -> None:
    if actual != SYMBOL_FONTTOOLS:
        raise ValueError(f'Symbol generation requires FontTools {SYMBOL_FONTTOOLS}, got {actual}')


def symbols_font(archive: Path) -> bytes:
    return subset_symbols(read_symbols_donor(archive))


def subset_symbols(donor: bytes) -> bytes:
    from fontTools import subset, version

    require_symbols_tool_version(version)
    require_hash(donor, SYMBOL_DONOR_SHA256, 'Official Symbols Regular TTF')
    options = subset.Options()
    options.layout_features = ['*']
    options.name_IDs = ['*']
    options.notdef_outline = True
    options.ignore_missing_unicodes = False
    font = subset.load_font(BytesIO(donor), options)
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=[0x25B8])
    subsetter.subset(font)
    result = BytesIO()
    subset.save_font(font, result, options)
    data = result.getvalue()
    require_hash(data, SYMBOL_OUTPUT_SHA256, 'Regenerated Symbols subset')
    return data


def cmap(path: Path | BytesIO) -> set[int]:
    from fontTools.ttLib import TTFont

    with TTFont(path) as font:
        return set(font.getBestCmap())


def required_codepoints(text: str) -> set[int]:
    # Control/format characters affect layout, not glyph coverage. Keep all
    # printable catalog characters (including unassigned ones if actually used).
    return {ord(c) for c in text if unicodedata.category(c) not in ('Cc', 'Cf')}


def check_coverage(text: str, fonts: list[Path | BytesIO]) -> None:
    covered = set().union(*(cmap(path) for path in fonts))
    missing = required_codepoints(text) - covered
    if missing:
        raise ValueError('Missing catalog glyphs: ' + ', '.join(
            f'U+{cp:04X} {chr(cp)}' for cp in sorted(missing)))


def qm_translations(path: Path) -> str:
    """Extract all translation strings from a Qt binary .qm catalog."""
    data = path.read_bytes()
    if data[:len(_QM_MAGIC)] != _QM_MAGIC:
        raise ValueError(f'Not a Qt .qm file: {path}')
    pos = len(_QM_MAGIC)
    messages = b''
    while pos + 5 <= len(data):
        tag = data[pos]
        length = struct.unpack_from('>I', data, pos + 1)[0]
        pos += 5
        if pos + length > len(data):
            raise ValueError(f'Truncated Qt .qm section in {path}')
        if tag == _QM_TAG_MESSAGES:
            messages = data[pos:pos + length]
            break
        pos += length
    if not messages:
        raise ValueError(f'Missing Qt .qm messages in {path}')
    texts: list[str] = []
    idx = 0
    while idx < len(messages):
        tag = messages[idx]
        idx += 1
        if tag == _QM_ENTRY_END:
            continue
        if idx + 4 > len(messages):
            raise ValueError(f'Truncated Qt .qm message entry in {path}')
        length = struct.unpack_from('>I', messages, idx)[0]
        idx += 4
        if length == 0xFFFFFFFF:
            continue
        if idx + length > len(messages):
            raise ValueError(f'Truncated Qt .qm message payload in {path}')
        payload = messages[idx:idx + length]
        idx += length
        if tag == _QM_ENTRY_TRANSLATION:
            texts.append(payload.decode('utf-16-be'))
    if not any(texts):
        raise ValueError(f'Empty Qt .qm translations in {path}')
    return ''.join(texts)


def default_qt_qms() -> list[Path]:
    """Locate pinned Qt's qtbase_zh_{CN,TW}.qm files under .qt/ when installed."""
    versions = ROOT / 'versions.env'
    if not versions.is_file():
        return []
    match = re.search(r'^PJ_QT_VERSION=["\']?([^\s"\']+)', versions.read_text(encoding='utf-8'), re.MULTILINE)
    if not match:
        return []
    qt_dir = ROOT / '.qt' / match.group(1)
    if not qt_dir.is_dir():
        return []
    found: list[Path] = []
    for language in ('zh_CN', 'zh_TW'):
        matches = sorted(qt_dir.glob(f'*/translations/qtbase_{language}.qm'))
        if matches:
            found.append(matches[0])
    return found


def save_subset(source: Path, output: Path, codepoints: set[int], *, horizontal_only: bool = False) -> None:
    from fontTools import subset

    options = subset.Options()
    options.ignore_missing_unicodes = False
    options.name_IDs = ['*']
    options.notdef_outline = True
    if horizontal_only:
        options.layout_features = ['locl', 'ccmp', 'rlig', 'liga', 'clig', 'calt', 'kern', 'mark', 'mkmk']
        options.drop_tables += ['vmtx', 'vhea', 'VORG', 'BASE']
    else:
        options.layout_features = ['*']
    font = subset.load_font(str(source), options)
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=codepoints)
    subsetter.subset(font)
    output.parent.mkdir(parents=True, exist_ok=True)
    subset.save_font(font, str(output), options)
    print(f'{output.relative_to(ROOT)}: {len(cmap(output))} covered codepoints, '
          f'{output.stat().st_size} bytes')


def gb2312_level1() -> str:
    """Rows 16-55 of GB2312 hold the 3,755 most common hanzi."""
    chars = []
    for row in range(0xB0, 0xD8):
        for cell in range(0xA1, 0xFF):
            try:
                chars.append(bytes((row, cell)).decode('gb2312'))
            except UnicodeDecodeError:
                pass
    return ''.join(chars)


def catalog_text(extra_qms: list[Path] | None = None) -> str:
    # Keep 紅 for file and series names supported in earlier browser builds.
    parts = [ENDONYMS, PROBE_GLYPHS, '紅']
    for catalog in CATALOGS:
        for translation in ET.parse(catalog).getroot().iter('translation'):
            if translation.get('type') in ('unfinished', 'obsolete', 'vanished'):
                continue
            parts.append(''.join(translation.itertext()))
    for qm in extra_qms or []:
        parts.append(qm_translations(qm))
    return ''.join(parts)


def check_bundled_fonts(catalog: str) -> None:
    require_hash(SYMBOL_OUTPUT.read_bytes(), SYMBOL_OUTPUT_SHA256, 'Tracked Symbols subset')
    latin, sc, symbols = map(cmap, (LATIN, OUTPUT, SYMBOL_OUTPUT))
    if 0x25B8 not in symbols or 0x25B8 in latin | sc:
        raise ValueError('U+25B8 must be provided uniquely by Noto Sans Symbols 2')
    if not required_codepoints('創擊補紅' + gb2312_level1()) <= sc:
        raise ValueError('Noto Sans SC missing probe or GB2312 level-1 glyphs')
    check_coverage(catalog, [LATIN, OUTPUT, SYMBOL_OUTPUT])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('source', nargs='?', type=Path, help='NotoSansSC-Regular.otf')
    parser.add_argument('--symbols-release', type=Path, help='local official NotoSansSymbols2 v2.008 ZIP')
    parser.add_argument('--symbols-source', type=Path, help='NotoSansSymbols2-Regular.ttf')
    parser.add_argument('--qm', type=Path, action='append',
                        help='Qt .qm catalog to include in coverage/subsetting (repeatable; defaults to pinned qtbase_zh_{CN,TW}.qm when present)')
    parser.add_argument('--check', action='store_true', help='Check committed fonts against current catalogs')
    args = parser.parse_args()
    if args.symbols_release is not None:
        if args.source or args.symbols_source or args.qm:
            parser.error('--symbols-release is a standalone operation')
        try:
            data = symbols_font(args.symbols_release)
            if args.check:
                require_hash(SYMBOL_OUTPUT.read_bytes(), SYMBOL_OUTPUT_SHA256, 'Tracked Symbols subset')
            else:
                SYMBOL_OUTPUT.write_bytes(data)
        except (OSError, ValueError, ImportError) as error:
            parser.error(str(error))
        print(f'{SYMBOL_OUTPUT.relative_to(ROOT)}: U+25B8, {len(data)} bytes; pinned SHA-256 verified')
        return 0
    if args.check and (args.source or args.symbols_source):
        parser.error('--check cannot be combined with generation sources')
    qms = args.qm or default_qt_qms()
    if not args.check and not all(any(qm.name.endswith(f'_{lang}.qm') for qm in qms)
                                  for lang in ('zh_CN', 'zh_TW')):
        parser.error('generation requires both *_zh_CN.qm and *_zh_TW.qm')
    catalog = catalog_text(qms)
    if args.check:
        check_bundled_fonts(catalog)
        scope = f' (including {len(qms)} .qm catalog(s))' if qms else ''
        print(f'All printable catalog characters covered by bundled fonts{scope}')
        return 0
    if args.source is None:
        parser.error('generation requires NotoSansSC-Regular.otf')
    require_hash(args.source.read_bytes(), SC_DONOR_SHA256, 'Noto Sans SC source')
    symbols = subset_symbols(args.symbols_source.read_bytes()) if args.symbols_source else SYMBOL_OUTPUT.read_bytes()
    require_hash(symbols, SYMBOL_OUTPUT_SHA256, 'Symbols subset')
    punctuation = ''.join(map(chr, range(0x3000, 0x3040))) + ''.join(map(chr, range(0xFF00, 0xFFF0))) + '“”‘’…—·'
    source_cmap = cmap(args.source)
    check_coverage(catalog + gb2312_level1(), [LATIN, args.source, BytesIO(symbols)])
    required = required_codepoints(catalog + gb2312_level1())
    # Optional ranges contain unassigned scalars and Hangul filler; they are not
    # catalog requirements. Never silently discard a required glyph.
    requested = required | {ord(c) for c in punctuation}
    save_subset(args.source, OUTPUT, {cp for cp in requested & source_cmap if cp > 0x7F}, horizontal_only=True)
    if args.symbols_source:
        SYMBOL_OUTPUT.write_bytes(symbols)
    check_bundled_fonts(catalog)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
