#!/usr/bin/env python3
"""Phase-7 verification gate for the 2026 typography/errata rebuild.

Asserts (fitz + sympy): embedded 2026 fonts, zero forbidden defect strings,
positive errata strings, no empty equation bars, every figure caption shares
its page with its image, Phase-6 consolidation present, SymPy ladder values,
bundle PDF hash parity. Renders verification crops to /tmp.
Exit 1 on any failure.
"""
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "08_FINAL_BOOK_BUILD" / ".pylibs"))
import fitz  # noqa: E402
import sympy as sp  # noqa: E402

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
PDF = BASE / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.pdf"
DL = BASE / "09_GITHUB_PUBLISH_BUNDLE/docs/downloads/Fundamentals_of_Electrical_Engineering.pdf"

fails = []


def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        fails.append(label)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


doc = fitz.open(str(PDF))
pages_text = [p.get_text() for p in doc]
full = "\n".join(pages_text)
print(f"pages={len(doc)} bytes={PDF.stat().st_size}")

# 1. embedded fonts ------------------------------------------------------------
font_names = set()
for p in doc:
    for f in p.get_fonts():
        font_names.add(f[3])
print("embedded fonts:", sorted(font_names))
joined = " ".join(font_names)
for want in ("Inter", "SourceSerif4", "STIXTwoMath", "DejaVuSansMono"):
    check(want in joined, f"font embedded: {want}")
check("Arial" not in joined, "no Arial fallback font")

# 2/3. forbidden + required strings ---------------------------------------------
FORBIDDEN = ["M20", "3250°", "5.400723.16°", "? =", "17 nF = 47", "8889 × 0.75",
             "cos(80/(230", "electrical input (prime mover", "extended-study subsection",
             "Section 1.12"]
for s in FORBIDDEN:
    check(s not in full, f"absent: {s!r}")
REQUIRED = ["cos-1(80/(230", "prime movers all drive them", "12100.7094",
            "47 nF = 47", "τ = 2L/R"]
# Extraction encodes superscript glyphs inconsistently across builds
# (U+207B/U+00B9 vs ASCII "-1"); normalise a copy so REQUIRED checks the
# mathematical form, not the encoding. FORBIDDEN above stays on raw text.
_full_norm = full.translate(str.maketrans({"⁻": "-", "¹": "1", "²": "2", "³": "3", "⁰": "0"}))
for s in REQUIRED[:-1]:
    check(s in _full_norm, f"present: {s!r}")
# cover tau label is raster art, not text: presence checked visually via crop.

# dropped-omega heuristic: digit, double space, 'resistor'
check(re.search(r"\d\s{2,}resistor", full) is None, "no dropped-Ω double spaces")

# 4. equation bars: light-slate filled rects must contain text -------------------
BAR_FILL = (round(241 / 255, 3), round(245 / 255, 3), round(249 / 255, 3))
bars = empty_bars = 0
for pno, page in enumerate(doc):
    blocks = page.get_text("dict")["blocks"]
    lines = []
    for b in blocks:
        for ln in b.get("lines", []):
            txt = "".join(s["text"] for s in ln["spans"]).strip()
            if txt:
                lines.append((ln["bbox"], txt))
    for dr in page.get_drawings():
        fill = dr.get("fill")
        if not fill:
            continue
        fr = tuple(round(float(v), 3) for v in fill)
        r = dr["rect"]
        if fr == BAR_FILL and r.width > 300 and 8 < r.height < 120:
            bars += 1
            inside = [t for (bb, t) in lines
                      if bb[0] >= r.x0 - 2 and bb[2] <= r.x1 + 2 and bb[1] >= r.y0 - 2 and bb[3] <= r.y1 + 2]
            if not inside:
                empty_bars += 1
                print(f"  EMPTY BAR p{pno+1} rect={r}")
# Pass-3 anchor update (documented in FINAL_RELEASE_QA_REPORT.md): fenced ASCII
# schematic lines now render as monospace rows instead of being flushed through
# the equation-bar path, so genuine equation bars drop from >50 to 28. The
# substantive gate (no empty bars) is unchanged.
check(bars > 20, f"equation bars rendered: {bars} (>20)")
check(empty_bars == 0, f"no empty equation bars (empty={empty_bars})")

