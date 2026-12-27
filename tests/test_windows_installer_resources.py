#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Cross-platform unit checks, not the Windows integration result."""
import hashlib
import shutil
import subprocess
import zipfile
import re
import importlib.util
from pathlib import Path
import struct
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ifw_smoke', ROOT / 'scripts/verify_windows_installer_resources.py')
smoke = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smoke)


class InstallerResourceSmokeTests(unittest.TestCase):
    def test_workflow_packages_with_the_verified_ifw_bin(self):
        workflow = (ROOT / '.github/workflows/zh-4x-packages.yml').read_text(encoding='utf-8')
        install, package = workflow.split('      - name: Package Windows installer\n')
        install = install.split('      - name: Install pinned Windows IFW\n')[1]
        package = package.split('      - name:', 1)[0]
        self.assertNotIn('aqt install-tool', install)
        self.assertIn('shell: pwsh', install)
        self.assertIn('$ifwBin = & ./packaging/installer/install_ifw.ps1', install)
        self.assertIn('"PJ_IFW_BIN=$ifwBin" >> $env:GITHUB_ENV', install)
        installer = package.split('./packaging/installer/build_windows_installer.ps1')[1].split(
            'if ($LASTEXITCODE', 1)[0]
        self.assertIn('-IfwDir "$env:PJ_IFW_BIN"', installer)

    def test_workflow_stops_before_portable_when_installer_fails(self):
        shell = shutil.which('pwsh') or shutil.which('powershell')
        if not shell:
            self.skipTest('PowerShell unavailable; exit propagation requires its actual script semantics')
        workflow = (ROOT / '.github/workflows/zh-4x-packages.yml').read_text(encoding='utf-8')
        start = workflow.index('          ./packaging/installer/build_windows_installer.ps1')
        block = workflow[start:workflow.index('      - name: Record original package hashes', start)]
        block = '\n'.join(line[10:] for line in block.splitlines())
        for installer_exit, portable_exit in [(31, 0), (0, 37), (0, 0)]:
            with self.subTest(installer=installer_exit, portable=portable_exit), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                scripts = root / 'packaging/installer'
                scripts.mkdir(parents=True)
                for name, code in [('installer', installer_exit), ('portable', portable_exit)]:
                    (scripts / f'build_windows_{name}.ps1').write_text(
                        f"Set-Content -Path '{name}.called' -Value called; exit {code}\n", encoding='utf-8')
                driver = root / 'driver.ps1'
                driver.write_text("$ErrorActionPreference='Stop'; $packageVersion='4.1.0.1';\n" + block,
                                  encoding='utf-8')
                result = subprocess.run([shell, '-NoProfile', '-NonInteractive', '-File', str(driver)],
                                        cwd=root, capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode == 0, installer_exit == portable_exit == 0,
                                 result.stdout + result.stderr)
                self.assertEqual((root / 'portable.called').exists(), installer_exit == 0)

    def test_stage_real_metadata_and_only_synthetic_payload(self):
        with tempfile.TemporaryDirectory(prefix='smoke space ') as directory:
            config, packages, meta, translations, qrc = smoke.stage_inputs(ROOT, Path(directory))
            self.assertNotIn('__PJ_', config.read_text(encoding='utf-8'))
            self.assertNotIn('__PJ_', (meta / 'package.xml').read_text(encoding='utf-8'))
            original = ROOT / 'packaging/installer/packages/io.plotjuggler.application/meta'
            for name in ('targetwidget.ui', 'languagewidget.ui', 'zh_CN.ts'):
                self.assertEqual((meta / name).read_bytes(), (original / name).read_bytes())
            self.assertEqual((meta / 'installscript.qs').read_bytes(), (original / 'installscript.qs').read_bytes())
            self.assertEqual([p.name for p in (meta.parent / 'data').iterdir()],
                             ['SYNTHETIC-NOT-AN-APPLICATION.txt'])
            group = ET.parse(qrc).getroot().find('qresource')
            self.assertEqual(group.attrib['prefix'], '/translations_new')
            self.assertEqual([e.text for e in group], ['ifw_zh_CN.qm', 'qt_zh_CN.qm', smoke.MARKER])

    def test_mesa_stage_gate_invocation_and_failure_propagation(self):
        """Exercise only the external gate, never treat a synthetic stage as accepted."""
        shell = shutil.which('pwsh') or shutil.which('powershell')
        if not shell:
            self.skipTest('PowerShell unavailable; real Windows stage not exercised')
        builder = (ROOT / 'packaging/installer/build_windows_installer.ps1').read_text(encoding='utf-8')
        start = builder.index('# Check the actual deployed helper DLL')
        block = builder[start:builder.index('# --- build the installer', start)]
        quote = lambda path: "'" + str(path).replace("'", "''") + "'"
        with tempfile.TemporaryDirectory() as directory:
            setup = ("$ErrorActionPreference='Stop'; $ExtraPrefix=$true; "
                     f"$stageData={quote(directory)}; $PSScriptRoot={quote(ROOT / 'packaging/installer')}; "
                     f"$expectedHelper={quote(ROOT / 'packaging/localization/windows_mesa_notices.py')}; "
                     "$script:helperCalls=0; "
                     "function Die([string]$message) { throw $message }; "
                     "function python { if ($args.Count -ne 3 -or "
                     "[IO.Path]::GetFullPath($args[0]) -cne $expectedHelper -or "
                     "$args[1] -cne '--prefix' -or $args[2] -cne $stageData) "
                     "{ throw 'Unexpected verifier invocation' }; "
                     "$script:helperCalls++; Write-Output 'EXACT_MESA_GATE_CALLED'; "
                     "$global:LASTEXITCODE=$helperExit }; ")
            for code in (23, 0):
                script = setup + f"$helperExit={code};\n" + block
                script += "\nif ($helperCalls -ne 1) { throw 'Expected one gate call' }"
                run = subprocess.run([shell, '-NoProfile', '-NonInteractive', '-Command', script],
                                     capture_output=True, text=True, timeout=30)
                self.assertEqual(run.stdout.count('EXACT_MESA_GATE_CALLED'), 1, run.stdout + run.stderr)
                if code:
                    self.assertNotEqual(run.returncode, 0)
                    self.assertIn('Windows Mesa notice verification failed.', run.stderr)
                else:
                    self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
    def test_license_sources_and_historical_notice_are_preserved(self):
        root = ROOT / 'packaging/installer'
        original = root / 'license_lgpl_historical.txt'
        # Git LF and Windows CRLF checkouts contain the same unedited notice.
        self.assertEqual(hashlib.sha256(original.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
                         '0a81c0c611ee9d06f6c247045ae7fa79316cf220431acdf5330e195abbac78c5')
        current = root / 'packages/io.plotjuggler.application/meta/license_lgpl.txt'
        self.assertEqual(hashlib.sha256(current.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
                         'e3a994d82e644b03a792a930f574002658412f62407f5fee083f2555c5f23118')
        builder = (root / 'build_windows_installer.ps1').read_text(encoding='utf-8')
        self.assertIn('Copy-Item (Join-Path $installerRoot "license_lgpl_historical.txt") (Join-Path $historyDir "license_lgpl.txt")', builder)
        self.assertLess(builder.index('$historyDir ='), builder.index('Copy-Item (Join-Path $stageData "share/licenses/Qt-LGPL.txt")'))
        portable = (root / 'build_windows_portable.ps1').read_text(encoding='utf-8')
        self.assertIn('$metadata = Join-Path $StageDir "packages/io.plotjuggler.application/meta"', portable)
        self.assertIn('Copy-Item -LiteralPath (Join-Path $metadata $name)', portable)
        self.assertNotIn('Join-Path $PSScriptRoot', portable)

    @unittest.skipUnless(shutil.which('pwsh') or shutil.which('powershell'), 'PowerShell runtime unavailable')
    def test_portable_uses_staged_bytes_and_keeps_history(self):
        # Execute the actual builder's notice-copy block and portable entry point
        # against a tiny synthetic stage. No binary is launched or downloaded.
        shell = shutil.which('pwsh') or shutil.which('powershell')
        root = ROOT / 'packaging/installer'
        builder = (root / 'build_windows_installer.ps1').read_text(encoding='utf-8')
        block = builder[builder.index('$historyDir ='):builder.index('# --- build the installer')]
        quote = lambda path: "'" + str(path).replace("'", "''") + "'"
        with tempfile.TemporaryDirectory(prefix="license 中文 stage's ") as directory:
            stage = Path(directory)
            payload = stage / 'packages/io.plotjuggler.application/data'
            meta = payload.parent / 'meta'
            meta.mkdir(parents=True)
            (payload / 'bin').mkdir(parents=True)
            (payload / 'bin/PlotJuggler4.exe').write_bytes(b'not executable')
            (payload / 'share/licenses').mkdir(parents=True)
            canonical = b'SYNTHETIC pinned Qt LGPL\n'
            mpl = b'SYNTHETIC staged MPL\n'
            (payload / 'share/licenses/Qt-LGPL.txt').write_bytes(canonical)
            (meta / 'license_mpl.txt').write_bytes(mpl)
            # This deliberately isolated tail runs via -Command, not -File.
            # Supply the real builder root and mock ONLY its external verifier;
            # this synthetic payload is not a distributable app/renderer stage.
            # Verify the exact helper/arguments and propagate its failure before
            # testing the successful notice-copy/portable path. The verifier's
            # real byte/manifest checks are covered by test_windows_mesa_notices.
            setup = (f"$ErrorActionPreference='Stop'; $stageData={quote(payload)}; "
                     f"$stageMeta={quote(meta)}; $pkgSrc={quote(root / 'packages/io.plotjuggler.application')}; "
                     f"$installerRoot={quote(root)}; $PSScriptRoot={quote(root)}; $ExtraPrefix=$true;\n"
                     f"$expectedHelper={quote(ROOT / 'packaging/localization/windows_mesa_notices.py')};\n"
                     "$script:helperCalls=0;\n"
                     "function Die([string]$message) { throw $message }\n"
                     "function python {\n"
                     "  if ($args.Count -ne 3 -or [IO.Path]::GetFullPath($args[0]) -cne $expectedHelper "
                     "-or $args[1] -cne '--prefix' -or $args[2] -cne $stageData) "
                     "{ throw 'Unexpected external verifier invocation' }\n"
                     "  $script:helperCalls++; Write-Output 'EXACT_MESA_GATE_CALLED';\n"
                     "  $global:LASTEXITCODE=$helperExit\n"
                     "}\n")
            for exit_code in (23, 0):
                script = (setup + f"$helperExit={exit_code};\n" + block +
                          "\nif ($helperCalls -ne 1) { throw 'Expected exactly one Mesa gate call' }")
                run = subprocess.run([shell, '-NoProfile', '-NonInteractive', '-Command', script],
                                     capture_output=True, text=True, timeout=30)
                self.assertEqual(run.stdout.count('EXACT_MESA_GATE_CALLED'), 1, run.stdout + run.stderr)
                if exit_code:
                    self.assertNotEqual(run.returncode, 0, run.stdout + run.stderr)
                    self.assertIn('Windows Mesa notice verification failed.', run.stderr)
                else:
                    self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            archive = stage / 'portable.zip'
            command = [shell, '-NoProfile', '-NonInteractive', '-File', str(root / 'build_windows_portable.ps1'),
                       '-StageDir', str(stage), '-OutFile', str(archive)]
            run = subprocess.run(command, capture_output=True, text=True, timeout=30)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            original = (root / 'license_lgpl_historical.txt').read_bytes()
            with zipfile.ZipFile(archive) as package:
                self.assertEqual(package.read('licenses/license_lgpl.txt'), canonical)
                self.assertEqual(package.read('licenses/license_mpl.txt'), mpl)
                self.assertEqual(package.read('share/licenses/PlotJuggler-installer-history/license_lgpl.txt'), original)
                self.assertEqual(package.read('share/licenses/PlotJuggler-installer-history/LICENSE-PROVENANCE.txt'),
                                 (root / 'LICENSE-PROVENANCE.txt').read_bytes())
            # Missing staged license must fail, never silently fall back to source.
            (meta / 'license_lgpl.txt').unlink()
            command[-1] = str(stage / 'must-not-exist.zip')
            run = subprocess.run(command, capture_output=True, text=True, timeout=30)
            self.assertNotEqual(run.returncode, 0)
            self.assertFalse((stage / 'must-not-exist.zip').exists())

    def test_offline_pin_matches_the_existing_installer_helper(self):
        helper = (ROOT / 'packaging/installer/install_ifw.ps1').read_text(encoding='utf-8')
        expected = re.search(r"\$expected = '([0-9a-f]{64})'", helper)
        self.assertIsNotNone(expected)
        self.assertEqual(smoke.IFW_ARCHIVE_SHA256, expected.group(1))

    def test_offline_extraction_checks_both_hashes_before_running_7z(self):
        with tempfile.TemporaryDirectory(prefix='ifw offline space ') as directory:
            root = Path(directory).resolve()
            archive, extractor, destination = root / 'ifw.7z', root / '7z.exe', root / 'ifw tools'
            archive.write_bytes(b'fake official archive')
            extractor.write_bytes(b'fake verified extractor')
            archive_hash = hashlib.sha256(archive.read_bytes()).hexdigest()
            extractor_hash = hashlib.sha256(extractor.read_bytes()).hexdigest()
            def fake_run(command):
                self.assertEqual(command, [extractor, 'x', archive, '-o' + str(destination), '-y'])
                (destination / 'bin').mkdir(parents=True)
                for name in ('binarycreator.exe', 'installerbase.exe', 'repogen.exe'):
                    (destination / 'bin' / name).write_bytes(b'synthetic')
                return ''
            with mock.patch.object(smoke, 'IFW_ARCHIVE_SHA256', archive_hash), \
                 mock.patch.object(smoke, 'run', side_effect=fake_run) as run:
                smoke.extract_pinned_ifw(archive, extractor, extractor_hash, destination)
                self.assertEqual(run.call_count, 1)
                with self.assertRaisesRegex(ValueError, 'existing IFW destination'):
                    smoke.extract_pinned_ifw(archive, extractor, extractor_hash, destination)

    def test_offline_bad_hash_or_partial_tools_fail_without_execution(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            archive, extractor = root / 'ifw.7z', root / '7z.exe'
            archive.write_bytes(b'archive'); extractor.write_bytes(b'extractor')
            archive_hash = hashlib.sha256(archive.read_bytes()).hexdigest()
            extractor_hash = hashlib.sha256(extractor.read_bytes()).hexdigest()
            with mock.patch.object(smoke, 'IFW_ARCHIVE_SHA256', archive_hash), mock.patch.object(smoke, 'run') as run:
                with self.assertRaisesRegex(ValueError, 'Extractor SHA-256 mismatch'):
                    smoke.extract_pinned_ifw(archive, extractor, '0' * 64, root / 'tools')
                with self.assertRaisesRegex(ValueError, '64 lower-case'):
                    smoke.extract_pinned_ifw(archive, extractor, 'X' * 64, root / 'tools')
                archive.write_bytes(b'tampered')
                with self.assertRaisesRegex(ValueError, 'IFW archive SHA-256 mismatch'):
                    smoke.extract_pinned_ifw(archive, extractor, extractor_hash, root / 'tools')
                run.assert_not_called()
            archive.write_bytes(b'archive')
            with mock.patch.object(smoke, 'IFW_ARCHIVE_SHA256', archive_hash), mock.patch.object(smoke, 'run'):
                with self.assertRaisesRegex(ValueError, 'missing tool'):
                    smoke.extract_pinned_ifw(archive, extractor, extractor_hash, root / 'tools')

    @unittest.skipUnless(shutil.which('cmake'), 'CMake is not installed in this source-only environment')
    def test_cmake_offline_inputs_are_all_or_none_and_fail_closed(self):
        cmake = shutil.which('cmake')
        with tempfile.TemporaryDirectory(prefix='ifw cmake options ') as directory:
            root = Path(directory)
            archive, extractor = root / 'ifw.7z', root / '7z.exe'
            archive.write_bytes(b'archive'); extractor.write_bytes(b'extractor')
            output = root / 'arguments.txt'; script = root / 'check.cmake'
            module = (ROOT / 'cmake/PjIfwTestOptions.cmake').as_posix()
            script.write_text(f'include("{module}")\nfile(WRITE "{output.as_posix()}" "${{PJ_IFW_TEST_ARGS}}")\n', encoding='utf-8')
            def call(*args):
                return subprocess.run([cmake, *args, '-P', str(script)], capture_output=True, text=True)
            self.assertEqual(call().returncode, 0)
            self.assertEqual(output.read_text(encoding='utf-8'), '')
            archive_arg = '-DPJ_IFW_TEST_ARCHIVE=' + str(archive)
            extractor_arg = '-DPJ_IFW_TEST_EXTRACTOR=' + str(extractor)
            digest_arg = '-DPJ_IFW_TEST_EXTRACTOR_SHA256=' + 'A' * 64
            valid = call(archive_arg, extractor_arg, digest_arg)
            self.assertEqual(valid.returncode, 0, valid.stderr)
            self.assertIn('--extractor-sha256;' + 'a' * 64, output.read_text(encoding='utf-8'))
            partial = call(archive_arg)
            self.assertNotEqual(partial.returncode, 0)
            self.assertIn('require archive, extractor and extractor SHA-256 together', partial.stderr)
            self.assertNotEqual(call(archive_arg, extractor_arg, '-DPJ_IFW_TEST_EXTRACTOR_SHA256=wrong').returncode, 0)
            self.assertNotEqual(call('-DPJ_IFW_TEST_ARCHIVE=' + str(root / 'missing'), extractor_arg, digest_arg).returncode, 0)
            for key in ('ARCHIVE', 'EXTRACTOR', 'EXTRACTOR_SHA256'):
                for value in ('0', 'OFF', 'NO', 'FALSE', 'a-NOTFOUND'):
                    with self.subTest(key=key, value=value):
                        result = call(f'-DPJ_IFW_TEST_{key}={value}')
                        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_embedded_resource_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'fixture.exe'
            content = bytearray(128)
            content[:2] = b'MZ'
            struct.pack_into('<I', content, 0x3c, 64)
            content[64:68] = b'PE\0\0'
            path.write_bytes(content)
            with self.assertRaisesRegex(ValueError, 'resource name missing'):
                smoke.verify_pe_resources(path)
            for name in ('ifw_zh_CN.qm', 'qt_zh_CN.qm', smoke.MARKER):
                content += name.encode('utf-16-be')
            path.write_bytes(content)
            smoke.verify_pe_resources(path)

    def test_non_pe_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'not-pe.exe'
            path.write_bytes(b'not a PE file')
            with self.assertRaisesRegex(ValueError, 'not a PE'):
                smoke.verify_pe_resources(path)


if __name__ == '__main__':
    unittest.main()
