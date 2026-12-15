#!/usr/bin/env python3
"""Compile Fundamentals_of_Electrical_Engineering.pdf (fpdf2).

Typography (2026 stack, OFL fonts in assets/fonts/static/, instantiated from the
variable fonts in assets/fonts/): Inter (headings/callouts/captions/tables),
Source Serif 4 (body), STIX Two Math (math glyphs + equation bars), DejaVu Sans Mono
(QR shortcodes/URLs, fenced schematics). Glyphs missing from the text fonts
(angle, script-R, ...) are switched to STIX inline; inside fenced monospace
lines the switch is per-character with runs positioned by character index so
monospace columns stay aligned.

Input: 08_FINAL_BOOK_BUILD/print_ready_chapters/ (falls back to 05_MANUSCRIPT_DRAFTS/).
Pagination: p1 full-bleed front cover, p2 copyright verso, p3 author/roadmap/legend/
master-QR card, p4 clickable contents, then chapters with inline figures, bordered
grid tables, tinted callout boxes, equation bars, compact QR strips, running headers,
clean folios, and the full-bleed back cover on the final page.
"""
import html as html_mod
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
sys.path.insert(0, str(BASE / "08_FINAL_BOOK_BUILD" / ".pylibs"))

from fpdf import FPDF  # noqa: E402
from fpdf.fonts import FontFace  # noqa: E402

BUILD = BASE / "08_FINAL_BOOK_BUILD"
PRINT_DIR = BUILD / "print_ready_chapters"
DRAFT = BASE / "05_MANUSCRIPT_DRAFTS"
SRC_DIR = PRINT_DIR if PRINT_DIR.exists() else DRAFT
EXP = BUILD / "expanded_chapters"
FIG = BASE / "06_BOOK_ASSETS" / "figures"
COVER_DIR = BASE / "06_BOOK_ASSETS" / "cover"
OUT_PDF = BUILD / "Fundamentals_of_Electrical_Engineering.pdf"
MANIFEST = BUILD / "QR_CONTENT_MANIFEST.json"
FONT_DIR = BASE / "assets" / "fonts" / "static"
FONT_FILES = {
    ("sans", ""): "Inter-Regular.ttf", ("sans", "B"): "Inter-Bold.ttf",
    ("sans", "I"): "Inter-Italic.ttf", ("sans", "BI"): "Inter-BoldItalic.ttf",
    ("serif", ""): "SourceSerif4-Regular.ttf", ("serif", "B"): "SourceSerif4-Bold.ttf",
    ("serif", "I"): "SourceSerif4-Italic.ttf", ("serif", "BI"): "SourceSerif4-BoldItalic.ttf",
    ("math", ""): "STIXTwoMath-Regular.ttf", ("math", "B"): "STIXTwoMath-Regular.ttf",
    ("math", "I"): "STIXTwoMath-Regular.ttf", ("math", "BI"): "STIXTwoMath-Regular.ttf",
    ("mono", ""): "DejaVuSansMono.ttf", ("mono", "B"): "DejaVuSansMono-Bold.ttf",
    ("mono", "I"): "DejaVuSansMono-Oblique.ttf", ("mono", "BI"): "DejaVuSansMono-BoldOblique.ttf",
}


def _load_cmap(fname: str) -> set:
    try:
        from fontTools.ttLib import TTFont
        return set(TTFont(str(FONT_DIR / fname), lazy=True).getBestCmap())
    except Exception:
        return set()


INTER_CMAP = _load_cmap("Inter-Regular.ttf")
SERIF_CMAP = _load_cmap("SourceSerif4-Regular.ttf")
MONO_CMAP = _load_cmap("DejaVuSansMono.ttf")
MATH_CMAP = _load_cmap("STIXTwoMath-Regular.ttf")

NAVY = (15, 23, 42)
GOLD = (217, 119, 6)
CRIMSON = (220, 38, 38)
CYAN = (14, 165, 233)
INK = (20, 20, 20)
GREY = (100, 116, 139)

CHAPTER_FILES = [
    ("CH00", "Chapter 0", "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"),
    ("CH01", "Chapter 1", "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md"),
    ("CH02", "Chapter 2", "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"),
    ("CH03", "Chapter 3", "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"),
    ("CH04", "Chapter 4", "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md"),
    ("CH05", "Chapter 5", "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"),
    ("CH06", "Chapter 6", "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"),
    ("CH07", "Chapter 7", "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"),
    ("CH08", "Chapter 8", "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"),
    ("CH09", "Chapter 9", "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"),
    ("CH10", "Chapter 10", "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"),
    ("CH11", "Chapter 11", "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"),
    ("CH12", "Chapter 12", "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"),
    ("APP_A", "Appendix A", "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"),
    ("APP_B", "Appendix B", "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"),
    ("APP_C", "Appendix C", "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"),
]
QR_PREFIX = {"BEE00": "CH00", "BEE01": "CH01", "BEE02": "CH02", "BEE03": "CH03",
             "BEE04": "CH04", "BEE05": "CH05", "BEE06": "CH06", "BEE07": "CH07",
             "BEE08": "CH08", "BEE09": "CH09", "BEE10": "CH10", "BEE11": "CH11",
             "BEE12": "CH12", "BEE0A": "APP_A"}