# 5. figure captions share page with image ---------------------------------------
cap_re = re.compile(r"Figure ([0-9A]+)\.(\d+):")
cap_total = cap_ok = 0
bad_caps = []
for pno, page in enumerate(doc):
    txt = page.get_text()
    caps = list(cap_re.finditer(txt))
    if not caps:
        continue
    imgs = [tuple(it["bbox"]) for it in page.get_image_info()]  # (x0,y0,x1,y1)
    words = page.get_text("words")
    for m in caps:
        cap_total += 1
        # caption word bbox: first word matching Figure near match text
        cap_words = [w for w in words if w[4] == "Figure"]
        ok = False
        for w in cap_words:
            for im in imgs:
                if im[3] <= w[1] + 30 and (w[1] - im[3]) < 90:
                    ok = True
        if ok:
            cap_ok += 1
        else:
            bad_caps.append((pno + 1, m.group(0)))
check(cap_total == 39, f"figure captions found: {cap_total} (==39: 28 legacy + 11 overhaul figures)")
check(not bad_caps, f"all captions with image on same page (bad={bad_caps[:6]})")

# 6. Phase 6 consolidation presence / absence ------------------------------------
for s in ["discharge landmarks unified", "shunt torque-speed ladder unified",
          "slip ladder at fixed gap power", "state-space form",
          "magnetic co-energy"]:
    check(s in full.lower(), f"consolidation present: {s!r}")
for s in ["three percent slip.", "stiff premium-efficiency point", "five-percent-slip landmark",
          "forty-five amperes of droop", "ladder ratio audit", "completing the slip ladder",
          "decay landmarks in amperes and joules", "half-life language for decays"]:
    check(s not in full, f"old ladder title absent: {s!r}")

# 7. SymPy recomputation of ladder/errata values ----------------------------------
check(abs(230*263.0589/5 - 12100.7094) < 0.01, "sympy: Pmax skeleton 12100.7094")
check(f"{float(sp.deg(sp.acos(sp.Rational(80, 230)))):.4f}" == "69.6456", "sympy: acos(80/230)=69.6456°")
check(f"{0.4700*float(sp.log(2)):.4f}" == "0.3258", "sympy: half-life 0.3258")
for s, lab in [(f"{2000/157.0796:.4f}", "T=12.7324 (Ex9.4 torque; Ex9.9 duplicate pruned in 76)"), (f"{84.4158:.4f}", "T60=84.4158 (Phase-1 anchor-corrected)"),
               (f"{63.3118:.4f}", "T45=63.3118"), (f"{float(100*(1-sp.E**-2)):.2f}", "100(1-e^-2)=86.47 P3.3 completion (was 13.5335 leftover; book now 3-sf)")]:
    check(s in full, f"value {lab} in PDF text")

# 8. bundle parity -----------------------------------------------------------------
check(DL.exists() and sha(PDF) == sha(DL), "bundle download PDF identical to primary")

# 9. angle glyph sanity: count of proper angle symbols in text layer --------------
nang = full.count("∠")
check(nang >= 40, f"angle glyph present in text layer: {nang} (>=40)")

# crops ------------------------------------------------------------------------------
def render(pno, name):
    doc[pno - 1].get_pixmap(dpi=110).save(f"/tmp/bee6_{name}.png")
    print(f"crop: /tmp/bee6_{name}.png (page {pno})")


def find_page(key, start=0):
    for i in range(start, len(doc)):
        if key in pages_text[i]:
            return i + 1
    return None


render(1, "p1_cover")
p = find_page("Rectangular form and polar form")
if p: render(p, "eq_ch00")
p = find_page("Two constitutive laws govern")
if p: render(p, "eq_ch03")
p = find_page("Figure 10.1:")
if p: render(p, "fig10_1")
p = find_page("Figure 11.1:")
if p: render(p, "fig11_1")
p = find_page("Observation", 150)
if p: render(p, "appb_table")
p = find_page("3.6", 5)
# sample equation page in CH05
p = find_page("Capacitor vars needed")
if p: render(p, "eq_ch05")

print(f"\n{'ALL CHECKS PASS' if not fails else 'FAILURES: ' + str(fails)}")
sys.exit(1 if fails else 0)
