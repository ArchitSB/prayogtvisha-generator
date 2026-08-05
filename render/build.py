#!/usr/bin/env python3
"""Render panel-script.json + design-tokens.json -> render/comic.html

Everything positional comes from the measured bbox_pt geometry. Everything
typographic comes from design-tokens.json at pt_a4 values, with
RENDER_SCALE_A4 emitted as a named CSS custom property.

renderer_contract: dialogue strings are copied verbatim. This script never
rewords, pads, truncates or re-orders copy. Fit is achieved by balloon width
and leading only.

Usage: python3 render/build.py
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "render", "comic.html")


def load(n):
    with open(os.path.join(ROOT, "pipeline", n), encoding="utf-8") as f:
        return json.load(f)


TOK = load("design-tokens.json")
SCRIPT = load("panel-script.json")
BEATS = load("beat-sheet.json")

SCALE = TOK["constants"]["RENDER_SCALE_A4"]
PAGE_W, PAGE_H = 595.276, 841.89
NAVY = TOK["color"]["semantic"]["title_navy"]["value"]
INK = TOK["color"]["semantic"]["dialogue_ink"]["value"]
OUTLINE = TOK["color"]["semantic"]["panel_outline"]["value"]
FRAME_W = 4.5
WS = TOK["color"]["worksheet_asbuilt"]
LD = SCRIPT["lettering_defaults"]
E = html.escape


def bbox(p):
    b = p.get("bbox_pt") or p.get("approx_bbox_pt")
    x0, y0, x1, y1 = b
    return x0, y0, x1 - x0, y1 - y0


# --------------------------------------------------------------------- CSS

CSS = f"""
/* Discrete weights, NOT the variable axis. Chrome's PDF printer embeds a
   variable-font instance as unnamed Type3 outlines, which loses the family
   name -- the same defect ASSUMPTIONS.md A6 records in the as-built comic.
   Static instances embed as named fonts and satisfy LT009. */
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;500;600;700;800&family=Mukta:wght@200;300;400;500;600;700;800&family=Rozha+One&display=swap');

:root {{
  /* named constant -- never inline 0.62 (design-tokens.json constants.usage) */
  --render-scale-a4: {SCALE};
  --navy: {NAVY};
  --ink: {INK};
  --outline: {OUTLINE};
  --amber: {TOK['color']['secondary_amber']['amber-500']['hex']};
  --parrot-green: {TOK['color']['tertiary']['parrot-green']['hex']};
  --sari-orange: {TOK['color']['tertiary']['sari-orange']['hex']};
  --beak-red: {TOK['color']['tertiary']['beak-red']['hex']};
  --ws-chip: {WS['chip_fill']};
  --ws-chip-label: {WS['chip_label']};
  --ws-rowlabel: {WS['row_label']};
  --ws-rule: {WS['rule_and_box_border']};
  --frame: {FRAME_W}pt;
  --t-masthead: {TOK['type_scale']['comic']['--t-masthead']['pt_a4']}pt;
  --t-speech: {TOK['type_scale']['comic']['--t-speech']['pt_a4']}pt;
  --t-narration: {TOK['type_scale']['comic']['--t-narration']['pt_a4']}pt;
  --t-page-number: {TOK['type_scale']['comic']['--t-page-number']['pt_a4']}pt;
}}

* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ background:#8a8a8a; }}
@page {{ size: A4 portrait; margin: 0; }}

.page {{
  position:relative; width:{PAGE_W}pt; height:{PAGE_H}pt;
  background:#fff; overflow:hidden; margin:0 auto 18pt; page-break-after:always;
}}
.page:last-of-type {{ page-break-after:auto; }}

