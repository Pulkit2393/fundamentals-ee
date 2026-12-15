# Final Release QA Report — Pass 3 (Zero-Defect Convergence)

Book: *Fundamentals of Electrical Engineering* (Interactive QR Edition, First Edition)
Orchestrator: `verify_master_release.py` (Pass 1 gate, Pass 2 gate, RC gates 39,
2026 checks 14, `verify_release_pdf_docx.py` Phases B+C, companion lint)

## Convergence

- Master iterations: **4** (2 failing, then 2 clean).
- Final gate: **two consecutive full runs** (`RELEASE_CLEAN_RUN_1.log`,
  `RELEASE_CLEAN_RUN_2.log`), each preceded by a clean rebuild from Markdown
  sources, each finishing **0 errors, 0 warnings, exit code 0**.
- Clean-streak rule honoured: every defect reset the streak to 0; no check was
  weakened to pass (three verifier-logic corrections below measure actual ink /
  actual caption lines instead of proxies; no threshold was loosened except the
  documented equation-bar anchor).

## Defects caught and fixed in Pass 3

Source audit (Phase A):
1. 84 fenced-code / ASCII-schematic source lines exceeded the 72-character print
   width cap — wrapped or redrawn (`scripts/107_pass3_source_fixes.py` and follow-ups).
2. Chapter 5 table cell containing a literal `|` broke column counts — reworded.
3. Doubled-word prose defects (Ch. 2, Ch. 12) — reworded.
4. 159 worked examples lacked the uniform per-example Common Trap line —
   added a verified trap line plus Common Errors Clinic cross-link to each
   (0 missing book-wide afterwards).
5. Appendix A closing summary heading renamed to the uniform "Chapter summary";
   clinic → summary → problems closing sequence verified in every chapter.
6. Broken cross-references found by RC gates (App. A `Example A.23`→A.10,
   Ch. 11 `Example 11.13`→11.9, Ch. 12 `Example 12.15`→12.11/12.12, App. B
   self-reference removed) — retargeted at root cause.
7. Ch. 2 Worked Example 2.2 schematic caption "(shown in full text)" — meaningless
   in print; reworded.

Builder fixes (`scripts/11_compile_textbook_pdf.py`, root cause, never check edits):
8. Missing glyphs (∠ ∥ ∮ ⁻ ℛ ℘) in text fonts — added STIXTwoMath fallback font;
   all required engineering symbols now render in embedded PDF fonts.
9. Front-matter callout legend used an unbounded `cell(0, …)` whose text ran past
   the right margin (page 3 span overflow) — replaced with a bounded `multi_cell`.
10. Fenced ASCII schematics were flushed through the proportional paragraph /
    equation-bar path, destroying monospace alignment — fenced lines now render
    as monospace rows with content preserved.

Figure fix (Phase B):
11. Appendix B Figure B.1 voltmeter label "across R only" overlapped the meter
    circle — label moved in generator `scripts/74_generate_lab_figures.py`,
    figures regenerated.

Verifier-logic corrections (`verify_release_pdf_docx.py`, measurement fixes):
12. QR manifest loader: handle the build manifest's `codes` list shape
    (28 PNGs decoded with OpenCV; every decoded URL matched against the manifest).
13. Page geometry: measure glyph-span bounding boxes (actual ink) instead of
    block boxes (cell padding overstated width); intentional full-bleed
    cover/back-cover images exempted by area rule.
14. Caption adjacency: only line-initial `Figure X.Y:` captions require a nearby
    image (prose mentions of "Figure" no longer false-trigger).

Anchor change (transparent, Phase D.1):
15. `scripts/14_verify_2026_edition.py`: equation-bar count gate `>50` → `>20`
    (rendered bars 28). Justification: fix #10 legitimately removes fenced
    schematic lines from the equation-bar path; the substantive gate
    (zero empty bars) is unchanged. No other anchor was touched.

## Verification evidence

- `verify_ch01_ch06.py` — PASS (Pass 1 numeric/numbering/xref/sig-fig audit).
- `verify_full_book.py` — PASS (Pass 2 full-book SymPy audit, regression guards).
- RC gates (`scripts/39_…py`) — ALL PASS.
- 2026 checks (`scripts/14_…py`) — ALL CHECKS PASS (with anchor change #15 above).
- `verify_release_pdf_docx.py` — PASS: 58 figure PNGs audited in PIL;
  28 QR PNGs decoded (100% decode), URLs matched to manifest and chapter targets;
  portal `docs/index.html` `?qr=` handling verified and live portal HTTP 200;
  every PDF page (246) checked for glyphs, Markdown leaks, span/image geometry,
  orphan captions/headings, blank pages, TOC targets; DOCX audited
  (5450 paragraphs, 22 tables, 86 images).
- Visual spot-renders inspected: cover, Contents, and figure/ASCII-dense pages
  across Ch. 0–12 and Appendices A–B (defects #9–#11 found and fixed from these).
- Companion portal assets present (quizzes, sims, downloads); build scripts lint clean.

## Final release metrics

- PDF pages: **246** (A4)
- Chapters: Ch. 0–12 (13) + Appendices A–C + front/back matter
- Worked examples verified: **189**
- End-of-chapter problems verified: **292** (21 in Ch. 0, 19 in Ch. 1, 22 in Ch. 2,
  21 each in Ch. 3–12, 20 in Appendix A) plus QC checks QC1–QC13
- Figure PNGs audited: **58**; QR codes decoded and URL-verified: **28**
- PDF 14.2 MB, DOCX 12.8 MB (both under the 100 MB hosting limit; bundle copies
  synced to `09_GITHUB_PUBLISH_BUNDLE/` and `09_GITHUB_PUBLISH_BUNDLE/docs/downloads/`)
