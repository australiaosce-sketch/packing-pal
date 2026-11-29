---
name: educational-before-after
description: Make realistic AI-generated before/after illustration pairs on skin of colour for education and illustration banks — acne, melasma, facial dullness/glow, razor bumps and ingrown hairs, hair thinning and regrowth (including traction alopecia and thinning edges), ashy-to-glowing legs and arms, and body hyperpigmentation. Use when asked for before/afters, "selfie-style" progress pairs, or a batch of them. Not for product result claims.
---

# Educational before/after pairs

Make sets of realistic, selfie-style before/after pairs that show what a skin
or hair condition can look like and how it can change over time, on brown and
Black skin.

## Ground rules (check these first)

- **These are illustrations, not results.** Every pair gets a small
  "AI-generated illustration" tag in the corner and a full-width yellow strip
  underneath: "AI-GENERATED ILLUSTRATION · FOR EDUCATION · NOT A REAL RESULT".
  `make_pairs.py` adds both. Never remove them, and never caption a pair as a
  real result, testimonial or customer photo.
- **Not for product claims.** Don't make pairs for, or lay them out as,
  "Real Result · <product>" cards, Trustpilot-style ratings, "90% of users"
  claims, or any ad implying a product caused the change. No product in hand
  or in shot. If the request or a reference screenshot points that way, stop
  and ask how the images will be used. For real product results, offer a
  customer photo guide and consent form instead.
- **Adults only.** Describe people as adults ("woman in her twenties",
  "adult man"). "Teenage", "young boy" and similar get flagged and shouldn't be
  used anyway.
- **Generic people.** No real or recognisable people, no celebrity likenesses.
- **Reference photos from the user.** Screenshots of real people are for
  understanding the look only. Describe what you see in words; never pass a
  real person's photo to the generator as a reference.
- **Everyday brands in the background are fine** (the user asked for them):
  a Kellogg's cereal box on the counter, supermarket bags, a kettle brand. They
  make rooms look real. Keep them incidental and in the background, and each
  one at most once in the whole bank (the same cereal box or takeaway bag
  everywhere looks fake). Leave them out by default. **Never**
  show a skincare, haircare or pharmacy product brand, or any product near the
  treated area, because that reads as a product result.
- **No skin lightening.** In every pigmentation, glow or body set, only the
  dark patch, mark or dullness changes. The person's overall skin colour stays
  the same depth. Say "skin colour the SAME depth, not lighter" in every after
  prompt and check for it when reviewing.

## Mistakes already made: never repeat these

Each of these reached the user and had to be redone. Check every set against
this list before showing it.

| Mistake | Why it happened | What prevents it |
|---|---|---|
| After is the same shot as the before (same angle, face size, pose; only clothes and room changed) | The before was passed as the reference image, and the generator copies a reference's framing whatever the prompt says. Review was done on thumbnails and new clothes were taken as "different". | Never use the before as the reference: use an identity portrait, or none for faceless shots (Workflow step 3). Run `scripts/shot_check.py`. Ask "would they line up if overlaid?" at full size. |
| Changing the angle hid the condition (hair over the parting, temple turned away, crown out of shot) | The prompt asked for a new angle but not for the area to stay visible. | Every after names the area and says it faces the camera, is well lit and uncovered; review fails any pair where you have to look for it. |
| Same hand pose in both (fingers lifting the parting twice) | The pose came from the same view template. | Change who holds the phone, height, side and hands for every after. |
| Images looked soft and AI | Medium quality at 896×1120, "phone grain" in the prompt. | High quality, 2K, the sharpness line; no "grain". |
| Faces looked "AI pretty" | Default generator look. | Ordinary uneven features, texture over the whole face, close framing. |
| Staged show-home rooms, then rooms full of rubbish | Over-correction both ways. | One to three ordinary items, plain to lightly lived-in. |
| Same light, same sun angle, same brand box (Kellogg's, McDonald's) in many photos | No tracking across the set. | Keep a table per set of light, room and props; any distinctive or branded item at most once in the whole bank. |
| Rubbish, clothes or toys on the floor | "Lived-in" and "messy" wording in prompts. | "Tidy floor, nothing on the floor" in every prompt; review fails any floor clutter. |
| A background-tidy edit recentred the person, so the before then matched the after (pair 7039) | Edits with the image as reference can drift the framing. | After ANY edit, rerun `shot_check.py` on the pair; if it fails, remake the other image with a new camera recipe. Clean up by editing the image itself (reference = its own job ID), never by regenerating. |
| Captions and pages showed old images | Phones cache images. | New filenames for every changed pair. |
| Old sets (ingrown, acne, melasma, glow, body) stayed on the page in the old style after the rules changed, so the user saw the same mistakes again and thought the rules had failed | Only the sets being worked on were redone; "fixed" was reported for the bank. | When any rule changes, audit EVERY published set against it before saying it is fixed. Redo or remove each set that breaks it, and tell the user plainly which sets are still old. |
| Same eye line and eyes looking the same way in before and after | Expression was left to the generator. | Each camera recipe fixes the eye direction too (down at screen / away off camera / up at screen / straight ahead past the phone / out of frame); before and after always use different recipes. |

