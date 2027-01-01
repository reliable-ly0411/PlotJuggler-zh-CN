#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Bind localized Linux libraries to linuxdeploy inputs and verify notices offline."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import tarfile

DOC = Path('share/doc/plotjuggler4')
MANIFEST = DOC / 'LINUX-LIBRARIES.json'
LISTING = DOC / 'DISTRIBUTION-PACKAGES.txt'
COMMON = DOC / 'common-licenses'
CURSOR = 'libxcb-cursor.so.0'
# Ubuntu Noble amd64, SHA-256 from the signed archive index.
TOOL = dict(package='libxcb-cursor0', architecture='amd64', version='0.1.4-1build1',
            deb_sha256='137cf52479b5a9d8c5926d70d311af04be41941a32ee777340d704cc458c06d8',
            source_sha256='10fc489c85d5a208843437d4a9b8867b9599b29a1b0a8e864afa79dca141aceb',
            copyright_sha256='8ee3b982784137d7e651d37c8c0978983984b0fe93ce2760013b0abbf6652bed')


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def command(*args):
    return subprocess.check_output(args, text=True, env=dict(os.environ, LC_ALL='C')).strip()


def digest(path):
    with path.open('rb') as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
        return h.hexdigest()


def libraries(prefix):
    result = {}
    for path in (prefix / 'lib').iterdir():
        if path.is_dir() and not path.is_symlink():
            continue
        require(path.is_file() and not path.is_symlink(), f'Unexpected library entry: {path}')
        with path.open('rb') as stream:
            if stream.read(4) == b'\x7fELF':
                result[path.name] = path
            else:
                require('.so' not in path.name, f'Invalid library: {path}')
    require(CURSOR in result, 'Qt XCB cursor library missing')
    return result


def copies(log, deployed):
    """Ignore re-scans of the deployed file. Never guess by SONAME."""
    lib = (deployed / 'lib').resolve()
    sources = {}
    for line in log.read_text(encoding='utf-8').splitlines():
        _, marker, dest = line.strip().partition('Copying file ')
        if not marker:
            continue
        origin, marker, target = dest.rpartition(' to ')
        if not marker or Path(target).parent != lib:
            continue
        name = Path(target).name
        path = Path(origin)
        if path.resolve() == lib / name:
            continue
        require(path.is_absolute() and path.name == name and path.is_file(), line)
        require(sources.setdefault(name, path).resolve() == path.resolve(), f'Conflicting sources: {name}')
    return sources


