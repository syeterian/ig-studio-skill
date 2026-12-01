"""Shared helpers for IG Studio scripts. Uses the user's own muapi key (keyring via
`muapi auth configure`, or the MUAPI_API_KEY env var). Never prints the key."""
import json
import sys
from pathlib import Path


def workspace(path: str) -> Path:
    ws = Path(path).expanduser().resolve()
    if not ws.is_dir():
        sys.exit(f"ERROR: workspace not found: {ws}")
    return ws


def studio(ws: Path) -> dict:
    f = ws / "studio.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def muapi_client():
    try:
        from muapi import client  # pip install muapi-cli
    except ImportError:
        sys.exit("ERROR: muapi-cli missing. Run: pip install muapi-cli")
    return client


def first_url(obj):
    """Find the first http(s) URL in a muapi response (keys differ per endpoint)."""
    if isinstance(obj, str):
        return obj if obj.startswith("http") else None
    if isinstance(obj, dict):
        for k in ("url", "file_url", "output", "outputs", "data", "result", "images"):
            if k in obj:
                u = first_url(obj[k])
                if u:
                    return u
        for v in obj.values():
            u = first_url(v)
            if u:
                return u
    if isinstance(obj, list):
        for v in obj:
            u = first_url(v)
            if u:
                return u
    return None


def all_urls(obj, out=None):
    out = [] if out is None else out
    if isinstance(obj, str) and obj.startswith("http"):
        out.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            all_urls(v, out)
    elif isinstance(obj, list):
        for v in obj:
            all_urls(v, out)
    return out


def upload(path: Path) -> str:
    """Upload a local file to the user's muapi storage and return its public URL."""
    client = muapi_client()
    resp = client.upload_file(str(path))
    url = first_url(resp)
    if not url:
        sys.exit(f"ERROR: upload returned no URL: {json.dumps(resp)[:300]}")
    return url


def upload_uguu(path: Path) -> str:
    """Fallback public host (files expire after about 3 hours)."""
    import urllib.request
    import uuid

    boundary = uuid.uuid4().hex
    mime = "video/mp4" if path.suffix.lower() == ".mp4" else "image/jpeg"
    body = (
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"files[]\"; "
        f"filename=\"{path.name}\"\r\nContent-Type: {mime}\r\n\r\n"
    ).encode() + path.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        "https://uguu.se/upload", data=body, method="POST",
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}", "User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.loads(r.read())
    if not data.get("success"):
        sys.exit(f"ERROR: uguu upload failed: {data}")
    return data["files"][0]["url"]
