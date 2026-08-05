# Prayogtvisha Comic Generator

A reproducible pipeline that turns an NCERT chapter into a print-ready educational comic for **Prayogtvisha**, an Indian STEM education company.

Output is a 3-page A4 unit — two pages of comic plus a worksheet — submittable as a single sheet with the student's name on page 1.

**Current target:** NCERT Class 9 Science, *Exploration* (2026-27), Chapter 6 — "How Forces Affect Motion."
**Issue 1:** *TARA'S CART TROUBLE* — beat sheet, panel script, worksheet and rendered PDF, passing all 37 validators.

```bash
python3 pipeline/validate.py    # 37 rules. exit 0 = clean
python3 render/build.py         # panel-script.json -> render/comic.html
# then Chrome headless -> render/comic.pdf (see render/README-render.md)
```

---

## What this is

Three reference PDFs were supplied: a character bible, a draft design system, and one delivered comic. None of them is a specification — the design system is a draft whose title-font name is corrupted by a find-and-replace, the delivered comic complies with almost none of it, and neither says anything about a syllabus.

The pipeline's job is to turn that into something a machine can check. Every constraint that could be extracted was extracted into JSON with a stable ID; every place the sources disagreed was recorded rather than resolved; and every rule that could be executed was executed against the output.

The point is **not** that a model wrote a comic. The point is that the comic is checkable: 37 rules run over it, and if a bubble runs long, a colour drifts off-palette, a child character uses a term before the phenomenon has been shown, or a declared learning objective is served by no beat, the build says so by ID.

## Pipeline architecture

Six phases. Each writes a JSON artefact that later phases read; nothing is passed by convention.

```
                     ┌───────────────────────────────────────────────┐
   3 reference PDFs   │ 1  EXTRACT                                    │
   ────────────────▶  │    design-tokens.json    fonts, type, colour  │
                      │    characters.json       voice, visual, role  │
                      │    narrative-template.json  measured geometry │
                      └───────────────────┬───────────────────────────┘
                                          │
   NCERT Ch 6 concepts  ┌─────────────────▼───────────────────────────┐
   ──────────────────▶  │ 2  GROUND                                   │
                        │    ncert-ch6.json                           │
                        │    20 objectives · 6 misconceptions         │
                        │    7 activities · 17 terms · 16 hooks       │
                        └─────────────────┬───────────────────────────┘
                                          │
                        ┌─────────────────▼───────────────────────────┐
                        │ 3  AUTHOR                                   │
                        │    beat-sheet.json    18 beats -> LO/M ids  │
                        │    panel-script.json  per-panel copy + art  │
                        └─────────────────┬───────────────────────────┘
                                          │
                        ┌─────────────────▼───────────────────────────┐
                        │ 4  VALIDATE   pipeline/validate.py          │
                        │    LT (typography) · SY (syllabus) · ST     │
                        │    exit 1 on any error                      │
                        └─────────────────┬───────────────────────────┘
                                          │
                        ┌─────────────────▼───────────────────────────┐
                        │ 5  RENDER     render/build.py               │
                        │    comic.html -> comic.pdf (A4, 3 pages)    │
                        │    art/{panel}.png dropped in later         │
                        └─────────────────┬───────────────────────────┘
                                          │
                        ┌─────────────────▼───────────────────────────┐
                        │ 6  ILLUSTRATE render/image-prompts.md       │
                        │    character + prop sheets, then 18 panels  │
                        └─────────────────────────────────────────────┘
```

**Why the split matters.** Phase 3 never touches typography and phase 5 never touches copy. The panel script holds final copy; the renderer may line-break it and must never add, drop or reword a word. That contract (`renderer_contract` in `panel-script.json`) is what makes the output auditable — if the PDF says something the script does not, that is a bug, not a style choice.