def fingerprint(path, *, deployed=False):
    """Compare all ELF64 SHF_ALLOC sections across strip and patchelf."""
    raw = path.read_bytes()
    require(raw[:6] == b'\x7fELF\x02\x01' and struct.unpack_from('<HH', raw, 16) == (3, 62), path)
    table = struct.unpack_from('<Q', raw, 40)[0]
    width, count, names = struct.unpack_from('<HHH', raw, 58)
    require(width == 64 and table + width * count <= len(raw), path)
    headers = list(struct.iter_unpack('<IIQQQQIIQQ', raw[table:table + width * count]))

    def contents(header):
        start, length = header[4:6]
        require(start + length <= len(raw), path)
        return raw[start:start + length]

    strings = contents(headers[names])
    labels = [strings[h[0]:strings.index(0, h[0])].decode() for h in headers]
    alloc = {name: h for name, h in zip(labels, headers) if h[2] & 2}
    require(len(alloc) == sum(bool(h[2] & 2) for h in headers), f'Duplicate allocated section: {path}')
    sections = {}
    for name, header in alloc.items():
        kind, flags = header[1:3]
        if name in ('.dynamic', '.dynsym', '.dynstr'):
            continue
        # SHT_NOBITS occupies memory but has no file payload.
        sha = None if kind == 8 else hashlib.sha256(contents(header)).hexdigest()
        sections[name] = dict(type=kind, flags=flags, size=header[5], sha256=sha)
    require('.text' in sections or '.rodata' in sections, path)

    # Normalize only table relocation, section renumbering and the local
    # loader path. Keep all symbol bytes except st_shndx, including st_name.
    for name, kind in (('.dynamic', 6), ('.dynsym', 11), ('.dynstr', 3)):
        require(alloc[name][1] == kind, name)
    dynstr = contents(alloc['.dynstr'])
    sym = bytearray(contents(alloc['.dynsym']))
    order = {name: i for i, name in enumerate(sorted(alloc), 1)}
    for at in range(6, len(sym), 24):
        index = struct.unpack_from('<H', sym, at)[0]
        if 0 < index < 0xff00:
            struct.pack_into('<H', sym, at, order[labels[index]])
    reloc = {5: alloc['.dynstr'][3], 6: alloc['.dynsym'][3], 10: len(dynstr)}
    if '.gnu.hash' in alloc:
        reloc[0x6ffffef5] = alloc['.gnu.hash'][3]
    dynamic = bytearray()
    soname = runpath = None
    entries = list(struct.iter_unpack('<QQ', contents(alloc['.dynamic'])))
    for index, (tag, value) in enumerate(entries):
        if tag == 0:  # DT_NULL terminates the table; remaining slots are padding.
            require(not deployed or not any(t or v for t, v in entries[index:]), path)
            break
        if tag in reloc:
            require(value == reloc[tag], f'Bad table reference: {path}')
            del reloc[tag]
            value = 0
        if tag in (15, 29):  # DT_RPATH or DT_RUNPATH
            require(runpath is None and dynstr[value:dynstr.index(0, value)] == b'$ORIGIN', path)
            runpath = tag
            continue
        if tag == 14:
            soname = dynstr[value:dynstr.index(0, value)].decode()
        dynamic.extend(struct.pack('<QQ', tag, value))
    else:
        raise ValueError(f'Unterminated dynamic table: {path}')
    require(not reloc and soname and (not deployed or runpath == 29), f'Changed ELF SONAME or RUNPATH: {path}')
    if runpath:
        dynstr = dynstr.removesuffix(b'$ORIGIN\0')
    for name, data in (('.dynamic', dynamic), ('.dynsym', sym), ('.dynstr', dynstr)):
        size = alloc[name][5] - (16 if runpath else 0) if name == '.dynamic' else len(data)
        sections[name] = dict(type=alloc[name][1], flags=alloc[name][2], size=size,
                              sha256=hashlib.sha256(data).hexdigest(), normalized=True)
    note = alloc.get('.note.gnu.build-id')
    build_id = contents(note)[16:16 + struct.unpack_from('<I', contents(note), 4)[0]].hex() if note else None
    return dict(soname=soname, sections=sections, build_id=build_id)


def cursor_notice(deb, source):
    require(digest(deb) == TOOL['deb_sha256'], 'Unexpected external XCB cursor package')
    for field in ('package', 'architecture', 'version'):
        require(command('dpkg-deb', '-f', deb, field.title()) == TOOL[field], field)
    archive = subprocess.check_output(['dpkg-deb', '--fsys-tarfile', deb])
    with tarfile.open(fileobj=io.BytesIO(archive)) as tf:
        lib = tf.extractfile('./usr/lib/x86_64-linux-gnu/libxcb-cursor.so.0.0.0').read()
        notice = tf.extractfile('./usr/share/doc/libxcb-cursor0/copyright').read()
    require(lib == source.read_bytes() and digest(source) == TOOL['source_sha256'], 'External XCB source mismatch')
    require(hashlib.sha256(notice).hexdigest() == TOOL['copyright_sha256'], 'XCB notice mismatch')
    return notice