CALLOUTS = [
    ("pioneer spotlight", GOLD, (253, 246, 227)),
    ("common errors clinic", CRIMSON, (254, 242, 242)),
    ("concept check", CYAN, (240, 249, 255)),
    ("coverage note", NAVY, (241, 245, 249)),
    ("why this bridge matters", NAVY, (234, 238, 248)),
    ("why this matters", NAVY, (234, 238, 248)),
    ("exam derivation", GOLD, (253, 246, 227)),
    ("core derivation", GOLD, (253, 246, 227)),
]
SUP_DIGITS = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def math_sanitize(t: str) -> str:
    # Operators FIRST: replacing >= after <sub> insertion would corrupt '</sub>=' sequences.
    t = t.replace("<=", "≤").replace("~=", "≈").replace("!=", "≠").replace("->", "→")
    # '>=' only outside markup tags: "</sub>=" must not become "</sub≥".
    t = re.sub(r"(?<!/sub)(?<!/sup)>=", "≥", t)
    t = re.sub(r"\^\(([^()]*)\)", r"<sup>\1</sup>", t)
    t = re.sub(r"(\w)\^([-\d]+)", r"\1<sup>\2</sup>", t)
    t = re.sub(r"(\w)\^([A-Za-z][A-Za-z0-9]*)", r"\1<sup>\2</sup>", t)
    t = re.sub(r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9]*)_([A-Za-z][A-Za-z0-9]*|\d+)(?![A-Za-z0-9])(?!\.\w)",
               r"\1<sub>\2</sub>", t)
    t = re.sub(r"\bmu0\b", "μ₀", t)
    t = re.sub(r"\bmur\b", "μ<sub>r</sub>", t)
    t = re.sub(r"\bmu\b", "μ", t)
    t = re.sub(r"omega0(?!\d)", "ω₀", t)
    t = re.sub(r"\bomega\b", "ω", t)
    t = re.sub(r"\bPhi\b", "φ", t)
    t = re.sub(r"sqrt\(", "√(", t)
    return t


def rich_html(text: str) -> str:
    t = math_sanitize(text)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = t.replace("`", "")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", t)
    t = html_mod.escape(t, quote=False)
    for tag in ("sub", "sup", "b", "i"):
        t = t.replace(f"&lt;{tag}&gt;", f"<{tag}>").replace(f"&lt;/{tag}&gt;", f"</{tag}>")
    # Glyphs the serif lacks (angle, script-R, superscript minus, ...) go to STIX.
    for ch in sorted({c for c in t if ord(c) > 127 and ord(c) not in SERIF_CMAP}):
        t = t.replace(ch, f'<font face="math">{ch}</font>')
    return t


def plain(text: str) -> str:
    t = math_sanitize(text)
    t = re.sub(r"</?(?:sub|sup|b|i)>", "", t)
    t = t.replace("`", "")
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*(.+?)\*", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = t.replace("|", "/")
    return t.strip()


def cell_text(text: str) -> str:
    """Table-cell text: subscripts flattened, numeric superscripts as Unicode."""
    t = math_sanitize(text)
    t = re.sub(r"<sub>(.*?)</sub>", r"\1", t)
    t = re.sub(r"<sup>([-\d]+)</sup>", lambda m: m.group(1).translate(SUP_DIGITS), t)
    t = re.sub(r"<sup>(.*?)</sup>", r"\1", t)
    t = t.replace("`", "")
    t = t.replace("|", "/")
    return t.strip()


class Book(FPDF):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.openers = set()
        self.suppress_pages = set()
        self.current_label = "Front Matter"

    def header(self):
        pg = self.page_no()
        if pg <= 1 or pg in self.openers or pg in self.suppress_pages:
            return
        self.set_y(8)
        self.set_font("sans", "", 8)
        self.set_text_color(*GREY)
        self.cell(90, 5, "Fundamentals of Electrical Engineering")
        self.cell(0, 5, self.current_label, align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(203, 213, 225)
        self.set_line_width(0.3)
        self.line(self.l_margin, self.get_y() + 1, self.w - self.r_margin, self.get_y() + 1)
        self.set_draw_color(0, 0, 0)
        self.set_text_color(*INK)
        self.set_y(16)

    def footer(self):
        pg = self.page_no()
        if pg <= 1 or pg in self.suppress_pages:
            return
        self.set_y(-12)
        self.set_font("sans", "", 9)
        self.set_text_color(*GREY)
        self.cell(0, 6, str(pg), align="C")
        self.set_text_color(*INK)

    def render_toc(self, page, entries):
        self.set_x(self.l_margin)
        self.set_font("sans", "B", 16)
        self.set_text_color(*NAVY)
        self.cell(0, 10, "Contents", new_x="LMARGIN", new_y="NEXT")
        self.ln(4)
        self.set_font("sans", "", 11)
        self.set_text_color(*INK)
        for e in entries:
            if isinstance(e, (tuple, list)):
                level, title, pno, link = (e[0], e[1], e[2], e[3] if len(e) > 3 else None)
            else:
                level = getattr(e, "level", 0)
                title = getattr(e, "name", None) or getattr(e, "title", str(e))
                pno = getattr(e, "page_number", None) or getattr(e, "pno", "?")
                link = getattr(e, "link", None)
            self.set_x(self.l_margin + level * 8)
            line = plain(str(title))
            tw = self.get_string_width(line)
            dots = "." * max(3, int((158 - tw) / self.get_string_width(".")))
            self.cell(0, 7, f"{line} {dots} {pno}", link=link, new_x="LMARGIN", new_y="NEXT")


def _para_runs(text: str, size: float):
    """Styled runs [(txt, family, style, pt, dy_mm)] for the justified renderer.

    Bold/italic/sub/superscript tags are honoured; glyphs missing from the
    serif font switch to the STIX math font per character (mirrors rich_html).
    """
    t = math_sanitize(text)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = t.replace("`", "")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"__(.+?)__", r"<i>\1</i>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", t)
    size_mm = size * 25.4 / 72.0
    runs: list = []
    bold = italic = sub = sup = 0

    def emit(seg: str):
        if not seg:
            return
        style = ("B" if bold else "") + ("I" if italic else "")
        if sub or sup:
            fs, dy = size * 0.72, (0.20 * size_mm if sub else -0.34 * size_mm)
        else:
            fs, dy = size, 0.0
        # split off glyphs the serif lacks -> math font runs
        cur, cur_math = "", None
        for ch in seg:
            is_math = ord(ch) > 127 and ord(ch) not in SERIF_CMAP
            if cur_math is None or is_math == cur_math:
                cur += ch
                cur_math = is_math
            else:
                runs.append((cur, "math" if cur_math else "serif",
                             "" if cur_math else style, size if cur_math else fs,
                             dy if not cur_math else dy))
                cur, cur_math = ch, is_math
        if cur:
            runs.append((cur, "math" if cur_math else "serif",
                         "" if cur_math else style, size if cur_math else fs, dy))

    for tok in re.split(r"(<b>|</b>|<i>|</i>|<sub>|</sub>|<sup>|</sup>)", t):
        if tok == "<b>":
            bold += 1
        elif tok == "</b>":
            bold = max(0, bold - 1)
        elif tok == "<i>":
            italic += 1
        elif tok == "</i>":
            italic = max(0, italic - 1)
        elif tok == "<sub>":
            sub += 1
        elif tok == "</sub>":
            sub = max(0, sub - 1)
        elif tok == "<sup>":
            sup += 1
        elif tok == "</sup>":
            sup = max(0, sup - 1)
        else:
            emit(tok)
    return runs


