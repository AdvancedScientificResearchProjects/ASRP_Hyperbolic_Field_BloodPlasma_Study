#!/usr/bin/env python3
"""Phone twins of the redrawn figures of tools/build_redraws.py and tools/redraws_more.py (never hand-edit the output).

    python3 tools/build_redraws.py          (writes the desktop redraws and, through main() here, their twins)

Output: guide/assets/diagrams/redraw-<name>-mobile.{en,ru}.svg next to every redraw-<name>.{en,ru}.svg.

Same labels by construction: each desktop figure function is run once against a recording canvas (`record`), which
keeps every card (title, body lines, status words, colour), every free label, panel, arrow and footnote in drawing
order; the twin lays out exactly those recorded items in portrait. Nothing is typed twice, so a twin cannot drift
from its desktop figure; when a desktop figure gains or loses a card, `need()` stops the build. Arrows are re-routed
for the portrait layout; the edges of the team figure are read off the recorded arrows.
"""
import datetime
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mobilekit import *  # noqa: E402,F401,F403
import mobilekit as mk  # noqa: E402
import svgkit  # noqa: E402
import build_redraws as br  # noqa: E402
import redraws_more as rm  # noqa: E402


# ---------------------------------------------------------------- recording
class Rec(svgkit.Canvas):
    """Canvas look-alike that records what a desktop figure draws instead of drawing it."""

    def __init__(self, w, h, title, desc, heading=None, sub=None, tag=None):
        self.w, self.h = w, h
        self.title, self.desc, self.heading, self.sub, self.tag = title, desc, heading, sub, tag
        self.o, self._markers = [], set()
        self.boxes, self.labels, self.panels, self.arrows, self.feet, self.events = [], [], [], [], [], []

    def box(self, x, y, w, title=None, lines=(), status=(), stroke=TEAL, h=None, **kw):
        b = {"t": title, "l": list(lines), "s": list(status), "c": stroke, "x": x, "y": y, "w": w, "h": h}
        self.boxes.append(b)
        self.events.append(("box", b))
        return (x, y, w, h or 0)

    def label(self, x, y, s, size=FS_SMALL, color=MUTED, anchor="start", weight=400, box=None):
        lab = {"s": s, "c": color, "x": x, "y": y, "size": size}
        self.labels.append(lab)
        self.events.append(("label", lab))

    def panel(self, x, y, w, h, label=None, color=LINE, fill=PANEL, opacity=1.0):
        p = {"label": label, "c": color, "x": x, "y": y, "w": w, "h": h}
        self.panels.append(p)
        self.events.append(("panel", p))

    def arrow(self, pts, color=TEAL, dashed=False, label=None, **kw):
        self.arrows.append({"pts": pts, "c": color, "label": label})


def record(fn, *args):
    """Run a desktop figure function against Rec; return the recording."""
    saved = (br.Canvas, rm.Canvas, br.foot, rm.foot, br.done, rm.done)
    br.Canvas = rm.Canvas = Rec
    br.foot = rm.foot = lambda cv, parts, bottom: cv.feet.append(parts)
    br.done = rm.done = lambda cv: cv
    try:
        return fn(*args)
    finally:
        br.Canvas, rm.Canvas, br.foot, rm.foot, br.done, rm.done = saved


def need(r, boxes, what):
    if len(r.boxes) != boxes:
        raise SystemExit("phone twin of %r expects %d cards, the desktop figure now has %d: update tools/mobile_redraws.py"
                         % (what, boxes, len(r.boxes)))


def C(b):
    """Recorded card -> (title, lines, status, colour) for Portrait.card/chain/row."""
    return (b["t"], b["l"], b["s"], b["c"])


def start(r):
    return Portrait(r.title, r.desc, r.heading, r.sub, r.tag)


def card(cv, b, **kw):
    return cv.card(b["t"], b["l"], b["s"], b["c"], **kw)


