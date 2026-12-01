# Getting started (about 30 minutes)

## 1 · Before you start
- [ ] Instagram app → Settings → Account type and tools → **Switch to professional account** (Business or Creator). Free and reversible.
- [ ] [Claude Code](https://claude.com/claude-code) installed and logged in.
- [ ] Python 3.10+ (`python --version`), git, and ffmpeg (Windows: `winget install Gyan.FFmpeg`, macOS: `brew install ffmpeg`).

## 2 · Install the skill
Run `install.ps1` (Windows) or `install.sh` (macOS/Linux) from this folder. Restart Claude Code afterwards.

## 3 · muapi (makes the images and videos)
1. Sign up at https://muapi.ai and add some credits ($10 is plenty to start).
2. Create an API key (Dashboard → Access keys).
3. In your terminal: `muapi auth configure` and paste the key there (stored in your system keychain).
4. Check: `muapi account balance`.

## 4 · Composio (posts to your Instagram)
1. Sign up at https://composio.dev.
2. Add Composio to Claude, either:
   - claude.ai → Settings → Connectors → add **Composio** (also shows up in Claude Code), or
   - in the Composio dashboard, open the MCP / Claude Code page and run the command it gives you in your terminal.
3. Restart Claude Code.

## 5 · Let Claude finish
Open Claude Code and say **"set up ig studio"**. It will:
1. run `check_setup.py` and fix what's missing,
2. give you a link to connect Instagram inside Composio,
3. confirm your account and create your workspace in `~/ig-studio/<handle>/`,
4. interview you about your account (business or personal, goals, audience, the accounts whose look you love, your voice, products or reference photos, posting times, budget),
5. write your brand profile and propose your first 9 post ideas.

## 6 · First post
Say e.g. "make the first post from the plan". You'll see the image and caption, then decide: post now, schedule, or change something.

## Tips
- Scheduled posts run on your computer: keep it awake with the Claude app open at posting times (or ask about cloud scheduling).
- Turn on Instagram's **AI info** label in the app for AI-made images (the API can't).
- Say "remember: …" to add a rule to your profile (e.g. "never use orange", "always tag our location").
- Video costs much more than images. The skill asks first, and can make reels from your photos for free.
- Optional: "set up comment-to-DM" for FewChat (about 45 minutes, mostly Meta's developer site).
