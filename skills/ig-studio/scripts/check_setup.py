"""Check the local pieces IG Studio needs. Prints no secrets.

usage: python check_setup.py
"""
import importlib
import shutil
import subprocess
import sys

ok = True


def line(good, label, fix=""):
    global ok
    ok &= good
    print(f"[{'OK' if good else '--'}] {label}" + ("" if good else f"   → {fix}"))


line(sys.version_info >= (3, 10), f"Python {sys.version.split()[0]}", "install Python 3.10+")
for mod, pkg in (("PIL", "pillow"), ("httpx", "httpx"), ("muapi", "muapi-cli")):
    try:
        importlib.import_module(mod)
        line(True, f"python package {pkg}")
    except ImportError:
        line(False, f"python package {pkg}", f"pip install {pkg}")

try:
    from muapi.config import get_api_key
    has_key = bool(get_api_key())
except Exception:
    has_key = False
line(has_key, "muapi API key configured (keyring or MUAPI_API_KEY)", "run: muapi auth configure")

if has_key and shutil.which("muapi"):
    r = subprocess.run(["muapi", "account", "balance"], capture_output=True, text=True,
                       env={**__import__("os").environ, "NO_COLOR": "1"})
    line(r.returncode == 0, "muapi account reachable", "check the key / internet")
    summary = " ".join((r.stdout or r.stderr).split())[:120]
    if r.returncode == 0 and summary:
        print("     " + summary)

line(bool(shutil.which("ffmpeg")), "ffmpeg on PATH (local reels, video re-encode)",
     "Windows: winget install Gyan.FFmpeg · macOS: brew install ffmpeg")
try:
    import zoneinfo
    zoneinfo.ZoneInfo("Europe/London")
    line(True, "time zone data")
except Exception:
    line(False, "time zone data", "pip install tzdata")

print()
print("Composio and Instagram are checked inside Claude (01-setup.md steps 5–6).")
print("All local checks passed." if ok else "Fix the items marked -- and run again.")
