# 10 · TikTok cross-posting (optional)

Composio has no managed TikTok app, so the user brings their own:
1. developers.tiktok.com → create an app (Individual is fine) with **Login Kit** and **Content Posting API**. Redirect URI: `https://backend.composio.dev/api/v1/auth-apps/add`. Scopes: user.info.basic, video.upload, video.publish (plus profile/stats/video.list for insights).
2. Terms and Privacy URLs (any page the user controls, e.g. their landing site).
3. In Composio connect TikTok with the user's own client key and secret (they paste them into Composio's form themselves).

Until TikTok audits the app, direct posts only go to private accounts (`unaudited_client_can_only_post_to_private_accounts`). The reliable route is **drafts**:
1. Render a 9:16 MP4 (photo slideshow with blurred fill, or the reel) with `scripts/render_reel.py`.
2. Upload it to a public URL (`scripts/ig_prep.py … --video`), download it into Composio's workbench, and call `TIKTOK_UPLOAD_VIDEO` with `publish=false`, `is_aigc=true` for AI content.
3. The draft lands in the TikTok app inbox without caption; the user adds caption, max 5 hashtags and a sound, then posts. Write the caption to `tiktok/CAPTIONS-TO-POST.md` for them.

Getting the audit (for direct posting) needs a demo video of the full flow and a verified domain; only worth it for high volume.
