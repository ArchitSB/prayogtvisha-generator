# Prayogtvisha Comic Generator

A reproducible pipeline that generates NCERT-aligned educational comics for **Prayogtvisha**, an Indian STEM education company. Each output is a 3-page A4 unit: two pages of comic plus a worksheet, submittable as a single sheet.

**Current target: NCERT Class 9 Science, *Exploration* (2026-27 session), Chapter 6 — "How Forces Affect Motion."**

## Status

**Phases 1–2 complete — reference extraction and syllabus grounding. No generation code exists yet, and none should be written until Phase 3 is opened.**

| Phase | Scope | State |
|---|---|---|
| 1 | Extract every machine-checkable constraint from the three reference PDFs into JSON | done |
| 2 | Syllabus grounding — Class IX Ch 6 objectives, activities, misconceptions, assessment hooks | done |
| 3 | Narrative authoring — beats mapped onto objective and misconception IDs | not started, **2 blocking decisions** (risk `R1`) |
| 4 | Coverage validator — checks beats against the `LO-`/`M` IDs | not started |

## Repository map

```
Characters_Prayogtvisha.pdf              character bible (BIBLE)
Prayogtvisha design-system-draftv2.pdf   design system v2 (SPEC)
Tara's Tong Trouble Digital.pdf          the one delivered comic (ASBUILT)
ASSUMPTIONS.md                           design risks, every source discrepancy, resolutions, confidence
pipeline/design-tokens.json              fonts, type scale, colour, SFX mapping, lettering rules, LT validators
pipeline/characters.json                 voice, traits, visual details, narrative role per character
pipeline/narrative-template.json         page layout, panel geometry, arc shape, worksheet format
pipeline/ncert-ch6.json                  learning objectives, activities, misconceptions, key terms,
                                         assessment hooks, coverage contract, SY validators
pipeline/prompts/                         (empty — Phase 3)
output/panels/                            (empty — Phase 3)
references/                               (empty — the PDFs currently live at the repo root)
```

## The four sources, and how to treat them

| Key | Document | Standing |
|---|---|---|
| **SYLLABUS** | `pipeline/ncert-ch6.json` | **Sole source of pedagogical truth.** Class IX Ch 6. Nothing else in the repo may determine what a comic teaches. |
| **SPEC** | `Prayogtvisha design-system-draftv2.pdf` | A **draft**. Internally inconsistent in several places, and its Font 1 name is corrupted by a find-and-replace. |
| **ASBUILT** | `Tara's Tong Trouble Digital.pdf` | **Structural and stylistic template only** — see below. Delivered work, predates SPEC v2, complies with almost none of it. |
| **BIBLE** | `Characters_Prayogtvisha.pdf` | Character brief plus pencil turnarounds. The only source for Kabir, who never appears in ASBUILT. |

### What the reference comic is, and is not

*Tara's Tong Trouble* is a **structural and stylistic template only.** It supplies:

- panel geometry and tier structure (measured, in points, in `narrative-template.json → page_layouts`)
- lettering conventions — bubble style, emphasis, punctuation, word budgets
- the *shape* of the narrative arc — domestic pretext, claim, falsification, refinement, derailment, principle named late, solution withheld
- the worksheet format — recall table, transfer questions, bonus draw box, student-info block

It supplies **no pedagogical content whatsoever.** It teaches materials and their properties at roughly Class 5–6 level; the target is Class IX. **Do not back-map it to an NCERT chapter** — it cannot be done and it should not be attempted. Pedagogical alignment comes fresh from SYLLABUS.

This gap is a tracked first-class design risk, **`R1` in `ASSUMPTIONS.md`**, because it drives four real authoring decisions in Phase 3 — most importantly that the reference comic's central *claim → immediate physical falsification* beat **does not transfer** to misconception `M1`, since everyday experience confirms M1 rather than refuting it. Read `R1` before authoring any beat.

### Standing conflict rule

> Where SPEC and ASBUILT disagree, **encode both, default to ASBUILT, and log the conflict in `ASSUMPTIONS.md`.** Never silently resolve.

In `design-tokens.json` a conflicted value is an object:

```json
{ "spec": "#243063", "asbuilt": "#003468", "default": "asbuilt", "value": "#003468", "conflict_id": "C2" }
```

A renderer reads `.value` and ignores the rest. Overridable globally via `render.source_preference` or per-token via `render.overrides`.

**One documented exception:** font families default to SPEC (`C1`, `C6`, `C7`). The as-built faces are `NF-PAGKAKI-Full` and `CanvaSchoolFontRegular` (Canva-proprietary, not licensable), `Comic Sans MS` (Microsoft core), and — for all dialogue — **unnamed Type3 vector outlines**, which are unidentifiable by construction. Defaulting to as-built would make the pipeline unbuildable. See `ASSUMPTIONS.md` §A6.