| Artefact | Holds | Read by |
|---|---|---|
| `pipeline/design-tokens.json` | fonts, dual type scale, colour ramps, SFX colour map, lettering rules, 22 LT rules | validate, render |
| `pipeline/characters.json` | voice register, `would_say` / `would_not_say`, visual details, narrative role | authoring, image prompts |
| `pipeline/narrative-template.json` | measured panel geometry, arc shape, worksheet format, 13 invariants | authoring, render |
| `pipeline/ncert-ch6.json` | objectives, misconceptions, activities, key terms, assessment hooks, 13 SY rules | authoring, validate |
| `pipeline/beat-sheet.json` | `target_objectives`, 18 beats mapped to IDs, the three scope decisions | validate, render |
| `pipeline/panel-script.json` | per-panel composition, dialogue, SFX, narration, worksheet, asset manifest | validate, render, image prompts |

## How ambiguity was handled

This was the hardest part of the work and it is worth reading [ASSUMPTIONS.md](ASSUMPTIONS.md) before the code.

The sources conflict constantly. The standing rule:

> Where the draft design system (**SPEC**) and the delivered comic (**ASBUILT**) disagree, **encode both, default to ASBUILT, and log the conflict**. Never silently resolve.

A conflicted token carries both values and names its default, so a renderer reads `.value` and a reviewer can see what was overridden:

```json
{ "spec": "#243063", "asbuilt": "#003468", "default": "asbuilt",
  "value": "#003468", "conflict_id": "C2" }
```

Thirteen conflicts (`C1`–`C13`) are logged with a resolution, a confidence level, and whether the client must confirm. Highlights:

- **`C1` — the title font.** §01 is headed "MUKTA" but its metadata describes a single-weight-400 high-contrast ITF display serif, which Mukta is not. The same find-and-replace bug survives in §02 ("Mukta handles every typographic job that *Mukta* and Baloo 2 do not") and §04. A sentence cannot exclude itself, so Font 1's real name was overwritten document-wide. Resolved as **Rozha One**, which matches the surviving metadata exactly.
- **`C3` — three incompatible type scales.** §01/§07 say 80/56/44/36pt; §04 says 72/52/40/22pt; the A4 comic measures 45pt and 14pt. All three reconcile once you notice §04 was authored on a 16:9 slide canvas: `RENDER_SCALE_A4 = 595.276 / 960 = 0.62`. Three independent slots confirm it to within 3%.
- **`C6`/`C7` — one documented exception to the standing rule.** Font families default to SPEC, not ASBUILT, because the as-built faces are Canva-proprietary or — for all dialogue — unnamed Type3 vector outlines that cannot be identified at all. Defaulting to as-built would make the pipeline unbuildable. The exception is flagged, not quiet.

**Nothing was invented to fill a hole.** Four activity page references are `null` because they were not supplied. Nine derived navy stops were deliberately *not* re-derived from the as-built base, because that would have produced nine invented values wearing the label "measured". Eighteen gaps (`G1`–`G19`) record what is still missing.

One entry is a **design risk** rather than a discrepancy: **`R1`**, the grade-band mismatch. The only comic we have teaches materials at roughly Class 5–6; the target is Class IX. It is a structural and stylistic template only and supplies no pedagogical content. That is not a footnote — it changes what beats are even possible (see the Third Law section below).

## Scope: a chapter is a comic series, not one issue

Twenty learning objectives cannot fit eighteen panels. Attempting it produces coverage that is nominal rather than real.

So each issue declares 5–7 `target_objectives` and its `target_misconceptions` in its beat sheet, and **coverage is checked against that declared subset** (`SY012`). `SY012` also fails if any chapter objective is neither targeted nor explicitly deferred to a named issue, so the roadmap cannot silently lose one.

