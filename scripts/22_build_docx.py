#!/usr/bin/env python3
"""Build Fundamentals_of_Electrical_Engineering.docx from the print-ready
chapters (same sources as the PDF), with cover, copyright page, contents,
notation page, Master Portal QR, per-chapter QR strips, and back cover.

Output: 08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.docx
"""
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "08_FINAL_BOOK_BUILD" / ".pylibs"))
from docx import Document  # noqa: E402
from docx.shared import Mm, Pt, RGBColor  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402
from docx.enum.section import WD_SECTION  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from PIL import Image  # noqa: E402

PRINT = ROOT / "08_FINAL_BOOK_BUILD" / "print_ready_chapters"
FIGS = ROOT / "06_BOOK_ASSETS" / "figures"
QRDIR = ROOT / "06_BOOK_ASSETS" / "qrcodes"
COVER = ROOT / "06_BOOK_ASSETS" / "cover"
PDF = ROOT / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.pdf"
OUT = ROOT / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.docx"
NAVY = RGBColor(0x0F, 0x17, 0x2A)
INK = RGBColor(0x1F, 0x29, 0x37)
GREY = RGBColor(0x5B, 0x6B, 0x7F)
ORDER = [f"CH{i:02d}" for i in range(13)] + ["APP_A", "APP_B", "APP_C"]
PORTAL = "https://pulkit2393.github.io/fundamentals-ee"

# Mirrors notation_page() tables in scripts/11_compile_textbook_pdf.py.
NOTATION_CONVENTIONS = [
    ["Convention", "Rule used in this book", "First used"],
    ["Passive sign convention",
     "Current enters the positive (+) terminal of a passive load. p = v·i > 0 absorbed; p < 0 delivered (generated).",
     "Chapter 1"],
    ["Phasor reference",
     "RMS phasors V, I in AC power, polyphase, transformer and machine chapters: P = Vrms·Irms·cosφ. Peak phasors Vm∠θ declared when plotting v(t) = Vm·sin(ωt + θ).",
     "Chapter 4"],
    ["Complex power sign", "S = V·I* = P + jQ. +Q (var) inductive, lagging; −Q capacitive, leading.", "Chapter 5"],
    ["Phase sequence", "Positive R–Y–B (A–B–C), 120° electrical displacement, counterclockwise rotation at ω = 2πf.", "Chapter 6"],
]
NOTATION_SYMBOLS = [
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
]


