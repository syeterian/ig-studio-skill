# How to publish one scheduled post for @{{HANDLE}}

Used by one-time scheduled tasks. The task prompt gives NAME, FORMAT (post | carousel | story | reel), CAPTION, ALT TEXT, optional SLIDES, LOCATION NAME + LOCATION ID, and PLANNED TIME. The user approved the image(s), caption and slot in chat, so publish without asking again. Do not change images, order, caption, hashtags or alt text.

WORKSPACE: `{{WORKSPACE}}`
SKILL SCRIPTS: `{{SKILL_DIR}}/scripts`
IG USER ID: `{{IG_USER_ID}}` · USERNAME: `{{HANDLE}}` · COMPOSIO ACCOUNT: `{{CONNECTED_ACCOUNT_ID}}`
NEVER use these other connections: {{OTHER_ACCOUNTS}}

The moment the task fires is the right time, even if PLANNED TIME differs. Don't report it as late or early unless it is more than 2 hours after PLANNED TIME.

## Outages
If a Composio call returns "connection closed" or a connector error: run `sleep 120` and retry, up to 40 minutes, then log FAILED. Never re-publish blindly after an error on the publish call: list the newest 5 media of the account and compare captions with the first line of CAPTION; if it's there, treat it as PUBLISHED. Token / "session invalidated" errors: log FAILED with that reason (the user re-authenticates in the Composio dashboard).

## Steps
1. Read `posting-log.md`. If NAME is already PUBLISHED, stop and report "already posted".
2. Prepare media: `python "{{SKILL_DIR}}/scripts/ig_prep.py" "{{WORKSPACE}}" <NAME or each slide> --ratio {{FEED_RATIO}}` (stories `--ratio 9:16`, reels `--video`). The last line is the public URL. Retry once; if it fails again, log FAILED.
3. Load tools with ToolSearch `select:{{TOOL_PREFIX}}COMPOSIO_SEARCH_TOOLS,{{TOOL_PREFIX}}COMPOSIO_MULTI_EXECUTE_TOOL,{{TOOL_PREFIX}}COMPOSIO_PROXY_EXECUTE`.
4. Collaborators (if the profile uses them): `python "{{SKILL_DIR}}/scripts/collab_list.py" "{{WORKSPACE}}"` → JSON list on the last line (may be empty).
5. Create the container with COMPOSIO_PROXY_EXECUTE, toolkit `instagram`, POST `/{{IG_USER_ID}}/media`:
   - post: `{"image_url", "caption", "alt_text", "location_id"?, "collaborators"?}`
   - carousel: each slide `{"image_url", "is_carousel_item": true, "alt_text"}`, then parent `{"media_type": "CAROUSEL", "children": "id1,id2,…", "caption", "location_id"?, "collaborators"?}`
   - story: `{"image_url", "media_type": "STORIES"}`
   - reel: `{"media_type": "REELS", "video_url", "caption", "share_to_feed": true, "collaborators"?}`
   Fallbacks: collaborator error → only valid names → none; location error → no location; proxy down → COMPOSIO_MULTI_EXECUTE_TOOL `INSTAGRAM_POST_IG_USER_MEDIA` / `INSTAGRAM_CREATE_CAROUSEL_CONTAINER` on account `{{CONNECTED_ACCOUNT_ID}}`.
6. Publish: COMPOSIO_MULTI_EXECUTE_TOOL, account `{{CONNECTED_ACCOUNT_ID}}`, `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with ig_user_id, creation_id (the parent for carousels), max_wait_seconds 120 (reels 300).
7. Verify: `INSTAGRAM_GET_IG_MEDIA` fields `id,caption,permalink,timestamp,username,media_type`. Username must be `{{HANDLE}}`.
8. Append to `posting-log.md`: `- <UTC YYYY-MM-DDTHH:MM:SS>Z | NAME | PUBLISHED | <permalink> | location: <name or not applied> | collaborators: <sent or none>` (or `FAILED | <reason>`).
9. Final message: permalink (or failure), collaborators sent, location applied or not, and a reminder to switch on the AI label in the app if the media is AI-made.