def system_package(source):
    # Merged-/usr installations may register either spelling of the same file.
    require(source.parent == Path('/usr/lib/x86_64-linux-gnu'), f'Unknown library source: {source}')
    for path in (source, Path('/') / source.relative_to('/usr')):
        if path.resolve() != source:
            continue
        result = subprocess.run(['dpkg-query', '-S', path], text=True, capture_output=True)
        if result.returncode == 0:
            owner, sep, actual = result.stdout.strip().partition(': ')
            require(sep and actual == str(path) and re.fullmatch(r'[\w.+-]+(:amd64)?', owner), result.stdout)
            break
    else:
        raise ValueError(f'No dpkg owner: {source}')
    pkg, arch, version, status = command('dpkg-query', '-W',
        '-f=${Package} ${Architecture} ${Version} ${db:Status-Status}', owner).split()
    require(arch == 'amd64' and status == 'installed', owner)
    copyright_file = Path('/usr/share/doc') / pkg / 'copyright'
    # Use dpkg's installed-file checksums for local consistency only. The
    # independent public inventory records source and final SHA-256 digests.
    sums = command('dpkg-query', '--control-show', owner, 'md5sums').splitlines()
    registered = {line[34:]: line[:32] for line in sums}
    for original in (path, copyright_file):
        md5 = hashlib.md5(original.read_bytes(), usedforsecurity=False).hexdigest()
        require(registered.get(str(original).lstrip('/')) == md5, f'Changed dpkg file: {original}')
    return dict(package=pkg, architecture=arch, version=version), copyright_file.read_bytes()


def common_names(text):
    matches = re.findall(r'/usr/share/common-licenses/(\{[^}]+\}|[A-Za-z0-9.-]+)', text)
    names = {entry.rstrip('.') for group in matches for entry in group.strip('{}').split(',')}
    require(all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.-]*', n) for n in names), 'Invalid license reference')
    return sorted(names)


def listing(rows):
    return ''.join(sorted({f"{r['package']}:{r['architecture']} {r['version']}\n"
                           for r in rows.values() if 'package' in r}))


def dependency(prefix, name):
    if name.startswith(('libQt6', 'libicu')):
        version = json.loads((prefix / 'share/plotjuggler4/release.json').read_text(encoding='utf-8'))['qt_version']
        return 'qt', 'Qt-' + version
    if name.startswith('libpython'):
        return 'conan', 'cpython'
    if name.startswith(('libavcodec.', 'libavutil.', 'libswscale.')):
        return 'conan', 'ffmpeg'
    return 'distribution', None


def check_notices(prefix, family, component):
    licenses = prefix / 'share/licenses'
    data = json.loads((licenses / 'DEPENDENCIES.json').read_text(encoding='utf-8'))
    if family == 'conan':
        entry, = [x for x in data['components'] if x.get('reference') == component]
        folder = entry['notices']
        require(folder == 'conan/' + entry['component'].replace('/', '_'), component)
    else:
        folder = component
    files = {i['path']: i['sha256'] for i in data['files'] if i['path'].startswith(folder + '/')}
    require(files and (family != 'qt' or folder + '/THIRD-PARTY-NOTICES.txt' in files), folder)
    for name, sha in files.items():
        require('..' not in Path(name).parts and digest(licenses / name) == sha, name)


def seal(prefix, deployed, log, qt, graph, cursor_deb=None):
    sources = copies(log, deployed)
    libs = libraries(prefix)
    require(set(sources) == set(libs), f'Unmatched Linux libraries: {set(sources) ^ set(libs)}')
    nodes = json.loads(graph.read_text(encoding='utf-8'))['graph']['nodes'].values()
    rows, texts = {}, {}
    for name, final in sorted(libs.items()):
        src = sources[name].resolve(strict=True)
        family, component = dependency(prefix, name)
        code = fingerprint(src)
        row = dict(family=family, source_sha256=digest(src), sha256=digest(final), **code)
        transformed = row['source_sha256'] != row['sha256']
        require(code['soname'] == name and code == fingerprint(final, deployed=transformed),
                f'Changed ELF sections: {name}')
        if family == 'qt':
            require(src == (qt / 'lib' / name).resolve(), f'Wrong Qt source: {name}')
            row.update(component=component)
        elif family == 'conan':
            node, = [n for n in nodes if n.get('context') == 'host' and n.get('name') == component
                     and n.get('package_folder') and (Path(n['package_folder']) / 'lib' / name).resolve() == src]
            row.update(component=node['ref'])
        else:
            if name == CURSOR and cursor_deb:
                notice = cursor_notice(cursor_deb, src)
                row.update(family='tool', **TOOL)
            else:
                package, notice = system_package(src)
                row.update(package)
            pkg = row['package']
            require(notice and texts.setdefault(pkg, notice) == notice, pkg)
            row.update(copyright_sha256=hashlib.sha256(notice).hexdigest(),
                       common=common_names(notice.decode('utf-8')))
        rows[name] = row

    for pkg, notice in texts.items():
        dest = prefix / 'share/doc' / pkg / 'copyright'
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            require(not dest.is_symlink() and dest.read_bytes() == notice, str(dest))
        else:
            dest.write_bytes(notice)
    common = {}
    (prefix / COMMON).mkdir(parents=True, exist_ok=True)
    for name in sorted({n for r in rows.values() for n in r.get('common', [])}):
        original = Path('/usr/share/common-licenses') / name
        (prefix / COMMON / name).write_bytes(original.read_bytes())
        common[name] = digest(original)
    (prefix / LISTING).write_text(listing(rows), encoding='utf-8')
    (prefix / MANIFEST).write_text(json.dumps(dict(schema=1, libraries=rows, common=common),
                                               sort_keys=True, indent=2) + '\n', encoding='utf-8')
    verify(prefix)


