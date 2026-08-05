# Image prompts — TARA'S CART TROUBLE

Generated from `pipeline/panel-script.json` and `pipeline/characters.json`.
Do not hand-edit — regenerate if either file changes.

**Output prompts only. This file generates no images.**

---

## ChatGPT workflow — consistency by session, not by prompt engineering

Run all of this in **one single ChatGPT session**, in this order. The session's
context is what carries character consistency; re-describing a character in every
panel prompt is how drift happens.

1. **Sheets first.** Generate the five sheets in section A, one message each, in order:
   `SHEET-TARA`, `SHEET-TAI`, `SHEET-KABIR`, `SHEET-KIKO`, `SHEET-CART`. Approve each
   before moving on. If one comes back off-model, regenerate it *before* any panel —
   a bad sheet propagates to all 18 panels.
2. **Lock them.** After the last sheet, send: *"These five sheets are now the canonical
   reference for this session. For every image that follows, match the characters and the
   handcart to these sheets exactly — same faces, same proportions, same clothing, same
   colours, same cart construction. Do not restyle."*
3. **Panels next.** Send the 18 panel prompts from section B **in order**, one message each.
   Each names which sheets to reference; do not paste character descriptions back in.
4. **On drift.** Do not add appearance tags to the panel prompt. Instead reply:
   *"Regenerate, matching SHEET-<X> exactly."* Re-tagging teaches the session that the
   sheet is negotiable.
5. **Export** at 300 dpi minimum, sized to the panel's aspect ratio given in each prompt,
   and save as `render/art/<PANEL_ID>.png`. The renderer picks them up with no code change.
6. **Worksheet art** is the last prompt, section C.

---

**HOUSE STYLE (applies to every prompt below).** Indian children's comic
illustration in the Tinkle / Amar Chitra Katha lineage. Clean confident black ink
outlines of even weight, flat cel-style colour fills, minimal cross-hatching, soft
cel shading only where form needs it. Warm domestic palette. Set in a growing
tier-two Indian town: half-built concrete houses beside old workshops, narrow lanes,
electric wires sagging overhead. Characters are drawn at their existing depicted
age -- Tara and Kabir are upper-primary school children, NOT teenagers.

**NEGATIVE, NON-NEGOTIABLE, REPEAT IN EVERY PROMPT.** Panel art only.
NO speech bubbles. NO speech balloons. NO word balloons. NO captions.
NO narration boxes. NO sound effects. NO onomatopoeia. NO text of any kind.
NO letters, NO numbers, NO signage lettering, NO watermarks, NO logos,
NO signatures, NO borders, NO panel frames, NO gutters.
All typography is applied afterwards by the renderer from panel-script.json.
Art delivered with baked-in text is unusable -- it breaks the renderer contract,
cannot be localised into Hindi/Marathi/Punjabi/Tamil, and cannot be validated.
Where a shop sign or shelf label is described, draw the BOARD BLANK.


---

## A. Character and prop sheets

Generate these first. Five messages, in this order.

### `SHEET-TARA` — Tara

```
CHARACTER SHEET: Tara, Tara the Techie.

Reference: match the pencil turnaround sketches in the Prayogtvisha character
bible. Keep the established proportions and face. Do not age the character up.

ESTABLISHED APPEARANCE (from the delivered comic -- treat as canon):
  - light blue school shirt
  - navy pleated school skirt with small butterfly motifs
  - two low plaits
  - small hair clips
  - dark slippers
  - a pencil tucked behind/through her hair in the workshop panels

CHARACTER DETAILS (from the bible):
  - oil stains on fingers
  - school notebook margins filled with sketches of machines
  - hair tied carelessly with pencils stuck through it
  - shirt pockets full of screws and bits of wire
  - bicycle always leaning somewhere nearby

PERSONALITY TO READ IN THE FACE AND POSTURE:
  - brings broken things home — old radios, dead torches, fan switches, loose screws in matchboxes, toy cars missing a wheel
  - wants to learn what transforms, not what survives (her grandmother's opposite)
  - quick to react, quick to defend, quick to anger — 'naak pe gussa'
  - sharp instinct for how objects work even when she cannot explain why

SHEET LAYOUT: one sheet, plain flat background, figures arranged in a grid.
  ROW 1 -- full-body turnaround: front, three-quarter, side, back.
  ROW 2 -- head studies, five expressions: neutral, delighted,
           furious (naak pe gussa), concentrating, quietly worried.
  ROW 3 -- three action poses drawn from the character details above.

Consistent flat colour throughout. Same character in every figure.

PANEL ART ONLY. NO speech bubbles, NO captions, NO sound effects,
NO text, NO letters, NO numbers, NO labels, NO name tags, NO logos,
NO watermarks, NO panel borders. A character sheet with labels is unusable.
```

