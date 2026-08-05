# render/

`build.py` reads `pipeline/panel-script.json` + `pipeline/design-tokens.json` and emits
`comic.html`. Do not hand-edit `comic.html` — re-run the builder.

```bash
python3 render/build.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=14000 \
  --run-all-compositor-stages-before-draw \
  --print-to-pdf="$PWD/render/comic.pdf" "file://$PWD/render/comic.html"
```

## Dropping art in

Each panel renders `<img src="art/{panel_id}.png">` over a styled placeholder that shows
the panel's `composition` text. The img removes itself if the file is absent, so the
placeholder shows through. Drop `art/P1.png` … `art/P18.png` (and `art/W3-tara-kiko.png`)
into `render/art/` and re-export — no edit to any file.

## renderer_contract

Every dialogue, narration, SFX and worksheet string is copied verbatim from
`panel-script.json`. The builder never rewords, pads, truncates or re-orders copy.
Fit is achieved by balloon width and leading only. When even that is not enough the
builder prints a **FIT REPORT** and the item is reported, never silently reworded.

## Known limitations

- **Baloo 2 embeds as unnamed Type3 outlines.** Google Fonts serves Baloo 2 variable-only,
  and Chrome's PDF printer paths variable-font instances. The glyphs are correct and
  print-faithful (vector), but `LT009` cannot verify the family from the PDF. Fix: self-host
  a static Baloo 2 instance. Ironic echo of `ASSUMPTIONS.md` §A6, where the as-built comic's
  dialogue was also unnamed Type3.
- **Lettering coordinates are not in `panel-script.json`** (gap `G19`). Balloon, narration and
  SFX positions are computed by policy here: bubbles flow from the top alternating sides,
  narration is a full-width caption box below the lettering, SFX sits in the remaining space.
  A letterer will want to move things; those positions belong in the panel script.
- **Rozha One is wider than the as-built NF-PAGKAKI**, so the masthead and worksheet banner
  do not fit their measured columns at the 45pt token size and are fitted down (39.5pt and
  34.0pt). Reported every build. A consequence of font conflict `C1`.
- **The logo is a text placeholder**, not the Prayogtvisha crest. No vector asset was supplied.
- **The 4-column worksheet table** does not use the reference's measured 3-column geometry
  (123.2pt chips at 195.05pt pitch) — this issue's situations are 5–6 words where the
  reference's row labels were single words. New geometry, documented in `build.py`.
