# SPDX-License-Identifier: MPL-2.0
"""Test the localized Linux notice gate without rebuilding an application."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'packaging/localization'))
import linux_notices as notices


class NoticeTests(unittest.TestCase):
    def test_references(self):
        self.assertEqual(notices.common_names(
            "/usr/share/common-licenses/{MPL-1.1,GPL-2,LGPL-2.1}'. /usr/share/common-licenses/GPL-2."),
            ['GPL-2', 'LGPL-2.1', 'MPL-1.1'])

    def test_cursor_pin(self):
        with tempfile.TemporaryDirectory() as folder:
            deb = Path(folder) / 'wrong.deb'
            deb.write_bytes(b'not the pinned package')
            with self.assertRaisesRegex(ValueError, 'Unexpected external XCB'):
                notices.cursor_notice(deb, deb)

    @unittest.skipUnless(shutil.which('bash') and os.name == 'posix', 'requires bash')
    def test_seal_after_overlay_before_archive(self):
        source = (ROOT / 'packaging/appimage/build_appimage.sh').read_text(encoding='utf-8')
        start = source.index('# Seal localized distribution notices')
        self.assertLess(source.index('cp -a "${EXTRA_PREFIX}/."'), start)
        stage = source[start:source.index('ARCH="${ARCH}" "./${AT}"')]
        with tempfile.TemporaryDirectory() as folder:
            env = dict(os.environ, ROOT=str(ROOT), BUILD=folder, APPDIR=folder, QT_DIR=folder)
            for extra in ('', folder):
                result = subprocess.run(['bash', '-euc', stage], env=dict(env, EXTRA_PREFIX=extra),
                                        capture_output=True, text=True)
                if extra:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn('linuxdeploy-sources.log', result.stderr)
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)


LIB = Path('/usr/lib/x86_64-linux-gnu/libz.so.1')


@unittest.skipUnless(LIB.is_file() and shutil.which('readelf') and shutil.which('dpkg-query'),
                     'requires Debian amd64 ELF tooling')
class LinuxFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.prefix = self.base / 'AppDir/usr'
        (self.prefix / notices.DOC).mkdir(parents=True)
        (self.prefix / 'lib').mkdir()
        self.final = self.prefix / 'lib' / LIB.name
        shutil.copyfile(LIB, self.final)
        self.log = self.base / 'deploy.log'
        self.log.write_text(f'Copying file {LIB} to {self.final} \n'
                            f'[qt/stdout] Copying file {self.final} to {self.final}\n', encoding='utf-8')
        self.graph = self.base / 'graph.json'
        self.graph.write_text('{"graph":{"nodes":{}}}', encoding='utf-8')
        # Stand in for the mandatory cursor SONAME with a tiny installed
        # library. Keep actual dpkg/ELF, copy log and notice processing.
        for change in (patch.object(notices, 'CURSOR', LIB.name), patch.dict(notices.TOOL, package='zlib1g')):
            change.start()
            self.addCleanup(change.stop)

    def seal(self):
        notices.seal(self.prefix, self.prefix, self.log, self.base, self.graph)

    def test_inherited_deb_prefix_and_offline_validation(self):
        self.seal()
        target = self.base / 'deb/opt/plotjuggler4'
        target.mkdir(parents=True)
        shutil.copytree(self.prefix / 'lib', target / 'lib')
        script = (ROOT / 'packaging/deb/build_deb.sh').read_text(encoding='utf-8')
        block = script[script.index('# Bundled-library copyright'):script.index('# Only these three cross')]
        subprocess.run(['bash', '-euc', block], check=True,
                       env=dict(os.environ, APPDIR=str(self.prefix.parent), PREFIX_DIR=str(target)))
        with patch.object(notices, 'command', side_effect=AssertionError):
            notices.verify(target)
        listing = target / notices.LISTING
        self.assertRegex(listing.read_text(encoding='utf-8'), r'^zlib1g:amd64 \S+\n$')
        for path in (listing, target / 'share/doc/zlib1g/copyright', target / 'lib' / LIB.name):
            original = path.read_bytes()
            path.write_bytes(original + b'\n')
            with self.assertRaises(ValueError):
                notices.verify(target)
            path.write_bytes(original)
        data = json.loads((target / notices.MANIFEST).read_text(encoding='utf-8'))
        data['libraries'][LIB.name]['architecture'] = 'i386'
        (target / notices.MANIFEST).write_text(json.dumps(data), encoding='utf-8')
        with self.assertRaises(ValueError):
            notices.verify(target)

    def test_same_build_id_different_code(self):
        info = notices.command('readelf', '-WS', self.final)
        original = LIB.read_bytes()
        for name in ('.text', '.data', '.init', '.dynsym', '.dynstr'):
            with self.subTest(section=name):
                match = re.search(r'\]\s+' + re.escape(name) + r'\s+\w+\s+\w+\s+(\w+)', info)
                offset = int(match[1], 16)
                data = bytearray(original)
                data[offset] ^= 1
                self.final.write_bytes(data)
                before = notices.fingerprint(LIB)
                after = notices.fingerprint(self.final)
                self.assertEqual(before['build_id'], after['build_id'])
                self.assertNotEqual(before['sections'][name], after['sections'][name])
                with self.assertRaisesRegex(ValueError, 'Changed ELF'):
                    self.seal()

    def test_unattributed_source_and_conflicts(self):
        original = self.log.read_text(encoding='utf-8')
        self.log.write_text('', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Unmatched'):
            self.seal()
        other = self.base / LIB.name
        shutil.copyfile(LIB, other)
        line = f'Copying file {other} to {self.final}\n'
        self.log.write_text(original + line, encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            self.seal()
        self.log.write_text(line, encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Unknown library source'):
            self.seal()


if __name__ == '__main__':
    unittest.main()