### `SHEET-TAI` — Suvarna Tai

```
CHARACTER SHEET: Suvarna Tai, Suvarna Tai.

Reference: match the pencil turnaround sketches in the Prayogtvisha character
bible. Keep the established proportions and face. Do not age the character up.

ESTABLISHED APPEARANCE (from the delivered comic -- treat as canon):
  - grey hair in a low bun
  - reading glasses pushed up onto her head — matches the bible exactly
  - red-orange sari with a mid-blue blouse and orange border
  - bindi
  - gold bangles on both wrists
  - pendant necklace
  - nose stud

CHARACTER DETAILS (from the bible):
  - saree pallu always tucked tightly at the waist while working
  - a cloth bag hanging from her shoulder filled with notebooks, receipts and odd samples
  - reading glasses usually on her head, never on her eyes
  - a speaking style that can sound like comfort or command in the same sentence

PERSONALITY TO READ IN THE FACE AND POSTURE:
  - 'batuni' — can talk to anyone and make them feel heard
  - carries herself with the confidence of someone who has survived harder things than embarrassment
  - can negotiate with officials without trembling
  - yet hesitates before signing her own name in front of strangers

SHEET LAYOUT: one sheet, plain flat background, figures arranged in a grid.
  ROW 1 -- full-body turnaround: front, three-quarter, side, back.
  ROW 2 -- head studies, five expressions: neutral, delighted,
           warm and amused, commanding, patient, tired.
  ROW 3 -- three action poses drawn from the character details above.

Consistent flat colour throughout. Same character in every figure.

PANEL ART ONLY. NO speech bubbles, NO captions, NO sound effects,
NO text, NO letters, NO numbers, NO labels, NO name tags, NO logos,
NO watermarks, NO panel borders. A character sheet with labels is unusable.
```

### `SHEET-KABIR` — Kabir

```
CHARACTER SHEET: Kabir, Kabir the Artist.

Reference: match the pencil turnaround sketches in the Prayogtvisha character
bible. Keep the established proportions and face. Do not age the character up.

CHARACTER DETAILS (from the bible):
  - slightly oversized shirt sleeves rolled up
  - ear always tilted as if listening to something distant
  - a phone on which he likes to record what he hears
  - fingers stained with ink and colours

PERSONALITY TO READ IN THE FACE AND POSTURE:
  - soft-spoken in a world that rewards louder boys
  - patient, observant, quietly funny, emotionally perceptive
  - drawn to patterns others miss
  - caught between who he is and who his family hopes he will become

SHEET LAYOUT: one sheet, plain flat background, figures arranged in a grid.
  ROW 1 -- full-body turnaround: front, three-quarter, side, back.
  ROW 2 -- head studies, five expressions: neutral, delighted,
           listening intently, quietly amused, uncertain, absorbed.
  ROW 3 -- three action poses drawn from the character details above.

Consistent flat colour throughout. Same character in every figure.

PANEL ART ONLY. NO speech bubbles, NO captions, NO sound effects,
NO text, NO letters, NO numbers, NO labels, NO name tags, NO logos,
NO watermarks, NO panel borders. A character sheet with labels is unusable.
```

### `SHEET-KIKO` — Kiko