def para(pdf: Book, text: str, size=10.5):
    """Justified paragraph: greedy run-aware wrap, inter-word stretch on all
    but the final line. Line pitch 1.15x size (1.20x on lines carrying
    sub/superscript runs); 3 pt before and after the paragraph."""
    pdf.set_text_color(*INK)
    runs = _para_runs(text, size)
    # words: consecutive runs split on spaces
    words: list = []
    cur: list = []
    for txt, fam, sty, fs, dy in runs:
        for i, part in enumerate(txt.split(" ")):
            if i > 0:
                if cur:
                    words.append(cur)
                    cur = []
            if part:
                cur.append((part, fam, sty, fs, dy))
    if cur:
        words.append(cur)
    if not words:
        return
    cache: dict = {}

    def run_w(seg) -> float:
        key = seg
        if key not in cache:
            pdf.set_font(seg[1], seg[2], seg[3])
            cache[key] = pdf.get_string_width(seg[0])
        return cache[key]

    def word_w(w) -> float:
        return sum(run_w(s) for s in w)

    pdf.set_font("serif", "", size)
    space_w = pdf.get_string_width(" ")
    avail = pdf.w - pdf.l_margin - pdf.r_margin
    size_mm = size * 25.4 / 72.0
    if pdf.get_y() > pdf.t_margin + 1:
        pdf.ln(3 * 25.4 / 72.0)
    lines: list = []
    cur, cur_w = [], 0.0
    for w in words:
        ww = word_w(w)
        if cur and cur_w + space_w + ww > avail:
            lines.append(cur)
            cur, cur_w = [w], ww
        else:
            cur_w = cur_w + space_w + ww if cur else ww
            cur.append(w)
    if cur:
        lines.append(cur)
    old_cm = pdf.c_margin
    pdf.c_margin = 0
    for li, line in enumerate(lines):
        tall = any(dy != 0 for w in line for *_x, dy in [(s[0], s[4]) for s in w])
        lh = size_mm * (1.20 if tall else 1.15)
        if pdf.get_y() + lh > pdf.page_break_trigger and pdf.get_y() > pdf.t_margin + 5:
            pdf.add_page()
        y0 = pdf.get_y()
        nat = sum(word_w(w) for w in line) + space_w * (len(line) - 1)
        extra = max(0.0, (avail - nat) / (len(line) - 1)) if li < len(lines) - 1 and len(line) > 1 else 0.0
        x = pdf.l_margin
        for wi, w in enumerate(line):
            if wi:
                x += space_w + extra
            for txt, fam, sty, fs, dy in w:
                pdf.set_font(fam, sty, fs)
                wdt = pdf.get_string_width(txt)
                pdf.set_xy(x, y0 + dy)
                pdf.cell(wdt, lh, txt, new_x="RIGHT", new_y="TOP")
                x += wdt
        pdf.set_xy(pdf.l_margin, y0 + lh)
    pdf.c_margin = old_cm
    pdf.ln(3 * 25.4 / 72.0)


def heading(pdf: Book, text: str, level: int):
    sizes = {1: 19, 2: 13.5, 3: 11.5}
    if pdf.get_y() > pdf.page_break_trigger - 30 and pdf.get_y() > pdf.t_margin + 5:
        pdf.add_page()
    pdf.set_font("sans", "B", sizes.get(level, 11))
    pdf.set_text_color(*(NAVY if level <= 2 else (30, 30, 30)))
    pdf.set_x(pdf.l_margin)
    pdf.ln(3)
    pdf.multi_cell(0, 7.2 if level > 1 else 9, plain(text), align="L", new_x="LMARGIN")
    pdf.ln(1.2)
    pdf.set_text_color(*INK)
    pdf.set_font("serif", "", 10.5)


