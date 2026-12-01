# 02 · Onboarding: learn the account

The whole skill runs off `profile.md`. Interview the user in short rounds (3–5 questions at a time, use AskUserQuestion with options when it helps), then write the profile and read it back for confirmation. Re-run any section later with "update my profile".

## Round 1 · What kind of account
- Account type: **business** (product / service / local / e-commerce), **creator / personal brand** (the user is the face), **personal** (lifestyle, travel, family), or **AI persona** (a fictional character).
- Handle, niche, city/region, language(s) of captions.
- Goal for the next 90 days: followers, leads/DMs, sales, bookings, brand deals, community, portfolio.
- Who is the audience (age, place, what they care about)?

## Round 2 · Look and voice
- 3–6 Instagram accounts they love the look of (any niche). For each, study public posts if possible (Claude in Chrome when the user is logged in), and write a **style playbook** with `templates/style-playbook.template.md`: visual DNA, lighting, camera, framing, colour, recurring props, caption voice, 8–12 post ideas, a prompt add-on block. Take techniques only, never copy a person's likeness or a photo.
- Words that describe the vibe (e.g. "quiet luxury", "bold and loud", "warm and homemade").
- Colours, fonts, logo (business accounts), things that are off-brand.
- Caption voice: length, emoji, lowercase or not, humour, languages, standard sign-off or CTA.

## Round 3 · The subject (who or what appears)
- **Business**: products/services list with names and prices, product photos (real ones to use as references), location, staff who may appear (only with consent), offers and seasonality.
- **Creator / personal**: the user's own reference photos (6–12: face close-up in daylight, half body, full body, a few outfits). These become the identity references. Only use photos of the user or of people who gave consent.
- **AI persona**: the character sheet: name, age (adult, 21+), home city, background, personality, wardrobe, recurring places, supporting cast. Generate a reference sheet first (front, three-quarter, profile, full body) and get the user's approval; it becomes the identity lock.
- Physical identity lock in words (for people): face shape, eyes, hair, skin tone, build, height, distinctive marks. This sentence goes into every prompt.

## Round 4 · Operations
- Feed ratio (4:5 default, 3:4, 1:1), stories and reels 9:16.
- Posting frequency and preferred time slots, the user's time zone and the audience's time zone, hours the computer is awake (scheduled tasks need it on).
- Formats: single image, carousels, stories, reels (local slideshow reels vs paid AI video).
- Hashtag policy (count, mix), location tags yes/no, collaborators to invite (a list and any per-day limits), CTA keyword for DMs (if FewChat is used).
- Budget: monthly muapi spend, what may be auto-approved (e.g. images under $0.20 each), video yes/no.
- Content limits: anything they never want (topics, competitors, alcohol, faces of kids, etc.).

## Outputs
1. `profile.md` from `templates/profile.template.md`.
2. `studio.json` from `templates/studio.template.json`.
3. `playbooks/STYLE-PLAYBOOK-<source>.md` for each reference account, plus `playbooks/STYLE-MIX.md`: which look for which kind of post and the rotation rule (never the same look twice in a row).
4. Reference images in `refs/`, uploaded with `python scripts/upload_refs.py <workspace>` → `refs/refs.json` with public muapi URLs. Models with reference inputs get these URLs.
5. A first content plan (see `05-content-planning.md`): 9 ideas the user can pick from.

Read the profile back in a short summary and ask "anything wrong or missing?" before producing content.
