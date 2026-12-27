#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Host provenance follows authoritative pins, independently of plugin history."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'packaging/localization'))
from host_versions import read_host_versions
from collect_licenses import collect
import nanoarrow_notices as nano


def nanoarrow_fixture(case, root, build, *, override=False):
    """Small offline inputs with synthetic byte hashes and the real release declaration."""
    pin = Path('pj_datastore/cmake/PjNanoarrow.cmake')
    (root / pin).parent.mkdir(parents=True)
    (root / pin).write_bytes((ROOT / pin).read_text(encoding='utf-8').replace('\n', '\r\n').encode())
    base = build / '_deps'
    source = root / '外部 nano-src' if override else base / 'nanoarrow-src'
    source.mkdir(parents=True)
    cache = [
        f'CMAKE_HOME_DIRECTORY:INTERNAL={root}', f'CMAKE_CACHEFILE_DIR:INTERNAL={build}',
        f'FETCHCONTENT_BASE_DIR:PATH={base}', f'FETCHCONTENT_SOURCE_DIR_NANOARROW:PATH={source if override else ""}',
        f'nanoarrow_SOURCE_DIR:STATIC={source}', f'nanoarrow_BINARY_DIR:STATIC={base / "nanoarrow-build"}',
        'nanoarrow_DIR:PATH=nanoarrow_DIR-NOTFOUND', 'NANOARROW_IPC:BOOL=ON', 'NANOARROW_BUNDLE:BOOL=OFF',
        'NANOARROW_FLATCC_INCLUDE_DIR:BOOL=OFF', 'NANOARROW_FLATCC_ROOT_DIR:BOOL=OFF',
        'NANOARROW_FLATCC_LIB_DIR:BOOL=OFF',
    ]
    (build / 'CMakeCache.txt').write_bytes(('\r\n'.join(cache) + '\r\n').encode())
    (source / 'CMakeLists.txt').write_bytes(b'fixture')
    line = hashlib.sha256(b'fixture').hexdigest() + '  CMakeLists.txt\n'
    inputs = patch.object(nano, '_INPUTS', hashlib.sha256(line.encode()).hexdigest())
    inputs.start()
    case.addCleanup(inputs.stop)
    hashes = {}
    for name in ('LICENSE.txt', 'NOTICE.txt', 'thirdparty/flatcc/LICENSE'):
        (source / name).parent.mkdir(exist_ok=True, parents=True)
        data = (name + '\n').encode()
        (source / name).write_bytes(data)
        hashes[name] = hashlib.sha256(data).hexdigest()
    files = patch.object(nano, '_FILES', hashes)
    files.start()
    case.addCleanup(files.stop)
    return source


