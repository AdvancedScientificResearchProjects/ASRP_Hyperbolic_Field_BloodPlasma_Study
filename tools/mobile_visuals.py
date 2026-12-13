#!/usr/bin/env python3
"""Phone twins of the showcase visuals of tools/build_visuals.py (never hand-edit the SVG output; edit this file).

    python3 tools/build_visuals.py          (writes the desktop figures and, through main() here, their twins)

Output: NAME-mobile.{en,ru}.svg next to every NAME.{en,ru}.svg that build_visuals.py writes (icons excluded: they
are 44 px decorations). Every label, number, colour and status word comes from the same dictionaries and the same
tools/facts.py values as the desktop figure; only the layout differs (portrait, MW units wide, top to bottom).
Where a desktop subtitle names a direction ("left to right") the twin says "top to bottom" instead (MOBILE_SUB).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobilekit import *  # noqa: E402,F401,F403
import mobilekit as mk  # noqa: E402
import build_visuals as bv  # noqa: E402

F, fmt, STATE = bv.F, bv.fmt, bv.STATE

MOBILE_SUB = {
    "design": {"en": "Top to bottom: samples, photographs, readers", "ru": "Сверху вниз: образцы, фотографии, читатели"},
    "claim": {"en": "Each card: the texts, then what the files support", "ru": "В каждой карточке: тексты, затем то, что подтверждают файлы"},
}


def banner(lang):
    c = bv.BANNER[lang]
    cv = Portrait(c["title"], fmt(c["desc"]))
    y = 38
    cv.o.append(text(PAD, y, c["kicker"], FS_SMALL, TEAL, "start", 700, 0, INNER))
    y += 22
    cv.o.append(text(PAD, y, c["tag"], FS_SMALL, MUTED, "start", 700, 1.5, INNER))
    y += 44
    cv.o.append(text(PAD, y, c["title"], 30, INK, "start", 800, 0, INNER))
    for line in c["sub"]:
        y += 25
        cv.o.append(text(PAD, y, line, FS_BODY, MUTED, "start", 400, 0, INNER))
    # three tubes, same colours and fill levels as the desktop banner, scaled to 0.7
    y += 30
    cols = [MUTED, TEAL, VIOLET]
    for i, (lab, col) in enumerate(zip(c["vials"], cols)):
        x = 70 + i * 110
        cv.o.append("<rect x='%d' y='%d' width='40' height='120' rx='17' fill='%s' fill-opacity='0.35' stroke='%s' stroke-width='2.2'/>" % (x, y + 6, PANEL, col))
        level = [50, 43, 65][i]
        cv.o.append("<rect x='%d' y='%d' width='34' height='%d' rx='13' fill='%s' fill-opacity='0.45'/>" % (x + 3, y + 6 + level, 120 - level - 3, col))
        cv.o.append("<rect x='%d' y='%d' width='46' height='9' rx='4' fill='%s'/>" % (x - 3, y, col))
        cv.o.append(text(x + 20, y + 150, lab, FS_SMALL, INK, "middle", 700))
    y += 176
    for i, chip in enumerate(c["chips"]):
        chip = chip.format(**F)
        w = text_width(chip, FS_KICKER, True) + 28
        if w > INNER:
            raise SystemExit("chip does not fit the phone banner: %r" % chip)
        col = [GOLD, TEAL, GREEN][i]
        cv.o.append("<rect x='%d' y='%d' width='%.1f' height='34' rx='17' fill='%s' stroke='%s'/>" % (PAD, y, w, PANEL, col))
        cv.o.append(text("%.1f" % (PAD + w / 2), y + 22, chip, FS_KICKER, INK, "middle", 700))
        y += 44
    cv.y = y
    cv.para(c["foot"])
    return cv.done()


def design(lang):
    c = bv.DESIGN[lang]
    st = STATE[lang]
    cv = Portrait(c["title"], fmt(c["desc"]), c["title"], MOBILE_SUB["design"][lang], c["tag"])
    t, body = c["c1"]
    donors = cv.card(fmt(t), [fmt(b) for b in body], stroke=GOLD)
    cv.y += 16
    conds = []
    for i, (nm, sub, col) in enumerate(c["conds"]):
        if i:
            cv.y += 10
        conds.append(cv.card(nm, [sub], stroke=col, x=PAD + 30, w=INNER - 60))
    cv.rail_out(donors, conds, GOLD)
    cv.gap()
    t, body = c["c3"]
    photos = cv.card(fmt(t), [fmt(b) for b in body], stroke=BLUE)
    cv.rail_in(conds, photos, BLUE)
    cv.y += 16
    readers = []
    for i, (nm, sub, state) in enumerate(c["readers"]):
        label, col = st[state]
        if i:
            cv.y += 10
        readers.append(cv.card(nm, [fmt(sub)], [(label, col)], stroke=col, title_size=14, x=PAD + 30, w=INNER - 30))
    cv.rail_out(photos, readers, BLUE)
    cv.gap(18)
    cv.card(None, [fmt(c["absent"])], stroke=AMBER)
    cv.foot(c["foot"])
    return cv.done()


def units(lang):
    c = bv.UNITS[lang]
    cv = Portrait(c["title"], fmt(c["desc"]), c["title"], c["sub"], c["tag"])
    cv.chain([(fmt(t), [fmt(b) for b in body], [], col) for t, body, col in c["boxes"]])
    cv.foot(fmt(c["foot"]))
    return cv.done()


def claimed(lang):
    c = bv.CLAIM[lang]
    st = STATE[lang]
    cv = Portrait(c["title"], fmt(c["desc"]), c["title"], MOBILE_SUB["claim"][lang], c["tag"])
    for i, (topic, claim, shown, state) in enumerate(c["rows"]):
        label, col = st[state]
        if i:
            cv.y += 22
        cv.y += 18
        cv.o.append(text(PAD, cv.y, topic, FS_BODY, INK, "start", 700, 0, 150))
        cv.status(MW - PAD, cv.y, label, col, "end", box=INNER - 160)
        cv.y += 8
        cv.kicker(c["cols"][1], TEAL)
        cv.card(None, [fmt(claim)], stroke=BLUE, center=False)
        cv.kicker(c["cols"][2], TEAL)
        cv.card(None, [fmt(shown)], stroke=col, center=False)
    cv.foot(c["foot"])
    return cv.done()


def bars(lang):
    c = bv.BARS[lang]
    cv = Portrait(c["title"], fmt(c["desc"]), c["title"], fmt(c["sub"]), c["tag"])
    x0, x1 = PAD, MW - PAD
    span = x1 - x0
    cxp = x0 + span * float(F["chance_pct"]) / 100
    cv.y += 6
    cv.o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2' stroke-dasharray='6 5'/>" % (x0 + 6, cv.y - 14, x0 + 6, cv.y + 4, TEAL))
    cv.o.append(text(x0 + 18, cv.y, fmt(c["chance"]), FS_SMALL, TEAL, "start", 700, 0, 200))
    top = cv.y + 8
    cv.y = top
    for k in ["gemini", "perplexity", "groq", "openai"]:
        pct = float(F[k + "_pct"])
        state = "above" if pct > 40 else ("near" if pct > 30 else "below")
        col = GOLD if state == "above" else AMBER
        cv.y += 22
        cv.o.append(text(x0, cv.y, c["names"][k], FS_BODY, INK, "start", 700, 0, INNER))
        cv.y += 19
        cv.o.append(text(x0, cv.y, c["n"].format(n=F[k + "_n"], r=F[k + "_runs"]), FS_SMALL, MUTED, "start", 400, 0, INNER))
        cv.y += 10
        y = cv.y
        cv.o.append("<rect x='%d' y='%d' width='%d' height='30' rx='6' fill='%s' stroke='%s'/>" % (x0, y, span, PANEL, LINE))
        cv.o.append("<rect x='%d' y='%d' width='%.1f' height='30' rx='6' fill='%s' fill-opacity='0.85'/>" % (x0, y, span * pct / 100, col))
        cv.o.append("<line x1='%.1f' y1='%d' x2='%.1f' y2='%d' stroke='%s' stroke-width='2' stroke-dasharray='6 5'/>" % (cxp, y - 5, cxp, y + 35, TEAL))
        cv.o.append(text(x1 - 10, y + 21, "%s%%" % F[k + "_pct"], FS_BODY, INK, "end", 700, 0, 70))
        cv.y += 30 + 19
        cv.status(x0, cv.y, c["state"][state], col, box=INNER)
        cv.y += 6
    cv.y += 20
    for tick in (0, 25, 50, 75, 100):
        tx = x0 + span * tick / 100
        anchor = "start" if tick == 0 else ("end" if tick == 100 else "middle")
        cv.o.append(text("%.1f" % tx, cv.y, "%d%%" % tick, FS_SMALL, MUTED, anchor, 400, 0, 60))
    cv.foot(c["foot"])
    return cv.done()


def timeline(lang):
    c = bv.TL[lang]
    st = STATE[lang]
    cv = Portrait(c["title"], c["desc"], c["title"], c["sub"], c["tag"])
    dots = []
    for i, (date, txt, state, path, needle) in enumerate(bv.TIMELINE):
        if needle not in open(os.path.join(bv.ROOT, path), encoding="utf-8").read():
            raise SystemExit("timeline: %r not found in %s" % (needle, path))
        label, col = st[state]
        if i:
            cv.y += 16
        cv.y += 20
        dots.append((cv.y - 5, col, state))
        cv.o.append(text(PAD + 26, cv.y, date, FS_BODY, INK, "start", 700, 0, 150))
        cv.status(MW - PAD, cv.y, label, col, "end", box=INNER - 26 - 150)
        cv.para(txt[lang], INK, FS_SMALL, x=PAD + 26, w=INNER - 26)
    for i, (y, col, state) in enumerate(dots):
        if i < len(dots) - 1:
            dash = " stroke-dasharray='5 6'" if state == "plan" or dots[i + 1][2] == "plan" else ""
            cv.o.append("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='2'%s/>" % (PAD + 8, y + 8, PAD + 8, dots[i + 1][0] - 8, LINE, dash))
        cv.o.append("<circle cx='%d' cy='%.1f' r='7' fill='%s' stroke='%s' stroke-width='2.4'/>" % (PAD + 8, y, BG0, col))
    cv.foot(c["foot"])
    return cv.done()


TWINS = [("guide/assets/banner/hero-banner.%s.svg", banner), ("guide/assets/diagrams/study-design.%s.svg", design),
         ("guide/assets/diagrams/units.%s.svg", units), ("guide/assets/diagrams/claimed-vs-shown.%s.svg", claimed),
         ("guide/assets/diagrams/blinded-results.%s.svg", bars), ("guide/assets/diagrams/timeline.%s.svg", timeline)]


def main():
    for lang in ("en", "ru"):
        for pattern, fn in TWINS:
            write(mk.mobile_name(pattern % lang), fn(lang))


if __name__ == "__main__":
    main()
