# 08 · Growth: insights and the trial-reel loop

## Baseline (do once, then monthly)
1. Pull the last 50 media and their insights (see `06-publishing.md` → Insights).
2. Compute medians by format (image, carousel, reel) for reach, saves, shares.
3. Rank topics/concepts by reach and saves. Write `growth/BASELINE-<date>.md`: followers, medians, top 5 and bottom 5 posts with why (hook, look, topic, time).
4. Feed the winners back into `05-content-planning.md` (more of the top topics, fewer of the bottom).

## Trial-reel loop (6 steps)
1. Pick 3 topics from the top of the baseline.
2. For each, build one reel from existing approved images (`scripts/render_reel.py`, free) with 3 different hooks (first 2–3 s on-screen text): a statement, a POV, a question/rating.
3. Post them as Trial reels (shown to non-followers first) from the Instagram app, or normal reels if trial isn't available via the API. Add trending audio in the app.
4. After 72 h pull insights: views, average watch time, shares, saves, follows.
5. Rehook the losers (new first 2 s, same body), drop what's still flat.
6. Double down on the winning hook format and topic: make 3 more in that pattern.

Log every reel and result in `growth/TRIAL-REELS.md` (id, hook, topic, 72 h numbers, decision).

## Weekly check (5 minutes)
- Reach and follows of last week's posts vs the medians.
- Which look and which time slot won.
- One change for next week, written into `profile.md` → "Current focus".