## What makes a pair look real

The before and after must look like two separate selfies, taken months apart
(about 6 months for hair). For every after, change **all** of these:

| Change | Examples |
|---|---|
| Location / backdrop | bathroom → car, bedroom, kitchen, hallway, cafe, park, bus, office |
| Clothes | grey vest → mustard hoodie, navy tee, knit jumper, denim jacket |
| Head pose | chin up / down, head turned more or less than before |
| Eye direction | at the lens, at the screen, up and away, down |
| Camera angle and distance | held higher, lower, to one side, closer or further |
| Lighting | bathroom vanity → window daylight, warm lamp, overcast, golden hour |
| Expression | neutral → smiling, frowning → laughing, serious → relaxed |
| Hair / accessories | restyled, longer or shorter, different headscarf, braids out |
| Body drift | slight weight change is fine (face a little fuller or leaner) |

Every photo is a **phone selfie-camera** shot, or a phone held above or behind
for crowns, partings, napes and backs, or a friend's phone for backs.

### Hard rule: the after must never copy the before's shot

**Different camera position, different size.** The after is taken from a
genuinely different camera position, so the subject appears at a clearly
different **size and scale** in the frame, but both stay close enough to see
the skin: for example an extreme close-up in one and a head-and-shoulders or
three-quarter close shot in the other. Combine that with a different angle
(height, side, and who holds the phone). Never step back so far that the
condition can't be judged. A pair where the face or body part is roughly the same size
in both photos fails, even if the background changed.
The area being shown must still be large and clear: for hair, switch between
an extreme close-up and a head-and-shoulders shot, never waist-up or full
body where the hairline or crown is too small to judge.

Before showing any pair, put the before and after side by side and check
these. If **any** match, regenerate the after:

- **Camera angle and viewpoint**: same height, same side, same distance.
  Change at least one of front / side / three-quarter / from above / from
  below / from behind, and move the camera closer or further.
- **Pose**: same body position, same arm position, same head tilt, the top
  pulled up by the same amount, the same hand placement.
- **Framing and crop**: the body part sits in the same place in the frame.
- **Clothes**: same garment, **or the same colour or type** (dark leggings
  then dark leggings, a black vest then a black vest). Change both colour and type.
- **Setting and light**: same room, same wall, same light direction.

Shots that are naturally similar need a different *kind* of shot in the
after, not just a new outfit:
- **Partings**: before from straight above, after from the front with the head
  tipped forward, a hand flipping the hair, or a friend's phone at an angle.
- **Crowns**: before straight above, after from behind at 45° with the head
  bowed, or lower and to one side.
- **Backs, lower backs, underarms, napes**: switch between a friend's photo,
  a mirror selfie twisting round (phone visible), a side or three-quarter view,
  and arms up vs. arms down.
- **Knees, shins, feet**: switch between looking down while standing, sitting
  with knees bent toward the camera, a side view, and legs up on a stool.
- **Faces**: switch between straight-on, three-quarter, profile, camera above
  and camera below.

**Clothes must be obviously different.** The generator copies the outfit from
the reference image unless told otherwise. In every after prompt, name a new
garment that differs in **both colour family and type** from the before
(grey hoodie → red patterned blouse; black vest → cream chunky knit), and say
"not wearing the same top as the reference".

**Vary the light across the whole set.** Keep a table of each after's light
source and direction. No two afters in a set share the same source *and*
direction (e.g. only one "low sun from the left").

**Outdoor light must match.** Outdoors, the face is lit by the same sun or
overcast sky as the background: same direction, same colour, same brightness.
A face lit softly like indoors against a bright sunny background looks pasted
in. Prefer overcast or open shade for outdoor selfies, or say where the sun is
and that the face shows matching hard shadows.

