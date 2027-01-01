# Interface translations

A fresh profile uses Simplified Chinese. In Preferences → Appearance → Language,
choose 简体中文 (`zh_CN`), 繁體中文（台灣） (`zh_TW`) or English (`en_US`).
Click OK and restart the desktop application or reload the browser page.
When browser storage is available, the page can reload immediately after OK.
Cancel leaves the previous setting intact.

`plotjuggler4 --language zh_CN|zh_TW|en_US` (BCP-47 hyphen aliases `zh-CN`,
`zh-TW` and `en-US` are also accepted) overrides only the current session.
An unsupported nonempty code produces a warning and selects English.
`--help` and parser diagnostics use the selected language.

On desktop, an unsupported saved language appears as English. Clicking OK
without touching the language selector preserves the saved value.
Reselecting English and clicking OK saves `en_US`. The browser stores only
the supported canonical codes `en_US`, `zh_CN` and `zh_TW`.

The interface language never changes
`QLocale`, data parsing, numeric formatting, serialized IDs, color-map tokens
stored in layouts, or user-authored text.

## Catalog and build

- `pj_app/src/AppLanguage.{h,cpp}` owns the startup translator for the UI's lifetime.
- `pj_app/cmake/PjAppLanguage.cmake` compiles `pj_app/translations/plotjuggler4_zh_CN.ts` and `plotjuggler4_zh_TW.ts`,
  merges Qt's own `qtbase_zh_CN` and `qtbase_zh_TW` catalogs (standard buttons, dialogs) and embeds the
  result as a resource. Configuration fails if the Qt kit lacks either `qtbase_zh_CN.qm` or `qtbase_zh_TW.qm`
  (relative, absolute and split-prefix translation directories are supported:
  Nix's `qtbase` points into `qttranslations`). The CMake path test registered in
  `pj_app/cmake/PjAppLanguage.cmake` covers those layouts plus missing-catalog guards.
- `AppLanguage.cpp` extracts the `QFileDialog`/`QAbstractFileIconProvider` keys the
  pinned Qt `qtbase_zh_CN` and `qtbase_zh_TW` catalogs lack into the application catalogs; drop one when Qt carries it.
- This distribution also translates selected plugin controls and Marketplace
  metadata. [Language coverage](localization/MULTILINGUAL.zh-CN.md) describes the
  supported plugin versions, artwork and installer boundaries.

## Keeping the catalog current

Keep the same complete set of source keys in both Chinese catalogs. The checker
uses the shipped pair by default. To check specific files, pass `--catalog` once
per file. A check extracts source keys once. A refresh runs `lupdate` for each
catalog.

```sh
python3 tests/check_translations_4x.py --lupdate .qt/<version>/gcc_64/bin/lupdate \
  --catalog pj_app/translations/plotjuggler4_zh_CN.ts \
  --catalog pj_app/translations/plotjuggler4_zh_TW.ts
python3 tests/check_translations_4x.py --lupdate .qt/<version>/gcc_64/bin/lupdate --update-ts \
  --catalog pj_app/translations/plotjuggler4_zh_CN.ts \
  --catalog pj_app/translations/plotjuggler4_zh_TW.ts
```

Relative paths for `--catalog` and `--lupdate` start in the caller's working
directory. The `language` attribute on `<TS>` must be `zh_CN` for
`plotjuggler4_zh_CN.ts` and `zh_TW` for `plotjuggler4_zh_TW.ts`. Before
refreshing any catalog, `--update-ts` checks the headers of all existing
files with these names in the batch. It sets the matching language when
creating either file. A later error can leave earlier catalogs updated.

Then translate the new unfinished entries in Qt Linguist, keeping placeholders,
markup, mnemonics and technical identifiers. The `pj_app_lupdate` build target
runs the same refresh for both catalogs; ordinary builds never rewrite them.

The default check requires complete catalogs. It checks duplicate keys,
placeholders, markup, plural forms, translations and source coverage.
`--catalog-only` omits source extraction. For an upstream comparison,
`--warn-incomplete` can report missing, stale or unfinished entries as warnings
(exit 77 outside a refresh). The development checks keep strict validation.
See `pj_app/cmake/PjAppLanguage.cmake` for the registered catalog, validator,
lifecycle, file-dialog, path and font-coverage tests. Extraction covers
production `.cpp/.h/.hpp/.ui` files under `pj_*`, excluding tests, tools, demos
and the WebAssembly probes.

A context must be visible to lupdate: call `tr()` on a class with `Q_OBJECT` or
`Q_DECLARE_TR_FUNCTIONS` (see `SceneText` in `pj_scene3D/widgets/rhi/rhi_scene_pass.h`),
never through a free helper function. Mark object names, shortcuts, brand
titles and stylesheets in `.ui` files `notr="true"`. Qt 6.12's lupdate can
crash on a function-local `using` of a class name in a file that uses `tr()`;
qualify the names instead.

## Browser build

The browser has no system font fallback, so the WebAssembly build embeds
`resources/fonts/NotoSansSC/NotoSansSC-Subset.otf` (OFL-1.1) and
`resources/fonts/NotoSansSymbols2/NotoSansSymbols2-Subset.ttf` (OFL-1.1, for
the menu separator `▸`) as fallback families after PlotJuggler Sans. Together
the bundled fonts cover both `.ts` catalogs, the merged `qtbase_zh_CN.qm` and
`qtbase_zh_TW.qm` catalogs, the hardcoded language-selector endonyms, and the
3,755 common GB2312 level-1 hanzi for user text. The SC subset keeps only
horizontal layout features/tables and uses Mainland regional glyph shapes for
both catalogs, not Taiwan-specific shapes.

After a catalog refresh, build `pj_app_lrelease`. Set `qm_dir` to the generated
`translations` directory and use the `fontTools` version pinned in
`.pre-commit-config.yaml`. Regenerate from the verified font sources and check
coverage against the same two merged catalogs.

```bash
qm_args=(--qm "$qm_dir/plotjuggler4_zh_CN.qm" --qm "$qm_dir/plotjuggler4_zh_TW.qm")
python3 scripts/make_cjk_font_subset.py NotoSansSC-Regular.otf \
  --symbols-source NotoSansSymbols2-Regular.ttf "${qm_args[@]}"
python3 scripts/make_cjk_font_subset.py --check "${qm_args[@]}"
python3 -m unittest discover -s tests -p 'test_cjk_font_coverage.py'
```

Sources (retain their adjacent OFL notices):

- [Noto Sans SC](https://github.com/notofonts/noto-cjk/tree/main/Sans/SubsetOTF/SC),
  SHA-256 `faa6c9df652116dde789d351359f3d7e5d2285a2b2a1f04a2d7244df706d5ea9`.
- [Noto Sans Symbols 2](https://github.com/google/fonts/tree/main/ofl/notosanssymbols2),
  SHA-256 `7d5fb73b7ca67a6798101741f5d280a3d016a56a197afcd4199dbb57b4b82a21`.

The check reads the fonts' actual Unicode maps. Printable catalog characters
(including the pinned `qtbase_zh_CN.qm` and `qtbase_zh_TW.qm` catalogs when
`.qt/` is present) are required; unassigned codepoints in optional punctuation
ranges are not. This coverage check complements browser rendering tests and the
full WASM package budget, rather than replacing them.

## Terminology

### Simplified Chinese (`zh_CN`)

Use 话题 for data topics and 主题 for the interface theme. Use 扩展清单 for the
extension registry. “刷新派生标记” re-runs marker rules; source promotion means
conversion to a file-backed data source (“已转为文件数据源” / “数据源转换服务”).
Use 数据流 for a stream and 流数据源 in layout diagnostics. Spell out 二维/三维 views, keep canonical type names such as
`SceneEntities`, and distinguish a remotely hosted layout from a local file.
Preserve technical names and placeholders when translating diagnostics.

### Traditional Chinese (`zh_TW`)

Use 主題 for data topics and 佈景主題 for the interface theme. Use 擴充功能清單 for
the extension registry, AI 代理程式 for AI agents, 資料來源 for data sources,
版面配置 for layouts, 網路託管的版面配置 for web-hosted layouts, 串流 / 串流資料來源
for streams/streaming sources, 預設集 for presets (distinct from 預設 for default),
檔案型別 for file types, 取代 for replace, 配置 for GPU buffer allocation, 實例
for geometry instances, 按一下 for click, 建立 for create, 新增 for new, 目前 for current,
執行 for run, 標題列 for title bar, 檢視 for views, 傳回 for return, 物件 for
objects, 遺失 for lost, and 則訊息 for message counts. Use 「重新整理衍生標記」 for
Refresh derived, 「已轉為檔案資料來源」 / 「資料來源轉換服務」 for source
promotion, 「%1（標準格式）」 for canonical formats, and 「顯示游標所在資料點的數值」
for Show point in plot. Spell out 二維/三維 views, keep canonical type names
such as `SceneEntities`, and use Taiwan corner brackets `「」` in visible prose.

## Plugin protocol

Desktop startup exports the canonical selected UI locale (`en_US`, `zh_CN` or
`zh_TW`) in `PLOTJUGGLER_UI_LANGUAGE` before loading plugin libraries, overriding
any inherited value. Saved preferences and `--language` take precedence over an
inherited environment variable, and child processes spawned by the app inherit
this value. Plugins can read this value without linking Qt. The host also maps verified
controls in selected bundled plugins. Unrecognized labels keep their original
text. See [the plugin language contract](localization/MULTILINGUAL.zh-CN.md)
for the boundaries between host, plugin and installer translations.