| # | Working title | Objectives | Misconceptions | Vehicle | Blocked by |
|---|---|---|---|---|---|
| **1** | **TARA'S CART TROUBLE** *(authored)* | LO-01, LO-08, LO-09, LO-10, LO-12, LO-13, LO-15 | M1, M6 | Handcart to the district fair | — |
| 2 | friction, surfaces, measuring force | LO-04, LO-11, LO-19, LO-20 | M4, M5 | `ACT-6.1` coin launcher, `ACT-6.2` spring balance | `G14`, `G15` |
| 3 | Newton's Third Law and systems | LO-17, LO-18 | M2 | two-body bookkeeping | force-arrow grammar |
| 4 | the three effects of force | LO-05, LO-06, LO-07 | — | Tai's bamboo and stitching work | — |
| 5 | F = ma, quantitatively | LO-02, LO-03, LO-14 | M3 | numerals, units, one equation | no equation lettering precedent |
| 6 | momentum | LO-16 | — | undecided | **`G12` — scope undefined** |

All 20 objectives and all 6 misconceptions are accounted for.

**Issue 1's story**, for context: Tara builds a handcart so Suvarna Tai can get the self-help group's stitched bags and woven trays to the district fair. The loaded cart will not move however hard she pushes; she shoves harder and it starts; then it rolls at a steady walking pace **while she keeps pushing** — and Kabir is the one who notices that the push has not changed and the cart is not speeding up. That is the central turn, not a side beat.

## The Third Law deferral

The brief for issue 1 offered a Newton's Third Law beat — Tara pushes off the cart handle and feels herself pushed back — and permitted it only if the beat sheet could carry misconception `M2` honestly. **It was deferred.** The reasoning matters because it generalises:

The proposed beat establishes that the force **pair** exists. It does not refute `M2`. `M2` is *"they cancel, so nothing should move"*, and refuting that requires a separate step: tallying forces **per body**. The push forward acts on the cart; the push back acts on Tara; so when you ask what moves the cart, you count only the forces on the cart. Feeling the push back does not deliver that step.

Stating "equal and opposite" without the non-cancellation tally is precisely the failure `SY007` exists to catch — it teaches `M2` instead of `LO-17`. Three further reasons are in `beat-sheet.json → third_law_deferral`: the issue already carries `M1` (counter-observational, and directed to be the central turn) plus `M6`; the tally needs labelled arrows on two separate bodies, which is new visual grammar with no precedent in the reference art; and a third-act coda gets roughly three panels in an eighteen-panel comic.

Issue 1 leaves **no residue**: beat B3 has Tai say the ground *"holds it back"*, deliberately never *"pushes back"*, so no half-statement of the Third Law is seeded.

## The validator system

37 executable rules in three families, plus 3 correctly skipped with stated reasons. Rules live as data in the JSON (`design-tokens.json → validators.rules`, `ncert-ch6.json → coverage_contract.rules`); `pipeline/validate.py` executes them.

| Family | Count | Checks |
|---|---|---|
| **LT** | 22 | typography and lettering — font allowlist, register minimums, palette membership, em-dash and semicolon bans, all-caps emphasis cap, SFX rules, word budgets, reflow locks |
| **SY** | 13 | syllabus and coverage — objective coverage by ID, misconception targeting, vocabulary ceiling, unit orthography, textbook-reference discipline |
| **ST** | 5 | structural coherence — panel IDs against measured geometry, declared counts against actual, beat/panel cross-references, data shape |

Every rule ID is permanent. So is every `LO-`, `M`, `KT-`, `AH-`, `ACT-`, `C`, `G` and `R` ID — renumbering silently invalidates every comic authored before the change.

### Rules added because running them found something

Writing rules is easy; running them is what finds defects. Five surfaced this way, all logged in `ASSUMPTIONS.md` rather than quietly patched:

