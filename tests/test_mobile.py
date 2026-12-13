"""Phone layout: every figure a page shows has a portrait twin with the same words, pages offer it through <picture>
with a folded text description, and no table on a guide page is too wide for a phone.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import collections
import glob
import html
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402
import phone_tables  # noqa: E402

ASSETS = os.path.join(ROOT, "guide", "assets")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def run(*args):
    return subprocess.run([sys.executable] + list(args), cwd=ROOT, capture_output=True, text=True)


def svg_words(path):
    texts = re.findall(r"<text\b[^>]*>(.*?)</text>", read(path), re.S)
    t = " ".join(html.unescape(re.sub(r"<[^>]+>", "", x)) for x in texts)
    return collections.Counter(w.lower() for w in re.findall(r"[^\W_]+", t))


def shown_figures():
    out = set()
    for page in mobile_pictures.pages():
        for src in re.findall(r'(?:!\[[^\]]*\]\(|<img\b[^>]*\bsrc=")([^")\s]+\.svg)', read(str(page))):
            out.add(os.path.normpath(os.path.join(os.path.dirname(str(page)), src)))
    return out


class MobileTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_twin(self):
        shown = [f for f in shown_figures() if "/icons/" not in f]
        self.assertGreater(len(shown), 40)
        for f in shown:
            self.assertTrue(os.path.exists(os.path.join(os.path.dirname(f), mobile_pictures.twin(os.path.basename(f)))),
                            "no phone twin for " + os.path.relpath(f, ROOT))
        for twin in glob.glob(os.path.join(ASSETS, "*", "*-mobile.*.svg")):
            self.assertTrue(os.path.exists(twin.replace("-mobile", "")), "phone twin without desktop figure: " + twin)

    def test_twins_are_portrait_with_readable_text(self):
        """400 units wide, so 13-unit text is about 12.7 px on a 390 px screen; taller than wide."""
        twins = sorted(glob.glob(os.path.join(ASSETS, "*", "*-mobile.*.svg")))
        self.assertTrue(twins)
        for svg in twins:
            raw = read(svg)
            w, h = [float(x) for x in re.search(r'viewBox="0 0 ([0-9.]+) ([0-9.]+)"', raw).groups()]
            self.assertLessEqual(w, 400, svg)
            self.assertGreater(h, w, os.path.basename(svg) + " is not portrait")
            sizes = [float(x) for x in re.findall(r"font-size='([0-9.]+)'", raw)]
            self.assertGreaterEqual(min(sizes), 13, os.path.basename(svg) + " has text below 13 units")
            for need in ("<title", "<desc", 'role="img"'):
                self.assertIn(need, raw, svg)
            self.assertEqual(re.search(r"<desc[^>]*>(.*?)</desc>", raw, re.S).group(1),
                             re.search(r"<desc[^>]*>(.*?)</desc>", read(svg.replace("-mobile", "")), re.S).group(1),
                             "the twin's <desc> differs from the desktop figure's: " + svg)

    def test_twins_carry_the_desktop_words(self):
        """A twin adds no word and drops none, except: the subtitles that name a reading direction (MOBILE_SUB), the
        TOPIC/STATE column headings of claimed-vs-shown (each card is one topic with its state), and the weekly ticks of
        the Gantt axis between the fortnightly ones the twin keeps."""
        import build_visuals as bv
        import mobile_visuals as mv
        allowed_extra, allowed_missing = collections.defaultdict(set), collections.defaultdict(set)
        tok = lambda s: {w.lower() for w in re.findall(r"[^\W_]+", s)}  # noqa: E731
        for lang in ("en", "ru"):
            allowed_extra["study-design-mobile.%s.svg" % lang] |= tok(mv.MOBILE_SUB["design"][lang])
            allowed_missing["study-design-mobile.%s.svg" % lang] |= tok(bv.DESIGN[lang]["sub"])
            allowed_extra["claimed-vs-shown-mobile.%s.svg" % lang] |= tok(mv.MOBILE_SUB["claim"][lang])
            allowed_missing["claimed-vs-shown-mobile.%s.svg" % lang] |= (tok(bv.CLAIM[lang]["sub"]) | tok(bv.CLAIM[lang]["cols"][0])
                                                                       | tok(bv.CLAIM[lang]["cols"][3]))
            allowed_missing["redraw-gantt-mobile.%s.svg" % lang] |= {"%02d" % d for d in range(1, 32)}
        twins = sorted(glob.glob(os.path.join(ASSETS, "*", "*-mobile.*.svg")))
        for twin in twins:
            name = os.path.basename(twin)
            a, b = svg_words(twin.replace("-mobile", "")), svg_words(twin)
            self.assertFalse(set(b) - set(a) - allowed_extra[name], name + " adds words")
            self.assertFalse(set(a) - set(b) - allowed_missing[name], name + " drops words")

    def test_pages_offer_the_phone_twin_and_descriptions(self):
        r = run("tools/mobile_pictures.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_figure_descriptions_equal_the_svg_desc(self):
        blocks = 0
        for page in mobile_pictures.pages():
            text = read(str(page))
            for line in text.split("\n"):
                if not mobile_pictures.FIG_LINE.fullmatch(line):
                    continue
                src, alt = mobile_pictures.figure_of(line)
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(str(page)), src))
                tail = text.split(line, 1)[1]
                m = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(m, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(m.group(2)), desc)
                    self.assertEqual(m.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
        self.assertGreater(blocks, 0)

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "guide", "DATA.md")
        line = '<a href="assets/diagrams/units.en.svg"><img src="assets/diagrams/units.en.svg" width="100%" alt="a &quot;b&quot;"></a>'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/diagrams/units-mobile.en.svg"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        icon = '| <img src="assets/icons/data.svg" width="30" alt="data icon"> | x |'
        self.assertEqual(mobile_pictures.to_picture(icon, page), icon)
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")

    def test_guide_tables_fit_a_phone(self):
        r = run("tools/phone_tables.py", "--check")
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])

    def test_table_reshape_keeps_every_cell(self):
        table = ["| # | Name | Role | Email |", "|---|---|---|---|",
                 "| 1 | A VERY LONG NAME | Role one; with a semicolon | [x@example.org](mailto:x@example.org) |",
                 "| 2 | B | `a_very_long_unbreakable_file_name_that_cannot_wrap.md` | - |"]
        out = "\n".join(phone_tables.narrow(table))
        for row in table[2:]:
            for cell in phone_tables.cells_of(row):
                self.assertIn(cell, out)
        self.assertEqual(phone_tables.narrow(out.split("\n")), out.split("\n"))


if __name__ == "__main__":
    unittest.main()