def verify(prefix):
    """No host package database or original build folders required."""
    data = json.loads((prefix / MANIFEST).read_text(encoding='utf-8'))
    rows = data['libraries']
    libs = libraries(prefix)
    require(data['schema'] == 1 and rows.keys() == libs.keys(), 'Linux library inventory differs')
    packages, common, components = {}, set(), set()
    for name, final in libs.items():
        row = rows[name]
        actual = fingerprint(final, deployed=row['source_sha256'] != row['sha256'])
        require(actual['soname'] == name and all(row[k] == v for k, v in actual.items()), name)
        require(row['sha256'] == digest(final) and re.fullmatch('[a-f0-9]{64}', row['source_sha256']), name)
        expected, component = dependency(prefix, name)
        if row['family'] == 'tool':
            require(name == CURSOR and all(row[k] == v for k, v in TOOL.items()), name)
        else:
            require(row['family'] == expected, name)
        if expected != 'distribution':
            if name.startswith('libicu'):
                version = name.rsplit('.', 1)[1]
                require(f'ICU {version} (shipped with Qt)' in (prefix / DOC / 'THIRD_PARTY_NOTICES.txt').read_text(encoding='utf-8'), name)
            ref = row['component']
            require((ref == component if expected == 'qt' else ref.startswith(component + '/'))
                    and 'package' not in row, name)
            if (expected, ref) not in components:
                check_notices(prefix, expected, ref)
                components.add((expected, ref))
            continue
        pkg = row['package']
        if name == CURSOR and row['source_sha256'] == TOOL['source_sha256']:
            require(all(row[k] == TOOL[k] for k in ('version', 'copyright_sha256')), name)
        require(re.fullmatch(r'[a-z0-9][a-z0-9+.-]+', pkg) and row['architecture'] == 'amd64'
                and re.fullmatch(r'[0-9][A-Za-z0-9.+:~-]*', row['version']), name)
        require(name != CURSOR or pkg == TOOL['package'], name)
        require(packages.setdefault(pkg, row['version']) == row['version'], pkg)
        doc = prefix / 'share/doc' / pkg / 'copyright'
        require(not doc.is_symlink() and doc.stat().st_size and digest(doc) == row['copyright_sha256'], pkg)
        require(row['common'] == common_names(doc.read_text(encoding='utf-8')), pkg)
        common.update(row['common'])
    require({p.parent.name for p in (prefix / 'share/doc').glob('*/copyright')} == set(packages),
            'Distribution notices differ from library owners')
    require((prefix / LISTING).read_text(encoding='utf-8') == listing(rows), 'Distribution versions differ')
    require(set(data['common']) == common == {p.name for p in (prefix / COMMON).iterdir()}, 'License set differs')
    for name in common:
        path = prefix / COMMON / name
        require(not path.is_symlink() and path.stat().st_size and digest(path) == data['common'][name], name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('prefix', 'log', 'qt', 'graph'):
        parser.add_argument('--' + arg, type=Path, required=True)
    args = parser.parse_args()
    cursor = os.environ.get('PJ_XCB_CURSOR_DEB')
    seal(args.prefix, args.prefix, args.log, args.qt, args.graph, Path(cursor) if cursor else None)