- **`LT015` could not catch the defect it was written for.** It was created specifically to catch the delivered comic's shipped *"STEAL gets hot but bends.."* typo. Running it proved that impossible — "steal" is correctly spelled, so no dictionary flags it. A spellcheck is structurally incapable of catching a valid word used for another valid word. **`LT021`** (domain confusables: steal/steel, brake/break, weight/wait, …) is the rule class that actually works. Separately, the macOS system dictionary is a bare lemma list with no contractions or inflections, so the first run produced 25 false positives on every "pushes", "moved" and "it's".
- **`SY013` — balanced-force claims must be scoped to the instance.** Tai originally said *"The ground holds it back exactly as hard as you push."* True of that panel, but unscoped it licenses *friction always equals the applied force*, which makes acceleration impossible — and the comic **contradicts itself two panels later**, where Tara beats that same friction. Now *"holds it back **right now**, exactly as hard as you push."* `SY013` (warning) requires an instance qualifier on any such claim.
- **`LT022` — bubbles at the word ceiling are locked.** One bubble is exactly 20 words, which is legal but has zero headroom, and any layout pass rewording for fit would silently breach the budget. It now carries `reflow: "locked"`, and `LT022` requires that of any at-ceiling bubble — and warns if a lock is declared below the ceiling, so the marker cannot rot.
- **`ST005` — the harness must not die on bad input.** Adding `LT022` exposed a fault I had introduced: a bare string written into a dict-of-objects crashed three call sites and took the whole run down — exit 2, *zero findings reported*. A validator that dies on unexpected input is worse than no validator, because it reports nothing instead of one thing. A `registers()` guard now reports a bad shape as `ST005`.
- **`LT005` — the design system violates its own rule.** §07 says "no period after SFX"; §03 and §04 give the ambient specimen as `...tick... ...drip... ...rustle...`. The intent is "no *terminating full stop*", not "no ellipsis" — trailing breath-dots are structural to that register. `LT005` narrowed from `\.$` to `(?<!\.)\.$`.

Two Phase 1 defects were also caught by running: a generation target of `[5, 8]` lettering units per page sitting in the same file that measured **15** (`A22a`), and two type-scale values rounded to 13.6 where `22 × 0.62 = 13.64` and 22pt_ref *is* the register minimum — rounding below a minimum in breach of that file's own rounding rule (`A25`).

### Negative testing

**A rule that never fires is untested.** `SY013` and `LT022` were both run against a fixture carrying the pre-fix text to confirm they actually catch it. Both fired on the defective copy and both went silent on the corrected copy. Any new rule should get the same treatment.

## Image generation approach

No images are generated by this pipeline. `render/image-prompts.md` holds the prompts; a human runs them.

The approach is **consistency by session, not by prompt engineering**. Character and prop sheets are generated first in a single ChatGPT session, and the 18 panel prompts then inherit that context by reference rather than by re-describing every character in every prompt. Re-tagging a character's appearance eighteen times is how drift happens.

Every prompt specifies **panel art only — no speech bubbles, no text, no lettering of any kind**, because typography is applied by the renderer from the panel script. Art that arrives with baked-in text is unusable: it breaks the `renderer_contract`, it cannot be localised into Hindi, Marathi, Punjabi or Tamil (which the font system was chosen to support), and it cannot be validated.

The handcart gets its own prop sheet because it appears in every comic panel and must stay identical, loaded and empty, from three angles.

Art drops into `render/art/{panel_id}.png` and the placeholders disappear on the next export. No file needs editing.

## What is NOT done, and why

Stated plainly. Phases 4–6 were built against a **90-minute deadline**, in the priority order given, and the following was consciously left:

**Cut for time:**

- **No art.** Prompts only, as instructed. The renderer shows styled placeholders carrying each panel's composition text.
- **The Prayogtvisha logo is a text placeholder**, not the crest. No vector asset was supplied.
- **Lettering coordinates are computed by policy, not authored** (gap `G19`). The panel script has no balloon positions, so `build.py` decides them: bubbles flow from the top alternating sides, narration is a full-width caption box below the lettering, SFX takes the remaining space. It reads acceptably and a letterer will want to move things. Those coordinates belong in the panel script.
- **No answer key artefact** (`G18`), though 12 of 16 assessment hooks already carry an `expected_answer`.
- **`pipeline/validate.py` is a self-check harness, not production.** It executes the rule sets faithfully but a production implementation needs a real inflection-aware dictionary for `LT015` and a proper reporting format.