**Skin texture.** Every face and body shows real skin: visible pores, fine
lines, a few small marks, slight unevenness, a little shine. Never smooth,
airbrushed or plastic, even in the after. Say "real skin texture with pores
and small imperfections, not smooth or airbrushed" in every prompt.

**The difference must be easy to see.** Hair afters show clearly fuller
hairlines or partings with much less scalp, not a subtle change. Check every
pair at full size, not as a thumbnail.

### Review checklist (every pair, at full size, written down)

First run `scripts/shot_check.py` on the whole set; every FAIL is a fail.
Then, for each pair, ask: "If I laid the after over the before, would the
face or body line up?" If yes, it fails, however different the clothes and
room are. Different clothes and backgrounds do NOT make a different shot.

For each pair record pass/fail on: different clothes (colour and type);
different camera distance (subject size) and angle; different setting;
light direction different and not repeated in the set; outdoor light
realistic; skin texture visible in both; condition difference easy to see;
nothing covering the area; skin colour not lighter; **sharp, iPhone-quality
detail (pores and hairs crisp at full size, not soft or smeared)**. Any fail → regenerate and
re-check. Don't present a set until every pair passes.

Go through **every** pair in the set this way, not just the ones the user
points out.

Also check that nothing covers the area being shown in the after: no caps or
hats over thinning hair, no sleeves over the treated arm, no hair over the
forehead or neck.

Make the after an **imperfect amateur selfie**: tilted a few degrees,
off-centre, cropped in a different place (top of head, chin or an ear cut
off) or bad exposure, but always sharp. It must never line up with the before.

**Vary within a set.** Pairs shouldn't look alike. Mix zoom (extreme close-up
vs. whole face), severity (mild / moderate / severe), how much is left in the
after, and how strong the result is (soft sheen vs. high-gloss; slight vs.
clear regrowth).

## Make it look like a real phone photo

From real phone selfies the user shared, these are what make a photo read as
real rather than AI. Use several in every prompt and mix them across a set:

- **Close enough to see the skin. This comes first.** The area being shown
  fills most of the frame (phone about 20 cm away): a cheek and jaw with one
  eye, a hairline with the eyebrows at the bottom edge. Get the phone look
  from the angle, light and crop, not by moving further away. Only a few
  pairs per set should be wider shots, and the area must still be large.
- **The concern must be clearly visible in both photos, whatever the angle.**
  Turning, tilting or shooting from below is fine only if the affected area
  still faces the camera, is well lit (not in shadow or blown out) and is not
  covered by hair, hands or clothes. In the prompt, name which side and say
  "turned so the <area> faces the camera". At review, reject any photo where
  you have to hunt for the condition.
- **Tall vertical frame** (`aspect_ratio: "9:16"` for most; some `3:4`).
- **Low, close, wide-angle phone.** Often held below the face and pointing up,
  so the **ceiling fills the top of the frame** with a bright LED downlight
  making a **starburst lens flare**. The nose and chin look a bit bigger,
  the face is off-centre, and the chin or top of the head is cut off.
- **Eyes not on the lens:** glancing up, sideways, at the screen, half-blinking.
  Mouth relaxed, lips pressed or mid-word. **No moody scowl.**
- **Hands and arms in shot:** a hand pushing hair back, a sleeve, a shoulder.
  But never the same hand pose in the before and after (for example, fingers
  lifting the parting in both). Change who takes the photo (self vs friend),
  the height and the side as well.
- **Flat, ordinary light:** cool-white overhead LED, or plain window light. An
  oily shine on the forehead and nose, and slightly blown highlights. Muted,
  slightly grey colour. No warm glow, golden light or "cinematic" look.
- **Background in focus** (no portrait blur), and plain or lived-in.
  Real rooms are often fairly plain (white ceiling, door frame, headboard)
  with only a few items, so mix plain and messy.
- **Flyaway hairs** and frizz at the hairline; the odd grey hair.
- **Imperfect but sharp:** tilt, an awkward crop, a bit of over-exposure are
  fine. **No motion blur or soft focus**: the user doesn't want blurry
  images. The skin must stay sharp.
- **Faces must not look "AI pretty".** Reject smooth, symmetrical, evenly lit,
  model-like faces with a plastic sheen (this is the most common tell). Ask for
  ordinary, uneven features, real texture over the whole face (not just the
  problem area), slight under-eye shadows and uneven tone, and get close
  enough that texture dominates.