def shade(cell, hexcolor: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


_TOKEN_RE = re.compile(r"(\*\*|__|`|<b>|</b>|<i>|</i>|<sub>|</sub>|<sup>|</sup>)")


def add_inline(p, text: str) -> None:
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    # Paired tight asterisks are italic markers; any other "*" (conjugate,
    # multiplication) is literal text and must survive.
    text = re.sub(r"(?<!\*)\*(?!\*|\s)(.+?)(?<!\s)(?<!\*)\*(?!\*)", r"<i>\1</i>", text)
    bold = italic = mono = sub = sup = 0
    for tok in _TOKEN_RE.split(text):
        if tok == "**" or tok == "<b>":
            bold ^= 1 if tok == "**" else bold + 1
            continue
        if tok == "</b>":
            bold = max(0, bold - 1)
            continue
        if tok == "__":
            italic ^= 1
            continue
        if tok == "<i>":
            italic += 1
            continue
        if tok == "</i>":
            italic = max(0, italic - 1)
            continue
        if tok == "`":
            mono ^= 1
            continue
        if tok == "<sub>":
            sub += 1
            continue
        if tok == "</sub>":
            sub = max(0, sub - 1)
            continue
        if tok == "<sup>":
            sup += 1
            continue
        if tok == "</sup>":
            sup = max(0, sup - 1)
            continue
        if not tok:
            continue
        r = p.add_run(tok)
        r.bold = bool(bold)
        r.italic = bool(italic)
        if mono:
            r.font.name = "Consolas"
        if sub:
            r.font.subscript = True
        if sup:
            r.font.superscript = True


def para(doc, text, style=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=None,
         bold=False, italic=False, space_after=6, space_before=0, color=None):
    p = doc.add_paragraph(style=style)
    p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = 1.15
    add_inline(p, text)
    for r in p.runs:
        if bold:
            r.bold = True
        if italic:
            r.italic = True
        if size:
            r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return p


def resized_png(path: Path, max_w=1800) -> io.BytesIO:
    im = Image.open(path)
    if im.width > max_w:
        im = im.resize((max_w, round(max_w * im.height / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.convert("RGB").save(buf, format="PNG")
    buf.seek(0)
    return buf


def add_picture(doc, path: Path, width_mm: float, max_w=1800):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path) if path.suffix.lower() != ".png" or Image.open(path).width <= max_w
                            else resized_png(path, max_w), width=Mm(width_mm))
    return p


def add_table(doc, rows):
    ncol = max(len(r) for r in rows)
    table = doc.add_table(rows=0, cols=ncol)
    table.style = "Table Grid"
    table.alignment = 1  # center

    def is_num(s):
        s = re.sub(r"<[^>]+>", "", s.replace("`", "")).strip()
        return bool(re.match(r"^[-+−]?(\d|\.\d)", s))

    aligns = []
    for ci in range(ncol):
        body = [r[ci] for r in rows[1:] if ci < len(r)]
        hits = sum(1 for s in body if is_num(s))
        aligns.append(WD_ALIGN_PARAGRAPH.RIGHT if body and hits >= max(1, int(0.6 * len(body) + 0.5))
                      else WD_ALIGN_PARAGRAPH.LEFT)
    for ri, row in enumerate(rows):
        cells = table.add_row().cells
        for ci in range(ncol):
            cell = cells[ci]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[ci]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.space_before = Pt(1)
            add_inline(p, row[ci] if ci < len(row) else "")
            for r in p.runs:
                r.font.size = Pt(9.5)
                if ri == 0:
                    r.bold = True
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                else:
                    r.font.color.rgb = INK
            if ri == 0:
                shade(cell, "0F172A")
            elif ri % 2 == 0:
                shade(cell, "F8FAFC")
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return table


def split_row(line: str):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def add_chapter(doc, path: Path, short: str, qr_by_chapter: dict) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    title = ""
    i = 0
    in_fence = False
    first_h1 = True
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence:
            if s:
                para(doc, s, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_after=2)
                for r in doc.paragraphs[-1].runs:
                    r.font.name = "Consolas"
            i += 1
            continue
        if not s:
            i += 1
            continue
        m_img = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", s)
        if m_img:
            alt, rel = m_img.group(1), m_img.group(2)
            pth = (PRINT / rel).resolve()
            if pth.exists():
                add_picture(doc, pth, 150)
                para(doc, alt, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, italic=True, color=GREY, space_after=10)
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_row(lines[i])
                if not all(re.match(r"^:?-+:?$", c) for c in cells if c != ""):
                    rows.append(cells)
                i += 1
            if rows:
                add_table(doc, rows)
            continue
        m_h = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m_h:
            level = min(len(m_h.group(1)), 3)
            text = m_h.group(2)
            if level == 1:
                if not title:
                    title = text
                h = doc.add_heading(level=1)
                h.paragraph_format.page_break_before = not first_h1 or True
                first_h1 = False
                add_inline(h, text)
                for r in h.runs:
                    r.font.color.rgb = NAVY
            else:
                h = doc.add_heading(level=level)
                add_inline(h, text)
                for r in h.runs:
                    r.font.color.rgb = NAVY
            i += 1
            continue
        if s.startswith("> "):
            para(doc, s[2:], italic=True)
            i += 1
            continue
        if s.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(3)
            add_inline(p, s[2:])
            i += 1
            continue
        para(doc, s)
        i += 1
    # chapter QR strip from manifest
    entries = qr_by_chapter.get(short, [])
    if entries:
        para(doc, "Digital Companion — scan to open", size=11, bold=True, color=NAVY,
             space_before=12, space_after=4)
        for e in entries[:4]:
            qr_path = QRDIR / f"{e['shortcode']}.png"
            if qr_path.exists():
                add_picture(doc, qr_path, 24, max_w=600)
            para(doc, f"{e['shortcode']} — {e['title']}", align=WD_ALIGN_PARAGRAPH.CENTER,
                 size=10, bold=True, space_after=1)
            para(doc, e["url"], align=WD_ALIGN_PARAGRAPH.CENTER, size=9, color=GREY, space_after=8)
    return title


def copyright_lines() -> list[str]:
    import fitz
    doc = fitz.open(str(PDF))
    lines = [l.strip() for l in doc[1].get_text().splitlines() if l.strip()]
    # drop bare page number and running header remnants
    lines = [l for l in lines if not re.fullmatch(r"\d{1,3}", l)]
    return lines


def main() -> int:
    import json
    import segno

    files = {}
    for f in PRINT.glob("*.md"):
        files[f.name[:5].rstrip("_")] = f
    manifest = json.loads((ROOT / "08_FINAL_BOOK_BUILD" / "QR_CONTENT_MANIFEST.json").read_text(encoding="utf-8"))
    qr_by_chapter = {}
    for c in manifest.get("codes", []):
        key = (c.get("printed_in") or "").strip()
        m = re.match(r"(CH\d\d|APP_[ABC])", key)
        if not m:
            m = re.match(r"(CH\d\d|APP_[ABC])", c.get("shortcode", ""))
        if m:
            qr_by_chapter.setdefault(m.group(1), []).append(c)

    doc = Document()
    core = doc.core_properties
    core.title = "Fundamentals of Electrical Engineering"
    core.author = "Pulkit Tiwari"
    core.subject = "First-Principles Theory, Electromechanical Systems & Interactive Circuit Labs"
    core.keywords = "electrical engineering, BEE, BEEE, circuits, transformers, machines"

    st = doc.styles["Normal"]
    st.font.name = "Cambria"
    st.font.size = Pt(11)
    st.font.color.rgb = INK
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.15
    for name, size in (("Heading 1", 20), ("Heading 2", 15), ("Heading 3", 12.5)):
        hs = doc.styles[name]
        hs.font.name = "Cambria"
        hs.font.size = Pt(size)
        hs.font.bold = True
        hs.font.color.rgb = NAVY
        hs.paragraph_format.space_before = Pt(14)
        hs.paragraph_format.space_after = Pt(6)
        hs.paragraph_format.keep_with_next = True

    # --- cover section (zero margins, full-bleed image) ---
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(0)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_picture(str(COVER / "cover_front_300dpi.png"), width=Mm(210))
    p.add_run().add_break(docx_break())

    # --- body section ---
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.page_width, sec2.page_height = Mm(210), Mm(297)
    sec2.top_margin = Mm(16)
    sec2.bottom_margin = Mm(16)
    sec2.left_margin = Mm(18)
    sec2.right_margin = Mm(18)

    for idx, line in enumerate(copyright_lines()):
        para(doc, line, bold=(idx == 0), size=11 if idx else 13, space_after=6)
    para(doc, f"Companion portal: {PORTAL}", space_before=8)

    h = doc.add_heading("Contents", level=1)
    for r in h.runs:
        r.font.color.rgb = NAVY
    para(doc, "Use the Navigation Pane (Headings) to jump to any chapter. Page numbers in the PDF edition differ from this DOCX due to editor pagination.", italic=True, size=10, color=GREY)
    titles = {}
    for short in ORDER:
        f = files.get(short)
        if f:
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("# "):
                    titles[short] = line[2:].strip()
                    break
    for short in ORDER:
        if short in titles:
            para(doc, titles[short], size=11, space_after=2)

    h = doc.add_heading("Notation, Units & Sign Conventions", level=1)
    h.paragraph_format.page_break_before = True
    para(doc, "Every chapter uses the four conventions below without exception. Angles are in degrees unless radians are stated. RMS unless stated. If a formula in the book looks sign-flipped against another text, check this page first: the convention, not the physics, differs.")
    h = doc.add_heading("Four governing conventions", level=2)
    add_table(doc, NOTATION_CONVENTIONS)
    h = doc.add_heading("Core symbols and SI units", level=2)
    add_table(doc, NOTATION_SYMBOLS)
    para(doc, "Subscripts follow the text: rms, m (peak), ph (phase), L (line), th (Thevenin), eq (equivalent). Reactance and reluctance are spelled out at first use in every chapter, so this sheet is a check, not a prerequisite.")

    h = doc.add_heading("Master Portal QR", level=1)
    h.paragraph_format.page_break_before = True
    master_png = Path("/tmp/master_portal_qr.png")
    segno.make(PORTAL, error="q").save(str(master_png), scale=12, border=4)
    add_picture(doc, master_png, 24, max_w=600)
    para(doc, "Companion Portal", bold=True, size=12, color=NAVY, space_after=2)
    para(doc, PORTAL, size=10, space_after=2)
    para(doc, "14 simulators • 13 quizzes • 13 audio revision scripts", size=9, color=GREY)

    for short in ORDER:
        f = files.get(short)
        if f:
            add_chapter(doc, f, short, qr_by_chapter)

    # --- back cover section ---
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec3.page_width, sec3.page_height = Mm(210), Mm(297)
    sec3.top_margin = sec3.bottom_margin = sec3.left_margin = sec3.right_margin = Mm(0)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_picture(str(COVER / "cover_back_300dpi.png"), width=Mm(210))

    doc.save(str(OUT))
    print(f"written {OUT} ({OUT.stat().st_size} bytes)")
    print(f"qr chapters mapped: {sorted(qr_by_chapter)}")
    return 0


def docx_break():
    from docx.enum.text import WD_BREAK
    return WD_BREAK.PAGE


if __name__ == "__main__":
    sys.exit(main())
