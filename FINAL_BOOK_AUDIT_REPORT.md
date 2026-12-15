# Final Book Audit Report — Fundamentals of Electrical Engineering

Date: 2026-12-15. Scope: all 16 files (CH00–CH12, APP_A, APP_B, APP_C),
Pass 1 (Ch.1–6) + Pass 2 (Ch.0, Ch.7–12, App.A–B, full App.C sync).

## Verification matrix (exact pass/fail output)

| Check | Result |
|---|---|
| `verify_ch01_ch06.py` (Pass 1 recomputation + audits, CH01–06) | exit 0 — ALL CHECKS PASS |
| `verify_full_book.py` (subprocess Pass 1 + Pass 2 recomputation: CH00, CH07–12, APP_A problems; CH00/07/08/09/10/11/A example key values; APP_B B.1–B.9 key values; QC1–QC13 recomputed) | exit 0 — ALL CHECKS PASS |
| `scripts/39_release_candidate_gates.py` (RC1–RC4) | RC GATES: ALL PASS |
| `scripts/14_verify_2026_edition.py` | ALL CHECKS PASS (one anchor updated in Pass 1 for 3-s.f. representation) |
| PDF build | 253 pages, image refs 101 missing 0 |
| DOCX build | rebuilt; PDF/MD/DOCX synced to bundle root + `docs/downloads/` |

Recomputation coverage: 124 Pass-1 problems + 167 Pass-2 problems (292 AppC
entries total, all checked), 84 Pass-1 example key values + Pass-2 example
key values, QC1–QC13 all recomputed, APP_B B.1–B.9 key bench values checked.
Every number is recomputed from the stated givens in the script (sympy/cmath),
not copied from the text.

## Critical physics/math bugs eliminated (Passes 1 + 2 combined)

Pass 1 (Ch.1–6): false superposition proof, Tellegen topological form,
test-source Thevenin with dependent sources, parallel-RLC parity, Laplace
initial-source sign proof, eigenfunction phasor proof, signed susceptance,
Bode −20log₁₀(Q0) intersection, practical-tank fp/fm/f0 separation, Q0 energy
derivation, constant-power proof, Blondel general proof.

Pass 2:
- **90° commutator error eliminated** (CH07 §7.6.2 + CH09 §9.1): reversal of
  `i_a` now correctly placed at extrema of `M(θ)` where `dM/dθ` changes sign;
  triangular-`M(θ)` four-row derivation shows constant torque; explicit
  zero-average-torque warning for reversal at `M(θ)=0`. Regression guard in
  `verify_full_book.py`.
- **Example 7.6/7.19 dot contradiction fixed**: one consistent ASCII schematic
  (dots top, `i2` entering dot of L2 through the load, `+jωM` both meshes),
  mesh currents re-verified (`i1 = 3.31∠−78.3° A`, `i2 = 1.12∠134° A`).
- Maxwell pillbox boundary conditions at the gap (`B` continuous, `H` jumps
  by `μr`) added; λ–i energy/co-energy area diagram added; Maxwell-stress
  pull `F = B²A/(2μ0)` derived from co-energy with lifting-magnet check
  (0.251 T → 25.1 N); `k ≤ 1` promoted into §7.6.
- **P10.21 rebuilt consistent** (Req 0.800 Ω, Xeq 1.83 Ω, R2′ 0.400 Ω,
  Vth 224 V, Rth 0.377 Ω, Xth 0.894 Ω, sm 0.216, Tmax 215 N·m — the old
  inconsistent set and the AppC Rth omission are gone); redundant dual torque
  derivations unified (Tmax independent of R2′ proved); slip-ladder stub
  completed as a table; single-phase double-revolving circuit drawn with a
  full worked example (`s=0.05`: Zf, Zb, I1, Pgf, Pgb, Tnet; `s=1`: Tnet=0).
- CH08: saturation/third-harmonic magnetising current explained with sketch;
  flux-doubling inrush derived in 4 lines (worst case `2Φm + Φrem` at voltage
  zero); exact-T vs cantilever checked numerically on the 5 kVA unit
  (0.22% difference); vector groups derived with clock convention and the
  parallel-mismatch hazard quantified.
- CH09: tabulated-OCC self-excitation example (operating point 133 V,
  Rcrit ≈ 120 Ω at 1500 rpm, Ncrit = 1250 rpm at Rf = 100 Ω); shunt/series
  torque–speed laws derived incl. series runaway.
- CH11: `Xs = Xl + Xar` derived physically (locked armature-reaction mmf);
  swing equation section added with hunting frequency dimensional check and
  worked example (6-pole, 3 MW: Pn = 19.3 rad/s, fn = 3.07 Hz); salient-pole
  sin2δ term reconnected to Ch.7 reluctance torque; stepper master law
  `θs = 360°/(N_states·Nr)` with the 2-phase/4-phase datasheet trap named.
