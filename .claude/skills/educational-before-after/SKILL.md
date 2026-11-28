---
name: educational-before-after
description: Make realistic AI-generated skin before/after illustration pairs (acne, melasma, hyperpigmentation and similar) on skin of colour, for education and illustration banks. Use when asked for skin before/afters, "selfie-style" progress pairs, or a batch of them. Not for product result claims.
---

# Educational skin before/after pairs

Make sets of realistic, selfie-style before/after pairs that show what a skin
condition can look like and how it can change over time, on brown and Black skin.

## Ground rules (check these first)

- **These are illustrations, not results.** Every pair gets a small
  "AI-generated illustration" tag in the corner and a full-width yellow strip
  underneath: "AI-GENERATED ILLUSTRATION · FOR EDUCATION · NOT A REAL RESULT".
  `make_pairs.py` adds both. Never remove them, and never caption a
  pair as a real result, testimonial or customer photo.
- **Not for product claims.** Don't make pairs for, or lay them out as,
  "Real Result · <product>" cards or any ad that implies a product caused the
  change. If the request or a reference screenshot points that way, stop and
  ask how the images will be used. For real product results, offer a customer
  photo guide and consent form instead.
- **Adults only.** Describe people as adults ("woman in her twenties",
  "adult man"). Words like "teenage" or "young boy" get flagged by the
  generator's safety filter and shouldn't be used anyway.
- **Generic people.** No real or recognisable people, no celebrity likenesses.

## What makes a pair look real

The before and after must look like two separate selfies, taken months apart.
For every after, change **all** of these from its before:

| Change | Examples |
|---|---|
| Location / backdrop | bathroom → car, bedroom, kitchen, hallway, cafe, balcony, street |
| Clothes | grey vest → mustard hoodie, navy tee, knit jumper, denim jacket |
| Head pose | chin up / down, head turned more or less than before |
| Eye direction | at the lens, at the screen, up and away, down |
| Camera angle | held higher, lower, to one side |
| Lighting | bathroom vanity → window daylight, warm lamp, overcast outdoors |
| Hair / accessories (optional) | different headscarf, braids restyled, locs down, hair longer or shorter |

| Expression | neutral → smiling, frowning → laughing, serious → relaxed |
| Body / hair drift | ~6 months later: weight can shift slightly, hair grows or is restyled |

Every photo is a **phone selfie-camera** shot (or a phone held above / behind
for crowns, napes and backs). Clothing and settings should read as UK or US.

**Vary within a set.** Don't let pairs look alike: mix zoom (extreme close-up
vs. whole face), severity (mild / moderate / severe), and, for the after,
how strong the result is (soft sheen vs. high-gloss glow; slight vs. clear
regrowth). For razor bumps mix tiny dense clusters, a few larger bumps, and
pairs that are mostly hyperpigmentation.

Make the after an **imperfect amateur selfie**: tilted a few degrees,
off-centre, cropped in a different place (top of head, chin or an ear cut
off), a bit too close, slight motion blur or bad exposure. It must never line
up with the before.

**Backdrops:** default to UK, US or Australian settings (red-brick terraces,
suburban streets, typical Western interiors) unless the user asks otherwise.
Name the place explicitly in the prompt, e.g. "residential street in London,
England: red-brick terraced houses, black iron railings, grey overcast sky".
"City street" on its own can come out looking like somewhere else.

**No repeated backdrops across sets.** Keep a list of the locations already
used (including what shows through car windows) and give every pair a
different one. Red-brick terraced streets in particular turn up by default,
so use them at most once across the whole bank.

**Framing by condition:**
- Glow / tone / dullness: tight close-up, eyebrows to just below the chin, so
  the cheeks, cheekbones and mouth area fill the frame.
- Ingrown hairs / razor bumps (pseudofolliculitis barbae): keep it clinically
  realistic. On dark skin the bumps are small (2–5 mm), firm, skin-coloured to
  dark brown or purplish (not bright red or pink), scattered along the beard
  line, jaw, neck or nape, with tiny curled hairs and flat dark marks from old
  bumps. Don't exaggerate into big pink clusters. Avoid the word "pustules",
  which gets flagged.

- Body sets (ashy skin, body hyperpigmentation): women only unless asked.
- Glowing legs/arms: at least half the afters should be high-shine and glossy,
  with bright highlights down the shins, not just "a bit less dry".
- Hair regrowth: realistic partial regrowth only. For Black women, include
  thinning edges and traction alopecia (braids, ponytails, locs, wig glue).

**Skin change:** improved but not cured.
- Acne: most inflamed bumps gone, 2–3 small ones left, dark marks faded but visible.
- Melasma / pigmentation: patches lighter and less defined, edges still visible.
- The change must be obvious at thumbnail size. Write "CLEARLY and noticeably
  better than the reference" in every after prompt from the start.
- For glow sets, say "skin colour the SAME depth, not lighter" every time. If a pair looks almost the
  same, regenerate the after asking for a "CLEARLY and noticeably" better result.

**Timings:** mix the after labels across the set, e.g. 12 weeks, 16 weeks,
5 months (acne) or 3, 4, 6 months (melasma). Make the amount of improvement
roughly match the time.

## Diversity across a set (default 8 pairs)

Vary skin tone (light brown → very deep), gender, background (Black British,
African, Caribbean, South Asian, Latina, mixed race, East African and so on),
hairstyle (short natural, braids, locs, curls, fade, headscarf) and area of
the face (jawline, cheek, forehead, chin, upper lip, temple). Keep a table of
who is who.

## Workflow (Higgsfield)

1. Check `balance`. Use model `gpt_image_2_6`, `quality: "medium"`,
   `aspect_ratio: "4:5"` (about 1 credit per image).
2. **Befores:** one `generate_image_batch` call with 8 prompts. Each prompt:
   "Realistic front-facing smartphone selfie camera photo, close-up of the
   <area> of <adult person, skin tone, hair>. <condition details>. <lighting>,
   phone grain, real pores and texture, no makeup, no retouching. Amateur selfie."
3. **Afters:** a second batch. For each, pass the before's `job_id` in
   `medias` with role `image_references`, and write:
   "Same <person> as the reference (same face, same skin tone) in a NEW casual
   front-camera phone selfie about <time> later in <new location>. They wear
   <new clothes>. Imperfect amateur framing: <tilt, crop, blur>. <new head pose
   and eye direction>. <skin: improved but NOT clear, what remains>. Real pores,
   phone grain, no retouching."
4. `jobs_wait` until every job is done. If a job comes back `nsfw`, reword
   (adult wording, fewer details) and retry once. You can reference an earlier
   good after instead of the before.
5. Download every result into `raw/` (`b1..b8`, `a1..a8`). Move replaced
   afters into `raw/v1/`, `raw/v2/` and so on rather than deleting them.
6. Write a config and build the pairs:
   `python3 .claude/skills/educational-before-after/scripts/make_pairs.py config.json pairs/`
   (needs Pillow). Look at `pairs/contact_sheet.jpg` yourself before showing
   the user. Check identity holds, every row above changed, and the improvement shows.
7. Share them: publish a simple gallery page (one figure per pair, with a
   caption for area, person and timing) as an Artifact, and send the contact
   sheet. Tell the user the credits used.

## Fixing feedback

Regenerate only the pairs the user names. Keep the before, keep the other
afters, rebuild the pairs, and republish the same page so the link stays the same.
