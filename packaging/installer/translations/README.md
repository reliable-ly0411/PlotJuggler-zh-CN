# Qt Installer Framework Chinese standard-page catalogs

Qt contributors maintain the [Simplified Chinese catalog](https://code.qt.io/cgit/installer-framework/installer-framework.git/plain/src/sdk/translations/ifw_zh_CN.ts?h=4.11.1)
in [IFW 4.11.1](https://code.qt.io/cgit/installer-framework/installer-framework.git/tree/?id=00d280b12fc91b7f8f6bf5526d36c570aad4c66e).
The Windows tool archive reports the same source commit, `00d280b12fc91b7f8f6bf5526d36c570aad4c66e`.

| File | SHA-256 of UTF-8 source with LF line endings |
| --- | --- |
| Qt `ifw_zh_CN.ts` | `dbe34ccafee61b1f91f870aa42301a8f100631bedaeef0e318385ee549564bef` |
| Local `ifw_zh_CN.ts` | `2e4b8081a314e805cc679571a149f6dd5982c84e4e0b82d1ea946201d16d1527` |
| Local `ifw_zh_TW.ts` (QA) | `065c528be715e104ae2727c1656bc4353a6fbc6caff800f8206f68a7415d9dd8` |

On 2026-12-27 we updated all 646 source entries. The Simplified Chinese catalog
retains two local corrections from 2026-11-28. The protected-path warning describes
deletion on uninstall, and the component-selection instructions retain their HTML line break.

Under the [Qt source licensing rules](https://code.qt.io/cgit/installer-framework/installer-framework.git/plain/licenseRule.json?h=4.11.1)
the open-source terms for this IFW source are `GPL-3.0-only WITH Qt-GPL-exception-1.0`.
Keep `GPL-3.0-only.txt` and `Qt-GPL-exception-1.0.txt` from the
[4.11.1 licenses](https://code.qt.io/cgit/installer-framework/installer-framework.git/tree/LICENSES?h=4.11.1),
the historical `LICENSE.GPL3-EXCEPT`, this notice, and the corresponding source
for the modified catalogs. Review source availability and applicable notices
for each distribution channel, including offline installers, portable archives
and update repositories. The IFW terms do not replace the payload licenses.

The builder combines the standard and component dictionaries and embeds the result
with the kit's `qtbase_zh_CN.qm` under `:/translations_new`.
IFW 4.11.1 `src/sdk/sdk.pro` selects `*_??.ts`, which excludes region-qualified
filenames. A fixed `<Translations>` list in `config.xml` bypasses `--lang`.
See `src/sdk/sdkapp.h` and the [Qt guide](https://doc.qt.io/qtinstallerframework/ifw-customizing-installers.html).

## Opt-in Traditional Chinese Windows installer QA

The downstream QA dictionary derives from repository commit
`44ff7fce17e8f07229bf695c7f247f2e86cdcb97`. The 4.11.1 update retains 631
matching translations, adds 15 entries and drops 69 obsolete ones. An XML
character reference preserves the space after `Expected: %2` in the source key.
The separate component dictionary covers 9 PlotJuggler installer messages.
The application's language remains independent.

The normal installer still has two choices. To stage the third choice explicitly,
use a private Windows test workspace and pass -ExperimentalTraditionalChinese
to build_windows_installer.ps1 with an already-built app and an explicit, nonexistent -StageDir.
This opts into an offline installer whose file name ends in -ifw-zhtw-qa.exe;
clean release naming and update repository arguments are disallowed. The
builder checks IFW 4.11.1. The staging script validates the selected Qt version and requires that kit's nonempty
qtbase_zh_TW.qm; it checks catalog structure, combines the IFW and component
catalogs, adds the matching QtBase resource, then adds the third dropdown entry
only in the staging copy. Missing dependencies fail rather than silently hiding
the language while claiming a three-language candidate. Do not add a fixed
Translations setting to config.xml: it bypasses IFW's --lang choice.

Static checks:
  python3 scripts/test_ifw_traditional_catalog.py
  node scripts/test_installer_language.js

Native validation still required: actual pinned Windows IFW, six language
switches between zh_CN, en_US and zh_TW, a disposable folder with synthetic
payload, PID/restart argument and target retention, actual standard/component
pages in the selected locale, restart failure and existing install guard behavior.
Production activation and release eligibility are separate.