```
CHARACTER SHEET: Kiko, Kiko the Parrot.

Reference: match the pencil turnaround sketches in the Prayogtvisha character
bible. Keep the established proportions and face. Do not age the character up.

ESTABLISHED APPEARANCE (from the delivered comic -- treat as canon):
  - bright green body
  - red-orange beak
  - long tapering tail
  - pale eye ring
  - carries a twig in the workshop panels
  - breaks the panel frame when flying — the only element in the shipped comic permitted to cross a gutter

CHARACTER DETAILS (from the bible):
  - tilted head when judging humans
  - pecking wires despite being scolded daily
  - perched on bicycle handles or window grills

PERSONALITY TO READ IN THE FACE AND POSTURE:
  - curious the way some children are — not mischievous for its own sake, but genuinely unable to understand why anything should remain unexplored
  - tilts his head as if trying to solve people
  - sees and hears everything, then repeats it at the wrong time
  - behaves like a tiny witness, an unpaid assistant, an overinvolved roommate

SHEET LAYOUT: one sheet, plain flat background, figures arranged in a grid.
  ROW 1 -- full-body turnaround: front, three-quarter, side, back.
  ROW 2 -- head studies, five expressions: neutral, delighted,
           head tilted in judgement, alarmed, greedy, gone quiet.
  ROW 3 -- action poses: perched on a cart handle, mid-dive, wings full out
           in flight, landed with a small shiny object in the beak.

Consistent flat colour throughout. Same character in every figure.

PANEL ART ONLY. NO speech bubbles, NO captions, NO sound effects,
NO text, NO letters, NO numbers, NO labels, NO name tags, NO logos,
NO watermarks, NO panel borders. A character sheet with labels is unusable.
```

### `SHEET-CART` — the handcart

It appears in **every** comic panel and must not change shape between them.

```
PROP SHEET: Tara's handcart.

two-wheeled wooden handcart with a flat bed, a front rail and a single push handle, built from mismatched reclaimed planks
Note: Must be drawable from behind, from the side, empty and loaded. Its wheels must read as iron-rimmed wood in issue 1 so that 'better wheels' remains an open answer.

SHEET LAYOUT: one sheet, plain flat background.
  ROW 1 -- the empty cart from four angles: side, three-quarter front,
           three-quarter rear, straight from behind at the push handle.
  ROW 2 -- the cart LOADED: a stack of flat woven trays and canvas-strapped
           bundles of stitched cloth bags, roped nowhere, piled on the flat bed.
  ROW 3 -- detail studies: one iron-rimmed wooden wheel close up; the push
           handle; the front rail; a loose coil of jute rope lying beside a wheel.

The wheels must read clearly as iron-rimmed wood, NOT rubber or pneumatic --
'better wheels' has to stay an open answer for the worksheet.
Built from mismatched reclaimed planks: visibly homemade, sound, not decrepit.

PANEL ART ONLY. NO text, NO labels, NO dimension callouts, NO arrows,
NO speech bubbles, NO captions, NO logos, NO watermarks, NO borders.
```

---

## B. Panel prompts

18 panels, in order. Each names the sheets to reference. Do not paste character
descriptions back in — the session already holds them.

### Page 1

#### `P1`  ·  beat B1  ·  377 x 358 pt  (aspect 1.05:1)

```
PANEL P1. Reference sheets: SHEET-TAI, SHEET-TARA, SHEET-KABIR, SHEET-KIKO, SHEET-CART.
Aspect ratio 1.05:1 (377 x 358 pt). Framed panel.

SCENE:
  Tai's courtyard at early light. The handcart stands centre-right, loaded
  with a stack of woven trays and canvas-strapped bundles of stitched bags.
  Suvarna Tai is at frame right, cloth bag on her shoulder, reading glasses
  pushed up on her head, one hand raised toward the lane. Tara stands at the
  cart handle at frame left, one hand flat on the load, chin up, proud.
  Kabir sits on the low courtyard wall behind her, phone in hand, ear
  tilted. Kiko is perched on the cart handle. A coil of jute rope lies on
  the ground beside the near wheel — in frame, unlit, unremarked.

PLANTED DETAIL (must be visible, must NOT be emphasised or lit):
  the coil of rope beside the wheel (invariant N10)

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P2`  ·  beat B2  ·  286 x 233 pt  (aspect 1.23:1)

