# 04 · Prompting and QA

## Prompt skeleton (images)

```
[SUBJECT LOCK] <identity sentence from profile.md: face, hair, eyes, skin, build, height, marks>.
Face and body identical to the reference images, not older, not thinner, not curvier.
[SCENE] <place, time of day, weather> in <city>.
[ACTION] <ONE clear action>. Exactly two arms, two hands, two legs.
[WARDROBE / PRODUCT] <named items, colours, materials; brands if the profile wants them>.
[LOOK] <prompt add-on block of the chosen look from the playbook: light, lens, film/flash, grain, colour>.
[CAMERA] shot on <iPhone / Canon G7X II point-and-shoot flash / 35mm film / medium format>, candid, real photo,
natural skin texture, not CGI, not glossy studio.
[FRAME] <vertical 4:5 | 3:4 | 9:16>, <full-length | half body | close-up>, <where the subject sits in frame>.
```

Business variant: replace SUBJECT LOCK with PRODUCT LOCK ("the exact product from the reference photos: same label, colour, shape, logo, proportions").

## What reliably works
- **References + words**: pass 2–4 refs (best face close-up, full body, the outfit/product) AND restate the identity in text.
- **One action per hand**. Two hands with two separate props, "arm around someone", "hand on banister + other hand in hair", or "bag on elbow + other hand holds a hat" often produce a third arm or hand. Give one hand a job and let the other hang or rest.
- **Group shots**: give every person one clear job for their hands; reuse an approved group image as a reference for consistent side characters ("the same three people as in the reference photo").
- **Continuity across a series** (same night, same outfit): reference the previous approved image and say "exactly the same outfit as in the reference".
- **Body accuracy**: full-length framing when body matters; say what NOT to change ("not curvier and not thinner").
- **Skin tone**: direct flash and amber film tan the skin; say "fair skin, not tanned" (or the user's real tone) under flash/golden light.
- **Clothing coverage**: ask for "solid, opaque" fabrics when the brief needs coverage; lace/mesh often comes out sheerer than asked.
- **Prompts in files**: write prompts with the Write tool into `posts/<name>/prompt.txt`. Shell heredocs break on apostrophes.

## Edit pass (the cheapest fix)
`images_list = [<result URL>, <best identity ref>]`, prompt:
"Keep exactly the same image, same person, pose, light, framing and colours. Change only: <the fix>." Examples that worked: removing a third arm inside a sleeve, knee-high socks instead of mid-calf, matching shoes, adding film grain.

## QA before showing anything (mandatory)
Zoom-crop and check:
1. Hands and arms: count them; fingers; nothing growing out of a sleeve.
2. Legs and feet: count, shoes match, no sock/bare-foot mismatch.
3. Face vs reference: eye colour, marks/moles, hairline and colour, age.
4. Body vs reference: build, proportions.
5. Duplicate or floating props (second hairbrush, two phones), warped text and logos, extra people.
6. Coverage per `safety.md`; zoom on chest/hips for clothing that might be sheer.
7. Room: clean unless the brief says otherwise; horizon straight.
Failing images: fix with an edit pass or regenerate, then show only the passing version. Mention what you fixed in one line.

## Cost control
- One image first, then batch.
- Keep `run.json` (request + response) in each post folder so a result can be found again.
- Append failures and fixes to `LEARNINGS.md` ("2026-12-02: bag on elbow + hat in hand → third hand; one prop only").