def finish(cv, r):
    if r.feet:
        cv.foot(r.feet[0])
    return cv.done()


IND = 30  # indent of cards hanging off a rail


def stack(cv, bs, x=PAD + IND, w=INNER - IND, gap=10, title_size=15):
    out = []
    for i, b in enumerate(bs):
        if i:
            cv.y += gap
        out.append(card(cv, b, x=x, w=w, title_size=title_size))
    return out


def chain_from(cv, prev, bs, x=PAD, w=INNER, col=MUTED, gap=GAP):
    out = []
    for b in bs:
        cv.gap(gap)
        nb = card(cv, b, x=x, w=w)
        cv.down(prev, nb, col)
        out.append(nb)
        prev = nb
    return out


# ---------------------------------------------------------------- figures
def branchy(r, head, branches, first, tail, col_fan):
    """Chain `head`, then the branch cards on a rail (the branch `first` placed last so the tail can continue under
    it), then `tail` chained below that branch. Used by overview and protocol."""
    cv = start(r)
    hs = cv.chain([C(r.boxes[i]) for i in head])
    cv.y += 16
    order = [i for i in branches if i != first] + [first]
    bs = stack(cv, [r.boxes[i] for i in order])
    cv.rail_out(hs[-1], bs, col_fan)
    chain_from(cv, bs[-1], [r.boxes[i] for i in tail], x=PAD + IND, w=INNER - IND)
    return finish(cv, r)


def overview(lang):
    r = record(br.overview, lang)
    need(r, 10, "overview")
    return branchy(r, [0, 1, 2], [3, 4, 5, 6], 3, [7, 8, 9], BLUE)


def protocol(lang):
    r = record(br.protocol, lang)
    need(r, 11, "protocol")
    return branchy(r, [0, 1, 2, 3], [4, 5, 6, 7], 4, [8, 9, 10], AMBER)


def patent(lang):
    r = record(br.patent, lang)
    need(r, 5, "patent")
    cv = start(r)
    pt = card(cv, r.boxes[0])
    cv.gap(56)
    em = card(cv, r.boxes[1])
    cv.down(pt, em, GOLD)
    mid = pt[1] + pt[3] + 28
    protects, claimed, used = r.labels[0], r.labels[1], r.labels[2]
    cv.o.append(text(MW / 2 + 14, mid - 6, protects["s"], FS_SMALL, protects["c"], "start", 600, 0, INNER / 2 - 14))
    cv.o.append(text(MW / 2 + 14, mid + 12, claimed["s"], FS_SMALL, claimed["c"], "start", 600, 0, INNER / 2 - 14))
    cv.y += 40
    cv.o.append(text(PAD + IND, cv.y - 12, used["s"], FS_SMALL, used["c"], "start", 600, 0, INNER - IND))
    studies = stack(cv, r.boxes[2:5])
    cv.rail_out(em, studies, AMBER)
    return finish(cv, r)


def dates(lang):
    r = record(br.dates, lang)
    need(r, 11, "dates")
    cv = start(r)
    cv.y -= 18
    cv.kicker(r.labels[0]["s"], r.labels[0]["c"])
    cv.chain([C(b) for b in r.boxes[:7]])
    cv.y += 10
    cv.kicker(r.labels[1]["s"], r.labels[1]["c"])
    cv.chain([C(b) for b in r.boxes[7:]])
    return finish(cv, r)


def timelapse(lang, v6=False):
    r = record(br.timelapse, lang, v6)
    need(r, 7, "timelapse")
    cv = start(r)
    plan = r.labels[0]
    cv.status(PAD, cv.y, plan["s"], plan["c"], box=INNER)
    cv.y += 14
    hs = cv.chain([C(b) for b in r.boxes[:4]])
    cv.gap()
    two = cv.row([C(b) for b in r.boxes[4:6]])
    cv.fan(hs[-1], two, GREEN)
    cv.gap()
    cmp_ = card(cv, r.boxes[6])
    cv.join(two, cmp_)
    return finish(cv, r)


