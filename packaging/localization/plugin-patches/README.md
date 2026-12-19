# Pinned native plugin patches

These patches are maintained by this Chinese fork, not signed or published by
upstream. `source-lock.json` separates annotated tag objects from peeled source
commits. Every checkout uses the latter, verifies the exact SDK version and
applies a checksum-verified patch. Each plugin uses its own Conan graph and
native build; SDK 0.20.0, 0.32.0 and 0.34.1 are never substituted for one another.
The deferred Mosaico patch is not built or distributed in rc.2.

The display patches translate only fixed prose at its construction site:

- MCAP: fixed import/progress/error prose at its generation sites; topic names,
  paths, encoding IDs and external parser diagnostics remain unchanged.
- Protobuf: own fixed parser errors, preview headings and source-availability notices; source bytes and
  compiler diagnostics remain unchanged.
- Mosaico (deferred, not applied): proposed Info/status source patch retained for
  future review only. rc.2 keeps the official original binary and remaining English.
- Assistant: role headings, own status/settings notices and backend display
  labels. A separate `display_text` never changes canonical `ChatMessage.text`,
  user/model/tool content, persisted history, prompts or backend protocol.
- Transform Editor: fixed validation/help and own library-file status; actual
  Lua compiler errors, source and canonical series identifiers remain unchanged.
- WebRTC: ready/manual display columns only. Path selection/event keys stay raw.

## Windows ULog paths

The Windows build applies `ulog-loader.patch` to ULog Loader 1.1.2. Both the
parameter preview and the import stream open the host's UTF-8 file name as a
native filesystem path. The file format, topic names, plugin identity and ABI
are unchanged. The Linux distribution retains the upstream ULog plugin.

The native build checks the source tag object, peeled commit, SDK 0.34.1 and
patch bytes. CPM verifies the SHA-256 of ulog_cpp v1.0.1, including when
`PJ_ULOG_CPP_ARCHIVE` points at a local ZIP. The BSD-3-Clause notice is required.
Only the exact official 1.1.2 Windows DLL is eligible for first-time migration.
The reader suite covers missing files, binary reads, Chinese names and folders.
Package tests verify restored finite samples on both ASCII and Unicode paths.

## CSV UTF-8 paths and runtime display

`csv-loader.patch` fixes the two native file-open sites in CSV Loader 1.0.7,
pinned to `ba6ee417d91a01aae778a0ec3a4443a024671123` and SDK 0.34.1. It
converts the incoming UTF-8 path to a native `std::filesystem::path` before
opening the preview and import streams. CSV decoding, numeric parsing, time
selection, configuration strings, plugin ID/version and ABI remain unchanged.
The same pinned source patch also translates runtime progress, warning titles,
fixed warning prose and import-count logs at their construction sites. Internal
`CsvParseWarning::detail` remains canonical English; its separate display-only
`localized_detail` is composed from the original counts/timestamp values, never
by replacing text inside user data. Column names, quoted values, `%1` and paths
are appended unchanged. Parser decisions, warning order, cancellation and output
samples are unchanged. Dynamic file-open errors and external write-host errors
remain raw; no arbitrary error prefix or embedded user text is translated.

The existing host display allowlist accepts the exact SDK `plugin: ` wrapper for
only CSV 1.0.7's five fixed errors, preserving the wrapper. Unknown identities,
versions, domains and messages fall back unchanged. It does not add CSV policy
to `pj_app` or `pj_runtime`.

Both native platforms consume the same reviewed patch through `source-lock.json`.
The CSV build requires the parser and dynamically loaded plugin path tests,
plus five existing display-helper checks and five process-isolated real CSV
runtime-ABI suites (Simplified/Traditional/English/unknown/empty). The tests generate all inputs;
they cover ASCII, Chinese directory, Chinese filename and supplementary Unicode
paths, exact synthetic values/time axes, and missing-file behavior. Full package
acceptance also restores both generated fields and all three finite samples in
ASCII and Chinese paths with the English and Chinese application sessions.
The runtime suites cover malformed row 4 (expected 3 columns, actual 2), exact
Continue/Abort/Close results, no writes on failure, sorting, mixed-column names,
single/combined invalid timestamps, canonical warning order and progress Stop.
The first display language stays fixed even when the environment changes later.

After plugin staging, `run_csv_runtime_acceptance.py` validates the source lock
and DSO hash, enables `PJ_CSV_RUNTIME_PLUGIN`, freshly builds the real FileLoader
test target and requires all three language suites with `--no-tests=error`.
The resulting JUnit must contain three unique executed passes, each with all
seven exact GTest cases and the complete pass summary; disabled, skipped,
filtered, missing or truncated results fail staging even if CTest returns zero.
These exercise real DiagnosticDump JSON for empty CSV and the short/scrolling
warning UI including Continue/Abort/Close. The earlier full native test run cannot
substitute for this post-staging gate. Final package acceptance remains required.

