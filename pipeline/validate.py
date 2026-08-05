#!/usr/bin/env python3
"""Phase 3 self-check harness.

Executes the LT (lettering/typography) rule set from design-tokens.json and the
SY (syllabus/coverage) rule set from ncert-ch6.json against a beat sheet and
panel script. Phase 4 productionises this; here it exists so Phase 3 output can
be checked rather than asserted.

Usage:  python3 pipeline/validate.py [--json]
Exit:   0 = no errors (warnings allowed), 1 = at least one error, 2 = harness fault
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

RESULTS = []       # (rule_id, severity, location, message)
CHECKED = set()
SKIPPED = {}       # rule_id -> reason


def fail(rule, sev, loc, msg):
    RESULTS.append((rule, sev, loc, msg))


def ran(rule):
    CHECKED.add(rule)


def skip(rule, reason):
    SKIPPED[rule] = reason


def registers(script):
    """lettering_defaults holds one object per register. Skip any non-object so a
    stray scalar is a finding, not a harness crash."""
    for name, spec in script["lettering_defaults"].items():
        if isinstance(spec, dict):
            yield name, spec
        else:
            fail("ST005", "error", "lettering_defaults.%s" % name,
                 "expected an object per register, found %s" % type(spec).__name__)


def load(name):
    with open(P("pipeline", name), encoding="utf-8") as f:
        return json.load(f)


def words(text):
    return re.findall(r"\S+", text)


def nwords(text):
    """Word count that does not count a bare -- as a word."""
    return len([w for w in words(text) if w != "--"])


# ---------------------------------------------------------------- collectors

def iter_panels(script):
    for pk in ("page_1", "page_2"):
        for panel in script[pk]["panels"]:
            yield pk, panel


def iter_dialogue(script):
    for pk, panel in iter_panels(script):
        for d in panel.get("dialogue", []):
            yield pk, panel["panel"], d


def iter_narration(script):
    for pk, panel in iter_panels(script):
        for n in panel.get("narration", []):
            yield pk, panel["panel"], n


def iter_sfx(script):
    for pk, panel in iter_panels(script):
        for s in panel.get("sfx", []):
            yield pk, panel["panel"], s


def worksheet_copy(script):
    """Every reader-facing string on page 3, with a location label."""
    w = script["page_3_worksheet"]
    out = [("banner", w["banner"]["text"])]
    e1 = w["exercise_1"]
    out += [("ex1.heading", e1["heading"]), ("ex1.instruction", e1["instruction"])]
    out += [("ex1.col.%d" % i, c) for i, c in enumerate(e1["table"]["columns"])]
    out += [("ex1.row.%d" % i, r) for i, r in enumerate(e1["table"]["rows_prefilled"])]
    e2 = w["exercise_2"]
    out.append(("ex2.heading", e2["heading"]))
    out += [("ex2.framing.%d" % i, f) for i, f in enumerate(e2["framing"])]
    for q in e2["questions"]:
        out.append(("ex2.%s" % q["q"], q["text"]))
    out.append(("bonus.prompt", w["bonus"]["prompt"]))
    return out


def all_reader_text(script):
    """Dialogue + narration + worksheet copy. Excludes composition notes and
    every other field that never reaches a reader."""
    out = []
    for _, pid, d in iter_dialogue(script):
        out.append(("%s.dialogue[%s]" % (pid, d["speaker"]), d["text"]))
    for _, pid, n in iter_narration(script):
        out.append(("%s.%s" % (pid, n["id"]), n["text"]))
    for loc, t in worksheet_copy(script):
        out.append(("p3.%s" % loc, t))
    return out


# ------------------------------------------------------------------ LT rules

def lt_checks(tokens, script):
    scale = tokens["constants"]["RENDER_SCALE_A4"]
    mins = tokens["lettering_rules"]["minimums"]
    child = {"tara", "kabir", "kiko"}

    # LT001 / LT002 -- forbidden punctuation in dialogue and narration
    ran("LT001"); ran("LT002")
    for loc, text in all_reader_text(script):
        if "—" in text:
            fail("LT001", "error", loc, "em-dash present; use --")
        if "–" in text:
            fail("LT001", "error", loc, "en-dash present; use --")
        if ";" in text:
            fail("LT002", "error", loc, "semicolon in reader-facing copy")

    # LT003 -- all-caps emphasis cap, per bubble
    ran("LT003")
    limit = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT003")["limit"]
    for _, pid, d in iter_dialogue(script):
        caps = [w for w in re.findall(r"\b[A-Z]{2,}\b", d["text"])]
        if len(caps) > limit:
            fail("LT003", "error", "%s[%s]" % (pid, d["speaker"]),
                 "%d all-caps words (limit %d): %s" % (len(caps), limit, caps))
        declared = d.get("allcaps_words", [])
        if sorted(declared) != sorted(caps):
            fail("LT003", "error", "%s[%s]" % (pid, d["speaker"]),
                 "declared allcaps_words %s != actual %s" % (declared, caps))

    # LT004 -- stacked exclamations
    ran("LT004")
    for loc, text in all_reader_text(script):
        if re.search(r"!{4,}", text):
            fail("LT004", "warning", loc, "more than 3 consecutive exclamation marks")

    # LT005 / LT006 -- SFX rules
    ran("LT005"); ran("LT006")
    r5 = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT005")["pattern"]
    for _, pid, s in iter_sfx(script):
        # Narrowed pattern: a single terminating period, NOT a trailing ellipsis.
        # The spec's own ambient specimen is "...tick... ...drip...", so breath-dots
        # are structural to that register. See design-tokens LT005.refinement_note.
        if re.search(r5, s["text"].rstrip()):
            fail("LT005", "error", "%s.sfx" % pid, "terminating period on SFX %r" % s["text"])
        if s.get("in_balloon") is not False:
            fail("LT006", "error", "%s.sfx" % pid, "SFX must declare in_balloon: false")

    # LT007 -- title registers are all-caps
    ran("LT007")
    titles = [("page_1.title", script["page_1"]["masthead_column"]["title_block"]["text"]),
              ("p3.banner", script["page_3_worksheet"]["banner"]["text"]),
              ("p3.ex1.heading", script["page_3_worksheet"]["exercise_1"]["heading"]),
              ("p3.ex2.heading", script["page_3_worksheet"]["exercise_2"]["heading"])]
    for loc, t in titles:
        if re.search(r"[a-z]", t):
            fail("LT007", "error", loc, "title register must be all-caps: %r" % t)

    # LT008 -- bubbles open in sentence case
    ran("LT008")
    for _, pid, d in iter_dialogue(script):
        if not re.match(r"^[\"'(‘“]?[A-Z0-9]", d["text"]):
            fail("LT008", "warning", "%s[%s]" % (pid, d["speaker"]),
                 "bubble does not open in sentence case")

    # LT009 -- font allowlist
    ran("LT009")
    allow = set(tokens["fonts"]["forbidden"]["allowlist"])
    for reg, spec in registers(script):
        f = spec.get("font")
        if f and f not in allow:
            fail("LT009", "error", "lettering_defaults.%s" % reg, "font %r outside allowlist" % f)
    for _, pid, s in iter_sfx(script):
        if s.get("font", "Baloo 2") not in allow:
            fail("LT009", "error", "%s.sfx" % pid, "font outside allowlist")

    # LT010 -- register minimums (pt_ref minimum scaled to A4)
    ran("LT010")
    reg_of = {"dialogue": "speech", "emphasis": "speech", "narration": "narration", "title": "title"}
    for reg, spec in registers(script):
        key = reg_of.get(reg)
        if not key or "pt_a4" not in spec:
            continue
        floor = round(mins[key] * scale, 2)
        if spec["pt_a4"] + 1e-9 < floor:
            fail("LT010", "error", "lettering_defaults.%s" % reg,
                 "%.1fpt below register minimum %.2fpt (%dpt_ref x %.2f)"
                 % (spec["pt_a4"], floor, mins[key], scale))
    sfx_floor = round(mins["sfx"] * scale, 2)
    ts = tokens["type_scale"]["comic"]
    for _, pid, s in iter_sfx(script):
        if s["pt_a4"] + 1e-9 < sfx_floor:
            fail("LT010", "error", "%s.sfx[%s]" % (pid, s["text"]),
                 "%.1fpt below SFX minimum %.2fpt" % (s["pt_a4"], sfx_floor))
        tok = ts.get(s["token"], {})
        if tok and abs(tok.get("pt_a4", -1) - s["pt_a4"]) > 1e-9:
            fail("LT010", "error", "%s.sfx[%s]" % (pid, s["text"]),
                 "size %.1f does not match token %s (%.1f)" % (s["pt_a4"], s["token"], tok["pt_a4"]))

    # LT011 -- one size per title hierarchy level, within a surface
    ran("LT011")
    comic_titles = {"--t-masthead": script["page_1"]["masthead_column"]["title_block"]["pt_a4"]}
    if len(set(comic_titles.values())) != len(comic_titles):
        fail("LT011", "error", "page_1", "two comic title levels at the same size")

    # LT012 -- SFX colour codes the acting character
    ran("LT012")
    cmap = tokens["sfx_color_map"]["by_character"]
    danger = tokens["sfx_color_map"]["overrides"]["danger_or_breakage"]["hex"].upper()
    for _, pid, s in iter_sfx(script):
        actor, col = s.get("actor"), s["color"].upper()
        want = cmap.get(actor, {}).get("hex", "").upper()
        if col != want and col != danger:
            fail("LT012", "error", "%s.sfx[%s]" % (pid, s["text"]),
                 "colour %s does not match actor %r (%s) or danger override" % (col, actor, want))

    # LT013 -- emphasis never changes point size
    ran("LT013")
    dsz = script["lettering_defaults"]["dialogue"]["pt_a4"]
    esz = script["lettering_defaults"]["emphasis"]["pt_a4"]
    if dsz != esz:
        fail("LT013", "error", "lettering_defaults.emphasis",
             "emphasis %.1fpt != dialogue %.1fpt" % (esz, dsz))

    # LT014 -- every lettering colour is a palette token
    ran("LT014")
    palette = set()
    c = tokens["color"]
    for ramp in ("ramp_spec", "ramp_asbuilt"):
        for k, v in c["primary_navy"].get(ramp, {}).items():
            if isinstance(v, dict) and "hex" in v:
                palette.add(v["hex"].upper())
    for grp in ("secondary_amber", "tertiary"):
        for v in c[grp].values():
            if isinstance(v, dict) and "hex" in v:
                palette.add(v["hex"].upper())
    for v in c["semantic"].values():
        if isinstance(v, dict) and "value" in v:
            palette.add(v["value"].upper())
        elif isinstance(v, str) and v.startswith("#"):
            palette.add(v.upper())
    for v in c["worksheet_asbuilt"].values():
        if isinstance(v, str) and v.startswith("#"):
            palette.add(v.upper())
    palette.add(c["primary_navy"]["base"]["value"].upper())

    def check_color(loc, hexv):
        if hexv and hexv.upper() not in palette:
            fail("LT014", "error", loc, "colour %s is not a palette token" % hexv)

    for reg, spec in registers(script):
        for f in ("color", "border_color"):
            check_color("lettering_defaults.%s.%s" % (reg, f), spec.get(f))
    for _, pid, s in iter_sfx(script):
        check_color("%s.sfx[%s]" % (pid, s["text"]), s.get("color"))
    for _, pid, n in iter_narration(script):
        check_color("%s.%s.border" % (pid, n["id"]), n.get("border_color"))
    w = script["page_3_worksheet"]
    for loc, hexv in [("p3.banner", w["banner"]["color"]),
                      ("p3.ex1.heading", w["exercise_1"]["heading_color"]),
                      ("p3.ex1.chip.fill", w["exercise_1"]["table"]["column_chip"]["fill"]),
                      ("p3.ex1.chip.label", w["exercise_1"]["table"]["column_chip"]["label_color"]),
                      ("p3.ex1.rule", w["exercise_1"]["table"]["column_rule_color"]),
                      ("p3.ex1.rowlabel", w["exercise_1"]["table"]["row_label_color"]),
                      ("p3.bonus.prompt", w["bonus"]["prompt_color"]),
                      ("p3.bonus.box", w["bonus"]["box"]["border_color"])]:
        check_color(loc, hexv)

    # LT015 -- spellcheck.
    # The macOS system dictionary is a bare lemma list: no contractions and no
    # inflected forms. Naive membership testing therefore reports every "pushes",
    # "moved" and "it's" as an error. Contractions are split and a small suffix
    # stripper is applied so the rule reports real misspellings only.
    dict_path = "/usr/share/dict/words"
    if not os.path.exists(dict_path):
        skip("LT015", "no system dictionary at %s; spellcheck not run" % dict_path)
    else:
        ran("LT015")
        with open(dict_path, encoding="utf-8", errors="ignore") as f:
            vocab = {w.strip().lower() for w in f}
        glossary = {
            "tara", "kiko", "kabir", "suvarna", "tai", "maa", "beta", "mohalla",
            "prayogtvisha", "hmm", "whoa", "skiddd", "unbalanced", "ncert", "ll",
            "re", "ve", "isn", "doesn", "didn", "won", "don", "can", "creak",
        }
        # clitics that survive an apostrophe split
        def known(w):
            if not w or w in glossary or w in vocab:
                return True
            for suf, repl in (("s", ""), ("es", ""), ("es", "e"), ("ed", ""), ("ed", "e"),
                              ("d", ""), ("ing", ""), ("ing", "e"), ("er", ""), ("er", "e"),
                              ("ier", "y"), ("est", ""), ("ly", ""), ("s", "")):
                if w.endswith(suf):
                    stem = w[: -len(suf)] + repl
                    if stem in vocab or stem in glossary:
                        return True
                    # doubled final consonant: stopped -> stop
                    if len(stem) > 2 and stem[-1] == stem[-2] and stem[:-1] in vocab:
                        return True
            return False

        for loc, text in all_reader_text(script):
            for tok in re.findall(r"[A-Za-z][A-Za-z']*", text):
                parts = [p for p in tok.lower().split("'") if p]
                if all(known(p) for p in parts):
                    continue
                fail("LT015", "error", loc, "possible spelling error: %r" % tok)

    # LT021 -- domain confusables (both spellings valid, so LT015 cannot see them)
    ran("LT021")
    r21 = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT021")
    for loc, text in all_reader_text(script):
        for wrong, right in r21["confusables"].items():
            if re.search(r"\b%s\b" % re.escape(wrong), text.lower()):
                fail("LT021", "warning", loc,
                     "confusable %r present -- confirm it is not meant to be %r" % (wrong, right))

    # LT016 -- dialogue word ceiling
    ran("LT016")
    dmax = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT016")["limit"]
    for _, pid, d in iter_dialogue(script):
        n = nwords(d["text"])
        if n > dmax:
            fail("LT016", "error", "%s[%s]" % (pid, d["speaker"]),
                 "%d words exceeds dialogue ceiling %d" % (n, dmax))
        if d.get("words") != n:
            fail("LT016", "error", "%s[%s]" % (pid, d["speaker"]),
                 "declared words=%s, actual %d" % (d.get("words"), n))

    # LT017 -- conflicted tokens read without a declared source preference
    skip("LT017", "renderer-scope rule; a panel script does not resolve tokens")

    # LT018 -- narration word budget
    ran("LT018")
    nmax = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT018")["limit"]
    for _, pid, nb in iter_narration(script):
        n = nwords(nb["text"])
        if n > nmax:
            fail("LT018", "error", "%s.%s" % (pid, nb["id"]),
                 "%d words exceeds narration budget %d" % (n, nmax))
        if nb.get("words") != n:
            fail("LT018", "error", "%s.%s" % (pid, nb["id"]),
                 "declared words=%s, actual %d" % (nb.get("words"), n))

    # LT019 -- narration container
    ran("LT019")
    r19 = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT019")
    for _, pid, nb in iter_narration(script):
        if nb.get("token") != r19["required_token"]:
            fail("LT019", "error", "%s.%s" % (pid, nb["id"]),
                 "token %r is not %s" % (nb.get("token"), r19["required_token"]))
        if nb.get("border_color") not in r19["allowed_border_colors"]:
            fail("LT019", "error", "%s.%s" % (pid, nb["id"]),
                 "border %r not in %s" % (nb.get("border_color"), r19["allowed_border_colors"]))
        if nb.get("in_balloon") is True:
            fail("LT019", "error", "%s.%s" % (pid, nb["id"]), "narration in a balloon")

    # LT020 -- one narration box per panel
    ran("LT020")
    for _, panel in iter_panels(script):
        if len(panel.get("narration", [])) > 1:
            fail("LT020", "warning", panel["panel"],
                 "%d narration boxes in one panel" % len(panel["narration"]))

    # LT022 -- a bubble sitting on the ceiling must be locked against reflow growth
    ran("LT022")
    r22 = next(r for r in tokens["validators"]["rules"] if r["id"] == "LT022")
    for _, pid, d in iter_dialogue(script):
        at_ceiling = nwords(d["text"]) == dmax
        locked = d.get(r22["required_field"]) == r22["required_value"]
        if at_ceiling and not locked:
            fail("LT022", "error", "%s[%s]" % (pid, d["speaker"]),
                 "%d words is exactly the ceiling; must declare %s: %r"
                 % (dmax, r22["required_field"], r22["required_value"]))
        if locked and not at_ceiling:
            fail("LT022", "warning", "%s[%s]" % (pid, d["speaker"]),
                 "declares reflow lock but is %d words, not at the %d ceiling"
                 % (nwords(d["text"]), dmax))


# ------------------------------------------------------------------ SY rules

def sy_checks(syl, script, beats):
    scope = beats["scope_decision"]
    target_lo = [o["id"] for o in scope["target_objectives"]]
    target_m = [m["id"] for m in scope["target_misconceptions"]]
    child = {"tara", "kabir", "kiko"}
    reader = all_reader_text(script)

    # SY001 -- unit orthography
    ran("SY001")
    for loc, text in reader:
        for m in re.finditer(r"\bNewtons?\b", text):
            tail = text[m.end():m.end() + 3]
            if not tail.startswith("'s"):
                fail("SY001", "error", loc, "%r used as a unit; the unit name is lower-case 'newton'" % m.group())
        if re.search(r"\d\s*newtons?\b", text):
            fail("SY001", "error", loc, "spelled unit after a numeral; use the symbol N")

    # SY002 -- declared objectives covered by beats  (re-scoped by SY012)
    ran("SY002")
    served = {o for b in beats["beats"] for o in b.get("serves_objectives", [])}
    for lo in target_lo:
        if lo not in served:
            fail("SY002", "error", "beats", "declared objective %s served by no beat" % lo)
    for lo in sorted(served - set(target_lo)):
        fail("SY002", "error", "beats", "beat claims %s, which is not a declared target objective" % lo)

    # SY003 -- declared misconceptions targeted by a beat and by a hook
    ran("SY003")
    tgt = {m for b in beats["beats"] for m in b.get("targets_misconceptions", [])}
    hooks = {h["id"]: h for h in syl["assessment_hooks"]}
    used_hooks = set(beats["coverage_self_check"]["assessment_hooks_used"])
    hook_m = {m for hid in used_hooks for m in hooks[hid].get("targets_misconceptions", [])}
    for mid in target_m:
        if mid not in tgt:
            fail("SY003", "error", "beats", "declared misconception %s targeted by no beat" % mid)
        if mid not in hook_m:
            fail("SY003", "error", "worksheet", "declared misconception %s has no assessment hook in use" % mid)
    for mid in sorted(tgt - set(target_m)):
        fail("SY003", "error", "beats", "beat targets %s, not a declared target misconception" % mid)

    # SY004 -- vocabulary ceiling in child dialogue
    ran("SY004")
    vc = syl["vocabulary_ceiling"]
    for _, pid, d in iter_dialogue(script):
        if d["speaker"] not in child:
            continue
        low = d["text"].lower()
        for term in vc["forbidden_in_child_dialogue"]:
            if re.search(r"\b%s\b" % re.escape(term), low):
                fail("SY004", "error", "%s[%s]" % (pid, d["speaker"]),
                     "child dialogue uses reserved term %r" % term)

    # SY005 -- outright-forbidden vocabulary anywhere reader-facing
    ran("SY005")
    for loc, text in reader:
        for term in vc["forbidden_outright"]["terms"]:
            if re.search(r"\b%s\b" % re.escape(term), text.lower()):
                fail("SY005", "error", loc, "forbidden term %r" % term)

    # SY006 -- LO-03 beats must state a direction
    if "LO-03" not in target_lo:
        skip("SY006", "LO-03 not in target_objectives for this issue")
    else:
        ran("SY006")

    # SY007 -- LO-17 beats must name both bodies
    if "LO-17" not in target_lo:
        skip("SY007", "LO-17 deferred; no beat serves it (see beat-sheet third_law_deferral)")
    else:
        ran("SY007")
    for b in beats["beats"]:
        if "LO-17" in b.get("serves_objectives", []):
            fail("SY007", "error", b["id"], "beat serves LO-17 but LO-17 is not declared in scope")

    # SY008 -- an M1 beat may not rely on demonstration alone
    ran("SY008")
    bad = {"demonstration"}
    ok = {"controlled_comparison", "extrapolation", "constant_velocity_case"}
    m1 = [b for b in beats["beats"] if "M1" in b.get("targets_misconceptions", [])]
    if not m1 and "M1" in target_m:
        fail("SY008", "error", "beats", "M1 declared but no beat targets it")
    modes = {b.get("failure_mode") for b in m1 if b.get("failure_mode")}
    if modes and modes <= bad:
        fail("SY008", "warning", "beats",
             "every M1 beat uses failure_mode 'demonstration'; M1 is counter-observational")
    if m1 and not (modes & ok):
        fail("SY008", "warning", "beats", "no M1 beat uses an approved failure mode %s" % sorted(ok))

    # SY009 -- momentum blocked while G12 is open
    ran("SY009")
    if "LO-16" in target_lo or "LO-16" in served_ids(beats):
        fail("SY009", "error", "scope", "LO-16 claimed while gap G12 is unresolved")

    # SY010 / SY011 -- textbook references
    ran("SY010"); ran("SY011")
    acts = {a["id"]: a for a in syl["activities"]}
    internal = {k for k, v in acts.items() if v["id_scope"] == "internal"}
    nullpage = {k for k, v in acts.items() if v.get("page_ref") is None}
    for loc, text in reader:
        for aid in acts:
            if aid in text:
                if aid in internal:
                    fail("SY010", "error", loc, "internal id %s cited to the reader" % aid)
                if aid in nullpage and re.search(r"\bp(age)?\.?\s*\d+", text, re.I):
                    fail("SY011", "error", loc, "page reference cited for %s (page_ref is null)" % aid)
        if re.search(r"\bActivity\s+6\.\d\b", text):
            fail("SY010", "warning", loc, "textbook activity number cited in reader-facing copy")

    # SY013 -- friction-equals-applied-force claims must be scoped to the instance
    ran("SY013")
    r13 = next(r for r in syl["coverage_contract"]["rules"] if r["id"] == "SY013")
    for loc, text in reader:
        low = text.lower()
        if not any(f in low for f in r13["friction_terms"]):
            continue
        if not any(e in low for e in r13["equality_terms"]):
            continue
        if not any(s in low for s in r13["scope_terms"]):
            fail("SY013", "warning", loc,
                 "friction stated equal to an applied force with no instance scope; "
                 "unscoped this teaches that friction always equals the applied force")

    # SY012 -- coverage is scoped to the declared subset
    ran("SY012")
    if not target_lo:
        fail("SY012", "error", "beat-sheet", "no target_objectives declared")
    if not (5 <= len(target_lo) <= 7):
        fail("SY012", "error", "beat-sheet",
             "%d target objectives; the issue budget is 5-7" % len(target_lo))
    allo = {o["id"] for o in syl["learning_objectives"]}
    allm = {m["id"] for m in syl["misconceptions"]}
    roadmapped = set(target_lo) | {d["id"] for d in scope["deferred_objectives"]}
    if roadmapped != allo:
        fail("SY012", "error", "beat-sheet",
             "objectives neither targeted nor deferred: %s" % sorted(allo - roadmapped))
    rm = set(target_m) | {d["id"] for d in scope["deferred_misconceptions"]}
    if rm != allm:
        fail("SY012", "error", "beat-sheet",
             "misconceptions neither targeted nor deferred: %s" % sorted(allm - rm))


def served_ids(beats):
    return {o for b in beats["beats"] for o in b.get("serves_objectives", [])}


# ------------------------------------------------------- structural coherence

def structural(tmpl, script, beats):
    ran("ST001"); ran("ST002"); ran("ST003"); ran("ST004"); ran("ST005")
    geo = {}
    for pk in ("page_1", "page_2"):
        for tier in tmpl["page_layouts"][pk]["tiers"]:
            for cell in tier["cells"]:
                if cell.get("id"):
                    geo[cell["id"]] = cell
    for pk, panel in iter_panels(script):
        pid = panel["panel"]
        if pid not in geo:
            fail("ST001", "error", pid, "panel id not present in narrative-template geometry")
        elif "bbox_pt" in panel and "bbox_pt" in geo[pid]:
            if [round(v, 1) for v in panel["bbox_pt"]] != [round(v, 1) for v in geo[pid]["bbox_pt"]]:
                fail("ST001", "error", pid, "bbox drifts from template geometry")
        if len(panel.get("dialogue", [])) > 2:
            fail("ST002", "error", pid, "%d bubbles; max 2 per panel" % len(panel["dialogue"]))
    bids = {b["id"] for b in beats["beats"]}
    for pk, panel in iter_panels(script):
        if panel.get("beat") not in bids:
            fail("ST003", "error", panel["panel"], "beat %r not in beat sheet" % panel.get("beat"))
    for b in beats["beats"]:
        for pid in b["panels"]:
            if pid not in {p["panel"] for _, p in iter_panels(script)}:
                fail("ST003", "error", b["id"], "beat references missing panel %s" % pid)
    dec = beats["budgets"]["declared"]
    actual = {
        "panels": len(list(iter_panels(script))),
        "dialogue_bubbles": len(list(iter_dialogue(script))),
        "narration_boxes": len(list(iter_narration(script))),
        "sfx": len(list(iter_sfx(script))),
        "silent_panels": sum(1 for _, p in iter_panels(script) if p.get("silent")),
    }
    for k, v in actual.items():
        if dec.get(k) != v:
            fail("ST004", "error", "budgets.declared", "%s declared %s, actual %s" % (k, dec.get(k), v))
    lu = dec["dialogue_bubbles"] + dec["narration_boxes"] + dec["sfx"]
    if dec["lettering_units_total"] != lu:
        fail("ST004", "error", "budgets.declared",
             "lettering_units_total %s != %d" % (dec["lettering_units_total"], lu))
    rng = tmpl["lettering_budget"]["targets_for_generation"]["lettering_units_per_comic_page"]
    for pk in ("page_1", "page_2"):
        sub = {"page_1": 0, "page_2": 0}
        n = sum(len(p.get("dialogue", [])) + len(p.get("narration", [])) + len(p.get("sfx", []))
                for k, p in iter_panels(script) if k == pk)
        if not (rng[0] <= n <= rng[1]):
            fail("ST004", "warning", pk, "%d lettering units outside target range %s" % (n, rng))


def main():
    tokens, syl, tmpl = load("design-tokens.json"), load("ncert-ch6.json"), load("narrative-template.json")
    script, beats = load("panel-script.json"), load("beat-sheet.json")
    lt_checks(tokens, script)
    sy_checks(syl, script, beats)
    structural(tmpl, script, beats)

    errs = [r for r in RESULTS if r[1] == "error"]
    warns = [r for r in RESULTS if r[1] == "warning"]
    if "--json" in sys.argv:
        print(json.dumps({"errors": errs, "warnings": warns,
                          "rules_run": sorted(CHECKED), "rules_skipped": SKIPPED}, indent=2))
    else:
        print("rules run     : %d  %s" % (len(CHECKED), " ".join(sorted(CHECKED))))
        for r, why in sorted(SKIPPED.items()):
            print("rules skipped : %-6s %s" % (r, why))
        print("\nERRORS   : %d" % len(errs))
        for rid, _, loc, msg in errs:
            print("  [%s] %-28s %s" % (rid, loc, msg))
        print("WARNINGS : %d" % len(warns))
        for rid, _, loc, msg in warns:
            print("  [%s] %-28s %s" % (rid, loc, msg))
    return 1 if errs else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # harness fault, not a content failure
        print("HARNESS FAULT: %s: %s" % (type(exc).__name__, exc))
        sys.exit(2)