def issue6(lang):
    return timelapse(lang, True)


def pipeline(lang):
    r = record(br.pipeline, lang)
    need(r, 7, "pipeline")
    cv = start(r)
    hs = cv.chain([C(b) for b in r.boxes[:2]])
    cv.gap()
    two = cv.row([C(b) for b in r.boxes[2:4]])
    cv.fan(hs[-1], two, TEAL)
    cv.gap()
    s3 = card(cv, r.boxes[4])
    cv.join(two, s3)
    chain_from(cv, s3, r.boxes[5:7])
    return finish(cv, r)


def data_photos(lang):
    r = record(rm.data_photos, lang)
    cv = start(r)
    tot = sum(n for _, n in rm.COUNTS)
    cx0, rad = MW / 2, 130
    cy0 = cv.y + rad
    a0 = -math.pi / 2
    for (code, n), col in zip(rm.COUNTS, rm.COLS):
        a1 = a0 + 2 * math.pi * n / tot
        large = 1 if a1 - a0 > math.pi else 0
        cv.o.append("<path d='M%.1f,%.1f L%.1f,%.1f A%d,%d 0 %d 1 %.1f,%.1f Z' fill='%s' fill-opacity='0.85' stroke='%s' stroke-width='2'/>" % (
            cx0, cy0, cx0 + rad * math.cos(a0), cy0 + rad * math.sin(a0), rad, rad, large, cx0 + rad * math.cos(a1), cy0 + rad * math.sin(a1), col, BG0))
        am = (a0 + a1) / 2
        cv.o.append(text("%.1f" % (cx0 + rad * 0.68 * math.cos(am)), "%.1f" % (cy0 + rad * 0.68 * math.sin(am) + 5),
                         "%d%%" % round(100 * n / tot), 14, BG0, "middle", 800))
        a0 = a1
    cv.y = cy0 + rad + 20
    if len(r.labels) != 2 * len(rm.COUNTS):
        raise SystemExit("phone twin of data-photos: legend changed on the desktop figure")
    for i, col in enumerate(rm.COLS):
        cv.y += 30
        cv.o.append("<rect x='%d' y='%d' width='18' height='18' rx='4' fill='%s'/>" % (PAD + 40, cv.y - 14, col))
        cv.o.append(text(PAD + 70, cv.y, r.labels[2 * i]["s"], FS_BODY, INK, "start", 700, 0, 140))
        cv.o.append(text(PAD + 220, cv.y, r.labels[2 * i + 1]["s"], FS_BODY, MUTED, "start", 400, 0, 120))
    cv.y += 6
    return finish(cv, r)


def data_dates(lang):
    r = record(rm.data_dates, lang)
    need(r, 7, "data-dates")
    cv = start(r)
    cv.chain([C(b) for b in r.boxes])
    return finish(cv, r)


def data_metrics(lang):
    r = record(rm.data_metrics, lang)
    cv = start(r)
    groups = []
    for kind, ev in r.events:
        if kind == "panel":
            groups.append({"panel": ev, "labels": [], "boxes": []})
        elif kind == "label":
            groups[-1]["labels"].append(ev)
        elif kind == "box":
            groups[-1]["boxes"].append(ev)
    if len(groups) != 3:
        raise SystemExit("phone twin of data-metrics expects three columns")
    for gi, g in enumerate(groups):
        col = g["panel"]["c"]
        if gi:
            cv.y += 18
        top = cv.y
        at = len(cv.o)
        name, sub = g["labels"]
        cv.y += 30
        cv.o.append(text(MW / 2, cv.y, name["s"], 18, INK, "middle", 800, 0, INNER - 24))
        cv.y += 22
        cv.o.append(text(MW / 2, cv.y, sub["s"], FS_SMALL, sub["c"], "middle", 800, 0, INNER - 24))
        cv.y += 14
        bs = g["boxes"]
        for k in range(0, len(bs), 2):
            if k:
                cv.y += 10
            pair = bs[k:k + 2]
            cv.row([C(b) for b in pair], gap=10, x=PAD + 12, w=INNER - 24, title_size=14)
        cv.y += 14
        cv.o.insert(at, "<rect x='%d' y='%.1f' width='%d' height='%.1f' rx='%d' fill='%s' stroke='%s'/>"
                    % (PAD, top, INNER, cv.y - top, RADIUS + 2, PANEL, col))
    return finish(cv, r)


