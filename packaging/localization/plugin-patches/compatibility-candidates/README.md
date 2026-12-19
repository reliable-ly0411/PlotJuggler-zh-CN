# Browser plugin verification and native CSV compatibility

The browser build consumes the official archive pinned in
`cmake/PjWasmDependencies.cmake`. The active `wasm_adopted_upstream` record in
`provenance.json` checks the SDK version file, shared helpers, each registered
plugin's browser entry point and selected CSV and ULog sources and tests.
The application provides its own Log panel. The browser build does not fetch
a separate Log widget or apply the archived patches.

`scripts/bump_wasm_plugins.sh` refreshes the archive pin and the associated
file hashes. Review both diffs and the browser's `ulog_cpp` dependency before
accepting an update. The browser and native ULog loaders have separate locks.
A source check alone does not exercise a browser build.

The archived patches and `wasm_result_files_sha256` support offline
reproduction against `wasm_base`. See the
[compatibility report](../../../../docs/localization/SDK101-CANDIDATE-VALIDATION-20261117.md).

For production native rebuilds, `../csv-loader.patch` now combines the existing
localization/path repair and #397. `../source-lock.json` records its new hash;
the standalone SDK remains **0.34.1**. The strict native preflight additionally
requires `csv_source_test`. Its four #397-affected result files exactly match
the candidate tested with SDK 1.0.1 and independently with SDK 0.34.1.

`native-csv397-after-localization.patch` remains an additive review artifact.
To reproduce it, start with official plugin commit
`ba6ee417d91a01aae778a0ec3a4443a024671123`, apply the *historical* localization
patch from host commit `1613eaec28e7c4aee13f7efc72f5e2b2d73a35ae`, then this
additive patch. Its prerequisite hash is recorded in `provenance.json`.
Do not apply it on top of the current combined `../csv-loader.patch`.

The native candidate retains translated diagnostics and raw offending input,
fails before committing an empty import or asking to continue, adds a
fresh-process language regression and copies the upstream two-case real-DSO
regression unchanged. No upstream version/tag or registry archive hash is
rewritten; the resulting binary remains a recorded localized rebuild.

Preserve patch files byte-for-byte; generic trailing-whitespace hooks change
unified-diff context lines and invalidate recorded hashes. Validate syntax by
applying to the exact sources instead. Full host/FileLoader, Windows, WASM and
final-package acceptance are still required by the
[SDK/API contract](../../../../docs/localization/SDK101-INTEGRATION-CONTRACT-20261117.md).
