#!/usr/bin/env python3
"""Pedagogy + layout gate (chained master check).

Asserts on the canonical drafts (05_MANUSCRIPT_DRAFTS/):
- every chapter CH00-CH12 has exactly one '### Why This Matters' block and
  Appendices A/B exactly one '### Why This Bridge Matters';
- every Worked Example / Worked Drill block uses the vertical structure
  (header, **Problem:**, **Solution:**, **Engineering check:**) with zero
  single-paragraph (legacy) blocks remaining;
- reactive-power casing is standardised (no bare VAR/VARs/VAr tokens outside
  code fences) and no integer '.0000' remains inside example blocks.
Asserts on the compiled PDF:
- 'Why This Matters' x13, 'Why This Bridge Matters' x2, and one
  'Engineering check:' per worked block.
Then chains the existing gates (14 fonts/math, 15 QR/figures, 10 audit)
and requires all of them to pass.
Exit 1 on any failure.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "08_FINAL_BOOK_BUILD" / ".pylibs"))
import fitz  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "05_MANUSCRIPT_DRAFTS"
PDF = ROOT / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.pdf"
fails = []


def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        fails.append(label)


HEADER_RE = re.compile(r"^\*\*Worked (Example|Drill) ")
chapter_files = {}
for f in SRC.glob("*.md"):
    m = re.match(r"(CH\d\d|APP_[ABC])_", f.name)
    if m:
        chapter_files[m.group(1)] = f

for i in range(13):
    code = f"CH{i:02d}"
    text = chapter_files[code].read_text(encoding="utf-8")
    check(text.count("### Why This Matters") == 1, f"{code}: exactly one Why This Matters block")
for code in ("APP_A", "APP_B"):
    text = chapter_files[code].read_text(encoding="utf-8")
    check(text.count("### Why This Bridge Matters") == 1, f"{code}: exactly one Why This Bridge Matters block")

total_blocks = 0
legacy, missing_parts, var_hits, zeros_hits = [], [], [], []
for code, f in sorted(chapter_files.items()):
    lines = f.read_text(encoding="utf-8").splitlines()
    in_fence = False
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and re.search(r"\bVARs?\b|\bVAr\b", ln):
            var_hits.append((code, i + 1))
        if HEADER_RE.match(ln.strip()):
            total_blocks += 1
            j = i + 1
            body = []
            # vertical blocks are blank-separated: span runs to the next
            # worked header or markdown heading (exclusive)
            while j < len(lines) and not HEADER_RE.match(lines[j].strip()) \
                    and not re.match(r"^#{1,4}\s", lines[j]):
                body.append(lines[j]); j += 1
            joined = "\n".join(body)
            if "**Problem:**" not in joined and "**Engineering check:**" not in joined:
                legacy.append((code, ln.strip()[:60]))
            for part in ("**Problem:**", "**Solution:**", "**Engineering check:**"):
                if joined.count(part) != 1:
                    missing_parts.append((code, ln.strip()[:50], part, joined.count(part)))
            # .0000 rule scopes to the block proper (header..Engineering check),
            # not blank-separated interpretation prose that follows the block
            proper = [ln]
            for bl in body:
                proper.append(bl)
                if "**Engineering check:**" in bl:
                    break
            if re.search(r"(?<![\d.])\d+\.\d{2,}0\b", "\n".join(proper)):
                zeros_hits.append((code, ln.strip()[:50]))
            i = j
        else:
            i += 1
check(not legacy, f"zero legacy single-paragraph worked blocks (found={legacy[:4]})")
check(not missing_parts, f"every block has exactly one Problem/Solution/Engineering check (bad={missing_parts[:4]})")
check(not var_hits, f"var casing standardised in drafts (bad={var_hits[:5]})")
check(not zeros_hits, f"no trailing-zero decimals inside worked blocks (bad={zeros_hits[:4]})")
print(f"worked blocks in drafts: {total_blocks}")

doc = fitz.open(str(PDF))
full = "\n".join(p.get_text() for p in doc)
check(full.count("Why This Matters") >= 13,
      f"PDF Why This Matters occurrences: {full.count('Why This Matters')} (>=13 incl. legend)")
check(full.count("Why This Bridge Matters") == 2,
      f"PDF Why This Bridge Matters occurrences: {full.count('Why This Bridge Matters')} (==2)")
n_check = full.count("Engineering check:")
check(n_check == total_blocks,
      f"PDF Engineering check lines == worked blocks ({n_check} vs {total_blocks})")
check(full.count("Problem:") >= total_blocks,
      f"PDF Problem labels present ({full.count('Problem:')} >= {total_blocks})")

# --- editorial pass 2026: worked-example semantics + justification + notation --
def _chain_span_in(text):
    for m in re.finditer(r"`[^`]*`", text):
        s = m.group(0)
        if s.count("=") >= 2 or re.search(r"\d\s*[+\-×*/·]\s*[^=]*=\s*-?\d", s):
            return m
    return None


prob_chain, leaks, leading_eq = [], [], []
for code, f in sorted(chapter_files.items()):
    lines = f.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        if HEADER_RE.match(lines[i].strip()):
            j = i + 1
            span = []
            while j < len(lines) and not HEADER_RE.match(lines[j].strip()) \
                    and not re.match(r"^#{1,4}\s", lines[j]):
                span.append(lines[j]); j += 1
            head = lines[i].strip()[:52]
            for l in span:
                if l.startswith("**Problem:**") and _chain_span_in(l):
                    prob_chain.append((code, head)); break
            for idx, l in enumerate(span):
                if l.strip() == "**Solution:**":
                    nxt = [x for x in span[idx + 1:] if x.strip()]
                    if nxt and nxt[0].startswith("```"):
                        leading_eq.append((code, head))
                    break
            for idx, l in enumerate(span):
                if l.startswith("**Engineering check:**"):
                    if any(x.startswith("```") for x in span[idx + 1:]):
                        leaks.append((code, head))
                    break
            i = j
        else:
            i += 1
all_draft_text = "\n".join(f.read_text(encoding="utf-8") for f in chapter_files.values())
check(all_draft_text.count("follows directly from the stated givens") == 0,
      "zero boilerplate template checks in drafts")
check(all_draft_text.count("✓. ✓") + all_draft_text.count("✓ ✓") + all_draft_text.count("✓.✓") == 0,
      "zero double checkmarks in drafts")
check(not prob_chain, f"zero calculations inside Problem stems (bad={prob_chain[:4]})")
check(not leaks, f"zero leaked equation fences after Engineering check (bad={leaks[:4]})")
check(not leading_eq, f"zero floating equation bars above Step 1 (bad={leading_eq[:4]})")
appc_text = chapter_files["APP_C"].read_text(encoding="utf-8")
check(appc_text.count("1. Formula:") >= 179,
      f"Appendix C worked solutions present: {appc_text.count('1. Formula:')} (>=179 B/C chapter problems; 185 with AppA)")
check(full.count("Core Derivation") >= 5 and full.count("Exam Derivation") == 0,
      f"PDF Core Derivation occurrences: {full.count('Core Derivation')} (>=4 blocks + legend), Exam Derivation: {full.count('Exam Derivation')} (==0)")
cap_total_pdf = len(re.findall(r"Figure [0-9A]+\.\d+:", full))
check(cap_total_pdf == 39, f"PDF figure captions total: {cap_total_pdf} (==39: 28 legacy + 11 overhaul figures)")
# Notation page: conventions + symbols on one page, Chapter 0 next page
notation_pages = [i for i, p in enumerate(doc) if "Four governing conventions" in p.get_text()]
check(len(notation_pages) == 1 and "Core symbols and SI units" in doc[notation_pages[0]].get_text()
      and "Chapter 0" in doc[notation_pages[0] + 1].get_text(),
      f"Notation page single-page before Chapter 0 (pages={[p + 1 for p in notation_pages]})")
# Justification rules in compiler source (fpdf2 mapping of the CSS spec:
# body/callout/list/step text JUSTIFY, equations CENTER, tables/headings/
# captions/QR cards LEFT)
compiler_src = (ROOT / "scripts" / "11_compile_textbook_pdf.py").read_text(encoding="utf-8")
check("def _para_runs" in compiler_src and "1.15" in compiler_src,
      "body paragraphs justified by run-aware renderer (1.15 spacing) in compiler")
check('text_align="JUSTIFY"' in compiler_src, "callout prose justified in compiler")
check('text_align="CENTER"' in compiler_src, "display equations centered in compiler")
check("text_align=tuple(aligns)" in compiler_src, "tables: numeric columns RIGHT, text LEFT in compiler")
check('align="L", new_x="LMARGIN", new_y="NEXT"' in compiler_src, "figure captions left-aligned in compiler")
check('plain(text), align="L"' in compiler_src, "headings explicitly left-aligned in compiler")
check("\nFront Matter\n" not in full and not full.startswith("Front Matter"),
      "no stray 'Front Matter' running header anywhere (Ch0 opener clean)")
check("(compute" not in full and "(script sum" not in full,
      "zero script debug comments in PDF text")
check("[Core: CSVTU & AICTE]" not in full and "[Pan-India State Core]" not in full
      and "[Analytical Extension: IIT / NIT]" not in full,
      "zero regional curriculum tags in PDF text")
check("Coverage Note" not in full and "Coverage note" not in full,
      "zero Coverage Note boxes in PDF text")
check("[Advanced Extension]" in full, "[Advanced Extension] marker present in PDF text")

# Programmatic justification check: non-final lines of full-measure body
# paragraphs must reach the right text margin within 1.5 pt (incl. Sec 1.0).
def _justification_gaps(page) -> list:
    rm = page.rect.width - 51.02  # 18 mm right margin
    lm = 51.02
    gaps = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0 or len(b["lines"]) < 3:
            continue
        spans = [s for l in b["lines"] for s in l["spans"]]
        if not spans or not all(("Serif" in s["font"] or "STIX" in s["font"]) for s in spans):
            continue
        sizes = [s["size"] for s in spans]
        if not (10.2 <= max(sizes) <= 11.2 and min(sizes) >= 6.5):
            continue
        if abs(b["bbox"][0] - lm) > 3:
            continue
        max_x1 = max(max(s["bbox"][2] for s in l["spans"]) for l in b["lines"])
        if max_x1 < rm - 40:
            continue
        for l in b["lines"][:-1]:
            gaps.append(rm - max(s["bbox"][2] for s in l["spans"]))
    return gaps


sec10_pages = [i for i, p in enumerate(doc) if "1.0 What a DC circuit is" in p.get_text()]
gaps_all = []
for i in sec10_pages:
    gaps_all += _justification_gaps(doc[i])
check(bool(sec10_pages) and len(gaps_all) >= 3 and max(gaps_all) <= 1.5,
      f"Sec 1.0 body lines justified to right margin (n={len(gaps_all)}, max gap="
      f"{max(gaps_all) if gaps_all else -1:.2f} pt)")

# Every worked-example Problem: must carry an explicit question verb (or '?').
_QRE = re.compile(r"\b(find|calculate|determine|compute|convert|add|multiply|divide|solve|estimate|"
                  r"evaluate|prove|show|what|how|give|state|identify|name|verify|draw|plot|sketch)\b|\?",
                  re.I)
_noq = []
for _code, _f in sorted(chapter_files.items()):
    _lines = _f.read_text(encoding="utf-8").splitlines()
    _heads = [i for i, l in enumerate(_lines) if HEADER_RE.match(l.strip())]
    for _hi, _i in enumerate(_heads):
        for _j in range(_i, min(_i + 6, len(_lines))):
            if _lines[_j].strip().startswith("**Problem:**"):
                if not _QRE.search(_lines[_j]):
                    _noq.append(f"{_code}#{_hi + 1}")
                break
check(not _noq, f"every Problem: carries an explicit question (missing: {_noq[:8]})")

# Solution step numbering must be sequential 1..N before the Engineering check
# (post-check drill sequences restart legitimately and are excluded).
_badseq = []
for _code, _f in sorted(chapter_files.items()):
    _lines = _f.read_text(encoding="utf-8").splitlines()
    _heads = [i for i, l in enumerate(_lines) if HEADER_RE.match(l.strip())]
    for _hi, _i in enumerate(_heads):
        _nums = []
        for _j in range(_i, len(_lines)):
            _s = _lines[_j].strip()
            if _s.startswith("**Engineering check:**"):
                break
            if _j > _i and (HEADER_RE.match(_s) or re.match(r"^#{1,4}\s", _s)):
                break
            _m = re.match(r"^(\d+)\.\s", _s)
            if _m:
                _nums.append(int(_m.group(1)))
        if _nums and _nums != list(range(1, len(_nums) + 1)):
            _badseq.append(f"{_code}#{_hi + 1}:{_nums}")
check(not _badseq, f"solution steps sequential in every block (bad: {_badseq[:8]})")

for gate in ("14_verify_2026_edition.py", "15_verify_qr_figures.py", "10_audit_expanded_book.py"):
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / gate)],
                       capture_output=True, text=True)
    tail = (r.stdout + r.stderr).strip().splitlines()[-3:] if (r.stdout or r.stderr) else []
    ok = r.returncode == 0 and "FAIL" not in (r.stdout + r.stderr).split("ALL CHECKS PASS")[0][-2000:] \
        or "ALL CHECKS PASS" in r.stdout
    if gate.startswith("10_"):
        ok = r.returncode == 0 and "FAILURES (0)" in r.stdout and "WARNINGS (0)" in r.stdout
    check(ok, f"chained gate {gate} passes (rc={r.returncode}; tail={tail})")

print(f"\n{'ALL CHECKS PASS' if not fails else 'FAILURES: ' + str(fails)}")
sys.exit(1 if fails else 0)