def data_flow(lang):
    r = record(rm.data_flow, lang)
    need(r, 7, "data-flow")
    cv = start(r)
    src = card(cv, r.boxes[0])
    cv.y += 16
    lefts = []
    for i in range(3):
        if i:
            cv.y += 14
        cond, vals = r.boxes[1 + 2 * i], r.boxes[2 + 2 * i]
        a, b = cv.row([C(cond), C(vals)], gap=28, x=PAD + IND, w=INNER - IND)
        cv.arrow([(a[0] + a[2], a[1] + a[3] / 2), (b[0] - 3, b[1] + b[3] / 2)], cond["c"])
        lefts.append(a)
    cv.rail_out(src, lefts, GOLD)
    return finish(cv, r)


def tree(r, sizes, root_col=GOLD):
    """Root card; each kid on a rail from the root; each kid's leaves on a rail from the kid."""
    cv = start(r)
    root = card(cv, r.boxes[0])
    k = 1
    kids = []
    for n in sizes:
        kid, leaves = r.boxes[k], r.boxes[k + 1:k + 1 + n]
        k += 1 + n
        cv.y += 16
        kb = card(cv, kid, x=PAD + IND, w=INNER - IND)
        kids.append(kb)
        cv.y += 12
        lbs = stack(cv, leaves, x=PAD + 2 * IND, w=INNER - 2 * IND)
        cv.rail_out(kb, lbs, kid["c"], x=PAD + IND + 10)
    if k != len(r.boxes):
        raise SystemExit("phone twin of a tree: the desktop figure has %d cards, expected %d" % (len(r.boxes), k))
    cv.rail_out(root, kids, root_col)
    return cv, r


def osf(lang):
    cv, r = tree(record(rm.osf, lang), [1, 2, 2, 2])
    return finish(cv, r)


def program(lang):
    cv, r = tree(record(rm.program, lang), [3, 1, 2, 2])
    return finish(cv, r)


def team(lang):
    r = record(rm.team, lang)
    need(r, 9, "team")
    people, projects = r.boxes[:5], r.boxes[5:]
    edges = []
    for a in r.arrows:
        (x0, y0), (x1, y1) = a["pts"][0], a["pts"][-1]
        pi = [i for i, b in enumerate(people) if b["y"] + 31 == y0]
        qi = [i for i, b in enumerate(projects) if b["y"] + 33 == y1]
        if len(pi) != 1 or len(qi) != 1:
            raise SystemExit("phone twin of team: cannot read an edge off the desktop arrows")
        edges.append((pi[0], qi[0], a["c"]))
    cv = start(r)
    team_label, proj_label = r.panels[0]["label"], r.panels[1]["label"]
    cv.y -= 18
    # kicker "TEAM -> PROJECTS": the arrow is drawn (a phone font may lack the arrow glyph)
    cv.y += 18
    tw = text_width(team_label, FS_SMALL, True) + 0.6 * len(team_label)
    cv.o.append(text(PAD, cv.y, team_label, FS_SMALL, MUTED, "start", 800, 0.6, INNER))
    cv.arrow([(PAD + tw + 8, cv.y - 4), (PAD + tw + 34, cv.y - 4)], MUTED)
    cv.o.append(text("%.1f" % (PAD + tw + 42), cv.y, proj_label, FS_SMALL, MUTED, "start", 800, 0.6, INNER - tw - 42))
    cv.y += 10
    for qi, q in enumerate(projects):
        if qi:
            cv.y += 18
        else:
            cv.y += 4
        qb = card(cv, q)
        cv.y += 14
        mine = [(pi, col) for pi, qj, col in edges if qj == qi]
        pbs = []
        for k, (pi, col) in enumerate(mine):
            if k:
                cv.y += 8
            pbs.append(card(cv, people[pi], x=PAD + IND, w=INNER - IND))
        rx = PAD + 10
        for (pi, col), pb in zip(mine, pbs):
            y = pb[1] + pb[3] / 2
            cv.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (pb[0], y, rx, y, col))
        cv.arrow([(rx, pbs[-1][1] + pbs[-1][3] / 2), (rx, qb[1] + qb[3] + 3)], mine[0][1])
    return cv.done()


