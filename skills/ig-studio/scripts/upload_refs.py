"""Upload every image in <workspace>/refs/ to the user's muapi storage and write refs/refs.json.

usage: python upload_refs.py <workspace> [--force]

refs.json maps a short name (file name without extension, e.g. "main", "face", "fullbody")
to {"file": ..., "url": ...}. Already-uploaded files are skipped unless --force.
Name the files meaningfully: main.jpg (reference sheet), face.jpg, fullbody.jpg, product-1.jpg…
"""
import argparse
import json

from _common import upload, workspace

EXT = {".jpg", ".jpeg", ".png", ".webp"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workspace")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    ws = workspace(a.workspace)
    refs_dir = ws / "refs"
    refs_dir.mkdir(exist_ok=True)
    index_file = refs_dir / "refs.json"
    index = json.loads(index_file.read_text(encoding="utf-8")) if index_file.exists() else {}

    for f in sorted(refs_dir.iterdir()):
        if f.suffix.lower() not in EXT:
            continue
        key = f.stem.lower().replace(" ", "-")
        if key in index and not a.force:
            print(f"skip {key} (already uploaded)")
            continue
        index[key] = {"file": f.name, "url": upload(f)}
        print(f"uploaded {key}")
        index_file.write_text(json.dumps(index, indent=2), encoding="utf-8")

    print(f"{len(index)} refs in {index_file}")


if __name__ == "__main__":
    main()
