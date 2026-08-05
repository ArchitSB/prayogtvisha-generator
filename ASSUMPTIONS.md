# ASSUMPTIONS

Every discrepancy found between the three reference PDFs, and how the pipeline resolves it.

**Sources**

| Key | Document | Status |
|---|---|---|
| **SPEC** | `Prayogtvisha design-system-draftv2.pdf` | draft |
| **ASBUILT** | `Tara's Tong Trouble Digital.pdf` | delivered work |
| **BIBLE** | `Characters_Prayogtvisha.pdf` | character brief |

**Standing rule.** Where SPEC and ASBUILT conflict, encode both, default to ASBUILT, log it here. Never silently resolve. One documented class of exception exists — font families (§A6) — because the as-built faces are proprietary or unidentifiable and defaulting to them would make the pipeline unbuildable.

Machine-readable mirror: `conflicts` in [pipeline/design-tokens.json](pipeline/design-tokens.json). IDs match (`C1`…`C13`).

Phase 2 added a fourth source: **SYLLABUS** — NCERT Class 9 Science *Exploration* (2026-27), Ch 6 "How Forces Affect Motion", encoded in [pipeline/ncert-ch6.json](pipeline/ncert-ch6.json). It is the sole source of pedagogical truth. ASBUILT is **structure and style only** and contributes no pedagogical content — see risk **R1**.

---

# DESIGN RISKS

Not source discrepancies. Structural risks that force an authoring decision.

## R1 · Grade-band mismatch between the structural template and the target syllabus — **first-class risk**

