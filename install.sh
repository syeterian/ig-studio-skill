#!/usr/bin/env bash
# Installs the IG Studio skill into ~/.claude/skills/ig-studio and its Python packages.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
dst="$HOME/.claude/skills/ig-studio"
mkdir -p "$HOME/.claude/skills"
rm -rf "$dst"
cp -R "$here/skills/ig-studio" "$dst"
echo "Skill installed to $dst"
PY=$(command -v python3 || command -v python)
"$PY" -m pip install --upgrade muapi-cli pillow httpx tzdata
"$PY" "$dst/scripts/check_setup.py" || true
echo
echo "Next: restart Claude Code and say 'set up ig studio'."