- **Skin detail:** the user likes clearly visible, fine skin texture (pores,
  fine lines, tiny bumps) when the area is close up. Keep that detail on the
  area being shown, but keep the spots and marks irregular and uneven, not
  perfect round domes spaced evenly.
- Write "Unedited front-camera phone selfie" and "not posed, not cinematic,
  no portrait blur" in every prompt.

## Settings and backdrops

**Backgrounds must look like real phone photos, not catalogue sets.** The
generator defaults to tidy, evenly lit show-home rooms (glossy kitchens, lamps
glowing, candles, styled plants), as sharp as the face. These read as fake.
Add this to **every** prompt:

> Background must look like a real, lived-in place photographed by a phone
> front camera: slightly out of focus, ordinary everyday clutter, uneven mixed
> lighting, windows a bit blown out, slight wide-angle lens distortion, no
> staged show-home styling, no candles, fairy lights or styled props.

**Light has a direction.** Every photo has one clear light source you can
point to (a window to one side, a ceiling bulb overhead, a desk lamp, low
sun), with one side of the face or body brighter and visible shadows falling
away from it. Never flat, sourceless, even light. Name the source and side in
the prompt: "late-afternoon sun from a window on her left, right side of her
face in shadow".

**Backgrounds: lived-in but not junk-filled.** The user found the backdrops
too full of rubbish. Use a few ordinary items (a mug, a towel, a coat on a
hook, an unmade bed), not piles of litter, bins and clutter in every shot.

Name one to three ordinary items that fit the room (a towel on a rail, a
mug, a coat on a hook, a kettle, a door frame and light switch, a lamp).
**Never any rubbish or clutter on the floor** (no clothes, toys, bags,
packaging, cans, receipts or litter on the floor, in any photo), and no
bins, crisp packets or junk anywhere. Say "tidy floor, nothing on the floor"
in every prompt.

**No repeated props or packaging across a set.** A recognisable item
(a McDonald's bag, a Kellogg's box, a Cheerios box, a Walmart bag, the same
kettle or poster) appears at most **once** in the whole bank. Keep a list of
every branded or distinctive item used and check it before each prompt.
Branded food packaging is optional, never needed; leave it out by default. Reject
any background that looks staged and show-home perfect, **and** any that is
full of rubbish.

**Rooms differ.** Don't repeat a room style. Bedrooms in
particular vary: a student room with a cheap desk and fairy-light-free bare
walls, a cramped shared-house room with a clothes rail and a clear floor, a tidy older
person's room with a floral duvet, a dark-painted room with a clothes rail,
a parents' room with one child's drawing on the wall. Vary from plain to lightly lived-in (an unmade bed, a mug, a coat), never
junk-filled. Same for kitchens (small rented galley kitchen, older wooden-cupboard
kitchen, cluttered family kitchen), bathrooms and living rooms. Name the style
and the mess level in the prompt.

When reviewing, reject any image whose background looks staged, too clean,
too sharp, evenly lit with no light direction, or like a room already used.

- Default to **UK and US** settings, clothing and weather unless the user asks
  otherwise. Name the place in the prompt: "London bus top deck", "US college
  campus lawn", "UK allotment", "American strip-mall parking lot". A bare
  "city street" can come out looking like somewhere else.
- **No repeated backdrops across the bank.** Keep a list of locations already
  used, including what shows through car windows. Red-brick terraced streets
  turn up by default; use them at most once.

## Condition guides

**Acne:** most inflamed bumps gone in the after, 2–3 small ones left, dark
marks faded but visible. Timings 12 weeks – 5 months.

**Melasma / facial pigmentation:** patches lighter and less defined, edges
still visible. Make sure the affected area faces the camera in the after.
Timings 3–6 months.

**Dull to glowing (face):** close enough to see the skin, with cheeks,
cheekbones and mouth area clearly visible. Befores: dull, flat, matte or ashy
skin with no sheen, plus one concern: acne scars and marks, a darker ring
around the mouth, cheekbone pigmentation, or a grey ashy cast. Timings 3–5
months.