def repo(lang):
    r = record(rm.repo, lang)
    need(r, 10, "repo")
    steps, members = r.boxes[:6], r.boxes[6:]
    data_p, analysis_p, team_p = r.panels
    # which panel each member points at, read off the desktop arrows (they end at a panel's lower edge)
    target = []
    for m in members:
        a = [a for a in r.arrows if a["pts"][0][0] == m["x"] + 85]
        if len(a) != 1:
            raise SystemExit("phone twin of repo: cannot read a member's arrow")
        ax = a[0]["pts"][-1][0]
        target.append(0 if data_p["x"] <= ax <= data_p["x"] + data_p["w"] else 1)
    cv = start(r)
    pw = 218            # panel width; the member column sits to its right
    mx, mw = PAD + pw + 22, INNER - pw - 22
    prev = None
    for pi, (panel, idx) in enumerate(((data_p, range(0, 3)), (analysis_p, range(3, 6)))):
        if pi:
            cv.gap(GAP)
        top = cv.y
        at = len(cv.o)
        cv.y += 38
        bs = []
        for k, i in enumerate(idx):
            if k:
                cv.gap(24)
            b = card(cv, steps[i], x=PAD + 12, w=pw - 24)
            if bs:
                cv.down(bs[-1], b)
            elif prev is not None:
                cv.down(prev, b)
            bs.append(b)
        cv.y += 12
        cv.o.insert(at, "<rect x='%d' y='%.1f' width='%d' height='%.1f' rx='%d' fill='%s' stroke='%s'/>"
                    % (PAD, top, pw, cv.y - top, RADIUS + 2, PANEL, panel["c"]) +
                    text(PAD + 14, top + 24, panel["label"], FS_SMALL, MUTED, "start", 800, 0.6, pw - 28))
        end = cv.y
        # team members linked to this panel, in a column to its right, each with an arrow into the panel
        cv.y = top
        if pi == 0:
            cv.o.append(text(mx, top + 24, team_p["label"], FS_SMALL, MUTED, "start", 800, 0.6, mw))
        cv.y = top + 38
        for k, (m, t) in enumerate([(m, t) for m, t in zip(members, target) if t == pi]):
            if k:
                cv.y += 10
            mb = card(cv, m, x=mx, w=mw)
            cv.arrow([(mx, mb[1] + mb[3] / 2), (PAD + pw + 3, mb[1] + mb[3] / 2)], m["c"])
        cv.y = max(end, cv.y)
        prev = bs[-1]
    return cv.done()


def roadmap(lang):
    r = record(rm.roadmap, lang)
    need(r, 7, "roadmap")
    cv = start(r)
    cv.chain([C(b) for b in r.boxes])
    return finish(cv, r)


def donor_flow(lang):
    r = record(rm.donor_flow, lang)
    need(r, 11, "donor-flow")
    cv = start(r)
    first = card(cv, r.boxes[0])
    chain_from(cv, first, r.boxes[1:], gap=24)
    return finish(cv, r)


