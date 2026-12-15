# Audit Report — Chapters 1–6 Master Rewrite + Appendix C Sync

Date: 2026-12-15. Scope: CH01–CH06 drafts and the Ch.1–6 portions of
APP_C only. Chapters 7–12 and Appendices A–B were not rewritten (cross-references
into Ch.1–6 were remapped by the renumbering pass).

## Verification evidence (all run this session)

- `python3 verify_ch01_ch06.py` → exit 0, "ALL CHECKS PASS"
  (124 problem answers + 84 worked-example key values recomputed independently
  with sympy/cmath from the stated givens; numbering, cross-reference,
  significant-figure and convention audits clean).
- `scripts/39_release_candidate_gates.py` → RC GATES: ALL PASS.
- `scripts/14_verify_2026_edition.py` → ALL CHECKS PASS (one anchor updated:
  `100e^-2=13.5335` → `100(1-e^-2)=86.47`, because the book now rounds finals
  to 3 s.f. per this brief; the recomputation class is unchanged).
- PDF rebuilt: 231 pages, image refs 101 missing 0. DOCX rebuilt. PDF/MD/DOCX
  synced to bundle root and `docs/downloads/`.
- Deep-dive footprint (measured earlier this session, same detector HEAD vs
  final at that point): 33,102 → 20,991 words (−36.6%), 104 → 62 deep-dive
  examples (−40.4%). This pass dissolved the remaining `Deep dives` headings
  in Ch.1–6 entirely (content promoted into the numbered flow).

## Bugs fixed per chapter

### CH01
- Element definitions (resistor, ideal V/I sources, open, short, dependent)
  with `v-i` pictures moved before Worked Example 1.1 (was using Ohm's law
  before defining it; stale "(next section)" removed).
- KVL/inductor-flux paradox paragraph added to 1.4.2.
- Nonlinear load-line block promoted from Deep dives into §1.2 flow; static
  (chord) vs dynamic (incremental) resistance defined at the operating point.
- Full two-essential-node worked example added (Gaussian elimination,
  power-balance audit).
- P1.21: 3% lighting / 5% power drop guidelines stated alongside the 1% spec.
- Trivial drills P1.8/P1.9 cut; problem set re-tiered (19 problems).

### CH02
- False superposition proof replaced with the `Ax = b` proof (independent
  sources affine in `b`; dependent sources inside `A` forever).
- Tellegen restated topologically (any KVL set × any KCL set, even t1≠t2);
  power conservation shown as corollary; 3-line audit illustration.
- Dead §2.10.1 reference deleted; dependent-source Thevenin block promoted
  into §2.6 with two explicit test-source examples (independent source
  present, cross-checked by nodal; no independent source, `0/0`, negative
  `Rth = −10 Ω` with physical explanation).
- Two-port section rebuilt in main flow: Z/Y/h/ABCD table with existence
  conditions (series element has no Z; shunt element has no Y), full
  terminated T-network example computing Z and Y, reciprocity in both sets,
  loaded `Zin` and gain (script-verified knot: `Z21/Z11 = 0.6`).

### CH03
- Physical-picture opening (tank/flywheel analogies with stated limits)
  before the continuity laws.
- Parallel RLC given full parity: KCL integro-differential equation,
  differentiation to `v'' + (1/RC)v' + (1/LC)v = 0`, `α = 1/(2RC)`,
  `R_crit = ½√(L/C)`, damping-flip intuition, plus a complete source-free
  parallel-RLC worked example verified by KCL substitution (residuals < 1e-16).
- Two-state RC ladder completed: eigenvectors, modal step responses for
  10 V step, t=0+/t→∞ checks, slow common vs fast differential modes.
- §3.6.6 Laplace rewritten self-contained: transform definition,
  integration-by-parts derivative rule in 3 lines, opposite-polarity proof
  for L and C initial sources, full s-domain re-solution of the part-charged
  RC example matching the time-domain answer identically.
- ASCII schematics with passive reference arrows added to the ring-down
  examples (former 3.7–3.10).

### CH04
- Sine→phasor lock made explicit at first appearance in §4.1
  (`sin(ωt) = cos(ωt − 90°)` → `(Em/√2)∠−90°`); zero `sin(ωt)` phasor
  solutions after §4.3 (audited; one parenthetical removed).
- LTI eigenfunction proof added in §4.3 (`d/dt → jω` because `e^(jωt)` is an
  eigenfunction of differentiation), stability requirement stated
  (homogeneous part must decay), `Z_R/Z_L/Z_C` derived from element laws.
