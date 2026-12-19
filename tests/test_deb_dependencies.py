#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Exercise real ELF dependency discovery and generated Debian control fields."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(all(shutil.which(x) for x in ('gcc', 'dpkg-deb', 'readelf', 'file')),
                     'Linux packaging tools required')
class DebDependenciesTest(unittest.TestCase):
    def build_fixture(self, directory, soname, version=None, *, options=()):
        root = Path(directory)
        app = root / 'AppDir'
        for sub in ('bin', 'lib', 'share/applications', 'share/icons/hicolor/256x256/apps',
                    'share/icons/hicolor/scalable/apps'):
            (app / 'usr' / sub).mkdir(parents=True, exist_ok=True)
        shutil.copy2('/bin/true', app / 'usr/bin/plotjuggler4')
        for filename in ('share/applications/plotjuggler4.desktop',
                         'share/icons/hicolor/256x256/apps/plotjuggler4.png',
                         'share/icons/hicolor/scalable/apps/plotjuggler4.svg'):
            (app / 'usr' / filename).write_text('fixture\n', encoding='utf-8')
        provider = root / 'provider.c'
        provider.write_text('int dependency(void) { return 1; }\n', encoding='utf-8')
        consumer = root / 'consumer.c'
        consumer.write_text('extern int dependency(void); int call(void) { return dependency(); }\n', encoding='utf-8')
        subprocess.run(['gcc', '-shared', '-fPIC', str(provider), '-Wl,-soname,' + soname,
                        '-o', str(root / soname)], check=True)
        subprocess.run(['gcc', '-shared', '-fPIC', str(consumer), '-L' + str(root),
                        '-l:' + soname, '-o', str(app / 'usr/lib/consumer.so')], check=True)
        return subprocess.run(['bash', str(ROOT / 'packaging/deb/build_deb.sh'),
                               '--appdir', str(app), '--output-dir', str(root / 'out'), *options],
                              text=True, capture_output=True,
                              env={**os.environ, **({"PJ_VERSION": version} if version else {})})

    def test_readline_dependency_preserves_alternative(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.build_fixture(tmp, 'libreadline.so.8')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            package = next((Path(tmp) / 'out').glob('*.deb'))
            depends = subprocess.check_output(['dpkg-deb', '-f', str(package), 'Depends'], text=True)
            self.assertIn('libreadline8 | libreadline8t64', depends)
            self.assertNotIn(', |,', depends)

    def test_development_control_and_filename_use_candidate_mapping(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.build_fixture(tmp, 'libreadline.so.8', '4.1.0-zh.1.dev.3')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            package = next((Path(tmp) / 'out').glob('*.deb'))
            version = subprocess.check_output(['dpkg-deb', '-f', str(package), 'Version'], text=True).strip()
            self.assertEqual(version, '4.1.0~zh.1~dev.3-1')
            self.assertEqual(package.name, 'plotjuggler4_' + version + '_amd64.deb')

    def test_local_noble_package_has_a_distinct_runtime_floor(self):
        for options, libc, cxx in [
                ((), 'libc6 (>= 2.35)', 'libstdc++6'),
                (('--ubuntu-24.04',), 'libc6 (>= 2.39)', 'libstdc++6 (>= 14)')]:
            with self.subTest(options=options), tempfile.TemporaryDirectory() as tmp:
                result = self.build_fixture(tmp, 'libstdc++.so.6', options=options)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                package = next((Path(tmp) / 'out').glob('*.deb'))
                field = subprocess.check_output(['dpkg-deb', '-f', str(package), 'Depends'], text=True)
                self.assertEqual([x for x in field.strip().split(', ') if x.startswith(('libc6', 'libstdc++6'))],
                                 [libc, cxx])

    def test_unknown_dependency_remains_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.build_fixture(tmp, 'libunmapped_fixture.so.1')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('libunmapped_fixture.so.1', result.stderr)
            self.assertFalse((Path(tmp) / 'out').exists())

    def test_development_maps_unbundled_wayland(self):
        # Modern upstream intentionally adds native Wayland; test its generated
        # runtime dependency instead of applying the historical 4.1.0 exclusion.
        with tempfile.TemporaryDirectory() as tmp:
            result = self.build_fixture(tmp, 'libwayland-client.so.0')
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            package = next((Path(tmp) / 'out').glob('*.deb'))
            depends = subprocess.check_output(['dpkg-deb', '-f', str(package), 'Depends'], text=True)
            self.assertIn('libwayland-client0', [x.strip() for x in depends.split(',')])


if __name__ == '__main__':
    unittest.main()