def biochem(lang):
    r = record(rm.biochem, lang)
    need(r, 7, "biochem")
    cv = start(r)
    a = card(cv, r.boxes[0])
    cv.gap()
    two = cv.row([C(b) for b in r.boxes[1:3]])
    cv.fan(a, two)
    cv.gap()
    d = card(cv, r.boxes[3])
    cv.join(two, d)
    chain_from(cv, d, r.boxes[4:7])
    return finish(cv, r)


def gantt(lang):
    r = record(rm.gantt, lang)
    labs = [l["s"] for l in r.labels]
    ranges = [(i, re.findall(r"\d{4}-\d\d-\d\d", s)) for i, s in enumerate(labs)]
    ranges = [(i, d) for i, d in ranges if len(d) == 2]
    if len(ranges) != 5:
        raise SystemExit("phone twin of gantt expects five dated bars")
    bars = [(labs[i - 1], labs[i], datetime.date.fromisoformat(d[0]), datetime.date.fromisoformat(d[1])) for i, d in ranges]
    d0, dn = bars[0][2], bars[-1][3]
    days = (dn - d0).days
    ticks = [l for l in r.labels if re.fullmatch(r"\d\d-\d\d", l["s"])]
    kick = [l for l in r.labels if l["size"] == FS_KICKER]
    plan = r.labels[-1]
    cv = start(r)
    x0, x1 = PAD, MW - PAD
    ppd = (x1 - x0) / float(days)
    cv.status(PAD, cv.y, plan["s"], plan["c"], box=INNER)
    cv.y += 6
    top = cv.y
    at = len(cv.o)
    for i, (name, rng, a, b) in enumerate(bars):
        if i == 0 or i == 3:
            cv.y += 8
            k = kick[0 if i == 0 else 1]
            cv.kicker(k["s"], k["c"])
        cv.y += 18
        cv.o.append(text(x0, cv.y, name, FS_BODY, INK, "start", 700, 0, INNER))
        cv.y += 18
        cv.o.append(text(x0, cv.y, rng, FS_SMALL, MUTED, "start", 400, 0, INNER))
        cv.y += 8
        xa, xb = x0 + (a - d0).days * ppd, x0 + (b - d0).days * ppd
        cv.o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='22' rx='6' fill='%s' fill-opacity='0.25' stroke='%s' stroke-width='1.8' stroke-dasharray='6 4'/>"
                    % (xa, cv.y, xb - xa, PANEL, VIOLET))
        cv.y += 26
    bottom = cv.y
    shown = ticks[::2]   # every second weekly tick of the desktop axis: fortnightly, so the dates fit 390 px
    grid = []
    for t in shown:
        dd = datetime.date(d0.year, int(t["s"][:2]), int(t["s"][3:]))
        x = x0 + (dd - d0).days * ppd
        grid.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-dasharray='3 6'/>" % (x, top, x, bottom, LINE))
    cv.o[at:at] = grid
    cv.y = bottom + 20
    for j, t in enumerate(shown):
        dd = datetime.date(d0.year, int(t["s"][:2]), int(t["s"][3:]))
        x = x0 + (dd - d0).days * ppd
        cv.o.append(text("%.1f" % x, cv.y, t["s"], FS_SMALL, MUTED, "middle", 400, 0, 60))
    return finish(cv, r)


ALL = [("overview", overview), ("patent", patent), ("dates", dates), ("timelapse", timelapse), ("pipeline", pipeline),
       ("protocol", protocol), ("issue6-imaging", issue6), ("data-photos", data_photos), ("data-dates", data_dates),
       ("data-metrics", data_metrics), ("data-flow", data_flow), ("osf", osf), ("program", program), ("team", team),
       ("repo", repo), ("roadmap", roadmap), ("donor-flow", donor_flow), ("biochem", biochem), ("gantt", gantt)]


def main():
    for lang in ("en", "ru"):
        for name, fn in ALL:
            write(mk.mobile_name("guide/assets/diagrams/redraw-%s.%s.svg" % (name, lang)), fn(lang))


if __name__ == "__main__":
    main()