```
PANEL P2. Reference sheets: SHEET-TARA, SHEET-KIKO, SHEET-CART.
Aspect ratio 1.23:1 (286 x 233 pt). Framed panel.

SCENE:
  Low angle from behind the cart. Tara has both palms flat on the tailboard,
  back arched, one heel dug into the dirt, shoulder into it. The cart has
  not moved — the near wheel is still bedded in the same rut, and there are
  no motion lines anywhere in the panel. Kiko is on the handle above, head
  tilted, watching her strain.

CRITICAL DIRECTION:
  The absence of motion lines is the whole point of the panel. Do not add
  speed marks.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P3`  ·  beat B3  ·  285 x 233 pt  (aspect 1.23:1)

```
PANEL P3. Reference sheets: SHEET-TAI, SHEET-TARA, SHEET-CART.
Aspect ratio 1.23:1 (285 x 233 pt). Framed panel.

SCENE:
  Tai has crouched beside the near wheel, sari pallu gathered over one arm,
  and is pointing at the line where the iron rim meets the packed dirt. Tara
  is bent over beside her, following the finger. The rut, the grit and a
  small ridge of soil piled against the front of the wheel are all visible.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P4`  ·  beat B4  ·  195 x 232 pt  (aspect 0.84:1)

```
PANEL P4. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 0.84:1 (195 x 232 pt). Framed panel.

SCENE:
  Tight on Tara. Straightened up, one hand on her hip, the other turning an
  imaginary something over in the air. Eyes narrowed, not sulking — working.
  A pencil is stuck through her hair.

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P5`  ·  beat B5  ·  377 x 232 pt  (aspect 1.62:1)

```
PANEL P5. Reference sheets: SHEET-TARA, SHEET-KIKO, SHEET-TAI, SHEET-CART.
Aspect ratio 1.62:1 (377 x 232 pt). Framed panel.

SCENE:
  Wide. Tara has thrown her whole weight into the tailboard, both feet
  off-line behind her, and the cart has broken free — the near wheel is out
  of its rut, the trays have tipped back against the rail, and the first
  motion lines of the issue appear behind the wheels. Kiko is flapping up
  off the handle, indignant. Tai steps clear at frame right.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

### Page 2

#### `P6`  ·  beat B6  ·  172 x 190 pt  (aspect 0.91:1)

```
PANEL P6. Reference sheets: SHEET-TARA, SHEET-KABIR, SHEET-CART.
Aspect ratio 0.91:1 (172 x 190 pt). Framed panel.

SCENE:
  The lane out of the mohalla, unpaved. Cart rolling at a walking pace, Tara
  behind it with both hands on the tailboard, still pushing, face set with
  effort. Kabir walks alongside at frame right, half a step ahead, looking
  back at her hands rather than at the cart.

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P7`  ·  beat B7  ·  170 x 196 pt  (aspect 0.87:1)

```
PANEL P7. Reference sheets: SHEET-KABIR, SHEET-TARA, SHEET-KIKO, SHEET-CART.
Aspect ratio 0.87:1 (170 x 196 pt). Framed panel.

SCENE:
  Kabir in the near foreground, ear tilted in his signature listening
  attitude, eyes on the wheels. Behind him the cart and Tara continue at
  exactly the pace of the previous panel — same motion lines, same number,
  same length. Kiko rides the load.

CRITICAL DIRECTION:
  The motion lines must be IDENTICAL to P6's. The whole beat is that nothing
  changed.

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P8`  ·  beat B8  ·  228 x 190 pt  (aspect 1.20:1)

```
PANEL P8. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 1.20:1 (228 x 190 pt). Framed panel.