## Hard constraints

### Fonts — allowlist, enforced

| Role | Family | Weights |
|---|---|---|
| Title / masthead | **Rozha One** (ITF, single weight, display only) | 400 |
| Everything else | **Mukta** (Ek Type) | 200–800 |
| SFX / action | **Baloo 2** (Ek Type, variable) | 400–800 |

Localisation needs no new faces — swap to `Mukta Vaani` (Gujarati), `Mukta Mahee` (Gurmukhi) or `Mukta Malar` (Tamil) at identical weights. All three families are Google Fonts / SIL OFL 1.1.

Six faces are on the **forbidden** list because they are embedded in the delivered comic: `NF-PAGKAKI-Full`, `Baloo-Regular` (v1), `CanvaSchoolFontRegular`, `BryndanWrite`, `Comic Sans MS`, `Rajdhani`. Validator `LT009` fails the build on any font outside the allowlist.

### The scale factor

SPEC's §04 type scale was authored on a **16:9 slide canvas (960 × 540pt)**, not on a page. Comic output is A4 portrait (595.276 × 841.89pt), so:

```
RENDER_SCALE_A4 = 0.62          // = 595.276 / 960 = 0.620079
pt_a4 = round(pt_ref * RENDER_SCALE_A4, 1)
```

**Never inline `0.62`.** Read `constants.RENDER_SCALE_A4`.

Three independent slots confirm the factor against the delivered comic: speech `22 → 13.6` vs 14.0 measured, masthead `72 → 44.6` vs 45.0, large SFX `48 → 29.8` vs 30.4. All within 3%. Full derivation in `ASSUMPTIONS.md` §A3.

SPEC also contains a *second*, incompatible title scale (80/56/44/36pt in §01 and §07). It is retained as `deprecated_title_scale` for traceability and must not be used — it predicts a 49.6pt masthead against the 45pt actually shipped.

### Lettering — hybrid convention

SPEC and ASBUILT use opposite emphasis conventions. The resolution (`ASSUMPTIONS.md` §A4) is:

- **Enforced as hard checks** — no em-dash (`LT001`), no semicolon (`LT002`), `--` for interruptions. Unambiguous and testable.
- **Permitted as house style** — ALL CAPS on stressed words, capped at 2 per bubble (`LT003`); trailing `..`; stacked `!` up to three, warning above (`LT004`). This is what shipped and it is standard in Indian children's comics.
- **Never** — emphasis by point-size change (`LT013`). Both sources agree.

### SFX

Colour codes **who acts**; weight codes **how hard**. The two are set independently.

| Character | Colour |
|---|---|
| Kiko | Parrot Green `#B7D16D` |
| Tara | Navy `#003468` |
| Kabir | Amber `#FFAB53` |
| Suvarna Tai | Sari Orange `#DD663B` |
| *danger / breakage* | Beak Red `#F04E50` — overrides all |

SPEC keys these by role ("Boy actions", "Girl actions", "Grandma"). **Always resolve by character name** — the role reading breaks the moment a scene holds two children of the same gender.

SFX never sits in a balloon and never takes a trailing period (`LT005`, `LT006`).

### Cast is closed

Exactly four: **Tara** (protagonist), **Suvarna Tai** (her grandmother, whom she calls "maa"), **Kabir** (her friend), **Kiko** (her parrot). Parents are canon but never appear on the page. Background extras must be unnamed and silent.

Do not add a fourth human. `ASSUMPTIONS.md` §A5 explains why "Suvarna Tai", "Maa" and "Grandma" are one character and not two or three.

## How the pipeline is meant to work

The design intent is a **constraint-driven generator, not a free-form writer**. Every artefact is checked against `design-tokens.json` and `ncert-ch6.json` before it is allowed out.

```
objective IDs + misconception IDs  (selected from ncert-ch6.json)
      |
      v
[1] narrative planner  -- ncert-ch6.json -> objectives, misconceptions, activities
      |                   narrative-template.json -> reusable_skeleton (arc SHAPE only)
      |                   each beat declares serves_objectives[] + targets_misconceptions[]
      v
[2] script writer      -- characters.json + ncert-ch6.json -> vocabulary_ceiling
      |                   dialogue per character voice; enforces would_not_say
      |                   and behaviour-word-before-property-word
      v
[3] validators         -- design-tokens.json -> LT001..LT017  (typography, lettering)
      |                   ncert-ch6.json    -> SY001..SY011  (syllabus, coverage)
      |                   hard fail on: off-system font, size below register minimum,
      |                   non-palette colour, em-dash, caps count, SFX rules, spelling,
      |                   unit orthography, vocabulary ceiling, uncovered core objective,
      |                   untargeted misconception, invented page ref
      v
[4] panel layout       -- narrative-template.json -> page_layouts
      |                   measured A4 geometry; tier structure escalates
      v
[5] art generation     -- characters.json -> visual_details
      |                   (Phase 3+ — approach undecided; force-arrow grammar does
      |                    not exist yet, see risk R1)
      v
[6] worksheet builder  -- ncert-ch6.json -> assessment_hooks (slotted by worksheet_slot)
      |                   narrative-template.json -> worksheet_template
      v
   3-page A4 PDF + answer key
```