def render_table(pdf: Book, rows: list[list[str]], widths=None):
    if not rows:
        return
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    # Chapter 3 landmarks table: wide first column so row labels fit compactly.
    col_widths = widths
    if col_widths is None and ncols == 5 and "landmark" in plain(rows[0][0]).lower():
        col_widths = [45, 13.75, 13.75, 13.75, 13.75]
    # break-inside: avoid — move the whole table to the next page when the
    # estimated height does not fit in the remaining column.
    usable = 174.0
    fracs = col_widths or [100.0 / ncols] * ncols
    pdf.set_font("sans", "", 10)
    est = 0.0
    for r in rows:
        lines = 1
        for j, c in enumerate(r):
            cw = usable * fracs[j] / 100.0 - 4
            if cw > 5:
                lines = max(lines, -(-int(pdf.get_string_width(cell_text(c)) * 1000) // int(cw * 1000)))
        est += lines * 5.6 + 3.0
    if pdf.get_y() + est > pdf.page_break_trigger and pdf.get_y() > pdf.t_margin + 10:
        pdf.add_page()
    pdf.set_draw_color(203, 213, 225)
    pdf.set_line_width(0.3)
    pdf.set_x(pdf.l_margin)
    # Explicit per-row styles: ambient fill state mid-document must not leak
    # into body rows (ROW fill mode inherits the current font_face fill).
    body_white = FontFace(family="sans", color=INK, fill_color=(255, 255, 255))
    body_alt = FontFace(family="sans", color=INK, fill_color=(248, 250, 252))
    def _is_num(s: str) -> bool:
        s = re.sub(r"<[^>]+>", "", s.replace("`", "")).strip()
        return bool(re.match(r"^[-+−]?(\d|\.\d)", s))

    ncol = len(rows[0]) if rows else 0
    aligns = []
    for ci in range(ncol):
        body = [r[ci] for r in rows[1:] if ci < len(r)]
        hits = sum(1 for s in body if _is_num(s))
        aligns.append("RIGHT" if body and hits >= max(1, int(0.6 * len(body) + 0.5)) else "LEFT")
    with pdf.table(headings_style=FontFace(family="sans", emphasis="BOLD", color=(255, 255, 255),
                                           fill_color=NAVY),
                   col_widths=col_widths,
                   markdown=True, text_align=tuple(aligns) if aligns else "LEFT", line_height=5.6) as t:
        for i, r in enumerate(rows):
            row = t.row(style=None if i == 0 else (body_alt if i % 2 == 0 else body_white))
            for c in r:
                txt = cell_text(c)
                # Cells carrying glyphs Inter lacks (angle etc.) render in STIX.
                if any(ord(ch) > 127 and ord(ch) not in INTER_CMAP for ch in txt):
                    row.cell(txt, style=FontFace(family="math",
                                                 color=(255, 255, 255) if i == 0 else INK))
                else:
                    row.cell(txt)
    pdf.set_draw_color(0, 0, 0)
    pdf.ln(3)


def callout_para(pdf: Book, text: str, accent, tint):
    pdf.set_draw_color(203, 213, 225)
    content = cell_text(text)
    content = re.sub(r"\*\*(.+?)\*\*", r"**\1**", content)
    style = FontFace(family="serif", color=INK, fill_color=tint)
    style_accent = FontFace(family="sans", color=accent, fill_color=accent)
    pdf.set_x(pdf.l_margin)
    with pdf.table(first_row_as_headings=False,
                   markdown=True, text_align="JUSTIFY",
                   col_widths=(4, 96), borders_layout="NONE", line_height=5.6,
                   padding=(2, 3, 2, 3)) as t:
        cells = t.row()
        cells.cell("", style=style_accent)
        cells.cell(content, style=style)
    pdf.set_draw_color(0, 0, 0)
    pdf.ln(1.6)


def equation_bar(pdf: Book, text: str):
    # Explicit row style: passing this as headings_style never reached the single
    # body row, so the bar inherited ambient navy fill with dark text (invisible).
    style = FontFace(family="math", color=NAVY, fill_color=(241, 245, 249))
    pdf.set_x(pdf.l_margin)
    with pdf.table(markdown=True, text_align="CENTER", borders_layout="NONE",
                   line_height=6.2, padding=(3, 6, 3, 6), first_row_as_headings=False) as t:
        t.row(style=style).cell(cell_text(text))
    pdf.ln(2)


def is_equation_line(text: str) -> bool:
    t = text.strip().strip("`").strip()
    if not t or len(t) > 110:
        return False
    if not any(c in t for c in "=√∫≤≥→×"):
        return False
    words = t.split()
    if len(words) > 14:
        return False
    alpha = sum(any(ch.isalpha() for ch in w) for w in words)
    return alpha <= max(3, len(words) - 2)


IMG_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")


def render_picture(pdf: Book, alt: str, rel: str):
    path = (SRC_DIR / rel).resolve()
    if not path.exists():
        path = (BASE / rel.replace("../", "", 1)).resolve()
    if not path.exists():
        return
    # Keep figure + caption on one page: break before the image if both do not fit.
    try:
        from PIL import Image as _PILImage
        with _PILImage.open(str(path)) as _im:
            _img_h = 152 * _im.height / max(1, _im.width)
    except Exception:
        _img_h = 90
    if pdf.get_y() + _img_h + 24 > pdf.page_break_trigger and pdf.get_y() > pdf.t_margin + 5:
        pdf.add_page()
    pdf.set_x(pdf.l_margin)
    pdf.image(str(path), w=152, x=(210 - 152) / 2)
    pdf.set_font("sans", "I", 8.5)
    pdf.set_text_color(*GREY)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(0, 5, plain(alt), align="L")
    pdf.set_text_color(*INK)
    pdf.ln(2)


def render_markdown(pdf: Book, md: str, code: str):
    buf: list[str] = []
    callout = None  # (accent, tint) while inside a callout section

    def flush():
        nonlocal buf
        if not buf:
            return
        text = " ".join(buf)
        buf = []
        # Pagination discipline: a Worked Example/Drill header or its Problem
        # block must never be orphaned at a page foot (break-after: avoid);
        # multi-step solutions may still break between steps.
        lead = plain(text).lstrip()
        keep_mm = 75 if lead.startswith(("Worked Example", "Worked Drill")) else 65
        if (lead.startswith(("Worked Example", "Worked Drill", "Problem:"))
                and pdf.get_y() > pdf.page_break_trigger - keep_mm
                and pdf.get_y() > pdf.t_margin + 5):
            pdf.add_page()
        if is_equation_line(text) and not lead.startswith(("Engineering check:", "Problem:")):
            equation_bar(pdf, text)
        elif callout is not None:
            callout_para(pdf, text, callout[0], callout[1])
        else:
            para(pdf, text)

    lines = md.splitlines()
    i = 0
    in_fence = False
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        if line.startswith("```"):
            flush()
            in_fence = not in_fence
            continue
        if in_fence:
            # Fenced ASCII schematics render line-by-line in monospace with
            # content preserved (leading spaces intact) so nodes/polarities
            # stay aligned; never join into a proportional paragraph.
            # Glyphs missing from the monospace face (parallel, script-R,
            # ...) fall back per-character to STIX Two Math; every run is
            # placed at character_index * mono_advance so columns after a
            # fallback glyph keep their monospace alignment.
            flush()
            line_txt = line.rstrip()
            if pdf.get_y() + 4.2 > pdf.page_break_trigger and pdf.get_y() > pdf.t_margin + 5:
                pdf.add_page()
            y0 = pdf.get_y()
            pdf.set_text_color(*INK)
            old_cm = pdf.c_margin
            pdf.c_margin = 0
            if not line_txt:
                pdf.set_x(pdf.l_margin)
                pdf.cell(0, 4.2, "", new_x="LMARGIN", new_y="NEXT")
                pdf.c_margin = old_cm
                continue
            for _ch in line_txt:
                if ord(_ch) > 127 and ord(_ch) not in MONO_CMAP and ord(_ch) not in MATH_CMAP:
                    print(f"WARNING fence glyph U+{ord(_ch):04X} {_ch!r} missing from mono and STIX fallbacks")
            pdf.set_font("mono", "", 8.5)
            char_w = pdf.get_string_width("M")
            idx = 0
            while idx < len(line_txt):
                is_math = ord(line_txt[idx]) > 127 and ord(line_txt[idx]) not in MONO_CMAP
                j = idx + 1
                while j < len(line_txt) and (ord(line_txt[j]) > 127 and ord(line_txt[j]) not in MONO_CMAP) == is_math:
                    j += 1
                pdf.set_font("math" if is_math else "mono", "", 8.5)
                pdf.set_xy(pdf.l_margin + idx * char_w, y0)
                pdf.cell((j - idx) * char_w, 4.2, line_txt[idx:j], new_x="RIGHT", new_y="TOP")
                idx = j
            pdf.c_margin = old_cm
            pdf.set_xy(pdf.l_margin, y0 + 4.2)
            continue
        im = IMG_RE.match(line.strip())
        if im:
            flush()
            render_picture(pdf, im.group(1), im.group(2))
            continue
        hm = re.match(r"^(#{1,4})\s+(.*)", line)
        if hm:
            flush()
            lvl = min(len(hm.group(1)), 3)
            htext = hm.group(2)
            heading(pdf, htext, lvl)
            low = plain(htext).lower()
            callout = None
            for key, accent, tint in CALLOUTS:
                if key in low:
                    callout = (accent, tint)
                    break
            continue
        if line.startswith("|"):
            flush()
            rows = []
            cur = line
            while True:
                cells = [c.strip() for c in cur.strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                if i >= len(lines) or not lines[i].startswith("|"):
                    break
                cur = lines[i].rstrip()
                i += 1
            if callout is not None:
                for r in rows:
                    callout_para(pdf, " | ".join(r), callout[0], callout[1])
            else:
                render_table(pdf, rows)
            continue
        if re.match(r"^\s*[-*]\s+", line):
            flush()
            content = "• " + re.sub(r"^\s*[-*]\s+", "", line)
            if callout is not None:
                callout_para(pdf, content, callout[0], callout[1])
            else:
                para(pdf, content)
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            flush()
            if callout is not None:
                callout_para(pdf, line.strip(), callout[0], callout[1])
            else:
                para(pdf, line.strip())
            continue
        if line.startswith(">"):
            flush()
            para(pdf, line.lstrip("> "))
            continue
        if not line.strip():
            flush()
            continue
        buf.append(line.strip())
    flush()


def notation_page(pdf: Book):
    """Page 5 reference sheet after Contents, before Chapter 0 (single page)."""
    pdf.openers.add(pdf.page_no())
    try:
        pdf.start_section("Notation, Units & Sign Conventions", level=0)
    except Exception:
        pass
    heading(pdf, "Notation, Units & Sign Conventions", 1)
    para(pdf, "Every chapter uses the four conventions below without exception. "
              "Angles are in degrees unless radians are stated. RMS unless stated. "
              "If a formula in the book looks sign-flipped against another text, "
              "check this page first: the convention, not the physics, differs.")
    heading(pdf, "Four governing conventions", 2)
    render_table(pdf, [
        ["Convention", "Rule used in this book", "First used"],
        ["Passive sign convention",
         "Current enters the positive (+) terminal of a passive load. "
         "p = v·i > 0 absorbed; p < 0 delivered (generated).",
         "Chapter 1"],
        ["Phasor reference",
         "RMS phasors V, I in AC power, polyphase, transformer and machine chapters: "
         "P = Vrms·Irms·cosφ. Peak phasors Vm∠θ declared when plotting "
         "v(t) = Vm·sin(ωt + θ).",
         "Chapter 4"],
        ["Complex power sign",
         "S = V·I* = P + jQ. +Q (var) inductive, lagging; "
         "−Q capacitive, leading.",
         "Chapter 5"],
        ["Phase sequence",
         "Positive R–Y–B (A–B–C), 120° electrical displacement, "
         "counterclockwise rotation at ω = 2πf.",
         "Chapter 6"],
    ], widths=[22, 58, 20])
    heading(pdf, "Core symbols and SI units", 2)
    render_table(pdf, [
        ["Symbol", "Meaning", "SI unit"],
        ["v, i", "Voltage, current", "V, A"],
        ["R, G", "Resistance, conductance", "Ω, S"],
        ["L, C", "Inductance, capacitance", "H, F"],
        ["Z, Y", "Impedance, admittance", "Ω, S"],
        ["XL, XC", "Inductive, capacitive reactance", "Ω"],
        ["P, Q, S", "Active, reactive, apparent power", "W, var, VA"],
        ["Φ, B, H", "Flux, flux density, field strength", "Wb, T, A/m"],
        ["ℛ", "Reluctance", "A-t/Wb"],
        ["Eb", "Back EMF (DC machine)", "V"],
        ["s", "Induction-motor slip", "— (per unit)"],
        ["ns", "Synchronous speed", "rpm"],
        ["δ", "Load (torque) angle, synchronous machine", "degrees"],
    ], widths=[18, 54, 28])
    para(pdf, "Subscripts follow the text: rms, m (peak), ph (phase), L (line), "
              "th (Thevenin), eq (equivalent). Reactance and reluctance are spelled "
              "out at first use in every chapter, so this sheet is a check, not a prerequisite.")


def qr_strip(pdf: Book, code: str, entries: list[dict]):
    # Horizontal card rows: 24 mm QR (left, clickable) | slug + title + URL
    # (right, clickable). Whole card is kept on one page (break-inside: avoid).
    if not entries:
        return
    entries = entries[:4]
    row_h = 30.0
    need = 19 + len(entries) * row_h
    if pdf.get_y() + need > pdf.page_break_trigger:
        pdf.add_page()
    x0, y0 = pdf.l_margin, pdf.get_y()
    pdf.set_font("sans", "B", 11)
    pdf.set_text_color(*NAVY)
    pdf.set_x(x0)
    pdf.cell(0, 6, "Digital Companion — QR Codes", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("sans", "", 8.5)
    pdf.set_text_color(*GREY)
    pdf.set_x(x0)
    pdf.cell(0, 5, "Scan a code or click the link to open the simulator or quiz on the companion portal.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    box_top = pdf.get_y()
    for idx, e in enumerate(entries):
        ey = box_top + idx * row_h
        qr = BASE / e["qr_png"]
        if qr.exists():
            pdf.image(str(qr), x=x0 + 4, y=ey + 3, w=24, h=24)
            pdf.link(x0 + 4, ey + 3, 24, 24, e["url"])
        tx = x0 + 33
        pdf.set_xy(tx, ey + 4)
        pdf.set_font("mono", "B", 11)
        pdf.set_text_color(*NAVY)
        pdf.cell(0, 5, e["shortcode"], new_x="LMARGIN", link=e["url"])
        pdf.set_xy(tx, ey + 11)
        pdf.set_font("sans", "", 10)
        pdf.set_text_color(*INK)
        pdf.cell(0, 4.5, plain(e["title"]), new_x="LMARGIN")
        pdf.set_xy(tx, ey + 17)
        pdf.set_font("mono", "", 7)
        pdf.set_text_color(*GREY)
        pdf.cell(0, 3.5, e["url"], new_x="LMARGIN", link=e["url"])
        if idx + 1 < len(entries):
            pdf.set_draw_color(203, 213, 225)
            pdf.set_line_width(0.3)
            pdf.line(tx, ey + 28, x0 + 174, ey + 28)
            pdf.set_draw_color(0, 0, 0)
    box_h = len(entries) * row_h + 5
    pdf.set_draw_color(*NAVY)
    pdf.set_line_width(0.6)
    pdf.rect(x0 - 3, box_top - 1, 182, box_h)
    pdf.set_draw_color(0, 0, 0)
    pdf.set_text_color(*INK)
    pdf.set_y(box_top - 1 + box_h + 2)


def copyright_page(pdf: Book, portal_base: str):
    # Front-matter verso: no running header or folio on this page.
    pdf.openers.add(pdf.page_no() + 1)
    pdf.suppress_pages.add(pdf.page_no() + 1)
    pdf.add_page()
    pdf.current_label = "Front Matter"
    heading(pdf, "Copyright & Open-Access Information", 2)
    lines = [
        ("Fundamentals of Electrical Engineering: First-Principles Theory, Electromechanical "
         "Systems & Interactive Circuit Labs — Interactive QR Edition • First Edition — 2026.", True),
        ("Author: Pulkit Tiwari.", False),
        ("Copyright © 2026 Pulkit Tiwari. All rights reserved.", False),
        ("Licence — book content. The textbook text, figures and QR-linked learning materials in "
         "this edition are licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives "
         "4.0 International licence (CC BY-NC-ND 4.0). You may share (copy and redistribute) the material "
         "in any medium or format for non-commercial purposes, provided you give appropriate credit to "
         "Pulkit Tiwari, link to the licence, and indicate if changes were made. You may not use the "
         "material for commercial purposes, and you may not remix, transform, or build upon the material. "
         "The licence does not restrict uses permitted by copyright exceptions and limitations.", False),
        ("Licence — code. The interactive HTML5 simulators, quizzes and verification/build scripts "
         "distributed with this edition are licensed under the MIT licence (see LICENSE_CODE.txt in the "
         "publication bundle).", False),
        ("ISBN (Government of India): to be assigned on formal registration. "
         "No ISBN is claimed for this pre-release interactive build.", False),
        ("Copyright registration (DPIIT, Government of India): to be filed. Registration pending.", False),
        ("Companion portal: " + portal_base + " — chapter QR codes open the linked simulator "
         "or quiz for the printed page.", False),
        ("Coverage statement. Syllabus scope traces to verified source documents harvested for this edition "
         "(CSVTU Bhilai, AICTE Model Curriculum, and pan-India university syllabi; see the project "
         "traceability checklist). Syllabus titles and short topic labels are facts; all exposition, "
         "examples, figures and simulators in this book are original work.", False),
        ("Safety disclaimer. Laboratory and installation procedures are educational. Always follow "
         "current national electrical codes, institutional safety rules, and qualified supervision "
         "before energising equipment. The author accepts no liability for misuse.", False),
    ]
    for text, bold in lines:
        para(pdf, f"**{text}**" if bold else text)


def about_page(pdf: Book, portal_base: str):
    pdf.openers.add(pdf.page_no() + 1)
    pdf.add_page()
    pdf.current_label = "Front Matter"
    heading(pdf, "About the Author", 2)
    para(pdf, "Pulkit Tiwari (M.Tech, Integrated Power Systems) wrote this book to make first-year "
              "electrical engineering fully teachable from a single volume. The approach is strict: "
              "every prerequisite is taught inside the book, and every numerical value was verified "
              "computationally before printing.")
    para(pdf, "The interactive layer — fourteen browser simulators, thirteen chapter quizzes and "
              "audio revision scripts — was built alongside the text so that a printed page and a "
              "working circuit are never more than one QR scan apart.")
    heading(pdf, "Book Roadmap", 2)
    road = FIG / "fig_00_roadmap.png"
    if road.exists():
        pdf.image(str(road), w=155, x=(210 - 155) / 2)
        pdf.ln(3)
    heading(pdf, "How to Read the Callouts", 2)
    legend = [
        ("Pioneer Spotlight", GOLD, "short history of the scientist or engineer behind the idea."),
        ("Common Errors Clinic", CRIMSON, "the mistakes examiners and laboratories see most — and their fixes."),
        ("Concept Check", CYAN, "four rapid questions with answers; cover them and test yourself."),
        ("Why This Matters", NAVY, "the engineering motivation that opens every chapter and appendix bridge."),
        ("Core Derivation", GOLD, "first-principles derivations, step by step."),
    ]
    for label, accent, desc in legend:
        y = pdf.get_y()
        pdf.set_fill_color(*accent)
        pdf.rect(pdf.l_margin, y + 1, 4, 7, style="F")
        pdf.set_font("sans", "B", 10.5)
        pdf.set_text_color(*INK)
        pdf.set_xy(pdf.l_margin + 8, y)
        pdf.cell(48, 5.4, label)
        pdf.set_font("serif", "", 10.5)
        pdf.multi_cell(pdf.epw - 56, 5.4, desc, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(0.8)
    heading(pdf, "Master Portal QR", 2)
    para(pdf, "Scan once to open the companion portal, then browse every simulator, quiz and "
              "audio script. Chapter QR codes deep-link directly to their resource.")
    try:
        import qrcode as _qr
        master = Path("/tmp/bee_master_qr.png")
        _qr.make(portal_base, error_correction=_qr.constants.ERROR_CORRECT_Q,
                 border=4, box_size=12).save(str(master))
        if pdf.get_y() > 228:
            pdf.openers.add(pdf.page_no() + 1)
            pdf.add_page()
        x0 = pdf.l_margin
        y0 = pdf.get_y()
        pdf.set_draw_color(*NAVY)
        pdf.set_line_width(0.6)
        pdf.rect(x0, y0, 174, 52)
        pdf.image(str(master), x=x0 + 8, y=y0 + 6, w=24, h=24)
        pdf.link(x0 + 8, y0 + 6, 24, 24, portal_base)
        pdf.set_xy(x0 + 8, y0 + 34)
        pdf.set_font("sans", "B", 12)
        pdf.set_text_color(*NAVY)
        pdf.cell(0, 6, "Companion Portal", new_x="LMARGIN", new_y="NEXT")
        pdf.set_xy(x0 + 8, y0 + 41)
        pdf.set_font("mono", "", 10)
        pdf.set_text_color(*INK)
        pdf.cell(0, 5, portal_base, link=portal_base, new_x="LMARGIN", new_y="NEXT")
        pdf.set_xy(x0 + 8, y0 + 47)
        pdf.set_font("sans", "", 9)
        pdf.set_text_color(*GREY)
        pdf.multi_cell(0, 4.5, "14 simulators • 13 quizzes • 13 audio revision scripts", new_x="LMARGIN")
        pdf.set_y(y0 + 56)
        pdf.set_draw_color(0, 0, 0)
        pdf.set_text_color(*INK)
    except Exception as exc:  # pragma: no cover - QR lib is vendored in .pylibs
        print(f"master QR skipped: {exc}")


def chapter_title(md: str, code: str) -> str:
    m = re.search(r"^#\s+(.*)", md, re.M)
    return plain(m.group(1)) if m else code


def main():
    EXP.mkdir(parents=True, exist_ok=True)
    for _code, _label, fname in CHAPTER_FILES:
        shutil.copy2(SRC_DIR / fname, EXP / fname)
    print(f"copied {len(CHAPTER_FILES)} chapters from {SRC_DIR.name}/ -> expanded_chapters/")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    portal_base = str(manifest.get("host", "https://pulkit2393.github.io/fundamentals-ee")).rstrip("/")
    qr_by_chapter: dict[str, list[dict]] = {}
    for e in manifest.get("codes", []):
        ch = QR_PREFIX.get(e["shortcode"].split("-")[0])
        if ch:
            e["printed_in"] = ch
            qr_by_chapter.setdefault(ch, []).append(e)

    pdf = Book(format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(18, 16, 18)
    for (fam, style), fname in FONT_FILES.items():
        pdf.add_font(fam, style, str(FONT_DIR / fname), uni=True)
    try:
        pdf.set_fallback_fonts(["math"])
    except Exception:
        pass
    pdf.set_font("serif", "", 10.5)
    pdf.set_title("Fundamentals of Electrical Engineering: First-Principles Theory, "
                  "Electromechanical Systems & Interactive Circuit Labs")
    pdf.set_author("Pulkit Tiwari")

    # Page 1: full-bleed front cover (zero margins, no overlay text)
    cover_path = COVER_DIR / "cover_front_300dpi.png"
    pdf.set_margins(0, 0, 0)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=18)
    if cover_path.exists():
        pdf.image(str(cover_path), x=0, y=0, w=210, h=297)
    pdf.set_margins(18, 16, 18)
    pdf.set_x(pdf.l_margin)

    # Page 2: copyright verso. Page 3: author/roadmap/legend/master QR.
    copyright_page(pdf, portal_base)
    about_page(pdf, portal_base)

    # Page 4: contents (clickable, filled from outline). The placeholder
    # itself performs the page break to page 5, where Chapter 0 starts.
    pdf.openers.add(pdf.page_no() + 1)
    pdf.add_page()
    pdf.openers.add(pdf.page_no() + 1)
    pdf.insert_toc_placeholder(pdf.render_toc, pages=1)

    # Page 5: Notation, Units & Sign Conventions reference sheet (single page).
    notation_page(pdf)
    pdf.openers.add(pdf.page_no() + 1)
    pdf.add_page()

    first_chapter = True
    for code, label, fname in CHAPTER_FILES:
        md = (SRC_DIR / fname).read_text(encoding="utf-8", errors="ignore")
        title = chapter_title(md, code)
        if title.lower().startswith(label.lower()):
            title = title[len(label):].lstrip(" —–-").strip()
        if not first_chapter:
            pdf.openers.add(pdf.page_no() + 1)
            pdf.add_page()
        first_chapter = False
        pdf.current_label = label
        try:
            pdf.start_section(f"{label} — {title}", level=0)
        except Exception:
            pass
        render_markdown(pdf, md, code)
        qr_strip(pdf, code, qr_by_chapter.get(code, []))
        print(f"rendered {code}: {title[:60]}")

    # Final page: full-bleed back cover
    back = COVER_DIR / "cover_back_300dpi.png"
    if back.exists():
        pdf.set_margins(0, 0, 0)
        pdf.suppress_pages.add(pdf.page_no() + 1)
        pdf.add_page()
        pdf.image(str(back), x=0, y=0, w=210, h=297)
        pdf.set_margins(18, 16, 18)

    pdf.output(str(OUT_PDF))
    pages = pdf.pages_count
    print(f"PDF written: {OUT_PDF} pages={pages} bytes={OUT_PDF.stat().st_size}")

    manifest["pdf"] = "08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.pdf"
    manifest["pdf_pages"] = pages
    manifest["generated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    manifest["note"] = ("QR payloads encode PORTAL_BASE_URL from 09_GITHUB_PUBLISH_BUNDLE/qr_config.json "
                        "(default GitHub Pages URL); regenerate with update_qr_and_rebuild.py after any change.")
    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("QR manifest finalized with printed_in chapter mapping")


if __name__ == "__main__":
    main()
