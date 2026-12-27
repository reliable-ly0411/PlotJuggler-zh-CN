#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Guard the IFW component catalog independently of the application catalog."""
import ast
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / 'packaging/installer/packages/io.plotjuggler.application/meta'


class InstallerTranslationsTest(unittest.TestCase):
    def test_every_script_template_is_translated(self):
        script = (META / 'installscript.qs').read_text(encoding='utf-8')
        sources = {ast.literal_eval(value) for value in re.findall(
            r'qsTranslate\("PlotJugglerInstaller", ("(?:[^"\\]|\\.)*")\)', script)}
        catalog = ET.parse(META / 'zh_CN.ts').getroot()
        messages = catalog.find("context[name='PlotJugglerInstaller']").findall('message')
        self.assertEqual(sources, {m.findtext('source') for m in messages})
        self.assertGreaterEqual(len(sources), 8)
        for message in messages:
            translation = message.find('translation')
            self.assertIsNone(translation.get('type'))
            self.assertRegex(translation.text, r'[\u4e00-\u9fff]')
            self.assertEqual(re.findall(r'%[1-9]', message.findtext('source')),
                             re.findall(r'%[1-9]', translation.text))

    def test_component_display_catalog_matches_package_metadata(self):
        package = ET.parse(META / 'package.xml').getroot()
        catalog = ET.parse(META / 'zh_CN.ts').getroot()
        translations = {m.findtext('source'): m.findtext('translation') for m in
                        catalog.find("context[name='PlotJugglerInstaller']").findall('message')}
        for field in ('DisplayName', 'Description'):
            values = package.findall(field)
            self.assertEqual(len(values), 2)
            self.assertEqual(values[1].get('{http://www.w3.org/XML/1998/namespace}lang'), 'zh_CN')
            self.assertEqual(translations[values[0].text], values[1].text)

    def test_catalog_is_built_and_registered(self):
        package = ET.parse(META / 'package.xml').getroot()
        self.assertIsNone(package.find('Translations'))  # OS locale must not override --lang.
        build = (ROOT / 'packaging/installer/build_windows_installer.ps1').read_text(encoding='utf-8')
        self.assertIn('Resolve-Exe "lrelease.exe" (Split-Path $windeployqt -Parent)', build)
        self.assertIn('if (-not $lrelease)', build)
        self.assertIn('(Join-Path $installerRoot "translations/ifw_zh_CN.ts") (Join-Path $stageMeta "zh_CN.ts") -qm', build)
        smoke = (ROOT / 'scripts/verify_windows_installer_resources.py').read_text(encoding='utf-8')
        self.assertIn("meta / 'zh_CN.ts', '-qm', translations / 'ifw_zh_CN.qm'", smoke)
        self.assertIn('zh_CN.ts', build)

    def test_standard_pages_are_explicit_resources(self):
        root = ROOT / 'packaging/installer'
        catalog = ET.parse(root / 'translations/ifw_zh_CN.ts').getroot()
        messages = catalog.findall('.//message')
        self.assertEqual(len(messages), 646)
        for message in messages:
            self.assertNotEqual(message.find('translation').get('type'), 'unfinished')
            self.assertTrue(message.findtext('translation'))
        config = ET.parse(root / 'config.xml').getroot()
        self.assertIsNone(config.find('Translations'))  # Must not bypass --lang.
        self.assertIn('zh-CN', config.findtext('Name'))
        self.assertTrue(config.findtext('TargetDir').endswith('/PlotJuggler4-zh-CN'))
        build = (root / 'build_windows_installer.ps1').read_text(encoding='utf-8')
        self.assertIn('prefix="/translations_new"', build)
        self.assertIn('$installerKind = if ($UpdateUrl) { "--hybrid" } else { "--offline-only" }', build)
        self.assertIn('& $binarycreator $installerKind -r $translationQrc', build)
        self.assertIn('$_.Name -ne "zh_TW.ts"', build)
        self.assertIn('qtbase_zh_CN.qm', build)
        self.assertIn('requires Qt Installer Framework 4.11.1', build)

    def test_official_source_keys_and_tool_identity(self):
        root = ROOT / 'packaging/installer'
        catalog = ET.parse(root / 'translations/ifw_zh_CN.ts')
        keys = [[c.findtext('name'), m.findtext('source'), m.findtext('comment'), m.get('numerus')]
                for c in catalog.findall('context') for m in c.findall('message')]
        self.assertEqual(hashlib.sha256(json.dumps(keys).encode()).hexdigest(),
                         'd55cd5c22c81e0628375e1c92d61c493709dc9b6308ac6f9a18d86f046919b7c')
        pins = json.loads((ROOT / '.github/windows-native-kit/tool-pins.json').read_bytes())
        pin, = [row for row in pins['artifacts'] if row['name'] == 'ifw']
        self.assertEqual(pin['version'], '4.11.1')
        self.assertEqual(pin['bytes'], 57754522)
        versions = (ROOT / 'versions.env').read_text(encoding='utf-8').splitlines()
        self.assertIn('PJ_QT_IFW_VERSION=' + pin['version'].rsplit('.', 1)[0], versions)
        helper = (root / 'install_ifw.ps1').read_text(encoding='utf-8')
        for field in ('url', 'sha256', 'file'):
            self.assertIn(pin[field], helper)
        self.assertEqual(set(pin['executables']), {'binarycreator.exe', 'installerbase.exe', 'repogen.exe'})
        for digest in pin['executables'].values():
            self.assertRegex(digest, r'^[a-f0-9]{64}$')
        build = (root / 'build_windows_installer.ps1').read_text(encoding='utf-8')
        self.assertLess(build.index('Get-FileHash -LiteralPath $toolPath'), build.index('& $installerbase --version'))
        self.assertLess(build.index(r'$pjIfwVersion\bin'), build.index('$found = Resolve-Exe $name'))
        self.assertIn('$ifwVersion -ne [version]$ifwPin.version', build)

    def test_ifw_redistribution_notices(self):
        root = ROOT / 'packaging/installer'
        build = (root / 'build_windows_installer.ps1').read_text(encoding='utf-8')
        readme = (root / 'translations/README.md').read_text(encoding='utf-8')
        for name, expected in (
            ('GPL-3.0-only.txt', '8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903'),
            ('Qt-GPL-exception-1.0.txt', '8d54a7a204e225c5cc7db07236f3bef4d9d4605fb5c90d2ffc92f6cbef93527e'),
            ('LICENSE.GPL3-EXCEPT', '0dbe024961f6ab5c52689cbd036c977975d0d0f6a67ff97762d96cb819dd5652'),
        ):
            self.assertIn(name, build)
            self.assertIn(name, readme)
            payload = (root / 'translations' / name).read_bytes().replace(b'\r\n', b'\n')
            self.assertEqual(hashlib.sha256(payload).hexdigest(), expected)
        for locale in ('zh_CN', 'zh_TW'):
            path = root / 'translations' / f'ifw_{locale}.ts'
            self.assertIn(hashlib.sha256(path.read_text(encoding='utf-8').encode()).hexdigest(), readme)

    def test_standard_page_wording_and_format(self):
        catalog = ET.parse(ROOT / 'packaging/installer/translations/ifw_zh_CN.ts').getroot()
        for context, source, expected in (
            ('QInstaller::PackageManagerCore',
             'As the install directory is completely deleted on uninstall, installing in %1 is forbidden.',
             '卸载时会删除整个安装目录，因此不能安装到 %1。'),
            ('QInstaller::ComponentSelectionPage',
             'Select the components to install. Deselect installed components to uninstall them.'
             '<br>Any components already installed will not be updated.',
             '选择要安装的组件。取消选择已安装的组件即可卸载。<br>已经安装的组件不会更新。'),
        ):
            with self.subTest(context=context):
                messages = catalog.find(f"context[name='{context}']").findall('message')
                translations = [m.findtext('translation') for m in messages if m.findtext('source') == source]
                self.assertEqual(translations, [expected])

    def test_language_selection_is_registered(self):
        package = ET.parse(META / 'package.xml').getroot()
        self.assertIn('languagewidget.ui', [e.text for e in package.findall('UserInterfaces/UserInterface')])
        script = (META / 'installscript.qs').read_text(encoding='utf-8')
        self.assertIn('installer.addWizardPage(component, "LanguageWidget", QInstaller.TargetDirectory)', script)
        self.assertIn('Component.prototype.retranslateUi', script)
        self.assertIn('if (!installer.isInstaller() || installer.isCommandLineInstance())', script)

    def test_tool_discovery_uses_supported_version_command(self):
        build = (ROOT / 'packaging/installer/build_windows_installer.ps1').read_text(encoding='utf-8')
        self.assertIn('& $installerbase --version', build)
        self.assertNotIn('& $binarycreator --version', build)
        self.assertIn('if ($LASTEXITCODE -ne 0) { return $null }', build)
        self.assertIn('if ($IfwDir) {', build)
        self.assertLess(build.index('$pinned = Join-Path'), build.index('$found = Resolve-Exe $name'))
        self.assertIn('$ifwVersion = Get-IfwVersion $binarycreator', build)
        self.assertIn('It will not be replaced or bypassed', build)
        helper = (ROOT / 'packaging/installer/install_ifw.ps1').read_text(encoding='utf-8')
        self.assertIn('windows_x86/ifw/tools_ifw_411/qt.tools.ifw.411/', helper)
        self.assertIn('f97a2911755d0d7022e12b1e87eafa130e4a22ab3bacbc49d47b314e89983b6f', helper)
        self.assertLess(helper.index('Get-FileHash $archive'), helper.index('& $extractor.Source x $archive'))
        self.assertIn('"-o$payload"', helper)  # One argument, even with spaces.
        self.assertIn('-OutFile $archive -ErrorAction Stop', helper)
        self.assertIn('finally {', helper)
        self.assertIn('Refusing to replace existing IFW directory', helper)

    def test_version_output_fixtures(self):
        build = (ROOT / 'packaging/installer/build_windows_installer.ps1').read_text(encoding='utf-8')
        pattern = re.search(r"if \(\$output -match '([^']+)'", build).group(1)
        for version in ('4.7.0', '4.10.0', '4.11.0', '4.11.1'):
            output = f'IFW Version: {version}, built with Qt 6.7.2.\nBuild date: May 29 2025\nSHA1: example\n'
            self.assertEqual(re.search(pattern, output).group(1), version)
        self.assertIsNone(re.search(pattern, 'Unknown option: --version'))

    @unittest.skipUnless(shutil.which('pwsh') or shutil.which('powershell'), 'PowerShell runtime unavailable')
    def test_helper_download_failure_with_space_path(self):
        # Run real PowerShell control flow, replacing only network/tool discovery.
        # No network, executable download, or GUI is invoked by this test.
        shell = shutil.which('pwsh') or shutil.which('powershell')
        helper = str(ROOT / 'packaging/installer/install_ifw.ps1').replace("'", "''")
        with tempfile.TemporaryDirectory(prefix='ifw path with spaces ') as directory:
            dest = str(Path(directory) / 'new tools').replace("'", "''")
            script = f"""
function Get-Command {{ return [pscustomobject]@{{Source='unused-extractor'}} }}
function Invoke-WebRequest {{ throw 'simulated-download-failure' }}
try {{ & '{helper}' -Destination '{dest}'; throw 'unexpected-success' }}
catch {{ if ($_.Exception.Message -notlike '*simulated-download-failure*') {{ throw }} }}
if (Test-Path '{dest}') {{ throw 'Partial destination survived failed download' }}
"""
            run = subprocess.run([shell, '-NoProfile', '-NonInteractive', '-Command', script], capture_output=True, text=True, timeout=30)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_no_placeholder_labels(self):
        strings = [e.text for e in ET.parse(META / 'targetwidget.ui').findall('.//string')]
        self.assertNotIn('TextLabel', strings)
        self.assertNotIn('Form', strings)

    def test_manual_removal_guidance(self):
        script = (META / 'installscript.qs').read_text(encoding='utf-8')
        self.assertNotIn('replacementGuard', script)
        self.assertNotIn('existing.install', script)
        for language, action in [('zh_CN', '卸载'), ('zh_TW', '解除安裝')]:
            catalog = ET.parse(META / (language + '.ts'))
            warnings = [m for m in catalog.iter('message') if 'Uninstall it first' in m.findtext('source')]
            self.assertEqual(len(warnings), 1)
            text = warnings[0].findtext('translation')
            source = warnings[0].findtext('source')
            self.assertLess(source.index('maintenancetool.exe'), source.index('Settings'))
            self.assertLess(text.index('maintenancetool.exe'), text.index('设置' if language == 'zh_CN' else '設定'))
            self.assertIn(action, text)
            self.assertIn('maintenancetool.exe', text)
            self.assertIn('PlotJuggler 4', text)


if __name__ == '__main__':
    unittest.main()
