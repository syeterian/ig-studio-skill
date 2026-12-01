"""Prepare an image (or video) for Instagram and print a public URL on the last line.

usage:
  python ig_prep.py <workspace> <name>  [--ratio 4:5|3:4|1:1|9:16]   # posts/<name>/<name>.jpg
  python ig_prep.py <workspace> <path/to/file.jpg> --ratio 9:16       # any image (stories)
  python ig_prep.py <workspace> <path/to/reel.mp4> --video            # upload a video as is
  add --host uguu to use the free fallback host (expires after ~3 h)

Images are resized to 1080 px wide WITHOUT cropping. If the image isn't the requested
ratio the script stops, so nothing gets trimmed by accident.
"""
import argparse
import sys
from pathlib import Path

from _common import studio, upload, upload_uguu, workspace

SIZES = {"4:5": (1080, 1350), "3:4": (1080, 1440), "1:1": (1080, 1080), "9:16": (1080, 1920)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace")
    ap.add_argument("item")
    ap.add_argument("--ratio", default=None)
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--host", default=None, choices=["muapi", "uguu"])
    a = ap.parse_args()

    ws = workspace(a.workspace)
    cfg = studio(ws)
    host = a.host or cfg.get("upload_host", "muapi")

    src = Path(a.item)
    if not src.is_absolute():
        cand = [ws / "posts" / a.item / f"{a.item}.jpg", ws / a.item, Path.cwd() / a.item]
        src = next((c for c in cand if c.exists()), cand[0])
    if not src.exists():
        sys.exit(f"ERROR: not found: {src}")

    if a.video or src.suffix.lower() in (".mp4", ".mov"):
        out = src
    else:
        from PIL import Image
        ratio = a.ratio or cfg.get("feed_ratio", "4:5")
        if ratio not in SIZES:
            sys.exit(f"ERROR: ratio must be one of {', '.join(SIZES)}")
        W, H = SIZES[ratio]
        im = Image.open(src).convert("RGB")
        w, h = im.size
        if abs(w / h - W / H) > 0.012:
            sys.exit(f"ERROR: {src.name} is {w}x{h} ({w/h:.3f}), not {ratio} ({W/H:.3f}). "
                     "Regenerate at the right ratio or ask the user before cropping.")
        out = src.with_name(f"{src.stem}-ig-{ratio.replace(':', 'x')}.jpg")
        im.resize((W, H), Image.LANCZOS).save(out, quality=93, subsampling=0)
        print(f"prepared {out.name} {W}x{H}")

    try:
        url = upload(out) if host == "muapi" else upload_uguu(out)
    except SystemExit:
        raise
    except Exception as e:
        print(f"muapi upload failed ({e}); falling back to uguu.se", file=sys.stderr)
        url = upload_uguu(out)
    print(url)


if __name__ == "__main__":
    main()