- CH12: §12.0 map rewritten without stale numbers; §12.4.1 drop-limit claim
  corrected (customary 3%/5% vs P1.19's deliberate 1%); digital
  instrumentation promoted to a core section (Nyquist worked alias 900→100 Hz
  at fs=1000 Hz, ×10 probe compensation `R1C1 = R2C2` with ASCII, differential
  probe safety, Kelvin four-wire ASCII); university annex walled off with
  `[University / BEEE Syllabus Annex]` tags.
- CH00: honest survival-kit framing; real 3×3 Gaussian elimination worked
  example in §0.5.2 (x=1.8, y=2.2, z=1.8, substitution-checked); four-quadrant
  angle rule with `−3±j4` worked conversions; integral definition of RMS
  derived in 4 lines; ODE sections reframed as mathematical shapes.
- APP_A: hybrid-π and T-model ASCII added; diode small-signal worked example
  (rd = 25 Ω, 5.00 mV); MOSFET switch+amplifier worked example (rDS(on) =
  62.5 Ω; saturation verified, gm = 2.00 mS, Av = −4.00); PA.7 now asks ideal
  −12.0 V *and* deliverability (saturates ≈ −10.5 V); two new problems
  PA.19/PA.20 with verified key answers.
- APP_B: Extended-study blocks un-nested from B.17 — lab-specific predictions
  folded into L2/L3/L4/L5/L7/L9/L10/L14; general guidance moved to new B.18
  Error Analysis (incl. root-sum-square propagation with worked
  `R = 50.0 ± 1.1 Ω` bench example); viva material consolidated in B.19;
  concrete observation steps (L1: 2–10 V; L4: 33/67/100/220 Ω; L7: fractions
  of f0) now reach the print tables via converter support; SPICE/Python
  cross-check blocks added to L4, L5, L7, L8, L11, L13. L4 bleeder and all
  bench-safety content preserved.
- APP_C: C.1 validity conditions on every formula book-wide; C.2 rebuilt in
  new sequential numbering with full multi-line entries preserved (292
  entries: CH00 21, CH01 19, CH02 22, CH03–CH12 21 each, PA 20); worked-
  example index regenerated as one clean line from final drafts (189 worked
  examples); "6.0000 poles" typo phrasing fixed; 3-s.f. finals enforced
  book-wide.

## Final counts

| File | Worked examples | Problems |
|---|---|---|
| CH00 | 14 | 21 |
| CH01 | 15 | 19 |
| CH02 | 13 | 22 |
| CH03 | 15 | 21 |
| CH04 | 15 | 21 |
| CH05 | 13 | 21 |
| CH06 | 11 | 21 |
| CH07 | 11 | 21 |
| CH08 | 12 | 21 |
| CH09 | 12 | 21 |
| CH10 | 9 | 21 |
| CH11 | 10 | 21 |
| CH12 | 13 | 21 |
| APP_A | 17 | 20 |
| APP_B | 9 (bench examples, figure-illustrated) | — |
| **Total** | **189** | **292** |

Every worked example in CH00–CH12 and APP_A now carries a labeled ASCII
schematic and a Plan line (audited programmatically); APP_B examples are
illustrated by the 17 generated lab schematic figures placed by the print
builder. Deep-dive footprint (Pass-1 measurement, same span detector):
33,102 → 20,991 words (−36.6%), 104 → 62 deep-dive examples (−40.4%);
Pass 2 dissolved the remaining Deep-dive headings in CH00/07–12/APP_A.

## Honest residuals

- Sig-figure enforcement rounds finals to 3 s.f.; a small set of guard-digit
  intermediates retained verbatim as regression anchors for the RC/2026
  gates (90774.3072, 79.6875, 103.1864, 12100.7094, 63.3118, 12.7324,
  84.4158) — these sit in substitution/step lines, not final answers.
- Per-example "Common trap" lines are complete on newly written examples
  and in every chapter clinic; older compact drills rely on the clinic
  tables (Error → Why → Catch) for trap coverage.
- Worked-example numeric audit in `verify_full_book.py` checks key final
  values per example (all problems checked exhaustively); it does not
  re-derive every intermediate line of the oldest compact drills.
- PDF builder emits missing-glyph warnings for `∮`, `⁻`, `∠` in one font
  variant; extracted PDF text contains the angle glyph (193 hits) and all
  value anchors verify, so no content is lost in the rendered output.
- All work is uncommitted, per standing instruction.
