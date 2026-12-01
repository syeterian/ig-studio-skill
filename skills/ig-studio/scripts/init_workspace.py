"""Create (or refresh) a workspace for one Instagram account.

usage: python init_workspace.py <handle> [--root ~/ig-studio]

Creates <root>/<handle>/ with folders and starter files from the templates. Never overwrites
existing profile.md / studio.json / logs. Re-run after editing studio.json to regenerate
POSTING-STEPS.md (the file scheduled tasks follow) with the current ids.
"""
import argparse
import json
import shutil
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
T = SKILL / "templates"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("--root", default="~/ig-studio")
    a = ap.parse_args()
    handle = a.handle.lstrip("@").strip()
    ws = Path(a.root).expanduser() / handle
    for d in ("refs", "posts", "captions", "reels", "stories", "playbooks", "growth"):
        (ws / d).mkdir(parents=True, exist_ok=True)

    def seed(name, src=None, text=None):
        f = ws / name
        if f.exists():
            return
        if src:
            shutil.copy(T / src, f)
        else:
            f.write_text(text, encoding="utf-8")
        print(f"created {f}")

    seed("profile.md", "profile.template.md")
    if not (ws / "studio.json").exists():
        cfg = json.loads((T / "studio.template.json").read_text(encoding="utf-8"))
        cfg["handle"] = handle
        (ws / "studio.json").write_text(json.dumps(cfg, indent=2), encoding="utf-8")
        print(f"created {ws / 'studio.json'}")
    seed("playbooks/STYLE-MIX.md", "STYLE-MIX.template.md")
    seed("LEARNINGS.md", text=f"# Learnings for @{handle}\n\nOne dated line per rule or fix.\n")
    seed("posting-log.md", text="# Posting log\n\n")
    seed("POSTING-SCHEDULE.md", text=(
        f"# Posting schedule @{handle}\n\n"
        "| Date / time | Name | Format | Look | Status | Task |\n|---|---|---|---|---|---|\n"))

    cfg = json.loads((ws / "studio.json").read_text(encoding="utf-8"))
    comp = cfg.get("composio", {})
    steps = (T / "POSTING-STEPS.template.md").read_text(encoding="utf-8")
    for k, v in {
        "{{HANDLE}}": handle,
        "{{WORKSPACE}}": ws.as_posix(),
        "{{SKILL_DIR}}": SKILL.as_posix(),
        "{{IG_USER_ID}}": str(cfg.get("ig_user_id", "")),
        "{{CONNECTED_ACCOUNT_ID}}": comp.get("connected_account_id", ""),
        "{{TOOL_PREFIX}}": comp.get("tool_prefix", ""),
        "{{OTHER_ACCOUNTS}}": ", ".join(comp.get("other_instagram_accounts_never_use", [])) or "(none)",
        "{{FEED_RATIO}}": cfg.get("feed_ratio", "4:5"),
    }.items():
        steps = steps.replace(k, v)
    (ws / "POSTING-STEPS.md").write_text(steps, encoding="utf-8")
    missing = [k for k in ("ig_user_id",) if str(cfg.get(k, "")).startswith("FILL")]
    missing += [k for k in ("connected_account_id", "tool_prefix") if str(comp.get(k, "")).startswith("FILL")]
    print(f"wrote {ws / 'POSTING-STEPS.md'}")
    if missing:
        print("still to fill in studio.json (then re-run): " + ", ".join(missing))
    print(f"workspace ready: {ws}")


if __name__ == "__main__":
    main()
