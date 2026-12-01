# 09 · FewChat: comment-to-DM and DM automation (optional)

[FewChat](https://github.com/jasonc00person/fewchat) (MIT, by Jason Cooperson) is a self-hosted ManyChat alternative that runs free on the user's own Cloudflare account through Instagram's official API: comment a keyword → instant DM with a link, story-reply and DM-keyword automations, follow gates, inbox, metrics. IG Studio pairs with it through the **CTA keyword** in every caption (e.g. "comment CHAT").

## Install
Needs: Instagram professional account, a Facebook account (to register a Meta app), Cloudflare account (free), Node.js 22+, git. About 45 minutes, mostly clicking in Meta's developer site.
```
git clone https://github.com/jasonc00person/fewchat.git ~/fewchat
cd ~/fewchat
claude
```
Then say "set this up". FewChat ships its own Claude instructions (`CLAUDE.md`, `SETUP.md`) and continues where it left off if interrupted. Follow its rules (never print `.env`, don't hand-run wrangler). Without Claude: `npm run setup`.

## Meta's "Unified login" (all new apps)
Meta apps created since late October 2026 only offer **API setup with Unified login** ("API setup with Instagram login is not available for newer apps" is expected). FewChat supports this out of the box (December 2026 versions):
1. Meta dashboard → Customize the "Manage messaging & content on Instagram" use case → API setup with Unified login → Create new configuration → Create from template. Note the **Configuration ID**.
2. The Instagram account must be in a Business portfolio and linked to a Facebook Page; share both the account and the Page at login (otherwise DMs arrive late and hit a small rate budget).
3. `npm run setup -- --app-id=<App ID> --config-id=<Configuration ID>`. The App secret goes into `.env` by the user, never through chat.
4. A brand-new Facebook account may be told "too new" when creating a portfolio: wait an hour and retry.
Update later with `npm run update`.

## Automations that worked well
1. **Comment keyword → follow gate → link** (every post): keyword `CHAT` → private reply DM in the account's voice → button → follow check (not following: "follow first, then tap I followed") → link to the landing page / offer → optional nudge after 4 h if they didn't open it.
2. **Story reply** (any story) → short warm reply → same follow gate → link.
3. **DM keyword** `CHAT` → same follow gate → link.
Keep the copy in the brand voice from `profile.md`. Every caption then gets a fresh CTA line with the keyword (`05-content-planning.md`).

## Operations
- `npm run check` shows what works. Turn on phone alerts (free ntfy app, long random topic → `ALERT_TOPIC` in `.env`).
- Test from a second Instagram account (comment the keyword on a real post, DM the keyword, reply to a story).
- If Meta restricts the app ("API access blocked", subcode 5258005), check the app's Alert inbox and business.facebook.com/accountquality; missed comments are picked up when access returns.
- AI replies are optional and off by default; if switched on they must not claim to be a human.