The seed identity lists only the verified official 1.0.7 DSO hash for each
platform as an eligible same-version predecessor. Unknown same-version builds
remain protected by the existing generic migration policy. The official ZIP
checksums in `registry-lock.json` continue to identify official downloads; new
binary/manifest/identity hashes are recorded separately in `release.json`.
The upstream MIT license, source patch and dependency notices ship beside the
other rebuilt-plugin notices. No private log is a test or package input.

For an isolated proof, use `build_localized_plugins.py --preflight --plugin
csv-loader --work <new-work-directory> --prefix <new-prefix>`. Scoped selection
is rejected without `--preflight`; normal release staging still builds the
complete platform lock. See the [independent source review](../../../docs/localization/CSV-UTF8-SOURCE-REVIEW-20261026.txt)
and [integration supplement](../../../docs/localization/CSV-UTF8-INTEGRATION-20261026.md)
for completed checks and remaining gates. These changes do not modify any
previously published package.

## Display language and provenance

The host publishes `PLOTJUGGLER_UI_LANGUAGE` before loading any plugin. Each
plugin reads an immutable copy on its first display call; preference changes
require restart. The accepted IDs are `en_US`, `zh_CN` and `zh_TW`; missing,
empty, noncanonical and unknown values use English. `text(english, simplified,
traditional)` selects only fixed prose, while `isChinese()` covers both Chinese
scripts for display grammar. Traditional Chinese uses Taiwan terminology such
as 檔案, 匯入, 訊息 and 函式. No locale, credentials or protocol settings are conveyed.
The deferred Mosaico patch uses the same interface, but remains unapplied.

`build_localized_plugins.py` runs the unchanged upstream English tests except
live/smoke scenarios. Assistant uses an explicit pure-model allowlist, excluding
dialog tests that can probe installed CLIs. Additional five-process display
fixtures check Simplified Chinese, Traditional Chinese, English, unknown and
empty-language fallback, including Assistant raw user/model/system/tool data,
MCAP paths, existing Markdown escaping and the immutable startup selection. These
checks make no external AI requests. Native application tests and final original
package visual acceptance remain separately required.

For a fast offline check without Qt, Conan or the SDK, run
`python3 packaging/localization/plugin-patches/test_display_language.py` from
the repository root. It compiles the helper fixture and every fixed-prose tuple
from all maintained patches, tests three languages plus absent/invalid/oversized
values, and checks format placeholders and protocol names. It does not compile
plugin binaries or establish Mosaico release eligibility.

The rebuilt binary keeps upstream ID/version for ABI and configuration
compatibility. Package `release.json` marks it as a fork-localized rebuild and
records source/tag/SDK, patch/helper hashes, resolved dependency revisions,
new payload hashes and test selection. Original registry checksums identify only
upstream downloads, never these rebuilt binaries. Staging removes the original
plugin directory before copying the rebuilt one, and final package validation
requires an exact file set and hashes. License texts and patches are shipped in
`share/licenses/localized-plugins`. The root source commit binds this builder and
its fixtures. Marketplace upgrades can replace the localized build with an
upstream build; this fork does not claim an upstream signature or offer its own
automatic plugin update feed.

## Mosaico exception in rc.2

Mosaico 1.3.0 remains the original official precompiled package with its original
registry ZIP checksum and exact binary/manifest hashes. It is excluded from the
five-plugin rebuild list, and the replacement helper refuses its ID. No standalone
Mosaico SDK source is newly redistributed or linked by this release. Safe existing
static UI translations remain, but mixed Info/status prose keeps English because
its user-data origin cannot be determined from final plain text.

Independent SDK v0.1.0 redistribution license evidence has not been established;
this is not a conclusion that redistribution is prohibited. The proposed source
patch is deferred until evidence or a typed safe localization interface exists.
Track [issue #20](https://github.com/reliable-ly0411/PlotJuggler-zh-CN/issues/20).

The product-sync candidate additionally backports upstream CSV #397 without
changing the independent SDK 0.34.1 pin. The combined CSV patch rejects an
all-invalid import before prompting or committing empty data; its strict native
preflight requires the two real-DSO source regressions. See
[the exact validation report](../../../docs/localization/SDK101-CANDIDATE-VALIDATION-20261117.md).
The WASM-source CSV/Log fixes remain separately hashed in `compatibility-candidates/`.
