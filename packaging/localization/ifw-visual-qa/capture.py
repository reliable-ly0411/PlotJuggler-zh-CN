"""Collect exact original installer windows on a disposable runner."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import verify_package as capture

ORIGINALS = {
    ".exe": (147776129, "6cc1ad69e205dde291c8414eee1db358c3902b7ad532aab1f6c30a7f906da65e"),
    ".zip": (162552263, "c522abccc9d8f937ecac98ee0837936959580bebd56cd5fa3709ca713bed99e9"),
}
EVIDENCE = Path("ifw-receipts").resolve()


def verify_originals():
    files = {}
    for ext, expected in ORIGINALS.items():
        paths = list(Path("originals").glob(f"*{ext}"))
        if len(paths) != 1:
            raise ValueError(f"Expected one original {ext}")
        asset = paths[0].resolve()
        with asset.open("rb") as source:
            actual = (asset.stat().st_size, hashlib.file_digest(source, "sha256").hexdigest())
        if actual != expected:
            raise ValueError(f"Original {ext} size or digest differs")
        files[ext] = asset
    return files


def wizard_window(windows, pid):
    # Accept a dialog-style wizard instead of requiring an app main-window style.
    matches = [w["window_id"] for w in windows if w["pid"] == pid and not w["owner"]
               and w["visible"] and w["enabled"] and w["style"] & 0xC00000 == 0xC00000
               and not w["style"] & 0x40000000 and not w["extended_style"] & 0x80]
    if len(matches) != 1:
        raise ValueError(f"Expected one original IFW wizard, found {len(matches)}")
    return matches[0]


def inspect(exe, mode, marker, root, extra=()):
    log, screenshot = EVIDENCE / f"{mode}.log", root / f"{mode}-desktop.png"
    cache = root / ("cache-" + mode)
    cache.mkdir()
    env = capture.acceptance_environment(dict(os.environ, TMP=str(root), TEMP=str(root)))
    args = [str(exe), "--verbose", "--cache-path", str(cache), "--lang", "zh_CN", "--script",
            str(HERE / (mode + ".qs")), *extra]
    with log.open("wb") as out, subprocess.Popen(args, cwd=root, stdout=out, stderr=subprocess.STDOUT, env=env) as proc:
        try:
            deadline = time.monotonic() + 75
            while marker.encode("ascii") not in log.read_bytes():
                if time.monotonic() > deadline or proc.poll() is not None:
                    raise RuntimeError(f"{mode} did not reach its expected real wizard page "
                                       f"(process exit: {proc.poll()!r}, log bytes: {log.stat().st_size})")
                time.sleep(0.5)
            shot = capture.capture_windows_gui(proc, exe, screenshot)
            f, d = shot["frame"], shot["desktop"]
            with Image.open(screenshot) as screen:
                screen.crop((f[0]-d[0], f[1]-d[1], f[2]-d[0], f[3]-d[1])).save(EVIDENCE / f"{mode}.png")
            (EVIDENCE / f"{mode}.json").write_text(json.dumps(shot, indent=2))
        finally:
            if proc.poll() is None:
                proc.terminate()
                proc.wait(timeout=15)
            screenshot.unlink(missing_ok=True)


if __name__ == "__main__":
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("RUNNER_OS") != "Windows":
        raise RuntimeError("Use only the disposable Windows GitHub-hosted runner")
    EVIDENCE.mkdir()
    exe = verify_originals()[".exe"]
    capture.windows_capture_main_window = wizard_window
    with tempfile.TemporaryDirectory(prefix="ifw-original-", dir=os.environ["RUNNER_TEMP"], ignore_cleanup_errors=True) as tmp:
        root = Path(tmp)
        fresh, installed = root / "empty-target", root / "installed"
        fresh.mkdir()
        inspect(exe, "fresh", "PJ_QA_READY:fresh:zh_CN", root,
                (f"TargetDir={fresh.as_posix()}", f"QAExpectedTarget={fresh.as_posix()}"))
        if any(fresh.iterdir()):
            raise RuntimeError("Fresh wizard wrote to its target without advancing")
        with (EVIDENCE / "install.log").open("wb") as log:
            subprocess.run([str(exe), "install", "--root", str(installed), "--accept-licenses",
                            "--default-answer", "--confirm-command"], cwd=root, stdout=log,
                           stderr=subprocess.STDOUT, timeout=240, check=True)
        if not (installed / "components.xml").is_file():
            raise RuntimeError("No installed IFW components")
        inspect(installed / "maintenancetool.exe", "maintenance", "PJ_QA_READY:maintenance:offline", root)
    verify_originals()
