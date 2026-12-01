"""Render a 9:16 reel locally (free) from approved images and/or short clips:
Ken Burns motion, crossfades, a hook in the first seconds, small beat captions, silent AAC track.

usage: python render_reel.py <spec.json> [<out.mp4>]

spec.json:
{
  "hook": "pov: your monday reset\\nin oslo",      # big pill text, first hook_seconds
  "hook_seconds": 2.6,
  "size": [1080, 1920], "fps": 30, "crossfade": 0.25,
  "font": "",                                      # optional .ttf path
  "shots": [
    {"src": "posts/spa/spa.jpg", "seconds": 1.6, "caption": "steam first", "motion": "in"},
    {"src": "clips/fjord.mp4",   "seconds": 2.4, "caption": "",            "motion": "video"}
  ]
}
motion: in | out | up | down | left | right | video. Paths are relative to the spec file.
Needs ffmpeg on PATH and Pillow. Add music in the Instagram app (API can't attach library music).
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_CANDIDATES = [
    "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(path, size):
    for p in ([path] if path else []) + FONT_CANDIDATES:
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


def cover(im, W, H, scale=1.0):
    r = max(W / im.width, H / im.height) * scale
    return im.convert("RGB").resize((math.ceil(im.width * r), math.ceil(im.height * r)), Image.LANCZOS)


def shot_frames(src, secs, motion, W, H, fps):
    n = max(1, int(round(secs * fps)))
    if motion == "video":
        tmp = tempfile.mkdtemp()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf",
                        f"fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                        "-frames:v", str(n), os.path.join(tmp, "f%04d.png")], check=True)
        files = sorted(os.listdir(tmp))
        out = [Image.open(os.path.join(tmp, f)).convert("RGB") for f in files][:n]
        shutil.rmtree(tmp, ignore_errors=True)
        while len(out) < n:
            out.append(out[-1])
        return out
    big = cover(Image.open(src), W, H, 1.14)
    bw, bh = big.size
    out = []
    for i in range(n):
        t = i / max(n - 1, 1)
        t = t * t * (3 - 2 * t)
        z = {"in": 1.0 + 0.10 * t, "out": 1.10 - 0.10 * t}.get(motion, 1.06)
        cw = W / z  # crop size in pixels of the 1.14x cover, so pans have room
        ch = cw * H / W
        dx, dy = (bw - cw) / 2, (bh - ch) / 2
        cx, cy = dx, dy
        if motion == "up":
            cy = dy * (1.3 - 0.6 * t)
        if motion == "down":
            cy = dy * (0.7 + 0.6 * t)
        if motion == "left":
            cx = dx * (1.3 - 0.6 * t)
        if motion == "right":
            cx = dx * (0.7 + 0.6 * t)
        cx = min(max(cx, 0), bw - cw)
        cy = min(max(cy, 0), bh - ch)
        out.append(big.resize((W, H), Image.BILINEAR, box=(cx, cy, cx + cw, cy + ch)))
    return out


def text_layer(text, size, y, W, H, fontpath, pill):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = font(fontpath, size)
    d = ImageDraw.Draw(layer)
    lh = int(size * (1.55 if pill else 1.22))
    for k, line in enumerate(text.split("\n")):
        tw = d.textlength(line, font=f)
        x, yy = (W - tw) / 2, y + k * lh
        if pill:
            ph = int(size * 1.42)
            d.rounded_rectangle((x - 30, yy - 6, x + tw + 30, yy - 6 + ph), radius=ph // 2, fill=(255, 255, 255, 238))
            d.text((x, yy), line, font=f, fill=(15, 15, 15, 255))
        else:
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((x, yy + 3), line, font=f, fill=(0, 0, 0, 170))
            layer = Image.alpha_composite(layer, sh.filter(ImageFilter.GaussianBlur(6)))
            d = ImageDraw.Draw(layer)
            d.text((x, yy), line, font=f, fill=(255, 255, 255, 255))
    return layer


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    spec_path = Path(sys.argv[1]).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    base = spec_path.parent
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else spec_path.with_suffix(".mp4")
    W, H = spec.get("size", [1080, 1920])
    fps = spec.get("fps", 30)
    nx = int(spec.get("crossfade", 0.25) * fps)
    fontpath = spec.get("font", "")
    if not shutil.which("ffmpeg"):
        sys.exit("ERROR: ffmpeg not found on PATH")

    shots = spec["shots"]
    clips = [shot_frames(base / s["src"], s["seconds"], s.get("motion", "in"), W, H, fps) for s in shots]
    caps = [text_layer(s["caption"], 54, int(H * 0.80), W, H, fontpath, False) if s.get("caption") else None for s in shots]
    hook = text_layer(spec["hook"], 62, int(H * 0.13), W, H, fontpath, True) if spec.get("hook") else None
    hook_until = int(spec.get("hook_seconds", 2.6) * fps)

    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-f", "lavfi",
                           "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264",
                           "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(out)],
                          stdin=subprocess.PIPE)
    gi = 0

    def emit(fr, cap):
        nonlocal gi
        im = fr.convert("RGBA")
        if hook is not None and gi < hook_until:
            im = Image.alpha_composite(im, hook)
        elif cap is not None:
            im = Image.alpha_composite(im, cap)
        ff.stdin.write(im.convert("RGB").tobytes())
        gi += 1

    prev_k = 0
    for ci, frames in enumerate(clips):
        nxt = clips[ci + 1] if ci + 1 < len(clips) else None
        k = min(nx, len(frames) - 1, len(nxt) - 1) if nxt else 0
        body = frames[:len(frames) - k] if nxt else frames
        for fi in range(prev_k, len(body)):
            emit(body[fi], caps[ci])
        prev_k = k
        for j in range(k):
            a = (j + 1) / (k + 1)
            emit(Image.blend(frames[len(frames) - k + j], nxt[j], a), caps[ci + 1] if a > 0.5 else caps[ci])
    ff.stdin.close()
    ff.wait()
    print(f"OK {out} {gi / fps:.1f}s")


if __name__ == "__main__":
    main()