The glow the user wants in the after is strong and obvious, not a faint
improvement: clear, even, luminous, dewy skin, with soft light reflecting off
the cheekbones, forehead, nose bridge and cupid's bow, the old marks faded to
barely visible, and the same skin colour (not lighter). Real pores still show
in the highlights, so it reads as healthy skin, not makeup or plastic. Vary it
across a set, from a soft satin sheen to a high dewy glow; not the same glow on
everyone. Light the after with soft daylight from a window in front of or
beside the face, so the sheen shows; light the before flat and overhead. Write
it out: "visibly glowing, luminous, dewy healthy skin, soft natural highlights
on the cheekbones, forehead and nose bridge, even tone, same <tone> skin
colour, real pores visible in the highlights, no makeup look." Never use the
user's own reference photos as generator input: describe the glow in words.
The generator tends to under-do the glow (afters came out matte in 3 of 5).
Check each glow after at full size; if it looks matte, run a skin-only edit
on that after (reference = its own job ID: "Edit this photo: keep everything
the same, only make the skin visibly glowing and dewy … same skin colour"),
then rerun `shot_check.py`.

**Razor bumps / ingrown hairs (pseudofolliculitis barbae)** on Black men:
- Clinically realistic: mostly small (1–5 mm) firm bumps, skin-coloured to dark
  brown or purplish (not bright red or pink), with short curly stubble, tiny
  curled hairs, flat dark purple-black marks, and occasionally shiny raised
  clusters under the chin.
- Vary across the set: tiny dense clusters, a few larger bumps, mostly
  hyperpigmentation, mild vs. severe, extreme close-up vs. whole face. Areas:
  jawline, chin, under the jaw, cheek beard line, nape.
- Avoid the words "pustules" and "inner thighs" (flagged).
- Timings 4–12 weeks.

**Hair thinning to regrowth:**
- Views: front-facing selfie for hairlines and edges, side angle for temples,
  phone held straight down for partings, phone held above for crowns.
- Mix: about **70% women, 30% men** (28 and 12 in a set of 40), all aged
  **20s to about 55**, no older.
- Cover: thinning edges and traction alopecia in Black women (tight ponytails,
  cornrows, braids, locs, wig glue; at least 5 per 40), widening partings,
  crown and diffuse thinning, postpartum shedding, receding hairlines and
  crowns in men.
- Afters: **realistic partial regrowth only**, never a full head of hair. Show
  short new baby hairs along hairlines and edges, a narrower parting, a
  smaller thin patch at the crown, and keep some scalp visible. Older men get
  modest change. Hair is restyled (braids out, twist-out, bun, shorter cut).
- Timings about 6 months (4–6).

**Ashy to glowing (legs, arms, hands)** — women only unless asked:
- Befores vary from mild dullness to heavy grey-white ashiness with scaly
  lines; some have a few small dark spots.
- Afters vary from a soft sheen to high-shine. At least half should be glossy
  and "glazed", with bright highlights running down the shins and knees.
- Vary angles: looking down, side view, legs up on a counter or footstool,
  crossed ankles, mirror selfie, hands round a mug.
- Timings 2–6 weeks.

**Body hyperpigmentation** — women only unless asked:
- Areas: back, back acne marks, underarms, knees, elbows, back of the neck,
  neck, chest, waistline and navel, shoulders, shins, knuckles, forearms,
  lower back, backs of thighs, ankles and feet.
- Only the dark patch fades towards the surrounding skin; faint traces stay.
- Modest, non-sexual framing (sports bras, vest tops, shorts, leggings).
- Timings 3–6 months.

**For every set:** the change must be obvious at thumbnail size. Write
"CLEARLY and noticeably better than the reference" in every after prompt. Mix
the timing labels across the set and match the amount of change to the time.

## Diversity across a set

Vary skin tone (light brown → very deep), gender (where the set allows), age,
background (Black British, African American, Nigerian, Ghanaian, Somali,
Ethiopian, Caribbean, South Asian, Latina/Latino, Middle Eastern, Filipino,
mixed race), hairstyle and body area. Keep a table of who is who; it becomes
the page captions.

## Workflow (Higgsfield)

1. Check `balance`. Use model `gpt_image_2_6`, **`quality: "high"`,
   `resolution: "2k"`**, `aspect_ratio: "9:16"` (tall phone photo; 3:4 for a
   few). About 2 credits per image, plus about 1 for each identity portrait,
   so about 5 per pair with a face and 4 without. Tell the user the rough cost before a large set. Don't use
   `quality: "medium"` at the default 1k: it comes out 896×1120 and looks soft
   and blurry next to a real phone photo.
2. **Befores:** `generate_image_batch`, **at most 12 requests per call**.
   Prompt: "Unedited front-camera phone selfie, tall vertical photo of <adult
   person, skin tone, hair>. <close camera recipe: who holds the phone, height,
   side, what fills the frame>. <condition>. Wearing <clothes>. <expression, eyes
   not on the lens>. Setting: <room, one to three items>. Light: <source and
   side>. <area> faces the camera, is clearly visible and well lit. Real,
   ordinary face and skin texture, no plastic sheen. <IPHONE>"
   **Camera recipes (pick a different one for the after, never the same):**
   - *low*: phone close and low pointing up, chin raised, face fills frame, ceiling strip at top; eyes down at the screen.
   - *side*: friend at eye level to one side, head and shoulders, face three-quarters; eyes away off camera.
   - *high*: own arm above eye level, head tilted, face in upper two-thirds, one shoulder; eyes up at the screen.
   - *macro*: only the area and surrounding skin fill the frame, face cut by the edges; eyes out of frame.
   - *profile*: phone held out to the side, face near profile; eyes straight ahead past the phone.
   Good pairs differ in scale as well as angle: low→side, macro→high, side→macro, high→profile, profile→low.

3. **Afters: never pass the before itself as the reference.** The generator
   copies the reference's framing, angle, face size and pose, whatever the
   prompt says, so afters came out as the same shot with new clothes. Instead:
   a. **Identity portrait:** make one plain passport-style photo from the
      before (`quality: "medium"`, reference = the before's `job_id`): "same
      face, same skin colour, same hair; facing straight ahead, head and
      shoulders, plain light grey wall, soft even light, plain grey t-shirt".
   b. **After:** pass the identity portrait's `job_id` (not the before's) as
      `image_references`, with a camera recipe deliberately unlike the
      before's (different side, height, distance and who holds the phone).
   c. For faceless shots (nape, back, legs, knees) skip the reference and
      describe the person and skin tone in words.
   d. Run `scripts/shot_check.py` on every pair. Any FAIL is regenerated. Then
      also look at the pair yourself at full size.
   After prompt: "Same <person> as the reference photo (same face, SAME skin
   colour), unedited front-camera phone photo <time> later, tall vertical
   photo, a completely different camera angle and distance. <camera recipe
   unlike the before's>. <area> clearly visible, well lit, not covered. <slight
   weight change>. Wearing <new clothes, new colour and type>. <expression>.
   Setting: <different room, a few items>. Light: <different source/side>.
   <CLEARLY better, what remains>. <IPHONE>"

   End **every** prompt with this sharpness line (<IPHONE>), and don't write
   "phone grain" (it makes images soft):

   > Shot on a recent iPhone main camera: crisp sharp focus on the skin, fine
   > detail in pores and hairs, natural iPhone HDR and colour, slight
   > background softness only, no blur, no smoothing, no beauty filter.