class HostPackageVersionsTests(unittest.TestCase):
    def fixture(self, root):
        """Use future pins so hardcoded present-day values cannot pass."""
        (root / 'cmake').mkdir(exist_ok=True)
        (root / 'cmake/host-sdk-source.json').write_text(json.dumps({'version': '0.40.2', 'recipe_revision': 'revision'}), encoding='utf-8')
        (root / 'versions.env').write_text('PJ_APP_VERSION=4.2.0+zh.2\nPJ_QT_VERSION=6.13.2\n', encoding='utf-8')
        (root / 'conanfile.txt').write_text('[requires]\nplotjuggler_sdk/0.40.2 # host\n[options]\nfoo/*:shared=True\nfoo/*:other=False\n', encoding='utf-8')

    def test_current_and_future_host_pins(self):
        host = read_host_versions(ROOT)
        self.assertIn(f"PJ_QT_VERSION={host['qt_version']}", (ROOT / 'versions.env').read_text(encoding='utf-8'))
        self.assertIn(f"plotjuggler_sdk/{host['sdk_version']}", (ROOT / 'conanfile.txt').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root)
            self.assertEqual(read_host_versions(root), {'version': '4.2.0+zh.2', 'qt_version': '6.13.2', 'sdk_version': '0.40.2'})
            for refs in ['', 'plotjuggler_sdk/[>=0.40]', 'plotjuggler_sdk/0.40.2\nplotjuggler_sdk/0.41.0']:
                (root / 'conanfile.txt').write_text('[requires]\n' + refs, encoding='utf-8')
                with self.assertRaises(ValueError):
                    read_host_versions(root)

    def test_exact_prerelease_sdk_pins(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root)
            for version in ('1.0.0-dev.2', '1.0.0-rc.1', '1.0.0'):
                (root / 'conanfile.txt').write_text('[requires]\nplotjuggler_sdk/' + version, encoding='utf-8')
                self.assertEqual(read_host_versions(root)['sdk_version'], version)
            for version in ('1.0.0-', '1.0.0-dev..2', '1.0.0-dev.02', '01.0.0', '[>=1.0.0]', '*'):
                (root / 'conanfile.txt').write_text('[requires]\nplotjuggler_sdk/' + version, encoding='utf-8')
                with self.assertRaises(ValueError, msg=version):
                    read_host_versions(root)

    def test_license_collection_uses_selected_host_sdk_and_qt(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root)
            build, qt, licenses = root/'build', root/'qt', root/'licenses'
            for path in [build, qt/'mkspecs', qt/'sbom', licenses, root/'sdk/licenses']:
                path.mkdir(parents=True)
            graph = {'graph': {'nodes': {'1': {'ref': 'plotjuggler_sdk/0.40.2#revision',
                     'context': 'host', 'package_folder': str(root/'sdk')}}}}
            (build/'conan-graph.json').write_text(json.dumps(graph), encoding='utf-8')
            (root/'sdk/licenses/LICENSE').write_text('SDK notice', encoding='utf-8')
            (qt/'mkspecs/qconfig.pri').write_text('QT_VERSION = 6.13.2\n', encoding='utf-8')
            (qt/'sbom/qtbase.spdx.json').write_text('{"packages": []}', encoding='utf-8')
            for relative in ['3rdparty/Qt-Advanced-Docking/LICENSE', 'build/_deps/qwt_upstream-src/COPYING',
                             '3rdparty/nanocdr/include/nanocdr/nanocdr.hpp']:
                path = root/relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('notice', encoding='utf-8')
            lock = root/'packaging/localization/qt-license-lock.json'
            lock.parent.mkdir(parents=True)
            lock.write_text(json.dumps({'repository':'qt/qtbase', 'commit':'pinned',
                            'files': {'LGPL-3.0-only.txt':'hash'}}), encoding='utf-8')
            (lock.parent / 'registry-lock.json').write_text('{"extensions": []}', encoding='utf-8')
            (lock.parent / 'registry-provenance.json').write_text(
                '{"sources": [], "supplement_notices": []}', encoding='utf-8')
            nanoarrow_fixture(self, root, build)
            collect(root, build, qt, licenses, lambda url, path, digest: path.write_text('license', encoding='utf-8'))
            manifest = json.loads((licenses / 'DEPENDENCIES.json').read_bytes())
            self.assertIn('nanoarrow/0.9.0', [c['component'] for c in manifest['components']])
            for name in ('LICENSE.txt', 'NOTICE.txt', 'thirdparty/flatcc/LICENSE'):
                self.assertEqual((licenses / 'nanoarrow' / name).read_bytes(), (name + '\n').encode())
            self.assertIn('/qt/6.13/6.13.2/single/', (licenses/'Qt-6.13.2/SOURCE.txt').read_text(encoding='utf-8'))
            self.assertFalse((licenses/'Qt-6.11.1').exists())
            self.assertEqual(json.loads((licenses/'host-sdk-source.json').read_text(encoding='utf-8'))['recipe_revision'], 'revision')
            graph['graph']['nodes']['1']['ref'] = 'plotjuggler_sdk/0.40.2#wrong'
            (build/'conan-graph.json').write_text(json.dumps(graph), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Resolved host SDK recipe'):
                collect(root, build, qt, licenses, None)
            pin_path = root / 'cmake/host-sdk-source.json'
            pin = json.loads(pin_path.read_text(encoding='utf-8'))
            pin['version'] = '0.39.0'
            pin_path.write_text(json.dumps(pin), encoding='utf-8')
            graph['graph']['nodes']['1']['ref'] = 'plotjuggler_sdk/0.40.2#revision'
            (build/'conan-graph.json').write_text(json.dumps(graph), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Reviewed host SDK source'):
                collect(root, build, qt, licenses, None)
            pin['version'] = '0.40.2'
            pin_path.write_text(json.dumps(pin), encoding='utf-8')
            graph['graph']['nodes']['1']['ref'] = 'plotjuggler_sdk/0.34.1#old'
            (build/'conan-graph.json').write_text(json.dumps(graph), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Resolved host SDK'):
                collect(root, build, qt, licenses, None)
            graph['graph']['nodes']['1']['ref'] = 'plotjuggler_sdk/0.40.2#revision'
            (build/'conan-graph.json').write_text(json.dumps(graph), encoding='utf-8')
            (qt/'mkspecs/qconfig.pri').write_text('QT_VERSION = 6.11.1\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Selected Qt SDK'):
                collect(root, build, qt, licenses, None)


class NanoarrowNoticesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.build = self.root / 'build'
        self.build.mkdir()
        self.source = nanoarrow_fixture(self, self.root, self.build, override=True)
        self.licenses = self.root / 'share/licenses'

    def stage(self):
        return nano.collect_nanoarrow_notices(self.root, self.build, self.licenses)

    def test_override_rejects_system_stale_or_external_inputs(self):
        cache = self.build / 'CMakeCache.txt'
        original = cache.read_text(encoding='utf-8')
        for old, new in [('nanoarrow_DIR-NOTFOUND', 'installed'), ('NANOARROW_IPC:BOOL=ON', 'NANOARROW_IPC:BOOL=OFF'),
                         ('NANOARROW_FLATCC_ROOT_DIR:BOOL=OFF', 'NANOARROW_FLATCC_ROOT_DIR:PATH=external'),
                         ('nanoarrow_SOURCE_DIR:STATIC=', 'unused:STATIC='),
                         ('FETCHCONTENT_SOURCE_DIR_NANOARROW:PATH=', 'unused:PATH=')]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                cache.write_text(original.replace(old, new), encoding='utf-8')
                self.stage()
        cache.write_text(original, encoding='utf-8')
        (self.source / 'CMakeLists.txt').write_bytes(b'unreviewed')
        with self.assertRaisesRegex(ValueError, 'inputs'):
            self.stage()

    def test_changed_archive_pin_and_bad_source_notices_fail(self):
        pin = self.root / 'pj_datastore/cmake/PjNanoarrow.cmake'
        original = pin.read_bytes()
        for value in (b'801200a0', b'apache-arrow-nanoarrow-0.9.0'):
            self.assertIn(value, original)
            pin.write_bytes(original.replace(value, b'changed'))
            with self.assertRaisesRegex(ValueError, 'PjNanoarrow'):
                self.stage()
        pin.write_bytes(original)
        notice = self.source / 'NOTICE.txt'
        notice.write_bytes(b'NOTICE.txt\r\n')
        with self.assertRaisesRegex(ValueError, 'Changed'):
            self.stage()
        notice.unlink()
        with self.assertRaisesRegex(ValueError, 'Missing'):
            self.stage()

    def test_offline_package_requires_originals_and_unique_manifest_records(self):
        component = self.stage()
        records = [{'path': 'nanoarrow/' + name, 'sha256': digest} for name, digest in nano._FILES.items()]

        def check(components, files):
            data = json.dumps(dict(components=components, files=files), indent=2)
            (self.licenses / 'DEPENDENCIES.json').write_bytes(data.replace('\n', '\r\n').encode())
            nano.verify_nanoarrow_notices(ROOT, self.root)

        check([component], records)
        for components in ([], [component, component], [dict(component, source={})]):
            with self.assertRaises(ValueError):
                check(components, records)
        for rows in (records[1:], records + records[:1], records + [dict(records[0], path='NanoArrow/LICENSE.txt')]):
            with self.assertRaises(ValueError):
                check([component], rows)
        for row in records:
            path = self.licenses / row['path']
            data = path.read_bytes()
            path.unlink()
            with self.assertRaises(ValueError):
                check([component], records)
            path.write_bytes(b'changed')
            with self.assertRaises(ValueError):
                check([component], records)
            with self.assertRaises(ValueError):
                check([component], [dict(f, sha256=hashlib.sha256(b'changed').hexdigest())
                                    if f == row else f for f in records])
            path.write_bytes(data)


if __name__ == '__main__':
    unittest.main()
