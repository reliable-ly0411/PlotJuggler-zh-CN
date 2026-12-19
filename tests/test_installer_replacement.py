#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Source/mocked checks; native Windows descendant tests run when available."""
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InstallerReplacementTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'Node unavailable')
    def test_production_slot(self):
        subprocess.run(['node', str(ROOT / 'tests/test_installer_replacement.js')], check=True, timeout=30)

    @unittest.skipUnless(shutil.which('pwsh') or shutil.which('powershell.exe'), 'PowerShell unavailable')
    def test_supervisor(self):
        shell = shutil.which('powershell.exe') or shutil.which('pwsh')
        subprocess.run([shell, '-NoProfile', '-NonInteractive', '-File', str(ROOT / 'tests/test_installer_replacement.ps1')], check=True, timeout=60)

    def test_builders_do_not_embed_uninstaller(self):
        for name in ('packaging/installer/build_windows_installer.ps1', 'scripts/verify_windows_installer_resources.py'):
            builder = (ROOT / name).read_text(encoding='utf-8')
            self.assertNotIn('replacement_guard.ps1', builder)
            self.assertNotIn('__PJ_REPLACEMENT_HELPER_GZIP__', builder)

if __name__ == '__main__':
    unittest.main()
