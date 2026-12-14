# Phase Record — Final Pipeline Newline Fix, Content Bugs & Deep-Dive Polish (2026)

Book: *Fundamentals of Electrical Engineering* (Interactive QR Edition • First Edition), Pulkit Tiwari.
Final build: **226 pages** (unchanged; portal badge "(226 Pages)" already correct).

## Deliverables (byte-identical in build dir + bundle downloads)

| File | Bytes | SHA-256 |
|---|---|---|
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.pdf` | 12,976,506 | `6d1f9e677a5ce2e4251e9632c3782a5549a773c3d06b78c720709756c626c64a` |
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.docx` | 11,689,585 | `387cfdb7032ed3d562d0d2fef6edd5960811a6499f9206525bc1b3b2aba907ae` |
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.md` | 528,218 | `bb13a15cda2f3e353a111e30d694259e514f2a5a4d838de610e04af6d47a1145` |

Copies in `09_GITHUB_PUBLISH_BUNDLE/docs/downloads/` verified byte-identical by SHA-256. Old book files and print chapters replaced in place. Binaries remain untracked in git per repo precedent; sources, pipeline scripts, and print chapters are committed.

## Phase 1 — Fence newline flattening: root cause and fix

Diagnosis (verified against draft vs print fences): **two** joins flattened fenced blocks.
1. `scripts/13_clean_manuscript_for_print.py` `split_long_paragraphs` treated fence-content lines as prose and space-joined them into one line. Blocks survived only when a line accidentally started with a special char (`|Z|` line in §4.5, `-2 i1...` line in Ex1.8 Step 2).
2. `scripts/11_compile_textbook_pdf.py` buffered fence lines like prose and flushed them space-joined (also intercepting `|Z|` as a table).

Fixes: script13 is now fence-aware (delimiter + content lines pass through verbatim); script11 tracks `in_fence` and flushes each fence line separately. DOCX builder (22) and MD builder (35_build_complete_md) already preserved lines and needed no change. Result: 36 multi-line fences in print/exported MD (was ~2), PDF equation bars 126 → 184, DOCX Solve lines are separate paragraphs, PDF text shows each equation on its own line. New `scripts/33` **Gate C5** fails if any fence in print chapters or the exported MD flattens two equations onto one line (explicit patterns `W W1 =`, `V_line = .* I_line =`, `a = M cos θ b =`, `resistor Z = .* inductor`, plus a wide-gap two-equation-chunk rule; chain equalities with `=`-only chunks are exempt). Two annotation fence lines (CH03 `q/C = 0 (q = ...`, CH10 `n_s = 120f/P rpm, with P = ...`) were split in the drafts so C5 passes with no false positives.

## Phase 2 — Content bugs

- CH12 §12.4.4: stale "4.5 V on dry assumptions" sentence replaced with wet-skin `Ibody = Vtouch/Rbody` + rapid 30 mA RCD statement, consistent with §12.4.3/Ex12.7 (191.35 V dry touch at RE=10 Ω).
- CH10 Ex10.1: Step 3 now solves 8 poles (`n_s = 120×50/8 = 750 rpm`); Problem asks 4/6/8 and all three are solved.
- CH02 structure: new `### 2.5.2 Supernode and supermesh analysis` heading before Ex2.6 (supernode); Ex2.8 test-source block moved (same ordinal position 8, print number unchanged) to directly under §2.6 Dependent sources; §2.10.1 pointer updated to "Section 2.6".

## Phase 3 — Stale references and polish (via `scripts/36_final_polish_pass.py`, 80 edits, rerun = 0)

- P0.1 raw LaTeX → `` `40∠-70°` ``; CH03 `Section 3.6.9` → `3.6.8` (×2); CH04 `Example 5.6` → `Worked Example 5.3` (×4: §4.8.11, §4.8.15 ×2, Ex4.13), `(Section 4.6)` → `(Section 4.8.11)`, `(Section 4.4)` → `(Section 4.8.8)` (post-renumber numbers), `(Section 11.6)` → `(Section 11.4.8)`, orphan "Same answer, reciprocal route." → "Direct impedance-parallel arithmetic gives the same 3.4500 A."
- CH05: Ex5.7 derived-in ref → §5.1.1; AppB lab IDs verified against Appendix B (L7 = Series resonance): §5.6.8 `L8`→`L7` (Ex5.10 and §5.6.15 already L7); tank/series pointers: §5.5→§5.3 (Ex5.9 branch values, Ex5.10 check, Ex5.11 step 3), selectivity `Example 5.8`→`Worked Example 5.9` draft-label (prints as Worked Example 5.8), §5.6.21(→20) refs → Worked Ex5.8/§5.3/Worked Ex5.9 (draft labels 5.9/5.11); consistency extras in the same class: §5.6.18(→17) hazards ref → §5.6.14, §5.6.22(→21) filter-survey ref → §5.6.13.
- CH06: Ex6.12 step4 → §6.4; §6.7.20 → §6.3; §6.7.24 → §6.7.17.
- CH07: Ex7.1 check clause removed; §7.7.13/§7.7.16 `Section 7.6` → `Section 7.3`; §7.7.19/§7.7.21 `Section 7.9` → `Sections 7.2 and 7.7.18`; Ex7.13 → `Sections 7.4 and 7.7.13`.
- CH08: §8.8.9 efficiency-curve basis → `Worked Examples 8.9–8.10` (draft labels 8.20-8.8); §8.8.19 `Section 8.7` → `Sections 8.8.7 and 8.8.17` (×2). §8.8.1's separate 80 W/120 W unit refs (Examples 8.3-8.6 tests) left unchanged — different unit, not listed.
- CH09: Ex9.6 → `Sections 9.3 and 9.7.16`; §9.7.16 prose `154.9484` → `154.9473 rad/s` (matches Ia=60 A table row); §9.7.17 → §9.7.3; §9.7.21 → §9.7.11; Ex9.10 AppB `L6` → `L10` (L10 = DC shunt motor characteristics; L6 is the AC series lab).
- CH10: §10.8.13/§10.8.25 (+ §10.8.17, same stale anchor class) `Section 10.5 extended study` → `Worked Example 10.6, Section 10.8.7` (draft label 10.5 prints as 10.6); §10.8.23 `Section 10.9` → `Section 10.8.9`.
- CH11 deep-dive pointers fixed: §11.4.18→11.4.8, §11.4.19→11.4.7, §11.4.20→11.4.15, §11.4.24→11.4.5, §11.4.28→11.4.23, §11.4.30→11.4.17, §11.4.31→11.4.8, §11.4.32→11.4.13.
- **Gap closing (optional, applied):** CH00 0.11.4-9→0.11.3-7 (Extended drills →0.11.8), CH02 2.10.9→2.10.7 (Extended →2.10.8+), CH04 4.8.4-6→4.8.3-5 (Extended →4.8.6+), CH05 5.6.10-13→5.6.9-12 (Extended →5.6.13+). Verified beforehand: no draft prose/background reference points into any renumbered range, so no ref updates beyond the ones written in this pass (which use final numbers). Print headings now continuous in all four chapters; script28 lint clean.
- **Difficulty tags aligned** to enclosing Section letters (no label renumbering; all ten have Appendix C worked blocks in script18): P0.11/P0.12 →[B], P2.16/P2.17 →[C], P3.15/P3.17 →[C], P4.17 →[C], P7.3 →[A], P8.16 →[C], P11.2 →[A].
- **P11.7 realistic sizing:** 500 kW → 15 kW at `Vph = 230∠0° V`, 0.8 pf lagging, `Xs = 2 Ω/phase`. SymPy-verified: `I = 15000/(3×230×0.8) = 27.1739 A` at −36.8699°, `Ef = 262.6087 + j43.4783 V`, `|Ef| = 266.1836∠9.4008° V/phase` (old: 905.8 A / 1958.2578∠47.7386°). Updated CH11 problem, Appendix C answer/formula/substitution, script18 SOL (subst+expr), script31 answer registry, and the /tmp rigor manifest (Gate A14 passes).

## Gates (all exit 0, final run, 0 errors / 0 warnings)

- `scripts/36_final_polish_pass.py` rerun: **0 edits** (idempotent; 80 edits applied across the two runs incl. C5/A14 follow-ups).
- `scripts/28_lint_xrefs.py`: `files=16 problems=0 broken_refs=0`.
- `scripts/33_rigor_gates.py`: Gates A/B/C ALL PASS (incl. new C5, A14 manifest 106 entries with P11.7 recomputed).
- `scripts/14_verify_2026_edition.py`: ALL CHECKS PASS (226 pages, 184 equation bars, 0 empty bars, bundle hash parity).
- `scripts/15_verify_qr_figures.py`: ALL CHECKS PASS (39/39 captions same-page).
- `scripts/16_verify_pedagogy_layout.py`: ALL CHECKS PASS (chains 14+15+10; 225 worked blocks).
- `scripts/10_audit_expanded_book.py`: WARNINGS (0), FAILURES (0), originality overlaps=0, total words=82,219.
- PNG proofs inspected (150 dpi): p9 (§0.3.2 separate lines), p59 (§4.3 five equation bars), p91 (Ex6.9 Solve W2/W1 bars), p136 (Ex10.1 4/6/8 poles), p37 (§2.5.2 + Ex2.6), p162 (P11.7 15 kW), p223 (AppC P11.7 266.1836∠9.4008°).
