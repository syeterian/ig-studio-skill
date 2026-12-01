# 06 · Publishing through Composio

All calls use the user's own Composio connection. `IG` below = `studio.json` → `ig_user_id`. Load tools with ToolSearch (`COMPOSIO_SEARCH_TOOLS`, `COMPOSIO_MULTI_EXECUTE_TOOL`, `COMPOSIO_PROXY_EXECUTE`); for scheduled runs use the exact names with the prefix stored in `studio.json`.

Two ways to call Instagram:
- **Composio tools** via `COMPOSIO_MULTI_EXECUTE_TOOL`: `INSTAGRAM_POST_IG_USER_MEDIA` (create container), `INSTAGRAM_CREATE_CAROUSEL_CONTAINER`, `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`, `INSTAGRAM_GET_IG_MEDIA`. Tool slugs can change; confirm with `COMPOSIO_SEARCH_TOOLS` if one is rejected.
- **Graph API proxy** via `COMPOSIO_PROXY_EXECUTE` (toolkit `instagram`): needed for fields the tools lack, such as `collaborators` and `user_tags`. A non-2xx answer in the response is Instagram's error message, not a tool failure: read it.

## Before every publish
1. User approved this exact image + caption (or a scheduled task carries the approval).
2. `posting-log.md` has no PUBLISHED line for this name, and no scheduled task for it is running right now or just ran. If the slot is overdue and a task exists, let the task do it (or disable the task first, then post by hand). This prevents double posts.
3. Correct account: username from `studio.json`.

## Image hosting
Instagram fetches media from a public URL. `python scripts/ig_prep.py <workspace> <name> [--ratio 4:5|3:4|1:1|9:16]` resizes to 1080 wide without cropping (it refuses if the image is not the ratio asked) and uploads to the user's muapi storage, printing the URL on the last line (fallback host: uguu.se, ~3 h expiry, so publish soon).

## Single image
1. Container: `COMPOSIO_PROXY_EXECUTE` POST `/{IG}/media`, body `{"image_url", "caption", "alt_text", "location_id" (optional, string), "collaborators" (optional, list of up to 5 usernames)}` → `data.id`.
   - Collaborator error → resend with only the valid ones, then without. Location error → resend without (location is optional).
   - Proxy unavailable → `INSTAGRAM_POST_IG_USER_MEDIA` with `ig_user_id`, `image_url`, `caption`, `alt_text`, `location_id` (no collaborators).
2. Publish: `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with `ig_user_id`, `creation_id`, `max_wait_seconds` 120.
3. Verify: `INSTAGRAM_GET_IG_MEDIA` fields `id,caption,permalink,timestamp,username` → username matches, caption matches.
4. Log: `- <UTC ISO>Z | <name> | PUBLISHED | <permalink> | location: <name or not applied> | collaborators: <sent or none>`.

## Carousel (2–10 slides)
1. Each slide: POST `/{IG}/media` `{"image_url", "is_carousel_item": true, "alt_text"}` → child ids in order. All slides same ratio.
2. Parent: POST `/{IG}/media` `{"media_type": "CAROUSEL", "children": "<id1>,<id2>,…", "caption", "location_id", "collaborators"}`.
3. Publish the PARENT id; verify `media_type` = CAROUSEL_ALBUM. On HTTP 500 wait 60 s and retry once; a child in ERROR gets redone.

## Story
POST `/{IG}/media` `{"image_url" (1080×1920), "media_type": "STORIES", "user_tags": [{"username": …}]}` (optional tags, they show visibly) → publish → verify `media_product_type` STORY. No captions, links or music via the API; stickers and music are app-only.

## Reel
1. Re-encode: `ffmpeg -i in.mp4 -c:v libx264 -b:v 8M -pix_fmt yuv420p -vf scale=1080:1920 -c:a aac -shortest out.mp4` (add a silent track with `-f lavfi -i anullsrc` if there is no audio).
2. Upload for a public URL: `python scripts/ig_prep.py <workspace> <file.mp4> --video` (muapi upload).
3. Container: `{"media_type": "REELS", "video_url", "caption", "share_to_feed": true, "thumb_offset": <ms>, "collaborators"}` → publish with `max_wait_seconds` 300.
4. Instagram library music can't be added to API posts afterwards. If the user wants trending audio, hand them the file to post from the app instead.

## Location ids
Ask the user, or (if they're logged in to Instagram in Chrome) run in that tab: `fetch("/api/v1/fbsearch/places/?query=<place>", {headers: {"x-ig-app-id": "936619743392459"}})` and use `facebook_places_id`. Return only names + ids. Store them in a table in `POSTING-SCHEDULE.md`.

## Outages and errors
- "connection closed" / connector error: wait 2 min (`sleep 120`) and retry, up to 40 min, then log FAILED.
- Never re-publish blindly after an error on the publish call: list the newest 5 media first and compare captions. If it's live, log it as PUBLISHED.
- "session invalidated" / token errors: the user must re-authenticate the same Composio connection in the dashboard. Log FAILED with that reason.
- The API can't delete posts. Deleting is done in the app.

## Insights
GET `/{IG}/media?fields=id,caption,media_type,timestamp,permalink&limit=50`, then GET `/<media id>/insights?metric=reach,views,saved,shares,total_interactions` (reels also `ig_reels_avg_watch_time`). See `08-growth.md`.
