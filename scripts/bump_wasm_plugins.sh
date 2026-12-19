#!/usr/bin/env bash
# SPDX-License-Identifier: MPL-2.0
# Move the browser build's pj-official-plugins pin (cmake/PjWasmDependencies.cmake) to <ref>: a branch,
# a tag or a full commit sha (default main). The ref is resolved to a full sha, its codeload archive is
# downloaded and checked before updating the CMake and compatibility pins. Prints "<old sha> <new sha>"
# on stdout, the two equal when the pin is already at <ref> (nothing is downloaded or written then).
# A short sha yields a different archive prefix and hash. Requires Python 3 for the JSON and tar records.
set -euo pipefail

REPO=PlotJuggler/pj-official-plugins
ref="${1:-main}"
cmake="$(cd "$(dirname "$0")/.." && pwd)/cmake/PjWasmDependencies.cmake"

die() { echo "bump_wasm_plugins: $*" >&2; exit 1; }

record="$(dirname "${cmake}")/../packaging/localization/plugin-patches/compatibility-candidates/provenance.json"
old="$(sed -nE 's/^set\(_pj_official_plugins_commit ([0-9a-f]{40})\)$/\1/p' "${cmake}")"
[[ ${old} =~ ^[0-9a-f]{40}$ ]] || die "expected exactly one ${REPO} pin in ${cmake}"

if [[ ${ref} =~ ^[0-9a-f]{40}$ ]]; then
  new="${ref}"
else
  # Only plain refnames: a glob character would make ls-remote match several refs.
  [[ ${ref} =~ ^[A-Za-z0-9_][A-Za-z0-9._/+-]*$ ]] || die "invalid ref '${ref}' (a branch, a tag or a 40-hex sha)"
  refs="$(GIT_TERMINAL_PROMPT=0 git ls-remote "https://github.com/${REPO}" \
    "refs/heads/${ref}" "refs/tags/${ref}" "refs/tags/${ref}^{}")" || die "git ls-remote ${REPO} failed"
  branch_sha="$(awk -v r="refs/heads/${ref}" '$2 == r { print $1 }' <<<"${refs}")"
  # An annotated tag's "^{}" line is the commit it points at.
  tag_sha="$(awk -v r="refs/tags/${ref}" -v p="refs/tags/${ref}^{}" \
    '$2 == r { plain = $1 } $2 == p { peeled = $1 } END { print (peeled != "" ? peeled : plain) }' <<<"${refs}")"
  if [[ -n ${branch_sha} && -n ${tag_sha} && ${branch_sha} != "${tag_sha}" ]]; then
    die "'${ref}' is both a branch (${branch_sha}) and a tag (${tag_sha}); pass the full sha"
  fi
  new="${branch_sha:-${tag_sha}}"
  [[ ${new} =~ ^[0-9a-f]{40}$ ]] || die "cannot resolve '${ref}' in ${REPO}"
fi

if [[ ${new} == "${old}" ]]; then
  echo "pin already at ${new}" >&2
  echo "${old} ${new}"
  exit 0
fi

work="$(mktemp -d)"
trap 'rm -rf "${work}"' EXIT
url="https://codeload.github.com/${REPO}/tar.gz/${new}"
curl -fsSL --retry 3 --max-time 300 -o "${work}/pin.tar.gz" "${url}" || die "download of ${url} failed"
hash="$(sha256sum "${work}/pin.tar.gz" | cut -d' ' -f1)"

sed -e "s/^set(_pj_official_plugins_commit ${old})$/set(_pj_official_plugins_commit ${new})/" \
    -e '/FetchContent_Declare(pj_official_plugins/,/)/{
  s#^\([[:space:]]*URL_HASH SHA256=\).*#\1'"${hash}"'#
}' "${cmake}" >"${work}/new.cmake"
[[ "$(diff "${cmake}" "${work}/new.cmake" | grep -c '^[<>]' || true)" -eq 4 ]] ||
  die "expected to rewrite exactly the commit and URL_HASH lines of pj_official_plugins"

python3 - "${record}" "${work}/pin.tar.gz" "${old}" "${new}" >"${work}/new.json" <<'PYTHON'
import hashlib
import json
import sys
import tarfile
from pathlib import Path

record, archive, old, new = sys.argv[1:]
data = json.loads(Path(record).read_text(encoding="utf-8"))
pin = data["wasm_adopted_upstream"]
if pin["commit"] != old or not pin["files_sha256"]:
    sys.exit("browser plugin provenance does not match the current pin")
with tarfile.open(archive, "r:gz") as tar:
    for path in pin["files_sha256"]:
        try:
            member = tar.getmember(f"pj-official-plugins-{new}/{path}")
        except KeyError:
            sys.exit(f"missing browser plugin file: {path}")
        if not member.isfile():
            sys.exit(f"expected a regular file: {path}")
        pin["files_sha256"][path] = hashlib.sha256(tar.extractfile(member).read()).hexdigest()
pin["commit"] = new
print(json.dumps(data, indent=2))
PYTHON

cat "${work}/new.json" >"${record}"
cat "${work}/new.cmake" >"${cmake}"
echo "${old} ${new}"
