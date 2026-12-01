# Installs the IG Studio skill into ~/.claude/skills/ig-studio and its Python packages.
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skills\ig-studio"
$dst = Join-Path $HOME ".claude\skills\ig-studio"
New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
Copy-Item -Recurse $src $dst
Write-Host "Skill installed to $dst"
python -m pip install --upgrade muapi-cli pillow httpx tzdata
python (Join-Path $dst "scripts\check_setup.py")
Write-Host ""
Write-Host "Next: restart Claude Code and say 'set up ig studio'."