### Coverage is the contract

`ncert-ch6.json` exists so that Phase 4 can check *coverage by ID*. Consequences:

- **IDs are permanent.** `LO-01`…`LO-20`, `M1`…`M6`, `KT-01`…`KT-17`, `AH-01`…`AH-14`, `ACT-6.1`…`ACT-6.4`. Never renumber, never reuse, never reorder. Renumbering silently invalidates every comic authored before the change.
- **Coverage is enforced across the comic *series*, not per comic** (`SY002`, `SY003`). One comic cannot carry 19 core objectives.
- **Activity IDs carry `id_scope`.** `textbook` means the number is real and may be cited to a student or teacher; `internal` means this repo assigned it (`FEAT-TOC-104`, `FEAT-RRR-112`, `EX-CANOE`). Only textbook-scoped IDs may be cited as textbook references (`SY010`).
- **Never invent a page reference.** Only pages 98, 104 and 112 are known. Activities with `page_ref: null` must not be given one (`SY011`, gap `G13`).

### The pedagogical contract

This is the part that matters most, and it is fully specified in `narrative-template.json → pedagogical_arc`. The load-bearing rules:

1. **Claims are correct-but-incomplete, never wrong.** Tara says "Wood is great! Doesn't burn your hand.." — true, and insufficient.
2. **Falsification is physical and immediate.** Nobody is argued out of a position. The mug leaks, the glass nearly shatters, the finger burns.
3. **Failure modes vary** — demonstration, counterfactual, somatic, third-party demonstration.
4. **After every failure the child restates the property with a "but".** This beat is the unit of pedagogy and is mandatory.
5. **The adult never pre-teaches.** Suvarna Tai runs the tests and names the abstraction exactly once, at the end, in plain words.
6. **The animal causes the scene change** that enables the final discovery.
7. **A rejected material is rehabilitated in a new role** — steel fails as a container, succeeds as a mechanism. This is what turns a list of failures into engineering.
8. **The answer is planted as set dressing** before it is needed and not remarked upon. In the delivered comic the steel mug has a wooden mid-section, and the adult says so out loud, one page before the composite insight is required.
9. **The solution is withheld.** The comic ends on "I know what to do with the tong NOW!!!!" and never shows the tong. The worksheet asks the reader to take the step the comic refused.
10. **All science is dialogue.** Zero narration boxes in the delivered comic — 21 lettering units, all speech.

Rule 9 is why the worksheet's last question ("Could you use the SAME material for both parts?") is the load-bearing one: Q1 and Q2 can be answered from recall, but only Q3 requires understanding that no single material satisfies both requirements.

> **These rules describe the arc *shape*, derived from a Class 5–6 comic. Two of them do not transfer to Class IX unchanged.** Rules 2–4 (immediate physical falsification, varied failure modes) hold for misconceptions `M3`, `M4` and `M6`, but **not** for `M1` — everyday experience confirms M1, so demonstrating it reinforces the error (`SY008` guards this) — and **not** for `M2`, which needs force bookkeeping across two bodies rather than any demonstration (`SY007`). See risk `R1`.

### Budgets measured from the delivered comic

- 2 comic pages, 5 panels on page 1, 13 panel units on page 2
- 21 lettering units total: 20 speech balloons, **1** SFX, 0 narration, 0 whispers
- 2–11 words per bubble; max 2 bubbles per panel; at least 1 silent panel
- Layout escalates: clean grid → grid → collage, with Kiko breaking the frame in the final act

## Working conventions