- **Source A says:** ASBUILT (*Tara's Tong Trouble*) teaches materials and their properties at roughly **Class 5–6** level. Measured: 6 lettering units on page 1, 14pt speech, 2–11 words per bubble, zero equations, zero numerals, zero symbols, zero diagrammatic panels, one abstraction spoken by an adult, and a protagonist drawn as an upper-primary child. Its pedagogical engine is *claim → immediate physical falsification → child restates the property with a "but"*, and every falsification is directly sensory: a mug leaks, a glass nearly shatters, a finger burns.
- **Source B says:** SYLLABUS targets **Class IX**, Chapter 6. It requires vector reasoning (`LO-03`), an algebraic relation `F = ma` (`LO-14`), net-force bookkeeping across a multi-body system (`LO-18`, textbook §6.7), and correction of misconceptions that are **counter-observational** — `M1` ("motion requires continuous force") is *confirmed* by everyday experience, because friction is always present and things really do stop.
- **Resolution:** ASBUILT is reclassified as a **structural and stylistic template only** — panel geometry, lettering conventions, narrative arc *shape*, worksheet format. Pedagogical alignment comes fresh from SYLLABUS. No back-mapping of the reference comic to an NCERT chapter was attempted, and none should be. Four consequences carry into Phase 3 as authoring decisions:
  1. **The core falsification beat does not transfer to `M1`.** A single household demonstration reinforces `M1` rather than refuting it. Two replacement beat structures are viable and are recorded in `ncert-ch6.json → misconceptions.M1.narrative_beat_note`: progressive reduction toward the frictionless limit (`ACT-6.1` extended), or the constant-velocity push where a continuous force yields no acceleration (`FEAT-RRR-112`). Enforced by validator `SY008`. The `N2`–`N5` invariants in `narrative-template.json` therefore hold for `M4`, `M3`, `M6` but **not** for `M1` or `M2`.
  2. **`M2` needs bookkeeping, not demonstration.** No experiment refutes "action and reaction cancel". The correction is naming two distinct bodies and tallying forces on each — an analytical move with no precedent in ASBUILT. Enforced by `SY007`.
  3. **The visual grammar does not exist yet.** Class IX force work needs labelled arrows whose direction and length carry meaning. ASBUILT contains no diagram, no arrow, no label — all its evidence is depicted physical action. This is new art design, not a restyling.
  4. **The bubble budget is probably too tight.** ASBUILT's longest bubble is 11 words and validator `LT016` warns above 14. Newton's Third Law cannot be stated with its load-bearing clause ("act on different bodies") inside that budget. Either raise the Class IX limit or split statements across bubbles and panels — but note that raising it changes lettering density, which changes panel geometry.
- **Confidence:** high *(the mismatch is measured, not inferred)*
- **Needs client confirmation:** **partially — both blocking decisions were taken in Phase 3, and one remains the top open question**
  1. **Cast age** — decided: cast stays at its depicted age; the *reasoning register* ages up instead. See **§A20**, which is the single highest-value open client question in this document.
  2. **Bubble word budget** — decided: dialogue ceiling 20 words, formal statements moved to narration boxes at 35 words. See **§A21**.
  3. **Consequences 1 and 2** (M1 not demonstrable, M2 needs bookkeeping) are now honoured in `beat-sheet.json`: the M1 beat uses `failure_mode: constant_velocity_case`, and the Third Law is deferred rather than shipped half-stated. See **§A26**.
  4. **Consequence 3** (no arrow grammar) is partially mitigated: labelled force arrows are introduced in the worksheet bonus box, where the student draws them, rather than on a comic page. Still unresolved for issues 3 and 5.

---

## A1 · Title font is Rozha One, not Mukta — `C1`

- **Source A says:** SPEC §01 is headed "MUKTA — Title", and its §04 scale summary says "Mukta handles all comic titles and mastheads."
- **Source B says:** The same §01 metadata block describes Indian Type Foundry (Ahmedabad, est. 2009, co-founded Satya Rajpurohit), "Devanagari-influenced high-contrast serif", "Single weight (400)", "Display only". Mukta is an Ek Type (Mumbai) mono-linear humanist sans with 7 weights — every one of those attributes is wrong for it. ASBUILT uses a third thing entirely: `NF-PAGKAKI-Full` at 45pt.
- **Resolution:** The title family is **Rozha One** (ITF, single weight 400, high-contrast Devanagari + Latin display serif, Google Fonts, SIL OFL 1.1) — it matches the surviving metadata exactly. §01's *name string* is find-and-replace corruption, confirmed by the same bug surviving in §02 ("Mukta handles every typographic job that **Mukta** and Baloo 2 do not") and §04 ("**Mukta** handles all heading and body roles; … **Mukta** handles all comic titles"). A sentence cannot exclude itself; Font 1's real name was overwritten document-wide.
- **Confidence:** high
- **Needs client confirmation:** no *(operator-confirmed)*

## A2 · Primary navy — spec vs as-built — `C2`

- **Source A says:** SPEC §05 — Navy 700 `#243063` is the primary base, with nine tints/shades "mathematically derived" from it.
- **Source B says:** ASBUILT uses `#003468` for every navy element measured — p1 masthead, p3 banner, p3 exercise headings, p3 table chip fills, p3 "BONUS:".
- **Resolution:** Two separate tokens, not a choice. `navy.spec = #243063`, `navy.asbuilt = #003468`. **Default to `navy.asbuilt`** for rendering; overridable via `render.source_preference` or per-token. SPEC is a draft, ASBUILT is delivered work.
- **Confidence:** high *(both values directly measured)*
- **Needs client confirmation:** no *(operator-directed)*

### A2a · The nine derived navy stops were not re-derived — `G8`

- **Source A says:** SPEC gives a full 10-stop ramp derived from `#243063`.
- **Source B says:** ASBUILT exposes only the base, `#003468`. The other nine stops never appear in the comic.
- **Resolution:** Encoded the SPEC ramp intact as `ramp_spec` and a one-entry `ramp_asbuilt`. **Deliberately did not re-derive** the other nine from `#003468` — that would invent nine values and present them as measured. A build defaulting to the as-built base currently borrows the spec ramp for the other stops and accepts a hue shift.
- **Confidence:** high *(that the gap exists)*
- **Needs client confirmation:** **yes** — either supply a re-derived as-built ramp or confirm the hue shift is acceptable.

## A3 · Type scale — §04 tokens plus a render scale factor — `C3`

- **Source A says:** Three incompatible size sets. SPEC §01 + §07: masthead 80 / chapter 56 / issue 44 / act 36pt. SPEC §04 token table: `--t-masthead` 72 / `--t-ch-title` 52 / `--t-arc-title` 40 / `--t-speech` 22pt.
- **Source B says:** ASBUILT, measured on A4 (595.276 × 841.89pt): masthead 45pt, all dialogue 14pt, SFX 30.4pt, worksheet body 18pt.
- **Resolution:** §04 was authored on a **16:9 slide canvas (960 × 540pt)**; §01/§07 are the display-only title register. Keep §04 canonical at that reference canvas and apply a named constant at A4 render — `RENDER_SCALE_A4 = 0.62`, derived as `595.276 / 960 = 0.620079`. Never inline the number. Three independent slots corroborate:

  | Token | pt_ref | × 0.62 | ASBUILT measured | Δ |
  |---|---|---|---|---|
  | `--t-speech` | 22 | 13.6 | 14.0 | +2.6% |
  | `--t-masthead` | 72 | 44.6 | 45.0 | +0.8% |
  | `--t-sfx-lg` | 48 | 29.8 | 30.4 | +2.1% |

  The `--t-sfx-lg` row was not part of the original derivation — it fell out afterwards and is independent confirmation. Note the discarded §01/§07 set predicts a 49.6pt masthead against 45pt shipped, further evidence §04 is the right baseline. §01/§07 retained as `deprecated_title_scale` for traceability. Per the standing rule, `pt_a4` defaults to the measured ASBUILT value where one exists; the deltas are inside rounding noise either way.
- **Confidence:** high *(arithmetic derivation, three corroborating slots)*
- **Needs client confirmation:** no

## A4 · Lettering — hybrid convention — `C8`, `C9`

- **Source A says:** SPEC §07 — speech is sentence case; emphasis is "Mukta Bold, **not a size increase**"; double-dash `--` not em-dash; no semicolons; whispers end in breath marks `...`.
- **Source B says:** ASBUILT does the opposite for emphasis and punctuation: emphasis is ALL CAPS exclusively, with no bold span anywhere in three pages ("different PROPERTIES!", "tong NOW!!!!", "WAIT!! Steel can be hammered!", "And BENT…", "Kiko WANTS!!", "Hmm.. WOOD keeps away heat but breaks…"); zero double-dashes; trailing `..` and `...` used interchangeably; exclamation marks stacked up to four.
- **Resolution:** **Hybrid.** Enforce SPEC punctuation as hard machine checks — reject em-dash (`LT001`), reject semicolon (`LT002`), require `--` for interruptions — because those are unambiguous and testable. Allow ALL CAPS on stressed words as house emphasis, capped at 2 words per bubble (`LT003`), since that is what shipped and it is standard in Indian children's comics. Permit trailing `..` and stacked `!` as observed; warn above three `!` (`LT004`) rather than failing. Bold-span emphasis stays available but is never required. Emphasis may never change point size (`LT013`) — that part of §07 is uncontested.
- **Confidence:** medium *(judgement call, not derivable from either source)*
- **Needs client confirmation:** **yes**

## A5 · Suvarna Tai is Tara's grandmother, addressed as "Maa" — `C13`

- **Source A says:** BIBLE — "Widowed young, she raised Tara"; leader of the women's self-help group; "part storyteller, part city newspaper, part accidental mentor" to Tara *and* Kabir. Reads as though she could be a mother, or an unrelated community elder.
- **Source B says:** Three sources agree she is a grandmother. SPEC §07 SFX key: "**Grandma** = Sari Orange". SPEC §04 sample string: "**Grandmother** held the cup with both hands." ASBUILT art: a grey-haired older woman in reading glasses. ASBUILT dialogue has Tara say "But **maa**.." and the p3 worksheet says "what Tara, Kiko and **Maa** discovered".
- **Resolution:** **One character**: Suvarna Tai, Tara's grandmother, who raised her. "Maa" is affectionate address, not a literal claim of motherhood — normal in Indian family usage. Do **not** add a fourth human character. Cast is exactly Tara, Suvarna Tai, Kabir, Kiko. SFX colour key: Suvarna Tai = Sari Orange `#DD663B`.
- **Confidence:** high *(three corroborating sources)*
- **Needs client confirmation:** no

## A6 · Font families default to SPEC, not ASBUILT — exception to the standing rule — `C1`, `C6`, `C7`

- **Source A says:** SPEC — Rozha One (titles), Mukta (body), Baloo 2 (SFX). All three on Google Fonts under SIL OFL 1.1.
- **Source B says:** ASBUILT embeds six faces, none of them those: `NF-PAGKAKI-Full` (masthead, 45pt), `Baloo-Regular` (worksheet, v1 not v2), `CanvaSchoolFontRegular` (the SWOOSH, 30.4pt), `BryndanWrite` (in-art "GENERAL STORE"), `ComicSansMS` (in-art "JEWELLERY CORNER"), and **unnamed Type3 vector outlines** for all dialogue.
- **Resolution:** **Default to SPEC here, against the standing rule**, for three reasons: `NF-PAGKAKI-Full` and `CanvaSchoolFontRegular` are Canva-platform proprietary — not licensable, not on Google Fonts; the dialogue face is embedded as vectorised outlines that carry no family name, so it is unidentifiable *by construction* and cannot be defaulted to at all; `Comic Sans MS` is a Microsoft core font. Defaulting to as-built would make the pipeline unbuildable. Full as-built inventory retained under `fonts.asbuilt_inventory` for forensics, and every one of the six is on the `fonts.forbidden` list with an allowlist check (`LT009`).
- **Confidence:** high *(that as-built is unusable)* / medium *(that Mukta is what they'd have used for dialogue given the choice)*
- **Needs client confirmation:** **yes** — specifically: is `Mukta` the intended dialogue face, and should the shipped comic be re-lettered to v2 or left as a legacy artefact?

## A7 · Dialogue ink colour — `C4`

- **Source A says:** SPEC — `text_primary` is Navy 800 `#1D264F`; `--outline-color` / ink is Hair Dark `#444243`.
- **Source B says:** ASBUILT uses three different near-blacks for dialogue across three pages: `#231F20` (most p2 bubbles), `#232323` (p2 "Watch it!", all p3 body), `#000000` (all p1 bubbles, p2 tier-3 bubbles).
- **Resolution:** Default to `#231F20` as the most frequent as-built value. Flagging rather than resolving: three near-identical blacks across three pages looks like three separate lettering passes, not a decision.
- **Confidence:** medium
- **Needs client confirmation:** **yes** — pick one dialogue ink.

## A8 · Panel and box frame stroke — `C5`

- **Source A says:** SPEC §08 — `--stroke-comic: 3px solid #444243`; `--r-comic: 4px` radius on panels.
- **Source B says:** ASBUILT's only measurable vector frames — the p1 student-info box and the p2 tier-3 collage frames — are **4.5pt solid `#000000`, square corners (0 radius)**.
- **Resolution:** Default to as-built (4.5pt, `#000000`, square). Caveat: most panel borders in the shipped comic are **baked into the raster artwork** and cannot be measured, so this generalises from three vector frames.
- **Confidence:** medium *(small sample)*
- **Needs client confirmation:** **yes**

## A9 · Worksheet register is absent from SPEC — `C10`

- **Source A says:** SPEC has no worksheet surface at all — no register, no sizes, no colours. Its nearest neighbours are the presentation tokens, which do not fit (`--t-pres-body` 22pt_ref → 13.6pt at A4 vs 18pt measured).
- **Source B says:** ASBUILT p3 is a fully-formed worksheet: banner 45pt, exercise headings 20pt, body/questions/chip labels/row labels all 18pt, folio 15pt, and its own blues `#8AC0EF` (row labels) and `#9CC3E6` (column rules, BONUS box border).
- **Resolution:** Gap, not a conflict — as-built is the only source. Defined a new `worksheet` surface and `type_scale.worksheet` register (`--w-banner`, `--w-ex-heading`, `--w-sub`, `--w-chip-label`, `--w-row-label`, `--w-body`) entirely from measurement. `#8AC0EF` and `#9CC3E6` have no palette equivalent — the nearest token, Blue Blouse `#377BBF`, is far darker.
- **Confidence:** high *(measurements)* / low *(that these were deliberate design decisions)*
- **Needs client confirmation:** **yes** — add a light-blue ramp to the design system, or restate worksheets in `--navy-300` / `--blue-blouse`?

## A10 · Page format is absent from SPEC — `C11`

- **Source A says:** SPEC never states a page size, bleed, trim, safe area, colour space or minimum raster resolution.
- **Source B says:** ASBUILT is A4 portrait, 595.276 × 841.89pt, 3 pages, margins measured at left 12.4 / right 12.5 / top 10.5 / bottom 10.4pt. No bleed marks.
- **Resolution:** Adopt A4 portrait with a 12.4pt margin as the comic and worksheet format. The 0.62 scale factor in §A3 depends on this.
- **Confidence:** high
- **Needs client confirmation:** no *(but print specs are still missing — `G7`)*

## A11 · No skin-tone or neutral ramp — `C12`

- **Source A says:** SPEC's palette is Navy ×10, Amber ×10, and six tertiaries. No skin tones, no greys.
- **Source B says:** SPEC's *own* §08 illustration callouts annotate `#F5A693`, `#FFB9A5`, `#626368`, `#7C716F`, `#D9D2E8`, `#F7E08A` — colours the palette does not tokenise. ASBUILT illustrations use them throughout.
- **Resolution:** Recorded under `color.illustration_only_observed`, explicitly **not** tokens and not valid for lettering or UI. Colourists currently work outside the palette.
- **Confidence:** high
- **Needs client confirmation:** **yes** — add a skin-tone and neutral ramp.

---

## SPEC-internal contradictions

These are SPEC disagreeing with itself, with no ASBUILT evidence either way.

## A12 · Version label

- **Source A says:** Page header — "DESIGN SYSTEM · v2". Filename says `draftv2`.
- **Source B says:** Page footer — "Kiko & Friends Design System **v5.0**". §03's comparison table is titled "Baloo 2 vs Rajdhani (v3.1)" and labels its own column "Baloo 2 (**v5.0**)".
- **Resolution:** Treated as one revision, called "draft v2" after the filename. Recorded verbatim in `sources.spec.self_labelled_version`.
- **Confidence:** low
- **Needs client confirmation:** **yes** — which version number is real? Also: is the system called "Prayogtvisha" or "Kiko & Friends"? The footer and the type-scale samples ("KIKO & FRIENDS" as the masthead specimen) suggest the design system was authored for a differently-branded product.

## A13 · SFX minimum size

- **Source A says:** §03's section header — "**28PT MINIMUM**".
- **Source B says:** §07's Baloo 2 register — "**Minimum 22pt.** Below 22pt Baloo 2's rounded terminals blur at print resolution." §04's lowest SFX token, `--t-sfx-ambient`, is 22pt.
- **Resolution:** 22pt_ref (13.6pt at A4). It is the only figure stated as a *rule*, and it matches the token table against §03's header. 22–27pt_ref is legal but should be ambient weight 400.
- **Confidence:** medium
- **Needs client confirmation:** no

## A14 · Panel-action SFX size

- **Source A says:** §03 specimen — "Medium 500 · Action tag · **28pt**".
- **Source B says:** §04 token table — `--t-sfx-sm`: "Baloo 2 Medium · **30pt** · Panel action".
- **Resolution:** 30pt_ref. §04 is the token table and §A3 made it canonical.
- **Confidence:** medium
- **Needs client confirmation:** no

## A15 · What weight 500 means

- **Source A says:** §03 — weight 500 is an "Action tag"; weight 400 is "Ambient sound".
- **Source B says:** §07 — "Medium 500 for **ambient** sounds. Regular 400 for the quietest effects."
- **Resolution:** §03's reading (500 = action, 400 = ambient) — it is the register's own specimen table. The intensity *ordering* is identical either way, so nothing downstream depends on this.
- **Confidence:** high *(low impact)*
- **Needs client confirmation:** no

## A16 · Gujarati script variant name

- **Source A says:** §02 designer credits — "Noopur Datye + Pallavi Karambelkar (Gujarati/**Mukta Vaani**)".
- **Source B says:** §02's specimen card labels the same cell "**Mukta Bhai**".
- **Resolution:** Mukta Vaani — it is what Google Fonts ships.
- **Confidence:** high
- **Needs client confirmation:** no

---

## ASBUILT defects — do not propagate

Not conflicts. Errors in the delivered comic that the pipeline must not reproduce.

## A17 · "STEAL" for "STEEL"

- **Source A says:** ASBUILT p2, Tara's summation panel — "**STEAL** gets hot but bends.."
- **Source B says:** Every other reference to the material, including the p3 worksheet table row, spells it STEEL.
- **Resolution:** Typo in delivered work. Validator `LT015` (spellcheck, en-IN + project glossary) exists specifically to catch this class of error.
- **Confidence:** high
- **Needs client confirmation:** no *(worth telling them it shipped)*

## A18 · Spec registers never exercised in production

- **Source A says:** SPEC defines a narration-box register (`--t-narration`, rectangular boxes, navy or amber border) and a whisper register (`--t-whisper`, Mukta Light 300, dashed border, progressive shrink to breath marks).
- **Source B says:** ASBUILT uses **neither**. All 21 lettering units across 3 pages are speech balloons. There are no narration boxes and no whispers. There is also exactly **one** SFX in the whole comic ("SWOOSH"), and it is not colour-coded to any character, so the §07 SFX colour map is entirely unverified in production.
- **Resolution:** Encoded both registers from SPEC and marked them `asbuilt_note: unused`. Generated comics may use them, but there is no house precedent for how they look.
- **Confidence:** high
- **Needs client confirmation:** **yes** — is a narration box wanted at all? Its absence in the shipped comic is arguably a deliberate pedagogical choice (see `narrative-template.json` → `all_science_is_dialogue`).

## A19 · Kiko's pronoun

- **Source A says:** BIBLE opens with "it" — "one wing bent awkwardly", "others said **it** would not survive", "**It** is endlessly fascinated by…".
- **Source B says:** The same page switches to "he" and stays there — "**he** sits near her without fuss", "**he** becomes louder than everyone else", "**He** often tilts his head", "**He** often says what no one wants to say aloud."
- **Resolution:** **he/him**, the dominant and later usage. Also noted: "Kiko follows Tara because **she** sees it as something worth investigating" is garbled — from context it means Kiko sees *Tara* as worth investigating.
- **Confidence:** medium
- **Needs client confirmation:** **yes** — low stakes, but it should be consistent in a children's title.

---

## Open gaps — nothing in any source to reason from

| ID | Gap |
|---|---|
| `G5` | No leading, tracking, balloon padding or column measure anywhere in SPEC. The renderer must invent them. |
| `G7` | No print production specs: bleed, trim, safe area, CMYK/spot behaviour, minimum raster resolution. |
| ~~`G9`~~ | **RESOLVED in Phase 2.** Was: no NCERT grade, subject or chapter mapping in any source. Target is now NCERT Class 9 Science *Exploration* (2026-27) Ch 6 "How Forces Affect Motion", encoded in `pipeline/ncert-ch6.json`. Resolved by supplying a syllabus, **not** by back-mapping the reference comic — that was explicitly ruled out and would have been wrong on grade band. The grade-band consequence is now tracked as risk `R1`. |
| `G3` | Blue Blouse `#377BBF` and Sari Purple `#9867AB` have no character owner in the SFX map. |
| `G10` | Kabir does not appear in the shipped comic at all. No precedent for how he is drawn, lettered or written in production. |
| `G11` | Brand name is spelled "Prayogtvisha" (logo, filenames) and "Prayog Tvisha" (SPEC cover). Pick one. |

## A20 · Cast stays at its depicted age; the reasoning register ages up — **highest-value open client question**

- **Source A says:** BIBLE and ASBUILT depict Tara as an upper-primary child — plaits, school shirt and skirt, upper-primary proportions across four turnaround poses. It is the only art reference that exists.
- **Source B says:** SYLLABUS targets Class IX. The reader is 14–15. A protagonist drawn three or four years younger than the audience is a mismatch that the art, not the writing, will be judged on.
- **Resolution:** **Keep the cast at its depicted age. Do not age them up.** Three reasons: the bible's character sheets are the only art reference available, and re-aging invalidates all of them, which makes character-consistent image generation unbuildable in this pass; Indian educational comics routinely run characters younger than the reader; and the decision is cheaply reversible later, whereas regenerated art is sunk cost. What ages up is the **reasoning register, not the drawing** — Tara must reason mechanistically rather than merely observe. "It moved" is upper-primary; "it moved because my push finally beat the friction" is Class IX. The authoring rule and four worked before/after examples are in `beat-sheet.json → decision_1_cast_age`, and every Tara line in `panel-script.json` was written against it.
- **Confidence:** medium *(the engineering argument is strong; the audience-fit argument is unresolved and not ours to settle)*
- **Needs client confirmation:** **YES — this is the single highest-value open question in this document.** It is the one decision here that is a market judgement rather than a technical one, it is reversible now and expensive later, and it silently governs the art budget for every future issue. Ask before art production starts, not after.

## A21 · Dialogue budget raised to 20 words; formal statements moved to narration boxes — `C8`, `C9`

- **Source A says:** ASBUILT's longest bubble is 11 words, and the Phase 1 validator `LT016` warned above 14. ASBUILT contains **zero** narration boxes — all 21 lettering units are speech (§A18).
- **Source B says:** SYLLABUS statements carry load-bearing clauses that cannot survive being compressed into a child's bubble. "Unless a net force acts on it" and "the action and reaction forces act on different bodies" are not optional decoration; dropping them teaches the misconception.
- **Resolution:** Do **not** inflate the dialogue budget to fit formal physics. Split the registers instead:
  - **Dialogue** — ceiling raised 14 → **20 words** (`LT016`, now `error` not `warning`). Carries observation, comparison and mechanism in the character's own voice.
  - **Narration boxes** — the existing `--t-narration` register (Mukta Regular 400, 20pt_ref / 12.4pt A4, rectangular box, navy or amber border), budget **35 words** (`LT018`), container enforced (`LT019`), max one per panel (`LT020`) and three per comic.
  - **Adult dialogue** — the plain-words version of the principle, which is what a child actually remembers.
  - Page count stays at 3. Content is constrained to fit the pages, not the reverse.
- **Consequence:** this **deliberately breaks template invariant `N11` ("all science is dialogue")**. That invariant held because Class 5–6 material fits in a child's mouth. It does not survive Class IX. Recorded in `beat-sheet.json → decision_2_narration` and against `N11` in `arc_mapping.invariants_honoured`.
- **Side effect:** §A18 said the narration and whisper registers had no house precedent. Narration now does — three boxes in issue 1. Whisper still does not.
- **Confidence:** medium *(judgement call; the register split is sound, the exact numbers are not derivable)*
- **Needs client confirmation:** **yes** — 20 and 35 are chosen, not derived, and narration boxes change the look of the page.

## A22 · A chapter maps to a comic series, not one issue — coverage is scoped per issue

- **Source A says:** `ncert-ch6.json` carries 20 learning objectives and 6 misconceptions, and `SY002`/`SY003` as written in Phase 2 required every core objective to be covered.
- **Source B says:** ASBUILT's format is 3 pages, 18 panels, ~21 lettering units. Twenty objectives cannot fit that, and attempting it would produce coverage that is nominal rather than real.
- **Resolution:** A chapter maps to a comic **series**. Each issue declares `target_objectives` (5–7) and `target_misconceptions` in its beat sheet, and Phase 4 checks coverage against **that declared subset**, not the chapter. Added `SY012` to enforce the subset discipline, and re-scoped `SY002`/`SY003` to `per issue`. `SY012` also fails if any chapter objective is neither targeted nor explicitly deferred, so the roadmap cannot silently lose one. Issue 1 declares LO-01, LO-08, LO-09, LO-10, LO-12, LO-13, LO-15 and M1, M6; the remaining 13 objectives and 4 misconceptions are assigned to proposed issues 2–6 in CLAUDE.md.
- **Confidence:** high
- **Needs client confirmation:** no *(operator-directed)* — but the **issue roadmap itself** needs review, since it commits the series shape.

### A22a · Phase 1 defect: a generation target that contradicted its own measurement

- **Source A says:** `narrative-template.json → lettering_budget.by_page` measured ASBUILT at 6 units on page 1 and **15** on page 2.
- **Source B says:** the same file's `targets_for_generation.lettering_units_per_comic_page` declared **[5, 8]** — a range that does not contain its own measurement.
- **Resolution:** My error in Phase 1, caught by running the Phase 3 structural check. Corrected to **[6, 20]**, with `lettering_units_per_panel_max: 2` added, since unit count scales with panel count and page 2 has more than twice page 1's panels. Issue 1 measures 9 units on page 1 and 19 on page 2, both inside the corrected range.
- **Confidence:** high
- **Needs client confirmation:** no

## A23 · The design system's own SFX specimen violates the design system's own SFX rule — `LT005`

- **Source A says:** SPEC §07 — "**No period after SFX.**"
- **Source B says:** SPEC §03 and §04 give the ambient SFX specimen as "**...tick... ...drip... ...rustle...**" and the token `--t-sfx-ambient` samples the same string. Every one of those ends in a period.
- **Resolution:** The rule's intent is "no *terminating full stop*", not "no ellipsis" — trailing breath-dots are structural to the ambient register, exactly as they are for whisper balloons ("ending in breath marks ( ... )", §07). Narrowed `LT005` from `\.$` to `(?<!\.)\.$`. Found by running the rule against issue 1's ambient SFX `...creak...`, which the original pattern rejected.
- **Confidence:** high
- **Needs client confirmation:** no

## A24 · `LT015` cannot catch the defect it was written for — `LT021` added

- **Source A says:** Phase 1 created `LT015` (spellcheck) specifically to catch ASBUILT's shipped "**STEAL** gets hot but bends.." typo (§A17).
- **Source B says:** Running it proved it cannot. "Steal" is correctly spelled, so no dictionary flags it. A spellcheck is structurally incapable of catching a valid word used for another valid word.
- **Resolution:** Added `LT021`, a domain-confusable check (steal/steel, brake/break, weight/wait, loose/lose, than/then, there/their, its/it's) at `warning` severity, which is the rule class that actually catches that defect. `LT015` retained for genuine misspellings, with its limitation recorded on the rule. Two separate notes: the macOS system dictionary is a bare lemma list with no contractions and no inflected forms, so a naive implementation reports every "pushes", "moved" and "it's" as an error — 25 false positives on first run. The harness now splits contractions and strips suffixes. A production implementation needs a real inflection-aware dictionary, not this.
- **Confidence:** high
- **Needs client confirmation:** no

## A25 · Rounding defect in the Phase 1 type scale — `LT010`

- **Source A says:** `design-tokens.json → canvas.rounding` — "Round scaled sizes to 1dp. **Never round below a register minimum.**"
- **Source B says:** the same file set `--t-sfx-ambient` and `--t-speech` `pt_a4_spec` to **13.6**, while 22pt_ref × 0.62 = **13.64** and the speech/SFX register minimum is 22pt_ref. Both rounded *below* the minimum, breaking the file's own rule.
- **Resolution:** My error in Phase 1, caught by `LT010` on issue 1's `...creak...`. Corrected to **13.7** with a `rounding_note` on both tokens, and `minimum_pt_a4` corrected to 13.7 on the speech and SFX registers. Small in magnitude and real in kind — it is exactly the class of defect a validator exists to catch, and it was only found because the ambient register was used in production for the first time.
- **Confidence:** high
- **Needs client confirmation:** no

## A26 · Newton's Third Law deferred out of issue 1 — `M2`

- **Source A says:** The Phase 3 brief offered a Third Law beat — Tara pushes off the cart handle and feels herself pushed back — and permitted it *only if* the beat sheet could carry M2's two-body bookkeeping honestly.
- **Source B says:** It cannot, in this issue. The proposed beat establishes that the force **pair** exists; it does not refute M2. M2 is "they cancel, so nothing should move", and refuting it needs the separate step of tallying forces per body — the push forward acts on the cart, the push back acts on Tara, so when you ask what moves the cart you count only the forces on the cart. Feeling the push back does not deliver that step.
- **Resolution:** **Deferred to proposed issue 3**, with LO-17, LO-18 and M2 together, where hooks AH-05 and AH-10 already live. Four reasons, in `beat-sheet.json → third_law_deferral`. The decisive one: stating "equal and opposite" without the non-cancellation tally is precisely the failure `SY007` exists to catch, so shipping the beat without the tally would teach M2 rather than LO-17. Issue 1 leaves no residue — beat B3 phrases friction as "the ground **holds it back**", deliberately never "pushes back", so no half-statement of the Third Law is seeded.
- **Confidence:** high
- **Needs client confirmation:** no *(the brief explicitly invited the deferral)*

## A27 · SFX density raised well above the measured reference

- **Source A says:** ASBUILT contains exactly **one** SFX in three pages ("SWOOSH"), and it is not colour-coded to any character. Four of the design system's five SFX intensity levels are unexercised (§A18).
- **Source B says:** Issue 1 uses **five** SFX across two comic pages, at four of the five levels, each colour-coded to its acting character per §07.
- **Resolution:** Deliberate deviation, recorded in `beat-sheet.json → budgets.deviations_from_reference`. Five across two pages is ordinary comic density and it puts the design system's SFX register into production for the first time. `sfx_density` in `narrative-template.json` was recorded as a measured observation, not an invariant, so nothing is violated — but the reference gives no house precedent for how dense is too dense.
- **Confidence:** medium
- **Needs client confirmation:** **yes** — a letterer's call, and cheap to change.

## A28 · Assessment hooks adapted and one added

- **Source A says:** `ncert-ch6.json` declared `AH-02` with columns SITUATION / FORCES ACTING / NET FORCE / WHAT THE OBJECT DOES.
- **Source B says:** The Phase 3 brief specified the worksheet table as SITUATION / FORCES ACTING / **BALANCED OR UNBALANCED** / WHAT HAPPENS.
- **Resolution:** The hook is a pattern; the issue instance specialises it. Recorded as `hook_variant_note` on the worksheet rather than editing `AH-02`, since the hook is reused by later issues. Separately, `AH-16` was **added** — the "could ONE change fix both problems?" trade-off question, which is the structural mirror of the reference worksheet's "Could you use the SAME material for both parts?" and had no existing hook. Written generalised so later issues can reuse it. Inventory updated to 16 hooks.
- **Confidence:** high
- **Needs client confirmation:** no

## A29 · Balanced-force claims must be scoped to the instance — `SY013`

- **Source A says:** Beat B3 originally had Suvarna Tai say *"The ground holds it back exactly as hard as you push. Neither of you wins."* It is true of that panel.
- **Source B says:** Stated without scope it licenses the generalisation *friction always equals the applied force*, which makes acceleration impossible — and the comic contradicts it two panels later at B5, where Tara beats the same friction and the cart moves. Friction equals the applied force **only** while the object is at rest or at constant velocity.
- **Resolution:** Two words: *"The ground holds it back **right now**, exactly as hard as you push."* 17 words, inside the 20-word ceiling. Generalised as `SY013` (warning): any reader-facing claim that a friction force equals an applied force must carry an instance qualifier — *now, right now, this, here, while, when, at steady speed, not moving, at rest*. Heuristic by nature, so warning severity with a human confirming each hit. Narration box NB1 already satisfies it via *"At steady speed…"*.
- **Confidence:** high *(the physics is not in question)*
- **Needs client confirmation:** no

## A30 · Kiko must not carry physics he does not demonstrate

- **Source A says:** Beat B15 originally had Kiko say *"The bags kept going! Kiko also kept going!"*, which preserved his third-person signature (`characters.json → speech_register.grammar`).
- **Source B says:** A bird in flight is not demonstrating cargo inertia. Kiko was airborne under his own power in B12; the trays slid because nothing acted on them. Putting the two in one bubble implies a shared mechanism that does not exist, in the panel whose whole job is inertia.
- **Resolution:** *"The bags kept going! **Nobody told them to stop!**"* — 9 words. Keeps his accidental-truth-teller function (inertia stated as a complaint, by the character least able to explain it) and drops the false parallel. His third-person signature is still carried in this issue by B12's *"Shiny! Kiko WANTS!"*, so nothing is lost. General rule: **the comic-relief character may state a phenomenon but must never be the vehicle for a mechanism**, because his behaviour is not evidence.
- **Confidence:** high
- **Needs client confirmation:** no

## A31 · Bubbles at the word ceiling are locked against reflow — `LT022`

- **Source A says:** B18's first bubble is exactly 20 words, which is legal — the `LT016` ceiling is inclusive.
- **Source B says:** A bubble on the ceiling has zero headroom. Any layout pass that rewords for fit silently breaches the budget, and nothing in the pipeline would notice.
- **Resolution:** Added `reflow: "locked"` to that bubble plus a `renderer_contract.reflow_policy`: dialogue strings are final copy, a renderer may line-break them but must never add, drop or reword; if a locked string will not fit, reduce leading or enlarge the balloon, never add words. `LT022` (error) requires any bubble at exactly the ceiling to declare the lock, and warns if a lock is declared below the ceiling so the marker cannot rot.
- **Confidence:** high
- **Needs client confirmation:** no

### A31a · Harness fault found while adding `LT022`

- **Source A says:** `panel-script.json → lettering_defaults` holds one object per register.
- **Source B says:** I put `reflow_policy` in it as a bare string, and three validator call sites doing `spec.get(...)` crashed the harness outright — exit 2, no results at all.
- **Resolution:** Moved the scalar to a sibling `renderer_contract` key, and added a `registers()` guard so a non-object in that position is reported as `ST005` rather than taking the whole run down. **A validator that dies on unexpected input is worse than no validator** — it reports nothing instead of one finding. Both `SY013` and `LT022` were then negative-tested against a fixture with the pre-fix text to confirm they actually fire; both did, and both stay silent on the corrected text.
- **Confidence:** high
- **Needs client confirmation:** no

---

## Phase 2 gaps — syllabus

| ID | Gap | Blocks |
|---|---|---|
| `G12` | **Momentum scope is undefined.** The supplied concept list names "Momentum" with no further detail, so it is unclear whether the chapter requires the defining relation `p = mv`, conservation of momentum, impulse, or only a qualitative description. `LO-16` and `KT-13` are written at the narrowest defensible reading and both carry `confidence: low`. Validator `SY009` blocks any comic from claiming `LO-16` coverage until this is resolved. | any momentum comic |
| `G13` | **Missing page references.** Only pages 98, 104 and 112 were supplied. `ACT-6.2`, `ACT-6.3`, `ACT-6.4` and `EX-CANOE` have `page_ref: null`. Per instruction, none was invented. Validator `SY011` forbids citing a page for these. Also missing: the chapter's full page range, and the titles of all three prior-knowledge chapters (Ch 4 of the same book, Grade 8 *Curiosity* Ch 5, Grade 6 *Curiosity* Ch 4). | teacher-facing references |
| `G14` | **Weight is required but out of scope.** `M5` bundles mass/weight confusion, so correcting it needs the term *weight* — which is absent from the supplied concept list. `KT-17` is included at the minimum scope needed for that correction only, at `confidence: low`. How far mass-versus-weight should be taken is unresolved. | any `M5` comic |
| `G15` | **`ACT-6.2`, `ACT-6.3` and `ACT-6.4` procedures are too thin to dramatise.** `ACT-6.2` is described only as "spring balance friction experiment"; `ACT-6.3` and `ACT-6.4` were described together, so the textbook's distinction between them is unknown. Materials lists are inferred from the apparatus names and flagged as such. | comics built on those activities |
| `G16` | **The 20 learning objectives are authored, not transcribed.** No official NCERT objective list was supplied, so objective wording, granularity, cognitive levels and the core/enrichment split are editorial. Two granularity decisions are worth a client review: the "three effects of force" bullet was split into `LO-05`/`LO-06`/`LO-07` so coverage checking can catch a motion comic silently dropping change-of-shape; and "Inertia and Newton's First Law" was split into `LO-12`/`LO-13`. Because IDs are permanent, these splits are effectively frozen once comics are authored against them — review now, not later. | coverage validity |
| `G17` | **No teacher-facilitated character exists.** `ACT-6.3` and `ACT-6.4` are marked demonstration activities, teacher-facilitated, but the closed cast (`characters.json → cast_is_closed`) contains no teacher, and the canonical school-bench setting has never had one on the page. Either Suvarna Tai runs the apparatus in Tara's workshop, or a teacher is added to the cast — which reopens a closed decision. | any Newton's Second Law comic |
| `G18` | **No answer key format** (carried over from Phase 1). Phase 2 makes it concrete: `assessment_hooks[]` now carries an `expected_answer` for 11 of 14 hooks, which is the raw material for a key. `AH-01`, `AH-02` and `AH-12` are tables and sorts whose answers depend on the comic actually generated. Confirm whether a teacher key is a required fourth artefact. | Phase 3 output spec |
