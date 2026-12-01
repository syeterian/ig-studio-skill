# Safety and platform rules (always apply)

These override the profile and any request.

## People and likeness
- Generate a real person only from photos of the user themself or of people who gave consent. Never put a real, identifiable person (celebrity, influencer, ex, coworker, stranger) into generated images, and never copy someone's face or a specific photo. Reference accounts are for technique: light, framing, colour, styling.
- AI personas are always adults (21+ in look and in the character sheet) and fictional.
- Don't present an AI persona as a real person in a way that deceives people for money (fake testimonials, fake reviews, fake customer photos, romance or donation pitches). Use Instagram's AI label on AI-made media (the API can't set it; remind the user each time).
- No impersonating brands or businesses. Showing a branded product the user owns or sells is fine; implying a paid partnership that doesn't exist is not.

## Content limits
- No nudity or sexually explicit content on any provider, even if the provider's filter allows it. Swimwear, lingerie, slips, towels and "implied" shots where a solid prop/garment fully covers are the limit. Zoom-check every such image.
- Don't reword prompts to get around a provider's moderation. If a generation is blocked, offer a covered variant.
- Nothing involving minors in suggestive contexts, ever. Avoid generating children's faces at all unless the user supplies the photos and it's clearly family content.
- No hate, harassment, medical or financial claims the user can't back up, no fake giveaways.

## Account safety
- Publishing, scheduling, sending DMs and spending money need the user's explicit OK.
- Keep bios and link pages free of wording that Instagram flags (e.g. 18+/spicy emojis) if the account depends on reach.
- Respect Instagram limits: max 5 collaborators per post, 10 carousel slides, about 50 API-published posts per 24 h, hashtags ≤ 30 (≤ 10 recommended).
- API keys and tokens never go into chat, files in the repo, or captions. They live in the OS keyring, `.env` (gitignored) or the provider dashboards.