- **Append to `ASSUMPTIONS.md`** whenever a new discrepancy appears. Format is fixed: Source A says / Source B says / Resolution / Confidence / Needs client confirmation. Give it a `C`-id and mirror it in `design-tokens.json → conflicts`. Structural risks go in the DESIGN RISKS section with an `R`-id; unfillable holes go in the gaps tables with a `G`-id.
- **Never invent a value to fill a gap.** Nine navy stops were deliberately *not* re-derived from the as-built base, and four activity page references were left `null`, for exactly this reason (`ASSUMPTIONS.md` §A2a, `G13`). Log the gap instead.
- **Never renumber an ID.** Every `LO-`, `M`, `KT-`, `AH-`, `ACT-`, `C`, `G` and `R` id is permanent. Append only.
- **Cite measurements.** Anything marked `asbuilt` in the JSON came out of the PDF via PyMuPDF; say which page and what was measured.
- **Flag single-source generalisations.** The narrative template is reverse-engineered from *one* comic, and it is a comic four grade bands below target. Beat *shape* is high-confidence; exact counts are not; pedagogical transfer is explicitly not (`R1`).
- **Distinguish authored from transcribed.** The 20 learning objectives were authored from a supplied concept list, not taken from an official NCERT objective list (`G16`). Anything editorial should say so.
- The PDFs referenced in the brief as living in `references/` are currently at the repo root. `references/` is empty.

### Re-extracting from the PDFs

No PDF tooling is installed system-wide (`pdftoppm`, `mutool`, `gs` are all absent). Phase 1 used a throwaway venv:

```bash
python3 -m venv /tmp/pv && /tmp/pv/bin/pip install pymupdf
```

Useful calls: `page.get_text("dict")` for spans with font/size/colour, `page.get_drawings()` for vector fills and strokes, `page.get_image_info()` for panel artwork bboxes, `page.get_pixmap(dpi=110)` for visual layout.

## Open questions for the client

Blocking or near-blocking, in rough priority order. All are written up in `ASSUMPTIONS.md`.

**Blocking Phase 3 — both from risk `R1`:**

1. **Does the cast age up for Class IX?** Tara is drawn as an upper-primary child; the target reader is in Class IX. Age the cast up (new model sheets, invalidating ASBUILT as art reference), keep the cast and accept the audience gap, or introduce older characters.
2. **Is the bubble word budget raised for Class IX, and to what?** ASBUILT's longest bubble is 11 words; `LT016` warns above 14. Newton's Third Law cannot be stated with its load-bearing "on different bodies" clause inside that budget. This number propagates into panel count, tier structure and page budget.

**Blocking specific comics:**

3. **What is the momentum scope?** `p = mv`, conservation, impulse, or qualitative only? `SY009` blocks any `LO-16` coverage claim until answered. (`G12`)
4. **Who runs the teacher-facilitated demonstrations?** `ACT-6.3`/`ACT-6.4` are marked teacher-facilitated, but the cast is closed and contains no teacher. (`G17`)
5. **How far should mass-versus-weight go?** Weight is needed to correct `M5` but is absent from the supplied concept list. (`G14`)
6. **Review the two objective-granularity splits before they freeze** — "three effects of force" → `LO-05`/`LO-06`/`LO-07`, and "inertia and Newton's First Law" → `LO-12`/`LO-13`. Permanent IDs mean these cannot be revised once comics are authored against them. (`G16`)
7. **Missing page refs and prior-chapter titles** — `ACT-6.2`, `ACT-6.3`, `ACT-6.4`, `EX-CANOE`, the chapter page range, and the titles of all three prior-knowledge chapters. (`G13`)

**Design-system questions, carried from Phase 1:**

8. **Should the nine derived navy stops be re-derived from `#003468`?** (`A2a`, `G8`)
3. **Is `Mukta` the intended dialogue face, and should the delivered comic be re-lettered to v2 or kept as a legacy artefact?** (`A6`)
4. **Confirm the hybrid lettering convention** — it is the one judgement call not derivable from either source. (`A4`)
5. **Pick one dialogue ink.** The delivered comic uses three near-blacks across three pages. (`A7`)
6. **Add a skin-tone ramp and a neutral/grey ramp.** SPEC's own illustration callouts cite six colours SPEC does not tokenise. (`A11`)
7. **Add a light-blue ramp, or restate worksheets in existing tokens.** The worksheet blues `#8AC0EF` / `#9CC3E6` have no palette equivalent. (`A9`)
8. **Which SPEC version is real?** Header says v2, footer says v5.0, lineage says v3.1 → v5.0. And is the system called "Prayogtvisha" or "Kiko & Friends"? The footer and the type-scale specimens suggest it was authored for a differently-branded product. (`A12`, `G11`)
9. **No leading, tracking, balloon padding or column measure anywhere in SPEC** (`G5`), and **no print specs** — bleed, trim, safe area, colour space, minimum raster resolution (`G7`).
10. **Is a narration box wanted at all?** Its absence in the delivered comic is arguably deliberate. (`A18`)
11. **Kiko's pronoun** — the bible uses both "it" and "he". Using he/him. (`A19`)
12. **Answer keys** — none exists in any source. If generated comics need one, confirm the format.

## Known defect in the delivered comic

Page 2 ships **"STEAL gets hot but bends.."** for STEEL. Validator `LT015` exists specifically to catch this class of error. Worth telling the client it shipped.