**Known defects, reported not hidden:**

- **Baloo 2 embeds as unnamed Type3 outlines.** Google Fonts serves it variable-only and Chrome's PDF printer paths variable instances. Glyphs are correct and print-faithful, but `LT009` cannot verify the family from the PDF. Fix: self-host a static instance. Same Type3 problem the as-built comic had (`A6`), different cause.
- **The masthead and worksheet banner do not fit their measured columns at 45pt** in Rozha One, which is wider than the as-built NF-PAGKAKI. Fitted to 39.5pt and 34.0pt, reported on every build.
- **`NB3` overhangs its panel frame.** It is 35 words — exactly the `A21` budget — in a 171pt panel that also carries a bubble. Given the choice between overhanging the frame and cutting the copy, the contract says overhang. Reported every build.
- **One of 28 lettering units (`P13`) does not survive into the PDF text layer.** P13 is an 81pt-wide open inset; the bubble does not fit it. Diagnosed, not fixed.

**Not attempted at all:**

- Print production specs — bleed, trim, safe area, CMYK (`G7`).
- Localisation, though the font system was chosen to support it.
- Issues 2–6.

**And the biggest open question is not technical.** `A20`: the cast stays at its depicted upper-primary age, for sound engineering reasons — the bible's sheets are the only art reference, and re-aging invalidates all of them. But the reader is 14–15. That is a market judgement, it is reversible now and expensive after art production, and it silently governs the art budget for every future issue. **Ask before art production starts.**

## Running it for a different chapter

The chapter-specific parts are exactly two files. Everything else is chapter-agnostic.

1. **Write `pipeline/ncert-<ch>.json`** following `ncert-ch6.json`'s shape: `chapter` metadata with prior-knowledge dependencies, `learning_objectives[]` (stable IDs, `core` or `enrichment`), `activities[]` (with `id_scope: "textbook"` vs `"internal"` — only textbook-scoped IDs may be cited to a student), `misconceptions[]` (each with a `narrative_beat_note` on how a beat could surface it), `key_terms[]` at grade vocabulary, `assessment_hooks[]`, and a `coverage_contract`. Do not invent page numbers; use `null` and log a gap.

2. **Write `pipeline/beat-sheet.json`** for the issue: declare 5–7 `target_objectives` and your `target_misconceptions`, defer every other chapter objective to a named issue, then write beats each declaring `serves_objectives` and `targets_misconceptions`. Reuse the arc *shape* from `narrative-template.json → pedagogical_arc` — pretext, claim, physical falsification, refinement, derailment, principle named late, solution withheld — but check `R1` first: that shape came from a Class 5–6 comic and does not transfer to counter-observational misconceptions.

3. **Write `pipeline/panel-script.json`** against the measured geometry in `narrative-template.json → page_layouts`. Panel IDs `P1`–`P18` map slot-for-slot; `ST001` fails if a bbox drifts.

4. **Run `python3 pipeline/validate.py`.** Fix errors. Warnings need a human decision, not a silent pass.

5. **Run `python3 render/build.py`** and export with Chrome. Read the FIT REPORT.

6. **Generate art** from `render/image-prompts.md` regenerated for the new panels, and drop it into `render/art/`.

Unchanged across chapters: `design-tokens.json`, `characters.json`, `narrative-template.json`, `validate.py`, `build.py`. If a new chapter forces a change to any of those, that is a signal the constraint was mis-generalised — log it.

---

## Documents

| File | Purpose |
|---|---|
| [CLAUDE.md](CLAUDE.md) | working context for future sessions — constraints, decisions, conventions |
| [ASSUMPTIONS.md](ASSUMPTIONS.md) | **read this** — every source discrepancy, resolution, confidence, and what needs client sign-off |
| [render/README-render.md](render/README-render.md) | how to build and export, and how to drop art in |
