# Phase Record — Rigor Overhaul Phases 1–6 (2026)

Book: *Fundamentals of Electrical Engineering* (Interactive QR Edition • First Edition), Pulkit Tiwari.
Final build: **226 pages**. The cover `SYMPY VERIFIED` badge is retained only now that every gate below exits 0.

## Deliverables (byte-identical in build dir + bundle downloads + project portal)

| File | Bytes | SHA-256 |
|---|---|---|
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.pdf` | 12,974,750 | `23ddea3610ba26e7ec46aea01a3cfdaf03a36950dcb479abd1f45c5ae849ea77` |
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.docx` | 11,694,572 | `3225db6e58a33e023df365e016749127ee8e93d8e0bcca2990b732d3d3880cb0` |
| `08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.md` | 526,933 | `dd0fdc4b961b19b3e166a70070b3052a3ce88c3990ad67b34506799a0574e0e7` |

Bundle copies live in `09_GITHUB_PUBLISH_BUNDLE/docs/downloads/` with identical hashes; bundle also carries `06_BOOK_ASSETS/figures|qrcodes/*.png` so the unified `.md` relative image paths (`../06_BOOK_ASSETS/...`) resolve from `docs/downloads/`. Portal badges updated to "(226 Pages)" with DOCX/MD download buttons.

## Gates (all exit 0, final run)

- Gate A/B/C — `scripts/33_rigor_gates.py`: SymPy symbolic re-derivations (p(t) extrema, conjugate match, VL=√3∠30°, P(δ)/Q(δ) from S=3VI*, sm stationarity, wattmeter identities, DC max-power) + [M,L,T,I] dimensional checks + 104-entry manifest expr audit vs Appendix C answers (tol 1e-3). Xref linter zero broken; sequential P-numbering; zero verbatim duplicates (numbers-kept containment ≥0.85). Hygiene zero-list (cram phrases, HTML-in-backticks, `</sub≥`, `0.003e-3`, bare `cos t`).
- Gate D — `07` originality CLEAN (0 overlaps); `10` audit 0 failures/0 warnings; `14` 2026-edition gate PASS; `15` QR/figure gate PASS (39/39 captions same-page, 28 QRs decode); `16` pedagogy gate PASS (179/179 B/C worked solutions in AppC via script18 oracle).
- Gate E — full rebuild PDF (script11) + DOCX (script22, zero markup leaks) + unified MD (script35, 84 image refs resolve, 0 missing); hash parity verified above; PNG proofs inspected: cover, p3, Notation p5, Figs 5.4/8.3/9.3/10.3/11.4, Ex 6.9/8.4/9.14, AppC p224.

## What changed (Phases 1–6)

- **Errata (scripts 23/24/25):** Ch0 mass row + Ex0.9; carbon reclassification; Ex1.7 rewrite; §2.10.1 false Rth claim replaced (test-source method); Ex2.8 fix; §3.6.9 roots (−5.0013/−19994.9987 for R=2000 Ω); Ex5.7 extrema +320.0/−80.0 W; Ex5.11 tank fallacy removed (fp=98.73 Hz, circulating 159.2 mA); §5.6.3 ±6.02 dB/octave; two-wattmeter √3 derivation rewritten to Fig 6.2 wiring (W1 on R line cos(30°+φ)); Ex8.4 Z%=5.00/R%=2.40/X%=4.3863 (missing Irated restored), Ex8.5 regulation 4.5518%; Ex9.14 constant-kΦ rebuild (kΦ=1.4069, T linear); Ch11 VR/hybrid stepper split, δ sign convention, Ex11.11 rewrite, kw; Ch12 parallel-body earthing model (series model deleted), realistic 50 Ω/1 mA meter (Rsh≈5.0005 mΩ), CT burden ≤0.40 Ω, Wheatstone §12.3.3; AppA integrator direction, CE Rin incl. divider, diode-drop reconciliation; AppB L7 half-power, L4 safe procedures, DSO + earth-clip warnings, observation tables; AppC markup/answer fixes (P7.3, P3.11, cos θ) + Ch11 handbook.
- **Figures (script08, 40 figs, 39 placed):** repaired Fig0.3/1.1/1.2/2.1/2.2; added fig30 running circuit, fig31 Bode, fig32/33 transformer, fig34/35 DC machines, fig36/37 induction, fig38/39/40 synchronous. All visually inspected; fig31/fig35 annotation pills added in final polish.
- **Derivations (script26, 35 inserts):** lumped abstraction, superposition/Thévenin proofs, supernode/supermesh/test-source, matrix Gv=i, L/C rules, characteristic equation + all damping regimes, phasor eigenfunctions, p(t)/S derivations, VL derivation, Millman, coupled-inductor equations + co-energy (moved to §7.6.2), T-equivalent derivation, travelling MMF wave, Steinmetz T(s)/sm, P(δ)/Q(δ), PMMC/MI torque, diode load-line, MOSFET/CMOS.
- **Structure (scripts 27–30):** deep-dive prune with 4,650-word floor guard (named duplicate families deleted first; Ch11 seven sinδ ladders → one consolidated table; AppC QC 97→13 keepers + generated worked-example index; both Formula-families-index sections deleted). Exam-cram stripped; "Exam Derivation" → "Core Derivation" (4 blocks + legend). Xref linter (script28) at zero broken on print chapters.
  - Deviation note: audit10's 4,500-word floor (a WARNING) vs Gate D's zero-warning requirement are jointly incompatible with a literal 60% deep-dive cut (deep dives were 30–78% of chapter words). Resolution applied: floor guard during prune; Phase-5 problem growth (+7/chapter) restored every chapter above 4,650 words (final print range 4,756–9,546). Block reduction ≈25% overall (348→~262), documented here rather than weakening gates.
- **Problems (scripts 31/34/32):** 265 problems (19/chapter ×13 + 18 AppA), strictly sequential P<ch>.1..N; 32 verbatim duplicates replaced (incl. P11.2/P11.3/P11.5, P12.1/P12.2/P12.4/P12.7/P12.11, PA.1/PA.7/PA.9/PA.10) + CH01 archetype clones P1.6/P1.7/P1.11/P1.12 replaced in script34 (loaded divider, 3-branch parallel, opposing loop, two-node nodal); Appendix C regenerated via script18 SOL (209 entries; 179/179 B/C worked, AppA B/C blocks inserted; script18's expr-vs-answer oracle passes with zero mismatches). Portal quiz ch11 stepper wording corrected in both portal copies.
  - Gate-caught self-corrections (honest log): authored x* regulation value was wrong (0.6325) → problem replaced with efficiency-maximum problem (x*=0.5000, ηmax=93.9849%); PMMC sensitivity arithmetic (20000→1000.0000 Ω/V for 1 mA); AppA Rin answer 7068.2→7080.2340 Ω (exact parallel recompute); stale kept answers P11.16 (0.72°), P11.17 (500 steps/rev), P12.14/P12.16 (parallel-body values) corrected.

## Known limitations

- Script26/31 append-style inserts are guarded by text presence; editing inserted block text (e.g. trailing-zero formatting) without updating guards would duplicate on rerun — do not rerun script26.
- ISBN remains the honest placeholder `978-93-XXXXX-XX-X [Pending Registration]`; publisher must assign real ISBN/DPIIT registration before formal release.
- Bundle `docs/downloads/*.md` images resolve via the synced bundle `06_BOOK_ASSETS/` tree added in this phase.