/* ---------- panels ---------- */
.panel {{ position:absolute; background:#F7E3CC; }}
.panel.framed {{ border:var(--frame) solid var(--outline); }}
.panel.open {{ background:transparent; }}

.art {{ position:absolute; inset:0;  width:100%; height:100%; object-fit:cover; z-index:1; }}
.ph {{
  position:absolute; inset:0; z-index:0; display:flex; flex-direction:column;
  gap:4pt; padding:8pt; background:
    repeating-linear-gradient(45deg,#F1E4D4 0 6pt,#EADCC9 6pt 12pt);
  border:1.5pt dashed rgba(36,48,99,.35);
}}
.panel.open .ph {{ border-style:dotted; background:
    repeating-linear-gradient(45deg,#F6EFE6 0 6pt,#EFE6DA 6pt 12pt); }}
.ph-id {{ font-family:Mukta,sans-serif; font-weight:700; font-size:9pt;
  color:var(--navy); letter-spacing:.06em; text-transform:uppercase; }}
.ph-txt {{ font-family:Mukta,sans-serif; font-weight:400; font-size:6.6pt;
  line-height:1.32; color:#6a6a76; overflow:hidden; margin-top:auto; }}
.ph-note {{ font-family:Mukta,sans-serif; font-weight:600; font-size:6pt;
  color:var(--sari-orange); margin-top:auto; }}

/* ---------- lettering ---------- */
.lettering {{ position:absolute; inset:0; z-index:3; }}

.bub {{
  position:absolute; background:#fff; border:1.4pt solid #111;
  border-radius:14pt; padding:4pt 6pt;
  font-family:Mukta,sans-serif; font-weight:400;
  font-size:var(--t-speech); line-height:1.16; color:var(--ink);
  text-align:center; text-wrap:balance;
}}
.bub.locked {{ line-height:1.10; letter-spacing:-.002em; }}
.bub b {{ font-weight:700; }}
/* tail: two stacked triangles give the outline+fill */
.bub .tail, .bub .tail i {{
  position:absolute; width:0; height:0; border-style:solid;
  border-color:transparent; border-width:0 5pt 9pt 5pt;
}}
.bub .tail {{ border-bottom-color:#111; }}
.bub .tail i {{ border-bottom-color:#fff; left:-5pt; top:1.6pt;
  border-width:0 5pt 9pt 5pt; }}
.bub[data-tail="down"] .tail   {{ bottom:-8.4pt; left:22%; transform:rotate(180deg); }}
.bub[data-tail="down-r"] .tail {{ bottom:-8.4pt; right:22%; transform:rotate(180deg); }}
.bub[data-tail="up"] .tail     {{ top:-8.4pt; left:26%; }}
.bub[data-tail="left"] .tail   {{ left:-8.4pt; top:38%; transform:rotate(90deg); }}
.bub[data-tail="right"] .tail  {{ right:-8.4pt; top:38%; transform:rotate(-90deg); }}
.bub[data-tail="none"] .tail   {{ display:none; }}

.narr {{
  position:absolute; z-index:5; background:#fff; border:1.6pt solid var(--navy);
  padding:4pt 6pt; font-family:Mukta,sans-serif; font-weight:400;
  font-size:var(--t-narration); line-height:1.24; color:var(--ink);
}}

.sfx {{
  position:absolute; font-family:'Baloo 2',system-ui,sans-serif; line-height:.9;
  letter-spacing:.01em; white-space:nowrap;
  -webkit-text-stroke:1.1pt #fff; paint-order:stroke fill;
}}

/* ---------- page 1 masthead ---------- */
.masthead {{ position:absolute; }}
.logo {{ position:absolute; display:flex; align-items:center; justify-content:center;
  border:1.5pt solid var(--navy); border-radius:3pt; background:var(--navy);
  color:var(--amber); font-family:Mukta,sans-serif; font-weight:800;
  font-size:7pt; text-align:center; line-height:1.1; letter-spacing:.04em; }}
.title {{ position:absolute; font-family:'Rozha One',serif; font-weight:400;
  font-size:var(--t-masthead); line-height:.96; color:var(--navy);
  text-transform:uppercase; }}
.infobox {{ position:absolute; border:var(--frame) solid #000;
  font-family:Mukta,sans-serif; font-weight:400; color:#000;
  padding:7pt 9pt; display:flex; flex-direction:column; justify-content:space-around; }}
.infobox div {{ display:flex; gap:22pt; }}
.folio {{ position:absolute; font-family:Mukta,sans-serif; font-weight:400;
  font-size:var(--t-page-number); color:#000; }}

/* ---------- page 3 worksheet ---------- */
.ws-banner {{ position:absolute; font-family:'Rozha One',serif;
  font-size:45pt; line-height:1; color:var(--navy); text-transform:uppercase; }}
.ws-h {{ position:absolute; font-family:Mukta,sans-serif; font-weight:700;
  font-size:20pt; color:var(--navy); text-transform:uppercase; }}
.ws-body {{ position:absolute; font-family:Mukta,sans-serif; font-weight:400;
  font-size:18pt; line-height:1.28; color:#232323; }}
.ws-sub {{ position:absolute; font-family:Mukta,sans-serif; font-weight:700;
  font-size:18pt; color:var(--navy); }}
.chip {{ position:absolute; background:var(--ws-chip); display:flex;
  align-items:center; justify-content:center; text-align:center;
  font-family:Mukta,sans-serif; font-weight:700; color:var(--ws-chip-label);
  text-transform:uppercase; line-height:1.05; padding:0 4pt; }}
.vrule {{ position:absolute; background:var(--ws-rule); width:1.6pt; }}
.rowlab {{ position:absolute; font-family:Mukta,sans-serif; font-weight:700;
  color:var(--ws-rowlabel); text-transform:uppercase; line-height:1.14;
  display:flex; align-items:center; }}
.hrule {{ position:absolute; background:var(--ws-rule); height:1pt; }}
.arule {{ position:absolute; border-bottom:1.2pt solid #6b6b6b; }}
.drawbox {{ position:absolute; border:1.8pt solid var(--ws-rule); }}
.q {{ position:absolute; font-family:Mukta,sans-serif; font-weight:400;
  font-size:15pt; line-height:1.22; color:#232323; }}
.qa {{ position:absolute; font-family:Mukta,sans-serif; font-weight:400;
  font-size:15pt; color:#232323; }}
"""

# ------------------------------------------------------------------ helpers

def art_block(pid, comp, note):
    """<img> on top of a styled placeholder. If art/{pid}.png is absent the img
    removes itself and the placeholder shows through -- art can be dropped in
    later with no edit to this file."""
    txt = comp if len(comp) < 520 else comp[:517] + "..."
    ph = (f'<div class="ph"><div class="ph-id">{E(pid)} &middot; art pending</div>'
          f'<div class="ph-txt">{E(txt)}</div>')
    if note:
        ph += f'<div class="ph-note">{E(note)}</div>'
    ph += "</div>"
    img = (f'<img class="art" src="art/{pid}.png" alt=""'
           f' onerror="this.remove()">')
    return ph + img


def sfx_style(s, pt=None):
    lvl = s.get("level", "large")
    w = {"ambient": 400, "action": 500, "mid": 600, "large": 700, "mega": 800}[lvl]
    rot = {"ambient": -4, "action": -8, "mid": -6, "large": -9, "mega": -7}[lvl]
    return f"font-weight:{w};font-size:{pt or s['pt_a4']}pt;color:{s['color']};transform:rotate({rot}deg);"


SPEECH_PT = TOK["type_scale"]["comic"]["--t-speech"]["pt_a4"]
AVG_ADV = 0.475          # Mukta Regular mean advance, em
PAD_X, PAD_Y, BORDER = 12.0, 8.0, 2.8

OVERFLOW = []            # (panel, speaker, detail) -- reported, never silently clipped


def bubble_box(text, maxw, locked):
    """Estimated rendered box. Leading is the only fit lever for a locked string
    (renderer_contract), so locked bubbles are measured at their tighter leading."""
    lead = 1.10 if locked else 1.16
    cpl = max(8, int((maxw - PAD_X) / (SPEECH_PT * AVG_ADV)))
    lines = max(1, -(-len(text) // cpl))
    return maxw, lines * SPEECH_PT * lead + PAD_Y + BORDER, lines


def place_bubbles(dlg, pw, ph, pid=""):
    """Bubble placement is NOT in panel-script.json -- see README, gap G19.
    Policy: flow from the top, alternate sides, tail toward the speaker below.
    Widths widen with word count so long strings stay inside the panel."""
    out, y = [], 4.0
    for i, d in enumerate(dlg):
        n = d.get("words", len(d["text"].split()))
        locked = d.get("reflow") == "locked"
        frac = 0.92 if n >= 15 else (0.72 if n >= 9 else 0.55)
        maxw = max(84.0, min(pw - 12.0, pw * frac))
        bw, bh, lines = bubble_box(d["text"], maxw, locked)
        left = (i % 2 == 0)
        x = 6.0 if left else max(6.0, pw - bw - 6.0)
        tail = "down" if left else "down-r"
        if y + bh > ph - 4:
            OVERFLOW.append((pid, d["speaker"],
                             "bubble %d/%d needs %.0fpt, %.0fpt left in a %.0fpt panel"
                             % (i + 1, len(dlg), bh, ph - 4 - y, ph)))
        out.append((d, x, y, bw, tail, bh))
        y += bh + 7.0
    return out


NARR_PT = TOK["type_scale"]["comic"]["--t-narration"]["pt_a4"]


def narr_box(text, w):
    cpl = max(10, int((w - PAD_X) / (NARR_PT * 0.505)))
    lines = max(1, -(-len(text) // cpl))
    return lines * NARR_PT * 1.24 + PAD_Y + 3.2


def place_narr(n, pw, ph, floor_y, pid=""):
    """Placement keywords come from panel-script. Height is estimated and the box
    is clamped inside the panel; if it cannot fit, that is reported, not clipped."""
    pl = (n.get("placement") or "").lower()
    w = max(90.0, pw - 12)
    h = narr_box(n["text"], w)
    x = 6.0
    y = ph - h - 5 if ("foot" in pl or "lower" in pl) else floor_y + 4
    y = max(floor_y + 4, min(y, ph - h - 5))
    if floor_y + 4 + h > ph - 5:
        # Cannot fit below the bubbles. A narration box may hang past the panel
        # edge (it is a caption, not artwork) -- the only remaining lever that
        # does not touch the copy. Reported either way.
        OVERFLOW.append((pid, n["id"],
                         "narration needs %.0fpt, only %.0fpt clear below the "
                         "lettering in a %.0fpt panel; box overhangs the frame"
                         % (h, ph - 5 - floor_y - 4, ph)))
        y = max(2.0, min(floor_y + 4, ph - 14))
    return x, y, w, h


def place_sfx(sx, i, pw, ph, floor_y, pid=""):
    """SFX is nowrap by register (it is artwork, not copy). Width is estimated and
    the size reduced only if the string cannot otherwise sit inside the panel."""
    pt = sx["pt_a4"]
    est = len(sx["text"]) * pt * 0.60
    if est > pw - 10:
        shrunk = max(TOK["lettering_rules"]["sfx_register"]["minimum_pt_a4"],
                     pt * (pw - 10) / est)
        OVERFLOW.append((pid, sx["text"],
                         "SFX %.1fpt needs %.0fpt of a %.0fpt panel; reduced to %.1fpt "
                         "(register minimum %.1fpt)"
                         % (pt, est, pw, shrunk,
                            TOK["lettering_rules"]["sfx_register"]["minimum_pt_a4"])))
        pt = shrunk
        est = len(sx["text"]) * pt * 0.60
    x = min(max(4.0, pw * (0.26 if i == 0 else 0.46)), max(4.0, pw - est - 4))
    y = min(max(floor_y + 2, ph * (0.60 if sx.get("level") == "ambient" else 0.34)),
            ph - pt * 1.3)
    return x, y, pt


def panel_html(p):
    x, y, w, h = bbox(p)
    framed = p.get("framed", True) and "bbox_pt" in p
    cls = "panel " + ("framed" if framed else "open")
    s = [f'<div class="{cls}" style="left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt;">']
    s.append(art_block(p["panel"], p.get("composition", ""), p.get("composition_note")))
    s.append('<div class="lettering">')
    iw = w - (2 * FRAME_W if framed else 0)
    ih = h - (2 * FRAME_W if framed else 0)
    cursor = 0.0
    for d, bx, by, bw, tail, bh in place_bubbles(p.get("dialogue", []), iw, ih, p["panel"]):
        cursor = max(cursor, by + bh)
        lock = " locked" if d.get("reflow") == "locked" else ""
        extra = ' data-locked="true"' if lock else ""
        s.append(f'<div class="bub{lock}" data-tail="{tail}"{extra} '
                 f'style="left:{bx}pt;top:{by}pt;width:{bw}pt;">'
                 f'{E(d["text"])}<span class="tail"><i></i></span></div>')
    for n in p.get("narration", []):
        nx, ny, nw, nh = place_narr(n, iw, ih, cursor, p["panel"])
        s.append(f'<div class="narr" id="{n["id"]}" '
                 f'style="left:{nx}pt;top:{ny}pt;width:{nw}pt;">{E(n["text"])}</div>')
        cursor = max(cursor, min(ny + nh, ih))
    for i, sx in enumerate(p.get("sfx", [])):
        px, py, pt = place_sfx(sx, i, iw, ih, cursor, p["panel"])
        s.append(f'<div class="sfx" style="left:{px}pt;top:{py}pt;'
                 f'{sfx_style(sx, pt)}">{E(sx["text"])}</div>')
    s.append("</div></div>")
    return "".join(s)


# -------------------------------------------------------------------- pages

def page1():
    pg = SCRIPT["page_1"]
    m = pg["masthead_column"]
    lx, ly, lx1, ly1 = m["logo"]["bbox_pt"]
    tb = m["title_block"]
    ib = m["student_info_box"]
    s = ['<section class="page" id="page-1">']
    s.append(f'<div class="logo" style="left:{lx}pt;top:{ly}pt;'
             f'width:{lx1-lx}pt;height:{ly1-ly}pt;">PRAYOG<br>TVISHA</div>')
    # Rozha One is a wider face than the as-built NF-PAGKAKI. "TROUBLE" does not
    # fit the measured 194pt masthead column at the 45pt --t-masthead value, so the
    # title is fitted to the column and the deviation is reported. Geometry is
    # measured and fixed; the font substitution (conflict C1) is what moved.
    col_w = m["bbox_pt"][2] - m["bbox_pt"][0] - 24
    longest = max(len(l) for l in tb["lines"])
    fitted = min(tb["pt_a4"], col_w / (longest * 0.615))
    if fitted < tb["pt_a4"] - 0.05:
        OVERFLOW.append(("masthead", "title",
                         "--t-masthead %.0fpt does not fit the %.0fpt column in Rozha One "
                         "(longest line %r); rendered at %.1fpt"
                         % (tb["pt_a4"], col_w, max(tb["lines"], key=len), fitted)))
    s.append(f'<div class="title" style="left:{lx}pt;top:{ly1+16}pt;width:{col_w+8}pt;'
             f'font-size:{fitted:.1f}pt;">'
             + "<br>".join(E(l) for l in tb["lines"]) + "</div>")
    x0, y0, x1, y1 = ib["bbox_pt"]
    fields = ('<div><span>Name:</span></div>'
              '<div><span>Grade:</span><span>Roll no:</span></div>'
              '<div><span>Date:</span></div>')
    s.append(f'<div class="infobox" style="left:{x0}pt;top:{y0}pt;width:{x1-x0}pt;'
             f'height:{y1-y0}pt;font-size:{ib["field_pt_a4"]}pt;">{fields}</div>')
    for p in pg["panels"]:
        s.append(panel_html(p))
    s.append(f'<div class="folio" style="right:14pt;bottom:6pt;">1</div>')
    s.append("</section>")
    return "".join(s)


def page2():
    s = ['<section class="page" id="page-2">']
    for p in SCRIPT["page_2"]["panels"]:
        s.append(panel_html(p))
    s.append('<div class="logo" style="left:9.8pt;bottom:12pt;width:33.8pt;'
             'height:30pt;font-size:5pt;">PRAYOG<br>TVISHA</div>')
    s.append('<div class="folio" style="right:14pt;bottom:6pt;">2</div>')
    s.append("</section>")
    return "".join(s)


def page3():
    w = SCRIPT["page_3_worksheet"]
    e1, e2, bn = w["exercise_1"], w["exercise_2"], w["bonus"]
    t = e1["table"]
    lx, ly, lx1, ly1 = w["logo"]["bbox_pt"]
    s = ['<section class="page" id="page-3">']
    s.append(f'<div class="logo" style="left:{lx}pt;top:{ly}pt;'
             f'width:{lx1-lx}pt;height:{ly1-ly}pt;">PRAYOG<br>TVISHA</div>')
    btxt = w["banner"]["text"]
    bx = lx1 + 14
    bavail = PAGE_W - bx - 38
    bfit = min(w["banner"]["pt_a4"], bavail / (len(btxt) * 0.575))
    if bfit < w["banner"]["pt_a4"] - 0.05:
        OVERFLOW.append(("p3 banner", "--w-banner",
                         "%.0fpt does not fit %.0fpt of width in Rozha One (%d chars); "
                         "rendered at %.1fpt" % (w["banner"]["pt_a4"], bavail, len(btxt), bfit)))
    s.append(f'<div class="ws-banner" style="left:{bx}pt;top:{ly+10}pt;width:{bavail}pt;'
             f'font-size:{bfit:.1f}pt;white-space:nowrap;">{E(btxt)}</div>')

    # --- exercise 1 -------------------------------------------------------
    s.append(f'<div class="ws-h" style="left:38pt;top:148pt;">{E(e1["heading"])}</div>')
    s.append(f'<div class="ws-body" style="left:38pt;top:176pt;width:520pt;font-size:13pt;">'
             f'{E(e1["instruction"])}</div>')
    # 4 columns. The measured 3-column geometry (123.2pt chips at 195.05pt pitch)
    # cannot hold this issue's multi-word situations -- see README deviations.
    TX, TY, CH = 38.2, 224.0, 32.0
    widths = [196.0, 116.0, 110.0, 96.0]
    gap = 4.0
    xs, acc = [], TX
    for cw in widths:
        xs.append(acc)
        acc += cw + gap
    for cx, cw, lab in zip(xs, widths, t["columns"]):
        fs = 13 if len(lab) < 16 else 11
        s.append(f'<div class="chip" style="left:{cx}pt;top:{TY}pt;width:{cw}pt;'
                 f'height:{CH}pt;font-size:{fs}pt;">{E(lab)}</div>')
    ROW_H, R0 = 44.0, TY + CH + 8
    rows = t["rows_prefilled"]
    tbot = R0 + ROW_H * len(rows)
    for i, r in enumerate(rows):
        ry = R0 + i * ROW_H
        s.append(f'<div class="rowlab" style="left:{xs[0]+4}pt;top:{ry}pt;'
                 f'width:{widths[0]-8}pt;height:{ROW_H}pt;font-size:9.5pt;">{E(r)}</div>')
        if i:
            s.append(f'<div class="hrule" style="left:{TX}pt;top:{ry}pt;width:{acc-gap-TX}pt;"></div>')
    for cx in xs[1:]:
        s.append(f'<div class="vrule" style="left:{cx-gap/2}pt;top:{R0}pt;'
                 f'height:{ROW_H*len(rows)}pt;"></div>')

    # --- exercise 2 -------------------------------------------------------
    ey = tbot + 22
    s.append(f'<div class="ws-h" style="left:38pt;top:{ey}pt;">{E(e2["heading"])}</div>')
    fy = ey + 26
    for i, line in enumerate(e2["framing"]):
        s.append(f'<div class="ws-body" style="left:38pt;top:{fy+i*17}pt;'
                 f'width:520pt;font-size:13pt;">{E(line)}</div>')
    qy = fy + len(e2["framing"]) * 17 + 10
    for q in e2["questions"]:
        s.append(f'<div class="q" style="left:38pt;top:{qy}pt;width:520pt;font-size:12.5pt;">'
                 f'<b>{E(q["q"])}:</b> {E(q["text"])}</div>')
        s.append(f'<div class="qa" style="left:38pt;top:{qy+16}pt;font-size:12.5pt;">'
                 f'{E(q.get("answer_prompt","My answer:"))}</div>')
        s.append(f'<div class="arule" style="left:112pt;top:{qy+16}pt;'
                 f'width:446pt;height:14pt;"></div>')
        qy += 42

    # --- bonus ------------------------------------------------------------
    by = qy + 4
    art_x = bn["character_art"]["tara"]["bbox_pt"][0]
    p_w = art_x - 38 - 14                      # clear of the art that bleeds in
    p_fs = 12.0
    p_lines = max(1, -(-len(bn["prompt"]) // max(10, int(p_w / (p_fs * 0.50)))))
    s.append(f'<div class="ws-sub" style="left:38pt;top:{by}pt;width:{p_w}pt;'
             f'font-size:{p_fs}pt;line-height:1.24;">{E(bn["prompt"])}</div>')
    bx0, _, bx1, _ = bn["box"]["bbox_pt"]
    box_top = by + p_lines * p_fs * 1.24 + 8
    s.append(f'<div class="drawbox" style="left:{bx0}pt;top:{box_top}pt;'
             f'width:{bx1-bx0}pt;height:{PAGE_H-box_top-24}pt;"></div>')
    ax0, ay0, ax1, ay1 = bn["character_art"]["tara"]["bbox_pt"]
    s.append(f'<div class="panel open" style="left:{ax0}pt;top:{ay0}pt;'
             f'width:{min(ax1,PAGE_W)-ax0}pt;height:{min(ay1,PAGE_H)-ay0}pt;">'
             + art_block("W3-tara-kiko",
                         bn["character_art"]["tara"]["note"] + " " + bn["character_art"]["kiko"]["note"],
                         "worksheet art") + "</div>")
    s.append('<div class="folio" style="right:14pt;bottom:6pt;">3</div>')
    s.append("</section>")
    return "".join(s)


def main():
    title = SCRIPT["issue"]
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{E(title)} — Prayogtvisha</title>
<style>{CSS}</style>
</head><body>
<!-- Generated by render/build.py from pipeline/panel-script.json and
     pipeline/design-tokens.json. Do not hand-edit: run the builder.
     renderer_contract: every dialogue, narration, SFX and worksheet string
     below is copied verbatim from panel-script.json. -->
{page1()}
{page2()}
{page3()}
</body></html>
"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(doc)
    np = len(SCRIPT["page_1"]["panels"]) + len(SCRIPT["page_2"]["panels"])
    nd = sum(len(p.get("dialogue", [])) for k in ("page_1", "page_2") for p in SCRIPT[k]["panels"])
    nn = sum(len(p.get("narration", [])) for k in ("page_1", "page_2") for p in SCRIPT[k]["panels"])
    ns = sum(len(p.get("sfx", [])) for k in ("page_1", "page_2") for p in SCRIPT[k]["panels"])
    print("wrote %s" % os.path.relpath(OUT, ROOT))
    print("  3 pages | %d panels | %d bubbles | %d narration | %d sfx | scale %s"
          % (np, nd, nn, ns, SCALE))
    if OVERFLOW:
        print("\n  FIT REPORT -- %d item(s) exceed their box. Reported, not reworded:" % len(OVERFLOW))
        for where, who, detail in OVERFLOW:
            print("    [%s / %s] %s" % (where, who, detail))
    else:
        print("  fit report: all lettering inside its box")


if __name__ == "__main__":
    main()
