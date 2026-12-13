#!/usr/bin/env python3
"""Portrait kit for the phone twins of the generated figures (NAME-mobile.<lang>.svg next to NAME.<lang>.svg).

A phone twin carries the same data, labels, colours and status words as its desktop figure, re-flowed for a narrow
screen: MW units wide (shown about 390 px wide on a phone, so 1 unit is close to 1 px), height grows with the content,
nothing placed side by side that does not fit. Same token set, same text measurer and the same build-time checks as
tools/svgkit.py (text must fit its container, nothing below FS_MIN, labels wrapped), so a twin that does not fit
aborts the build exactly like a desktop figure does.

Used by tools/mobile_visuals.py (twins of tools/build_visuals.py) and tools/mobile_redraws.py (twins of
tools/build_redraws.py and tools/redraws_more.py).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import *  # noqa: E402,F401,F403
import svgkit  # noqa: E402

MW = 400          # width of every phone twin (viewBox units)
PAD = 20          # side margin
INNER = MW - 2 * PAD
GAP = 30          # vertical room for an arrow between two boxes


def mobile_name(rel):
    """guide/assets/diagrams/units.en.svg -> guide/assets/diagrams/units-mobile.en.svg"""
    stem, lang, ext = rel.rsplit(".", 2)
    return "%s-mobile.%s.%s" % (stem, lang, ext)


GLYPHS = "■◧◇✕"
GW = 17  # room the drawn glyph takes before the word


def split_status(s):
    """'◧ PARTLY' -> ('◧', 'PARTLY'); a status without a leading glyph -> ('', s)."""
    if s[:1] in GLYPHS and s[1:2] == " ":
        return s[0], s[2:]
    return "", s


def glyph(g, x, y, col, size=FS_SMALL):
    """The status glyph drawn as a shape (the same four shapes as the desktop text glyphs ■ ◧ ◇ ✕, drawn because a
    phone's font may lack ◧ and ✕). (x, y) = left end of the text baseline the glyph sits on."""
    s = size * 0.78
    top = y - s
    if g == "■":
        return "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s'/>" % (x, top, s, s, col)
    if g == "◧":
        return ("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='none' stroke='%s' stroke-width='1.6'/>"
                "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s'/>" % (x + 0.8, top + 0.8, s - 1.6, s - 1.6, col, x, top, s / 2, s, col))
    if g == "◇":
        c, r = x + s / 2, s / 2 + 1
        return ("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z' fill='none' stroke='%s' stroke-width='1.6'/>"
                % (c, top - 1, c + r, top + s / 2, c, top + s + 1, c - r, top + s / 2, col))
    if g == "✕":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f' stroke='%s' stroke-width='2' stroke-linecap='round'/>"
                % (x + 1, top + 1, x + s - 1, top + s - 1, x + s - 1, top + 1, x + 1, top + s - 1, col))
    return ""


def status_text(x, y, s, col, anchor="start", size=FS_SMALL, weight=800, box=None):
    """A status word with its glyph drawn as a shape. Returns SVG fragments."""
    g, word = split_status(s)
    w = text_width(word, size, True) + (GW if g else 0)
    if box is not None and w > box:
        raise SystemExit("TEXT DOES NOT FIT (%.0f > %.0f px): %r" % (w, box, s))
    x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    return glyph(g, x0, y, col, size) + text("%.1f" % (x0 + (GW if g else 0)), "%.1f" % y, word, size, col, "start", weight)


def box_need(w, title=None, lines=(), status=(), title_size=15, pad=14):
    """Height Canvas.box would give a card of width w (the same arithmetic, so rows can share one height)."""
    inner = w - 2 * pad
    need = pad + pad - 4
    if title:
        need += len(wrap(title, title_size, inner, True)) * (title_size + 7)
    for body in lines:
        need += len(wrap(body, FS_SMALL, inner)) * (FS_SMALL + 7)
    for st, _ in status:
        g, word = split_status(st)
        need += len(wrap(word, FS_SMALL, inner - (GW if g else 0), True)) * (FS_SMALL + 8)
    return need


