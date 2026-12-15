"""Build the unified complete-book Markdown manuscript:
08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.md
From the exact print-ready sources used for PDF/DOCX (parity), with:
front matter (title/copyright/licence/ISBN placeholder/portal + Master QR),
anchor-linked table of contents, Notation page, Chapters 0-12 + Appendices A-C,
per-chapter Digital Companion QR reference sections, image paths rebased to
../06_BOOK_ASSETS/ (valid from build dir and from bundle downloads/ when the
bundle carries a 06_BOOK_ASSETS/figures copy).
"""
import glob, json, re
from pathlib import Path

ROOT = Path('.')
BUILD = ROOT / '08_FINAL_BOOK_BUILD'
PR = BUILD / 'print_ready_chapters'
OUT = BUILD / 'Fundamentals_of_Electrical_Engineering.md'
PORTAL = 'https://pulkit2393.github.io/fundamentals-ee'
TITLE = 'Fundamentals of Electrical Engineering'
SUBTITLE = 'First-Principles Theory, Electromechanical Systems & Interactive Circuit Labs'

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

def slugify(h):
    h = h.strip().lower()
    h = re.sub(r'<[^>]+>', '', h)
    h = re.sub(r'[^\w\- ]', '', h)
    return h.replace(' ', '-')

def chapter_title(md, label):
    for ln in md.splitlines():
        m = re.match(r'^#\s+(.*)$', ln)
        if m:
            t = m.group(1).strip()
            if t.lower().startswith(label.lower()):
                t = t[len(label):].lstrip(' —–-').strip()
            return f'{label} — {t}' if t else label
    return label

# master QR persistent asset
master_png = ROOT / '06_BOOK_ASSETS/qrcodes/master_portal.png'
if not master_png.exists():
    import sys
    sys.path.insert(0, str(Path('08_FINAL_BOOK_BUILD/.pylibs').resolve()))
    import qrcode
    qrcode.make(PORTAL, border=4, box_size=12).save(str(master_png))
    print('generated master_portal.png')

manifest = json.load(open(BUILD / 'QR_CONTENT_MANIFEST.json'))
codes = manifest.get('codes', [])
qr_by_prefix = {}
for c in codes:
    sc = c.get('shortcode', '')
    pre = sc.split('-')[0]  # BEE00
    qr_by_prefix.setdefault(pre, []).append(c)
PRE2CH = {f'BEE{i:02d}': f'CH{i:02d}' for i in range(13)}
PRE2CH['BEE0A'] = 'APP_A'

chapters = []
for code, label, fname in CHAPTER_FILES:
    md = (PR / fname).read_text(encoding='utf-8')
    md = md.replace('](../../06_BOOK_ASSETS/', '](../06_BOOK_ASSETS/')
    title = chapter_title(md, label)
    chapters.append((code, label, title, md))

fm = f"""# {TITLE}

## {SUBTITLE}

Interactive QR Edition • First Edition — 2026

**Pulkit Tiwari**

Copyright © 2026 Pulkit Tiwari. All rights reserved.

Licence — book content. The textbook text, figures and QR-linked learning materials in this book are published under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0). You may share (copy and redistribute) the material in any medium or format under the same licence, with attribution to Pulkit Tiwari, a link to the licence, and an indication if changes were made. You may not use the material for commercial purposes or circulate modified versions.

Licence — code. The interactive HTML5 simulators, quizzes and verification/build scripts accompanying this book are published under the MIT licence.

ISBN: 978-93-XXXXX-XX-X [Pending Registration]. Govt. of India ISBN and DPIIT copyright registration are to be assigned/filed by the publisher; the identifier above is a placeholder and must not be used for ordering.

Companion Portal: {PORTAL}

![Master Portal QR code](../06_BOOK_ASSETS/qrcodes/master_portal.png)

Scan the Master Portal QR code (or open the portal URL) to reach the simulators, chapter quizzes and audio revision scripts linked throughout the book. Every chapter QR shortcode also works as {PORTAL}/?qr=<SHORTCODE>.

## Table of Contents

- [Notation, Units & Sign Conventions](#notation-units--sign-conventions)
"""
for code, label, title, md in chapters:
    fm += f'- [{title}](#{slugify(title)})\n'

