"""Generate (or edit) one image with muapi from <workspace>/posts/<name>/prompt.txt.

usage:
  python muapi_gen.py <workspace> <name> --model seedream-5.0-edit [--refs main face fullbody]
                      [--ref-url https://...] [--ratio 4:5] [--extra key=value ...]

--refs     names from <workspace>/refs/refs.json (created by upload_refs.py)
--ref-url  extra reference URLs (e.g. an earlier result for an edit pass)
--extra    any additional model inputs (check them with: muapi run <model> -h)

Writes posts/<name>/run.json and posts/<name>/<name>.jpg (+ <name>-2.jpg … if several),
and prints the output URL(s). Costs money on the user's muapi account.
"""
import argparse
import json
import sys
import urllib.request
from pathlib import Path

from _common import all_urls, muapi_client, workspace

RATIO_MAP = {"4:5": "4:5", "3:4": "3:4", "1:1": "1:1", "9:16": "9:16", "16:9": "16:9", "2:3": "2:3"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace")
    ap.add_argument("name")
    ap.add_argument("--model", required=True, help="muapi REST endpoint, e.g. seedream-5.0-edit")
    ap.add_argument("--refs", nargs="*", default=[])
    ap.add_argument("--ref-url", nargs="*", default=[])
    ap.add_argument("--ratio", default=None)
    ap.add_argument("--extra", nargs="*", default=[])
    a = ap.parse_args()

    ws = workspace(a.workspace)
    folder = ws / "posts" / a.name
    prompt_file = folder / "prompt.txt"
    if not prompt_file.exists():
        sys.exit(f"ERROR: write the prompt first: {prompt_file}")
    prompt = prompt_file.read_text(encoding="utf-8").strip()

    images = []
    if a.refs:
        refs = json.loads((ws / "refs" / "refs.json").read_text(encoding="utf-8"))
        for r in a.refs:
            if r not in refs:
                sys.exit(f"ERROR: ref '{r}' not in refs.json ({', '.join(refs)})")
            images.append(refs[r]["url"] if isinstance(refs[r], dict) else refs[r])
    images += a.ref_url

    ratio = a.ratio or json.loads((ws / "studio.json").read_text(encoding="utf-8")).get("feed_ratio", "4:5")
    payload = {"prompt": prompt, "aspect_ratio": RATIO_MAP.get(ratio, ratio)}
    if images:
        payload["images_list"] = images
    for kv in a.extra:
        k, _, v = kv.partition("=")
        try:
            payload[k] = json.loads(v)
        except ValueError:
            payload[k] = v

    client = muapi_client()
    print(f"generating {a.name} with {a.model} ({len(images)} refs, {payload['aspect_ratio']})…", flush=True)
    try:
        result = client.generate(a.model, payload)
    except Exception as e:  # MuapiError carries the server message
        (folder / "run.json").write_text(json.dumps({"model": a.model, "payload": payload, "error": str(e)}, indent=2), encoding="utf-8")
        sys.exit(f"FAILED: {e}")

    (folder / "run.json").write_text(json.dumps({"model": a.model, "payload": payload, "result": result}, indent=2), encoding="utf-8")
    urls = [u for u in all_urls(result.get("outputs", result)) if u not in images]
    if not urls:
        sys.exit(f"FAILED: no output URL in result: {json.dumps(result)[:400]}")

    from PIL import Image
    for i, u in enumerate(urls, 1):
        raw = folder / f"_dl{i}"
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=180) as r:
            raw.write_bytes(r.read())
        out = folder / (f"{a.name}.jpg" if i == 1 else f"{a.name}-{i}.jpg")
        im = Image.open(raw).convert("RGB")
        im.save(out, quality=95)
        raw.unlink()
        print(f"OK {out} {im.size} {u}")


if __name__ == "__main__":
    main()
