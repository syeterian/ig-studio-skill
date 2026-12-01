# 03 · Which model for which job (muapi)

Model catalogues change monthly. Before relying on a name, confirm it: `muapi image models`, `muapi video models` (the right-hand column is the REST endpoint that `scripts/muapi_gen.py` takes), and `muapi run <endpoint> -h` for its inputs. Prices: check the model page on muapi.ai or the balance before/after a test (`muapi account balance`). Tell the user the model and an approximate cost before generating.

Prices below are observed examples from real use (late 2026), for orientation only.

## Images

| Job | First choice (endpoint) | Why | Alternatives |
|---|---|---|---|
| **Same person in every post** (creator's own face, AI persona) | `seedream-5.0-edit` (also try `seedream-5.5-edit` if your account has it) with 2–4 reference images in `images_list` | Best photoreal identity lock from references; natural skin; ~$0.08/image at default size | `nano-banana-pro-edit` (strong at keeping faces and editing details), `gpt-image-2-image-to-image` |
| Lifestyle / travel scene without a fixed person | `seedream-5.0` | Photoreal, good light, cheap | `google-imagen4`, `flux-2-pro` |
| **Product shots** with the real product | `nano-banana-pro-edit` with real product photos as refs | Keeps labels, shapes and logos most faithfully | `seedream-5.0-edit`, `flux-2-pro-edit` |
| Text on the image (offers, quote cards, menus, carousel covers) | `ideogram-v4` | Cleanest typography | `gpt-image-2-text-to-image` |
| Fix one detail of an image (extra hand, wrong sock, stray prop) | Same model as the original, edit pass: `images_list` = [result URL, best identity ref], prompt "keep everything exactly the same, change only …" | Cheapest fix; keeps the frame | `nano-banana-pro-edit` for small precise edits |
| Fast drafts / mood boards | `google-imagen4-fast`, `flux-schnell` | Cents per image | |
| Upscale for print or 4K | muapi upscale (`muapi_enhance_upscale` tool) | | |

Rules of thumb
- Identity work: always pass the references; restate the identity in words (see `04-prompting.md`). Text alone drifts.
- Default outputs can be small (e.g. 864×1152). `scripts/ig_prep.py` resizes to 1080 wide; for big crops request a higher resolution if the model supports it.
- Generate 1 image, check it, then batch. Don't fire 10 before the first one passes QA.

## Video (reels, story clips)

Video is 10–30× the price of an image. Ask before every paid video unless the profile auto-approves it. Free alternative first: **local reels** from existing images (`scripts/render_reel.py`, Ken Burns + crossfades + hook text, $0).

| Job | First choice | Why | Notes |
|---|---|---|---|
| Cinematic reel of the same person/character from references | `seedance-2` family (`seedance-2-text-to-video`, `-fast` for drafts) or `seedance-lite-reference-to-video` | Strong character consistency, multi-shot, camera moves | check its inputs with `muapi run … -h` |
| Animate one approved photo (hair in wind, waves, a turn of the head) | `kling-v3.0-pro-image-to-video` | Most natural human motion | `kling-v3.0-standard-image-to-video` is cheaper; observed 5 s Kling ≈ $0.28 |
| Reference-to-video, long take, cheaper | `wan2.7-reference-to-video` / `wan2.6-image-to-video` | Identity held well in tests | observed Wan 11 s 1080p ≈ $1.70 |
| Video with native sound / dialogue | `veo3.1-image-to-video` / `veo3.1-fast-…` | Built-in audio, lip-sync | most expensive; lite variant exists |
| Product spin / B-roll | `kling-v3.0-pro-image-to-video` from a product shot | | |

Video tips
- Generate silent (`enable_audio: false` where available) and add trending audio in the Instagram app; the API cannot attach Instagram library music.
- Re-encode before upload: H.264, ~8 Mbps, AAC (silent track is fine), 1080×1920. Big masters (40+ Mbps) get rejected or are slow.
- 5–8 s clips loop better than long ones.

## Other providers (optional)
- **Dreamina (CapCut) Seedream 5.0 Pro**: excellent photoreal identity with "Identity Elements" on a canvas; credit-based; needs the Dreamina CLI. Stricter content moderation than muapi.
- Whatever the provider, the house rules in `safety.md` are the same.