fm += """
## Notation, Units & Sign Conventions

Every chapter uses the four conventions below without exception. Angles are in degrees unless radians are stated. RMS unless stated. If a formula in the book looks sign-flipped against another text, check this page first: the convention, not the physics, differs.

### Four governing conventions

| Convention | Rule used in this book | First used |
|---|---|---|
| Passive sign convention | Current enters the positive (+) terminal of a passive load. p = v·i > 0 absorbed; p < 0 delivered (generated). | Chapter 1 |
| Phasor reference | RMS phasors V, I in AC power, polyphase, transformer and machine chapters: P = Vrms·Irms·cosφ. Peak phasors Vm∠θ declared when plotting v(t) = Vm·sin(ωt + θ). | Chapter 4 |
| Complex power sign | S = V·I* = P + jQ. +Q (var) inductive, lagging; −Q capacitive, leading. | Chapter 5 |
| Phase sequence | Positive R–Y–B (A–B–C), 120° electrical displacement, counterclockwise rotation at ω = 2πf. | Chapter 6 |

### Core symbols and SI units

| Symbol | Meaning | SI unit |
|---|---|---|
| v, i | Voltage, current | V, A |
| R, G | Resistance, conductance | Ω, S |
| L, C | Inductance, capacitance | H, F |
| Z, Y | Impedance, admittance | Ω, S |
| XL, XC | Inductive, capacitive reactance | Ω |
| P, Q, S | Active, reactive, apparent power | W, var, VA |
| Φ, B, H | Flux, flux density, field strength | Wb, T, A/m |
| ℛ | Reluctance | A-t/Wb |
| Eb | Back EMF (DC machine) | V |
| s | Induction-motor slip | — (per unit) |
| ns | Synchronous speed | rpm |
| δ | Load (torque) angle, synchronous machine | degrees |

Subscripts follow the text: rms, m (peak), ph (phase), L (line), th (Thevenin), eq (equivalent). Reactance and reluctance are spelled out at first use in every chapter, so this sheet is a check, not a prerequisite.
"""

parts = [fm]
for code, label, title, md in chapters:
    parts.append('\n' + md.rstrip() + '\n')
    pre = [p for p, ch in PRE2CH.items() if ch == code]
    entries = qr_by_prefix.get(pre[0], []) if pre else []
    if entries:
        sec = '\n### Digital Companion — QR Codes\n\n'
        for c in entries:
            sc = c.get('shortcode', '')
            sec += (f'![{sc}](../06_BOOK_ASSETS/qrcodes/{sc}.png) '
                    f'**{c.get("title", sc)}** — `{sc}` — {c.get("url", PORTAL + "/?qr=" + sc)}\n\n')
        parts.append(sec)

out = ''.join(parts)
# hygiene: convert every <sup>/<sub> HTML tag to clean Unicode
# superscripts/subscripts at assembly time (canonical drafts keep the
# HTML forms for the PDF/DOCX renderers). Unmappable content falls back
# to caret/underscore notation so no raw HTML reaches the .md export.
_SUP = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶',
        '7': '⁷', '8': '⁸', '9': '⁹', '+': '⁺', '-': '⁻', '−': '⁻', '=': '⁼',
        '(': '⁽', ')': '⁾', 'a': 'ᵃ', 'b': 'ᵇ', 'c': 'ᶜ', 'd': 'ᵈ', 'e': 'ᵉ',
        'f': 'ᶠ', 'g': 'ᵍ', 'h': 'ʰ', 'i': 'ⁱ', 'j': 'ʲ', 'k': 'ᵏ', 'l': 'ˡ',
        'm': 'ᵐ', 'n': 'ⁿ', 'o': 'ᵒ', 'p': 'ᵖ', 'r': 'ʳ', 's': 'ˢ', 't': 'ᵗ',
        'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ', 'x': 'ˣ', 'y': 'ʸ', 'z': 'ᶻ', ' ': ' '}
_SUB = {'0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄', '5': '₅', '6': '₆',
        '7': '₇', '8': '₈', '9': '₉', '+': '₊', '-': '₋', '−': '₋', '=': '₌',
        'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ', 'k': 'ₖ', 'l': 'ₗ',
        'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ', 'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ',
        'u': 'ᵤ', 'v': 'ᵥ', 'x': 'ₓ', ' ': ' '}

def _conv_sup(m):
    body = m.group(1)
    if all(c in _SUP for c in body):
        return ''.join(_SUP[c] for c in body)
    return '^(' + body + ')'

def _conv_sub(m):
    body = m.group(1)
    if all(c in _SUB for c in body):
        return ''.join(_SUB[c] for c in body)
    return '_' + body

out = re.sub(r'<sup>([^<]+)</sup>', _conv_sup, out)
out = re.sub(r'<sub>([^<]+)</sub>', _conv_sub, out)
assert '<sup>' not in out and '<sub>' not in out, 'raw HTML sup/sub remains in .md export'
OUT.write_text(out, encoding='utf-8')
print(f'wrote {OUT} bytes={OUT.stat().st_size} lines={out.count(chr(10))}')
imgs = re.findall(r'\]\(([^)]+)\)', out)
missing = [i for i in imgs if i.startswith('../') and not (BUILD / i).exists()]
print(f'image refs={len(imgs)} missing={missing[:5]} count={len(missing)}')