- Signed susceptance convention in §4.6 (`Y = G + jB`, `B_L = −1/(ωL) < 0`)
  replacing `Y = G + j(B_C − B_L)`.
- Switched-AC transient (peak asymmetric current) and multi-frequency
  superposition promoted from Deep dives into main §4.8; AC dependent-source
  Thevenin travels with them. P4.21 locked to cosine-reference in both the
  chapter stem and APP_C (6.88 A at 8.61 ms, grid-verified).

### CH05
- `Q0` derived from stored/dissipated energy in §5.3.2 (series and parallel
  dual proofs); remaining bare-`Q` quality-factor tokens swept to `Q0`
  (11 sites) with reactive-power `Q` untouched.
- Practical parallel tank promoted into §5.4 with the three-frequency table
  (`f0`, unity-pf `fp` with exact `Z = L/(RC)`, max-|Z| `fm`) and merge
  condition `Q0 ≥ 10`.
- §5.5 rebuilt as a full Bode section: transfer-function definition,
  asymptotic method, RC low/high-pass (±6.02 dB/octave, −3.01 dB corners),
  RLC band-pass asymptote intersection at `−20log₁₀(Q0)` dB, RLC low-pass
  peaking condition `ζ < 1/√2` with peak formula, one worked reading
  example. Old §5.6.3 (with its Q0=5 vs 6.2832 cross-reference bug) deleted.
- Two Bode problems added (RC reading; RLC peaking); trivial P5.2/P5.9 cut
  (21 problems).

### CH06
- Constant instantaneous power proved explicitly in §6.3 (three pulsating
  terms cancel via `cos(α−120°)+cos(α+120°) = −cos α`).
- Blondel's theorem proved generally in §6.4 (any 3-wire load), with the
  validity contrast: `W1+W2 = P` unconditional vs `tanφ` formula
  balanced-sinusoidal only.
- Per-unit (§6.7) and Fortescue (§6.8) promoted into main flow; two new
  problems added (per-unit fault level; symmetrical-component decomposition,
  answers verified in APP_C). Trivial P6.4/P6.10 cut (21 problems).
  Deep-dive numbering gap (started at 6.7.2) eliminated by dissolution.

### APP_C (Ch.1–6 sync)
- Every C.1 formula in Ch.1–6 now carries its validity condition.
- C.2 entries renumbered to the new sequential problem numbering; formulas/
  substitution follow-lines restored where an intermediate truncation had
  dropped them (79 entries); P4.21 in locked cosine form.
- Final answers rounded to 3 s.f. (intermediates keep guard digits);
  worked-example index for Ch.1–6 regenerated sequentially; the
  "`6 poles` is an error" typo corrected to "`6.0000 poles`".

## Structural changes (all Ch.1–6)

- `Deep dives` parents dissolved; essential content promoted (load lines,
  test-source Thevenin, practical tank, Bode, switched-AC, multi-frequency,
  per-unit, Fortescue, Laplace mini-section).
- Closing sequence per chapter is now: `X.N−2` Common Errors Clinic,
  `X.N−1` Chapter Summary, `X.N` End-of-Chapter Problems.
- All `##`/`###`/Worked Example/`PX.Y` numbering strictly sequential
  (audited programmatically); all cross-references remapped globally,
  including from Ch.7–12/AppA/AppB and inside APP_C.
- Problem sets rebuilt as 3 tiers (A: first 6, B: middle, C: last 6–7):
  CH01 19, CH02 22, CH03 21, CH04 21, CH05 21, CH06 21 problems.
- Every worked example in Ch.1–6 now carries a labeled ASCII schematic
  (polarities, reference arrows, ground) and a Plan line before the
  mathematics; Engineering-check lines retained/added; trap callouts in
  the new examples and the clinic tables.
- PDF builder caption-keep fix (`scripts/11`): figure heights measured via
  PIL (previous fpdf probe silently failed, orphaning Figure 2.1's caption)
  and captions wrapped with multi-cell.

## Honest residuals

- 4-layer pattern: schematics + Plan lines now appear in every Ch.1–6
  example; per-example "Common trap" lines exist on the newly written
  examples and throughout the clinics, but older compact drills rely on
  the clinic tables for trap coverage rather than an individual trap line.
- APP_C follow-lines restored from HEAD wording where the intermediate
  truncation had dropped them; first-line answers remain the recomputed
  current values (verify script checks all of them numerically).
- Work is uncommitted, per standing instruction.