def wrap_long(s, size, width, bold=False):
    """wrap(), except that a token wider than the line (a long file path) is split after a '/' or '_' first."""
    pieces = []  # (text, glued to the next piece without a space)
    for w in s.split(" "):
        while text_width(w, size, bold) > width:
            cuts = [i + 1 for i, ch in enumerate(w[:-1]) if ch in "/_" and text_width(w[:i + 1], size, bold) <= width]
            if not cuts:
                break
            pieces.append((w[:cuts[-1]], True))
            w = w[cuts[-1]:]
        pieces.append((w, False))
    out, cur, glue = [], "", False
    for p, g in pieces:
        trial = cur + ("" if glue or not cur else " ") + p
        if cur and (text_width(trial, size, bold) > width or len(trial) > MAX_CHARS):
            out.append(cur)
            cur = p
        else:
            cur = trial
        glue = g
    if cur:
        out.append(cur)
    for ln in out:
        fit(ln, size, width, bold)
    return out


class Portrait(svgkit.Canvas):
    """A dark ASRP canvas MW wide whose height follows the content. `self.y` is the layout cursor."""

    def __init__(self, title, desc, heading=None, sub=None, tag=None, w=MW):
        self.w, self.h = w, 0
        self.title, self.desc = title, desc
        self.o = []
        self._markers = set()
        y = 16
        if tag:
            y += 16
            self.o.append(text(PAD, y, tag, FS_SMALL, TEAL, "start", 700, 1.5, w - 2 * PAD))
            y += 6
        if heading:
            for ln in wrap(heading, 22, w - 2 * PAD - 30, True):  # headroom: real bold glyphs run wider than the estimate
                y += 29
                self.o.append(text(PAD, y, ln, 22, INK, "start", 700, 0, w - 2 * PAD))
        if sub:
            y += 4
            for ln in wrap(sub, FS_KICKER, w - 2 * PAD):
                y += 20
                self.o.append(text(PAD, y, ln, FS_KICKER, MUTED, "start", 400, 0, w - 2 * PAD))
        self.y = y + 24

    # -- cards ---------------------------------------------------------------------------------
    def box(self, x, y, w, title=None, lines=(), status=(), stroke=TEAL, h=None, title_size=15, pad=14,
            fill=PANEL, center=False, valign="middle"):
        """svgkit.Canvas.box with the same arithmetic; status glyphs are drawn as shapes (see glyph())."""
        inner = w - 2 * pad
        rows = []
        if title:
            for ln in wrap(title, title_size, inner, True):
                rows.append((ln, title_size, INK, 700, title_size + 7, False))
        for body in lines:
            for ln in wrap(body, FS_SMALL, inner):
                rows.append((ln, FS_SMALL, MUTED, 400, FS_SMALL + 7, False))
        for st, col in status:
            g, word = split_status(st)
            for k, ln in enumerate(wrap(word, FS_SMALL, inner - (GW if g else 0), True)):
                rows.append(((g + " " if g and k == 0 else "") + ln, FS_SMALL, col, 800, FS_SMALL + 8, True))
        need = pad + sum(r[4] for r in rows) + pad - 4
        if h is None:
            h = need
        elif need > h:
            raise SystemExit("box %r needs %d px, has %d" % (title, need, h))
        self.o.append("<rect x='%s' y='%s' width='%s' height='%s' rx='%d' fill='%s' stroke='%s' stroke-width='1.6'/>"
                      % (x, y, w, h, RADIUS, fill, stroke))
        cy = y + pad + ((h - need) / 2 if valign == "middle" else 0)
        for ln, size, col, weight, adv, is_status in rows:
            cy += adv
            if is_status:
                if center:
                    self.o.append(status_text(x + w / 2, cy - 5, ln, col, "middle", size, weight))
                else:
                    self.o.append(status_text(x + pad, cy - 5, ln, col, "start", size, weight))
            elif center:
                self.o.append(text("%.1f" % (x + w / 2), "%.1f" % (cy - 5), ln, size, col, "middle", weight))
            else:
                self.o.append(text(x + pad, "%.1f" % (cy - 5), ln, size, col, "start", weight))
        return (x, y, w, h)

    def status(self, x, y, s, col, anchor="start", box=None):
        self.o.append(status_text(x, y, s, col, anchor, box=box))

    def card(self, title=None, lines=(), status=(), stroke=TEAL, x=PAD, w=INNER, h=None, center=True, title_size=15,
             valign="middle", fill=PANEL, y=None):
        """A card at the cursor (or at y); the cursor moves below it. Returns (x, y, w, h)."""
        y = self.y if y is None else y
        b = self.box(x, y, w, title, list(lines), status=list(status), stroke=stroke, h=h, center=center,
                     title_size=title_size, valign=valign, fill=fill)
        self.y = max(self.y, b[1] + b[3])
        return b

    def row(self, cards, gap=12, x=PAD, w=INNER, center=True, title_size=15):
        """Cards side by side, equal width and equal height. cards: [(title, lines, status, stroke), ...]."""
        n = len(cards)
        cw = (w - gap * (n - 1)) / float(n)
        h = max(box_need(cw, t, ls, st, title_size) for t, ls, st, _ in cards)
        y0 = self.y
        out = []
        for i, (t, ls, st, col) in enumerate(cards):
            out.append(self.box(round(x + i * (cw + gap), 1), y0, round(cw, 1), t, list(ls), status=list(st),
                                stroke=col, h=h, center=center, title_size=title_size))
        self.y = y0 + h
        return out

    def gap(self, px=GAP):
        self.y += px

    def down(self, a, b, col=MUTED):
        """Arrow from the bottom of card a to the top of card b."""
        self.arrow([(a[0] + a[2] / 2, a[1] + a[3]), (b[0] + b[2] / 2, b[1] - 3)], col)

    def fan(self, a, targets, col=MUTED):
        """One source card above, several target cards below: a bus line, then a branch to each target."""
        sx, sy = a[0] + a[2] / 2, a[1] + a[3]
        ty = min(t[1] for t in targets)
        mid = sy + (ty - sy) / 2.0
        xs = [t[0] + t[2] / 2 for t in targets]
        self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (sx, sy, sx, mid, col))
        if len(xs) > 1:
            self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>"
                          % (min(xs + [sx]), mid, max(xs + [sx]), mid, col))
        for t, x in zip(targets, xs):
            self.arrow([(x, mid), (x, t[1] - 3)], col)

    def join(self, sources, b, col=MUTED):
        """Several source cards above, one target below."""
        ty = b[1]
        sy = max(s[1] + s[3] for s in sources)
        mid = sy + (ty - sy) / 2.0
        xs = [s[0] + s[2] / 2 for s in sources]
        tx = b[0] + b[2] / 2
        for s, x in zip(sources, xs):
            self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (x, s[1] + s[3], x, mid, col))
        self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>"
                      % (min(xs + [tx]), mid, max(xs + [tx]), mid, col))
        self.arrow([(tx, mid), (tx, ty - 3)], col)

    def rail_out(self, src, targets, col=MUTED, x=PAD + 10):
        """Source card above, target cards stacked below and indented: a rail down the left, an arrow into each."""
        ys = [t[1] + t[3] / 2 for t in targets]
        self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (x, src[1] + src[3], x, ys[-1], col))
        for t, y in zip(targets, ys):
            self.arrow([(x, y), (t[0] - 3, y)], col)

    def rail_in(self, sources, dst, col=MUTED, x=MW - PAD - 10):
        """Source cards stacked and indented, target card below: a line out of each onto a rail on the right, then down."""
        ys = [s[1] + s[3] / 2 for s in sources]
        for s, y in zip(sources, ys):
            self.o.append("<path d='M%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>" % (s[0] + s[2], y, x, y, col))
        self.arrow([(x, ys[0]), (x, dst[1] - 3)], col)

    def chain(self, cards, col=MUTED, x=PAD, w=INNER, title_size=15, prev=None):
        """Cards stacked top to bottom, each joined to the next by an arrow. cards: [(title, lines, status, stroke)]."""
        out = []
        for t, ls, st, c in cards:
            if prev is not None or out:
                self.gap()
            b = self.card(t, ls, st, c, x=x, w=w, title_size=title_size)
            if out:
                self.down(out[-1], b, col)
            elif prev is not None:
                self.down(prev, b, col)
            out.append(b)
        return out

    # -- text ----------------------------------------------------------------------------------
    def kicker(self, s, color=MUTED):
        self.y += 18
        self.o.append(text(PAD, self.y, s, FS_SMALL, color, "start", 800, 0.6, self.w - 2 * PAD))
        self.y += 10

    def para(self, parts, color=MUTED, size=FS_SMALL, weight=400, x=PAD, w=None, lead=None):
        """Wrapped muted text at the cursor."""
        w = w or self.w - 2 * PAD
        lead = lead or size + 6
        for p in ([parts] if isinstance(parts, str) else parts):
            for ln in wrap_long(p, size, w, weight >= 600):
                self.y += lead
                self.o.append(text(x, self.y, ln, size, color, "start", weight, 0, w))

    def foot(self, parts, color=MUTED, weight=400):
        self.y += 14
        self.para(parts, color, FS_SMALL, weight)

    def done(self, bottom=20):
        self.h = int(self.y + bottom)
        return "\n".join([svg_open(self.w, self.h, self.title, self.desc)] + self.o + ["</svg>\n"])