SCENE:
  Tara looking down at her own hands on the tailboard, the cart rolling on
  beneath them. Her expression is the one from P4 — working, not upset. The
  lane runs away behind her.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P9`  ·  beat B9  ·  172 x 243 pt  (aspect 0.71:1)

```
PANEL P9. Reference sheets: SHEET-TARA, SHEET-KIKO, SHEET-CART.
Aspect ratio 0.71:1 (172 x 243 pt). Framed panel.

SCENE:
  Outside a fair stall. Half the load is gone — a stack of trays now sits on
  the stall counter at frame left, and the cart bed behind Tara is bare
  boards. She has just given the tailboard the same one-handed shove as
  before and the cart has shot away from her, already a body-length off,
  tilting. Kiko clings to the rail with both feet and every feather out.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P10`  ·  beat B10  ·  252 x 243 pt  (aspect 1.04:1)

```
PANEL P10. Reference sheets: SHEET-KABIR, SHEET-TARA, SHEET-TAI, SHEET-CART.
Aspect ratio 1.04:1 (252 x 243 pt). Framed panel.

SCENE:
  Kabir centre, one hand toward the loaded trays on the stall counter and
  the other toward the empty cart, holding the comparison in the air between
  them. Tara at frame left, following his hands. Tai at frame right,
  counting bundles, half attending. The two objects being compared must both
  be clearly in frame on either side of him.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P11`  ·  beat B11  ·  149 x 243 pt  (aspect 0.61:1)

```
PANEL P11. Reference sheets: SHEET-TARA, SHEET-KIKO, SHEET-CART.
Aspect ratio 0.61:1 (149 x 243 pt). Framed panel.

SCENE:
  The cart crossing the lip where the dirt lane meets the tarred road — the
  join runs diagonally through the panel, grit and ruts on one side, smooth
  black tar on the other. Tara is pushing one-handed now, almost strolling.
  A cycle rickshaw with fat inflated tyres passes in the background,
  unremarked by anyone.

BACKGROUND DETAIL (visible, incidental, never the focus):
  the rickshaw's inflated tyres — the answer to worksheet Q1, in frame and never discussed (invariant N12)

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P12`  ·  beat B12  ·  290 x 123 pt  (aspect 2.37:1)

```
PANEL P12. Reference sheets: SHEET-KIKO, SHEET-CART.
Aspect ratio 2.37:1 (290 x 123 pt). OPEN panel -- no frame; subject sits on white with a clean silhouette edge.

SCENE:
  Kiko in flight, wings full out, breaking clear of any frame into open
  white and crossing what would have been the gutter. He is diving toward a
  glint on the tar below — a flattened bottle cap. Head cocked mid-dive.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P13`  ·  beat B13  ·  81 x 124 pt  (aspect 0.65:1)

```
PANEL P13. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 0.65:1 (81 x 124 pt). OPEN panel -- no frame; subject sits on white with a clean silhouette edge.

SCENE:
  Small open inset. Tara's head and shoulders only, eyes wide, mouth open —
  caught mid-shout. Same slot as the reference's furious-Tara inset.

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P14`  ·  beat B14  ·  271 x 383 pt  (aspect 0.71:1)

```
PANEL P14. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 0.71:1 (271 x 383 pt). Framed panel.

SCENE:
  Tara has thrown herself backwards on the handle, both heels skidding on
  the tar, the cart pitching down at the front as it stops dead. The stack
  of trays is still travelling — the whole stack has slid forward off its
  position and is riding up against the front rail, the topmost tray already
  tipping over it. Kiko is out of frame above. This is the panel the page is
  built around visually.

CRITICAL DIRECTION:
  Cart decelerating, cargo not. The two motions must read as separate: the
  cart's motion lines stop at the wheels, the trays' motion lines continue
  forward past them.

COMPOSITION CONSTRAINT: the renderer will place 1 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P15`  ·  beat B15  ·  164 x 261 pt  (aspect 0.63:1)

```
PANEL P15. Reference sheets: SHEET-KIKO, SHEET-TARA, SHEET-TAI, SHEET-CART.
Aspect ratio 0.63:1 (164 x 261 pt). Framed panel.

