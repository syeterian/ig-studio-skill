# IG Studio · an Instagram content studio skill for Claude Code

Plan, create and publish Instagram content from Claude Code, in **your** style, for **your** account. Works for a business, a creator, a personal page or an AI persona.

- **Learns your brand**: a short interview turns your goals, look, voice, products or reference photos into a brand profile it follows every time.
- **Creates**: on-brand photos and reels with [muapi](https://muapi.ai) (Seedream, Nano Banana, Ideogram, Seedance, Kling, Veo, Wan…) and tells you which model fits the job and what it costs.
- **Checks its own work**: hands, faces, products and coverage are zoom-checked before you see anything.
- **Writes**: captions, CTAs, hashtags, alt text, in your voice.
- **Publishes and schedules**: feed posts, carousels, stories and reels to your own Instagram through [Composio](https://composio.dev), with collaborators, location tags, double-post protection and outage retries.
- **Grows**: insights baseline and a trial-reel test loop.
- **Optional**: comment-to-DM automation with [FewChat](https://github.com/jasonc00person/fewchat), TikTok drafts.

Everything runs on your own accounts: your muapi credits, your Composio connection, your Instagram.

## Install

You need [Claude Code](https://claude.com/claude-code), Python 3.10+, git, and ideally ffmpeg.

**Windows (PowerShell)**
```powershell
git clone https://github.com/syeterian/ig-studio-skill.git
cd ig-studio-skill
./install.ps1
```

**macOS / Linux**
```bash
git clone https://github.com/syeterian/ig-studio-skill.git
cd ig-studio-skill
./install.sh
```

The installer copies the skill to `~/.claude/skills/ig-studio` and installs the Python packages (`muapi-cli`, `pillow`, `httpx`, `tzdata`). Then open Claude Code anywhere and say:

> **set up ig studio**

Claude walks you through the rest. Full guide: [GETTING-STARTED.md](GETTING-STARTED.md).

## What you'll connect (your own accounts)

| Service | What for | Cost |
|---|---|---|
| Instagram **Business or Creator** account | Publishing via the API | free (switch in the app) |
| [muapi.ai](https://muapi.ai) | Image + video generation, file hosting | pay as you go (images ≈ $0.02–0.10, videos ≈ $0.30–2+) |
| [composio.dev](https://composio.dev) | Connects Claude to your Instagram | free tier is enough |
| FewChat + Cloudflare + Meta app *(optional)* | Comment-to-DM automation | free |

You type API keys into your own terminal or the providers' dashboards. Never paste them into chat.

## Everyday use

| Say | Happens |
|---|---|
| "onboard me" | brand interview → `profile.md` |
| "plan my next week" | content calendar with looks, formats, costs |
| "make a post: Sunday brunch at our café, golden film look" | brief → model pick → image → QA → caption |
| "post it" / "schedule it for Friday 7pm" | publishes or creates a scheduled task |
| "make a carousel of the launch day" | multi-slide post |
| "turn this week's posts into a reel" | free local reel with hook text |
| "which model should I use for product shots with text?" | model advice with cost |
| "how did last week do?" | insights and next steps |
| "set up comment-to-DM" | FewChat guide |

Your data lives in `~/ig-studio/<your handle>/` (profile, references, posts, captions, schedule, logs).

## Repo layout
```
skills/ig-studio/
  SKILL.md            router Claude reads first
  references/         setup, onboarding, models, prompting, planning, publishing, scheduling, growth, FewChat, TikTok, safety
  templates/          profile, studio.json, caption, style playbook, style mix, posting steps
  scripts/            muapi_gen, ig_prep, upload_refs, collab_list, render_reel, init_workspace, check_setup
```

## Rules it keeps
No nudity or explicit content, no real people's likeness without consent, AI-label reminders on AI media, nothing posted, scheduled, DMed or paid without your OK. See [skills/ig-studio/references/safety.md](skills/ig-studio/references/safety.md).

## License
MIT. FewChat is a separate MIT project by Jason Cooperson.
