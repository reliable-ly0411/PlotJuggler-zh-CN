# SPDX-License-Identifier: MPL-2.0
"""Bind desktop nanoarrow IPC and its vendored flatcc runtime to the source release."""
import hashlib
import json
from pathlib import Path
import re

_RELEASE = 'apache-arrow-nanoarrow-0.9.0'
_URL = f'https://github.com/apache/arrow-nanoarrow/releases/download/{_RELEASE}/{_RELEASE}.tar.gz'
_ARCHIVE = '801200a0e95e869d5c4bdeb5b535dba58551482bb782b7dc8bd599c8b6e8cacf'
# An offline FetchContent override bypasses URL_HASH. Check the extracted inputs too.
_INPUTS = 'a212e58643d99e05a7b3fabbe1fab232f7200b4b883031da65e79e53ab577bfa'
_FILES = {
    'LICENSE.txt': 'abdc436530c715318d843424f4f9b7b817f80f592678526942c2070ace3cba71',
    'NOTICE.txt': '09026abb630fd06cb418815d48535cd46cb102fe6fc307debb586fa2ac49482e',
    'thirdparty/flatcc/LICENSE': 'c8f0d9c1f92c658d87ebd854ee7447a3d3912d2c3a5c78c117787be5d5da8af3',
}


def _component(root):
    pin = root / 'pj_datastore/cmake/PjNanoarrow.cmake'
    declarations = re.findall(
        r'^\s*FetchContent_Declare\(nanoarrow\s+URL\s+(\S+)\s+URL_HASH\s+SHA256=([a-f0-9]+)\)',
        pin.read_text(encoding='utf-8'), re.MULTILINE)
    if declarations != [(_URL, _ARCHIVE)]:
        raise ValueError('Unreviewed nanoarrow source in PjNanoarrow.cmake')
    return {'component': 'nanoarrow/0.9.0', 'kind': 'static IPC with vendored flatcc',
            'license': 'Apache-2.0', 'source': {'url': _URL, 'archive_sha256': _ARCHIVE},
            'notices': 'nanoarrow'}


def _source(root, build):
    cache = (build / 'CMakeCache.txt').read_text(encoding='utf-8')
    values = {}
    for key, value in re.findall(r'^([A-Za-z0-9_]+):[A-Z_]+=(.*)$', cache, re.MULTILINE):
        if not key.startswith(('nanoarrow_', 'NANOARROW_')) and key not in (
                'CMAKE_HOME_DIRECTORY', 'CMAKE_CACHEFILE_DIR', 'FETCHCONTENT_BASE_DIR',
                'FETCHCONTENT_SOURCE_DIR_NANOARROW', 'BUILD_SHARED_LIBS'):
            continue
        if key in values:
            raise ValueError(f'Duplicate CMake cache key: {key}')
        values[key] = value
    if (values.get('nanoarrow_DIR') != 'nanoarrow_DIR-NOTFOUND'
            or values.get('NANOARROW_IPC') != 'ON' or values.get('BUILD_SHARED_LIBS', 'OFF') != 'OFF'
            or any(values.get('NANOARROW_' + k) != 'OFF' for k in
                   ('BUNDLE', 'FLATCC_ROOT_DIR', 'FLATCC_INCLUDE_DIR', 'FLATCC_LIB_DIR'))):
        raise ValueError('Expected fetched static nanoarrow with IPC and vendored flatcc')
    base = Path(values.get('FETCHCONTENT_BASE_DIR', build / '_deps'))
    override = values.get('FETCHCONTENT_SOURCE_DIR_NANOARROW')
    expected_source = Path(override) if override else base / 'nanoarrow-src'
    for key, expected in [('CMAKE_HOME_DIRECTORY', root), ('CMAKE_CACHEFILE_DIR', build),
                          ('nanoarrow_SOURCE_DIR', expected_source),
                          ('nanoarrow_BINARY_DIR', base / 'nanoarrow-build')]:
        path = Path(values.get(key, ''))
        if not path.is_absolute() or not expected.is_absolute() or path.resolve() != expected.resolve():
            raise ValueError(f'Inconsistent nanoarrow build provenance: {key}')
    source = Path(values['nanoarrow_SOURCE_DIR'])
    if not (source / 'CMakeLists.txt').is_file():
        raise ValueError(f'Missing nanoarrow build inputs: {source}')
    names = ['CMakeLists.txt']
    for directory in ('src/nanoarrow', 'thirdparty/flatcc'):
        names.extend(p.relative_to(source).as_posix() for p in (source / directory).rglob('*')
                     if p.is_file() and p.suffix in ('.c', '.h', '.hpp', '.in'))
    lines = ''.join(hashlib.sha256((source / k).read_bytes()).hexdigest() + '  ' + k + '\n'
                    for k in sorted(names))
    if hashlib.sha256(lines.encode()).hexdigest() != _INPUTS:
        raise ValueError('nanoarrow build inputs differ from the reviewed source archive')
    return source


def _original(directory, name):
    path = directory / name
    if not path.is_file() or any(p.is_symlink() or getattr(p, 'is_junction', lambda: False)()
                                 for p in (path, *path.parents)):
        raise ValueError(f'Missing or linked nanoarrow notice: {path}')
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != _FILES[name]:
        raise ValueError(f'Changed nanoarrow notice: {path}')
    return data


def collect_nanoarrow_notices(root, build, licenses):
    component = _component(root)
    source = _source(root.resolve(), build.resolve())
    for name in _FILES:
        data = _original(source, name)
        target = licenses / component['notices'] / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return component


def verify_nanoarrow_notices(root, prefix):
    """Verify offline even when both a notice and its manifest record were replaced."""
    expected = _component(root)
    licenses = prefix / 'share/licenses'
    manifest_path = licenses / 'DEPENDENCIES.json'
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise ValueError('Missing or linked nanoarrow manifest')
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    records = [c for c in manifest['components'] if c['component'].split('/')[0] == 'nanoarrow'
               or c.get('notices') == 'nanoarrow']
    if records != [expected]:
        raise ValueError('Missing, duplicate or incorrect nanoarrow provenance')
    files = [f for f in manifest['files'] if f['path'].replace('\\', '/').lower().startswith('nanoarrow/')]
    expected_files = [{'path': 'nanoarrow/' + name, 'sha256': digest} for name, digest in _FILES.items()]
    if sorted(files, key=lambda f: f['path']) != sorted(expected_files, key=lambda f: f['path']):
        raise ValueError('Missing, duplicate or incorrect nanoarrow file records')
    for name in _FILES:
        _original(licenses / 'nanoarrow', name)