4. To change only part of an existing image (worse condition, new backdrop,
   tighter crop), pass that image as the reference and start the prompt with
   "Edit this photo: keep the same …".
5. `jobs_wait` until every job is done. If a job comes back `nsfw`, reword with
   milder, adult wording and retry once, or swap the body area.
6. Download results into `raw/` (`b1..bN`, `a1..aN`). Move replaced images
   into `raw/old/` and similar rather than deleting them.
7. Build the pairs:
   `python3 .claude/skills/educational-before-after/scripts/make_pairs.py config.json pairs/`
   (needs Pillow; default 1200 px per photo, set `"width"` in the config to
   change it; keep it at 1100 or more so the 2K detail survives). Pairs are
   about 1.3 MB each, so publish a large bank in several Artifact calls of
   under 64 MB. Make a review sheet and look at it yourself before showing
   the user. **Publish gate (no exceptions):** `scripts/shot_check.py` shows
   no FAIL, or each remaining flag has been looked at full size and written up
   as a false positive with the reason; and every pair has a written pass on
   the review checklist. Check: identity holds; clothes, place, angle, light and expression
   all changed; the improvement shows; skin colour didn't lighten; no skincare or
   haircare brands visible; no repeated backdrops.
8. Share: one gallery page as an Artifact, a section per condition, one figure
   per pair with a caption for area, person and timing. Tell the user the
   credits used and the balance left.

## Fixing feedback

- Regenerate only the pairs the user names; keep everything else.
- When a pair changes, **save it under a new filename** (e.g. `v2_pair_3.jpg`)
  and point the page at it. Phones cache images, so reusing a filename can
  keep showing the old version.
- Republish the same page so the link stays the same, and remove the old
  files from it.
