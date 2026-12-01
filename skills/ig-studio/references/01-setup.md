# 01 · Setup (first run)

Goal: the user's own muapi account generates, the user's own Composio account publishes to the user's own Instagram, and a workspace exists. Walk through it step by step, verifying each piece before moving on. Never ask the user to paste API keys into the chat: they type keys into their own terminal or dashboard.

## Checklist

| # | Piece | Required? | Verified by |
|---|---|---|---|
| 1 | Instagram is a **Professional** account (Business or Creator) | yes | Instagram app → Settings → Account type |
| 2 | Python 3.10+, `pip install muapi-cli pillow httpx` | yes | `python scripts/check_setup.py` |
| 3 | muapi account, credits, API key saved locally | yes | `muapi account balance` |
| 4 | muapi MCP server in Claude Code | optional (nice for quick one-offs) | ToolSearch "muapi" finds tools |
| 5 | Composio account + MCP in Claude Code | yes | ToolSearch "COMPOSIO_SEARCH_TOOLS" finds it |
| 6 | Instagram connected inside Composio | yes | proxy `GET /me?fields=id,username` returns their handle |
| 7 | ffmpeg (for local reels, re-encoding videos) | recommended | `ffmpeg -version` |
| 8 | FewChat (comment/DM automation) | optional | `09-fewchat.md` |
| 9 | TikTok drafts | optional | `10-tiktok.md` |

Run `python scripts/check_setup.py` first; it reports 2, 3 and 7 and prints what is missing.

## 1 · Instagram account type
Publishing through the API only works for Business or Creator accounts. Personal accounts: Instagram app → Settings → Account type and tools → Switch to professional account (free, reversible). A Facebook Page is NOT required for Composio's Instagram login.

## 2–3 · muapi (image and video generation)
1. Sign up at https://muapi.ai and add credits (Dashboard → Billing). $10 goes a long way on images; video is where money goes (see `03-models.md`).
2. Create an API key: Dashboard → Access keys (or run `muapi open access-keys`).
3. In the user's own terminal (not in chat):
   ```
   pip install muapi-cli pillow httpx
   muapi auth configure
   ```
   It stores the key in the OS keyring. Alternative: set the env var `MUAPI_API_KEY`.
4. Verify: `muapi account balance`.

## 4 · muapi MCP (optional)
In the user's terminal (the key goes in their own shell, never in chat):
```
claude mcp add --transport http muapi https://api.muapi.ai/mcp --header "Authorization: Bearer YOUR_MUAPI_KEY"
```
Or the local server: `claude mcp add muapi -- muapi mcp serve`. Restart Claude Code. The skill's scripts work without the MCP; the MCP only adds handy tools (`muapi_image_generate`, `muapi_upload_file`, `muapi_account_balance`).

## 5 · Composio (Instagram publishing)
1. Sign up at https://composio.dev (free tier is enough to post).
2. Add Composio's MCP server to Claude, either way:
   - **claude.ai connector** (works in Claude Code too when logged in with the same Claude account): claude.ai → Settings → Connectors → add Composio, follow its login.
   - **Claude Code only**: in the Composio dashboard open the MCP / "Connect to Claude Code" page, copy the command or URL it gives, and run it in the terminal (`claude mcp add --transport http composio <URL from dashboard>`).
3. Restart Claude Code. Verify with ToolSearch query `COMPOSIO_SEARCH_TOOLS`. Note the full tool prefix (e.g. `mcp__<id>__COMPOSIO_…`); it differs per user. Save it in `studio.json` → `composio.tool_prefix` so scheduled tasks can load the tools by exact name.

## 6 · Connect Instagram inside Composio
1. Call `COMPOSIO_MANAGE_CONNECTIONS` for toolkit `instagram`. Give the user the auth link; they log in to Instagram and approve.
2. Find the account: `COMPOSIO_PROXY_EXECUTE` toolkit `instagram`, method GET, endpoint `/me`, query `fields=id,username,account_type,followers_count`.
3. Confirm the username with the user. Save `ig_user_id`, `username` and the Composio connected-account id in `studio.json`.
4. If the user has several Instagram connections in Composio, write down which id is which, and pick the right one explicitly on every call. Posting to the wrong account is the worst failure this skill can have.

## Workspace
Create `~/ig-studio/<handle>/`:
```
profile.md          # brand bible (02-onboarding.md)
studio.json         # ids and preferences (templates/studio.template.json)
LEARNINGS.md        # technical rules learned over time
POSTING-SCHEDULE.md # the calendar (07-scheduling.md)
posting-log.md      # one line per publish attempt
refs/               # reference images + refs.json (muapi URLs)
posts/<name>/       # prompt.txt, run.json, final <name>.jpg
captions/<name>.md
reels/  stories/
```
Copy `templates/POSTING-STEPS.template.md` to `<workspace>/POSTING-STEPS.md` and fill in the placeholders (ig_user_id, connection id, tool prefix, workspace path). Scheduled tasks point at that file.

## Test post (recommended)
Offer a test before going live: create a media container (don't publish) with a sample image and confirm Instagram accepts it. Publishing the first real post still needs the user's yes.

## Common setup problems
- "session has been invalidated" / token errors while Composio shows "active": re-authenticate the SAME connection in the Composio dashboard (keeps the connection id that scheduled tasks use).
- Composio "connection closed" / connector errors: usually a short outage. Retry every 2 minutes, up to 40 minutes.
- muapi 401: key missing in this shell; rerun `muapi auth configure` or set `MUAPI_API_KEY`.
