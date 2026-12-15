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

## Hotfix pass — Page 23 physics swap, mangled §1.1.4 diagram, monospace tofu risk

Visual inspection of Page 23 found three defects that `get_text()` checks
cannot see. All fixed at root cause; no check weakened (one font-stack anchor
retargeted, item 5).

1. **Swapped v–i physics (§1.1.4 + one Ch. 2 instance).** With voltage `v`
   vertical and current `i` horizontal, an ideal voltage source (`v = Vs`) is
   a **horizontal** line and an ideal current source (`i = Is`) is a
   **vertical** line. The bullets, closing recap, and ASCII labels had them
   reversed; the Ch. 2 superposition proof repeated the swap ("vertical line
   that does not pass through the origin" for `v = Vs`). All five sites now
   read correctly ("Constant voltage means a **horizontal** source line;
   constant current means a **vertical** source line."). Book-wide
   horizontal/vertical sweep (CH00–CH12, APP_A–APP_C) found no other instance.
   The 3-panel ASCII diagram was redrawn (≤72 cols, aligned columns verified):
   resistor diagonal `slope=R`, voltage-source horizontal at `v=Vs`,
   current-source vertical at `i=Is`, each with `v ^` / `+----> i` axes.
   Edits applied identically to `05_MANUSCRIPT_DRAFTS/` and
   `print_ready_chapters/` (builder source). `scripts/13` was deliberately
   **not** re-run: it is not idempotent on APP_C (re-running mangles the
   worked-example index); hand-sync keeps the diff to the five corrected sites.
2. **Literal `-` bullets** rendered as hyphen paragraphs. Builder bullet
   prefix is now `•` (all chapters).
3. **Monospace missing-glyph (tofu) risk, book-wide.** Fenced schematics used
   JetBrains Mono (61/78 book glyphs) relying on fpdf2's implicit fallback.
   Builder now embeds **DejaVu Sans Mono** (70/78; Menlo best face 69/78,
   Courier New 53/78 — DejaVu maximum; `assets/fonts/static/DejaVuSansMono*.ttf`
   + `LICENSE_DEJAVU.txt`) and splits fenced lines **per-character**: glyphs
   absent from the mono cmap go to STIX Two Math (78/78), each run positioned
   at `character_index × mono_advance` so columns stay aligned. Builder warns
   if any fence glyph is missing from both faces (0 occurrences).
4. **Verifier glyph gate** (`verify_release_pdf_docx.py`): every embedded font
   is extracted (`extract_font` + `fontTools` cmap); every ToUnicode CID must
   map through CIDToGIDMap to that cmap glyph (present, non-`.notdef`, with
   ink); every span on every page must find a real glyph for each
   non-whitespace character in its font family. Failures report page, font,
   codepoint, and snippet. The gate passes the pre-hotfix PDF with 0 false
   positives (its maps were internally consistent — the hotfix removes the
   implicit-fallback fragility rather than repairing broken maps) and the
   rebuilt PDF with 0 failures.
5. **Anchor change (transparent):** `scripts/14_verify_2026_edition.py`
   embedded-font expectation `JetBrainsMono` → `DejaVuSansMono`, because the
   prescribed font switch replaces the mono face. Substantive gates
   (no-Arial, glyph presence, bundle parity) unchanged.

Convergence: first hotfix master run failed the 2026 stage (stale font anchor
+ unsynced bundle PDF) and reset the streak; after the anchor retarget and
download sync, **two consecutive clean rebuild + `verify_master_release.py`
runs** (`RELEASE_CLEAN_RUN_1.log`, `RELEASE_CLEAN_RUN_2.log`) each finished
**0 errors, 0 warnings, exit 0** (all six stages PASS).

Visual evidence (PNG renders inspected after rebuild): Page 23 (§1.1.4
diagram + bullets + Worked Example 1.1 `[4 Ω]`), p.41 (Ch. 2, `∥ Ω`), p.70
(Ch. 4, `∠ ∥ Ω`), p.104 (Ch. 7, `ℛ ℘ μ`), p.148 (Ch. 10 ASCII schematic, `∥`),
p.194 (App. A, `∥ Ω β ×`) — zero tofu boxes, monospace columns aligned.

Release state after hotfix: PDF **246 pp**, 14,263,183 bytes; DOCX
12,788,627 bytes; complete Markdown regenerated. Build, `docs/downloads/`,
and bundle downloads are byte-identical (SHA-256 verified). All **27**
`?qr=` shortcodes from `qr_config.json` present in `docs/index.html`/`docs/`
with QR PNGs in `06_BOOK_ASSETS/qrcodes/`; scratch file `verify_live_qrs.py`
absent (stale `.pyc` removed).

## Publication polish & pipeline lock

1. **Script 13 Appendix C corruption fixed at root cause**
   (`scripts/13_clean_manuscript_for_print.py`). Three compounding defects:
   the drafts index used `CH00.1`-style labels that the reference remapper
   could not match (chapter definitions use canonical `0.1` labels); the
   >95-word paragraph splitter cut the 108-word index-plus-closing block
   mid-list; and the committed print file still carried a duplicated tail
   paragraph from an older splitter. Fixes: drafts index normalised to
   canonical labels with verified counts (14/15/13/15/15/13/11/11/12/12/9/10/13/17/9);
   `REF_RE` now accepts optional `CHxx` prefixes on both range ends and
   normalises them; the index line is exempt from join/split. A full
   drafts→print rerun now changes only the Appendix C index (duplicated tail
   removed) and is idempotent — second rerun produces zero new diff. No
   hand-syncing remains anywhere in the pipeline.
2. **Front matter** (`scripts/11_compile_textbook_pdf.py`): the copyright
   verso immediately after the cover now carries the edition line
   `First Edition — 2026`, explicit `Author: Pulkit Tiwari.`, `© 2026`, and the
   companion portal URL (complete-Markdown front matter in
   `scripts/35_build_complete_md.py` matched; DOCX copyright page derives
   from the PDF page, so all formats agree). Running header and folio are
   suppressed on cover and copyright pages. Margins audited symmetric on
   every content page: left inset 51.0 pt and right gap 51.0 pt (18 mm each
   side, full-bleed covers excepted).
3. **Convergence:** clean rebuild (`13 → 11 → 22 → 35`) + download sync,
   then `verify_master_release.py` **twice consecutively** — each run
   0 errors, 0 warnings, exit 0 (`RELEASE_CLEAN_RUN_1.log`,
   `RELEASE_CLEAN_RUN_2.log`, byte-identical). PDF **246 pp**,
   14,265,687 bytes; DOCX 12,788,598 bytes; build/`docs/downloads/`/bundle
   downloads byte-identical (SHA-256 verified). Page 23 and the Appendix C
   index page (p.226) re-rendered and inspected clean.
