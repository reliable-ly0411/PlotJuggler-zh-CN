# SPDX-License-Identifier: MPL-2.0
"""Conan notices must survive a second configure from a nested source directory."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which('cmake') and shutil.which('ninja'), 'needs CMake and Ninja')
class ConanNoticesTest(unittest.TestCase):
    def test_relative_toolchain_on_reconfigure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build = root / 'build'
            build.mkdir()
            (root / 'pj_app').mkdir()
            # Match Windows here. Linux's full lock check would reject an empty
            # lookup, while a Windows build can silently keep just the hidden list.
            (root / 'CMakeLists.txt').write_text('''cmake_minimum_required(VERSION 3.22)
project(Notices NONE)
include("${PJ_NOTICES}")
set(CMAKE_SYSTEM_NAME "Windows")
set(_PJ_CONAN_HIDDEN_NOTICES dav1d)
add_subdirectory(pj_app)
''', encoding='utf-8')
            (root / 'pj_app/CMakeLists.txt').write_text('''file(WRITE "${CMAKE_BINARY_DIR}/text" "")
_pj_conan_notices("${CMAKE_BINARY_DIR}/text")
''', encoding='utf-8')
            texts = root / 'cmake/notices/conan'
            texts.mkdir(parents=True)
            for name in ('dav1d', 'luau'):
                (texts / (name + '.txt')).write_text(name + ' attribution\n', encoding='utf-8')
            toolchain = build / 'conan_toolchain.cmake'
            toolchain.touch()
            data = build / 'Luau-release-x86_64-data.cmake'
            data.write_text(f'set(luau_PACKAGE_FOLDER_RELEASE "{root.as_posix()}/luau")\n', encoding='utf-8')
            cmd = ['cmake', '-S', '.', '-B', 'build', '-G', 'Ninja',
                   '-DPJ_NOTICES:FILEPATH=' + (ROOT / 'cmake/PjNotices.cmake').as_posix()]

            def configure(value):
                return subprocess.run(cmd + ['-DCMAKE_TOOLCHAIN_FILE=' + value], cwd=root,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=40)

            relative = 'build/conan_toolchain.cmake'
            for spelling in (relative, relative, toolchain.name, toolchain.as_posix()):
                with self.subTest(toolchain=spelling):
                    result = configure(spelling)
                    self.assertEqual(result.returncode, 0, result.stdout)
                    text = (build / 'text').read_text(encoding='utf-8')
                    self.assertIn('dav1d attribution', text)
                    self.assertIn('luau attribution', text)

            # A relative path can exist in both roots. CMake searches the
            # binary directory before the source directory.
            nested = build / 'build'
            nested.mkdir()
            other = nested / toolchain.name
            other.touch()
            (texts / 'nested.txt').write_text('binary tree attribution\n', encoding='utf-8')
            (nested / 'Nested-data.cmake').write_text(
                f'set(nested_PACKAGE_FOLDER_RELEASE "{root.as_posix()}/nested")\n', encoding='utf-8')
            result = configure(relative)
            self.assertEqual(result.returncode, 0, result.stdout)
            body = (build / 'text').read_text(encoding='utf-8')
            self.assertIn('binary tree attribution', body)
            self.assertNotIn('luau attribution', body)

            result = configure('missing/conan_toolchain.cmake')
            self.assertNotEqual(result.returncode, 0)
            self.assertRegex(result.stdout, b'Conan toolchain not found|Could not find toolchain file')
            other.unlink()
            data.unlink()
            result = configure(relative)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b'no Conan package data', result.stdout)


if __name__ == '__main__':
    unittest.main()