SCENE:
  Aftermath at the front of the cart. Trays and one canvas bundle piled hard
  against the front rail, one stitched bag on the tar. Tai has a steadying
  hand on the top tray, glasses still on her head. Kiko has landed on the
  rail with the bottle cap in his beak, entirely unrepentant.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P16`  ·  beat B16  ·  205 x 180 pt  (aspect 1.14:1)

```
PANEL P16. Reference sheets: SHEET-TAI, SHEET-TARA, SHEET-CART.
Aspect ratio 1.14:1 (205 x 180 pt). Framed panel.

SCENE:
  Tai down on one knee restacking the trays, looking up at Tara over the top
  of the stack. Reading glasses still on her head, never on her eyes. Warm,
  not scolding. This is the principle-naming panel and she should own the
  frame.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P17`  ·  beat B17  ·  205 x 183 pt  (aspect 1.12:1)

```
PANEL P17. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 1.12:1 (205 x 183 pt). Framed panel.

SCENE:
  Silent. Close on the coil of jute rope on the tar beside the cart wheel,
  with Tara's hand resting on it — not lifting it. The wheel rim and a patch
  of grit are in the same frame. No faces.

This is a SILENT panel -- it carries no lettering at all, so the
image must do all the work. Compose it to be read on its own.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

#### `P18`  ·  beat B18  ·  143 x 236 pt  (aspect 0.61:1)

```
PANEL P18. Reference sheets: SHEET-TARA, SHEET-CART.
Aspect ratio 0.61:1 (143 x 236 pt). OPEN panel -- no frame; subject sits on white with a clean silhouette edge.

SCENE:
  Tara from behind, over the shoulder, three-quarter back view, hand on hip,
  looking at the restacked cart. The reader stands where she stands. Her
  largest bubble on the page, tail running off the bottom edge. Same staging
  as the reference's closing panel.

COMPOSITION CONSTRAINT: the renderer will place 2 lettering element(s)
over this panel, flowing from the top. Leave the upper third
comparatively uncluttered -- keep faces and key action in the
lower two-thirds. Do NOT draw the lettering.

PANEL ART ONLY. NO speech bubbles, NO speech balloons, NO captions,
NO narration boxes, NO sound effects, NO onomatopoeia, NO text,
NO letters, NO numbers, NO signage lettering, NO logos, NO watermarks,
NO panel borders. Any shop board or sign described above is BLANK.
```

---

## C. Worksheet art

#### `W3-tara-kiko`  ·  page 3, bleeds off the right and bottom edges

```
Reference sheets: SHEET-TARA, SHEET-KIKO, SHEET-CART.

Tara and Kiko with the FINISHED cart, for the worksheet's bonus corner.
  - Tara: bleeds off the right and bottom edges, one hand on the finished cart handle, rope visibly lashed across the load
  - Kiko: on the cart rail with the bottle cap, overlapping the draw box border

The cart here is the SOLVED version -- the load visibly roped down across
the trays, better wheels. This is the only place the finished cart appears;
the comic never shows it. Confident, pleased, not smug.

Composed to bleed off the right and bottom edges of the page, so leave the
left and top edges of the artwork clean. Transparent background.

PANEL ART ONLY. NO speech bubbles, NO captions, NO text, NO letters,
NO numbers, NO arrows, NO labels, NO logos, NO watermarks, NO borders.
```

---

## Delivery checklist

- [ ] 5 sheets approved before any panel was generated
- [ ] 18 panel files named exactly `P1.png` … `P18.png`
- [ ] worksheet art named exactly `W3-tara-kiko.png`
- [ ] all files in `render/art/`
- [ ] **every file free of text, bubbles, captions and SFX** — spot-check all 19
- [ ] cart identical across all 18 panels
- [ ] 300 dpi minimum, aspect ratio per panel
- [ ] re-run `python3 render/build.py` and re-export; placeholders should be gone
