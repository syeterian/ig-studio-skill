"""Print the collaborator list (JSON) for the post being published now.

usage: python collab_list.py <workspace>

Reads studio.json → collaborators:
  "pool":         ["a", "b", "c", ...]   accounts to invite (Instagram allows max 5 per post)
  "per_post":     5                       how many per post (0 = none)
  "daily_limits": {"b": 2}                max posts per local day for an account
  "substitutes":  {"b": "d"}              who replaces it once the limit is hit
The window over the pool moves 2 places per PUBLISHED line in posting-log.md, so
consecutive posts get different mixes. Prints [] when collaborators are not used.
"""
import json
import re
import sys
from datetime import datetime, timezone

from _common import studio, workspace


def local(dt_utc, tzname):
    try:
        from zoneinfo import ZoneInfo
        return dt_utc.astimezone(ZoneInfo(tzname))
    except Exception:  # Windows without tzdata: pip install tzdata
        return dt_utc


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ws = workspace(sys.argv[1])
    cfg = studio(ws)
    c = cfg.get("collaborators", {})
    pool, per_post = c.get("pool", []), min(int(c.get("per_post", 0)), 5)
    if not pool or per_post <= 0:
        print("[]")
        return
    tz = cfg.get("timezone", "UTC")
    today = local(datetime.now(timezone.utc), tz).date()
    log = ws / "posting-log.md"
    published, used_today = 0, {}
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            m = re.match(r"- (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})Z? \|", line)
            if not m or "PUBLISHED" not in line or "(STORY)" in line:
                continue
            published += 1
            when = local(datetime.fromisoformat(m.group(1)).replace(tzinfo=timezone.utc), tz).date()
            if when == today:
                for name in pool + list(c.get("substitutes", {}).values()):
                    if re.search(rf"\b{re.escape(name)}\b", line):
                        used_today[name] = used_today.get(name, 0) + 1
    n = min(per_post, len(pool))
    start = (published * 2) % len(pool)
    picks = [pool[(start + i) % len(pool)] for i in range(n)]
    for name, limit in c.get("daily_limits", {}).items():
        if name in picks and used_today.get(name, 0) >= int(limit):
            sub = c.get("substitutes", {}).get(name)
            if sub and sub not in picks:
                picks[picks.index(name)] = sub
            else:
                picks.remove(name)
    print(f"# post #{published + 1}, {today} ({tz})")
    print(json.dumps(picks))


if __name__ == "__main__":
    main()
