# Production-Grade Errata Pass — 2026-12-14

Response to the faculty-style teardown. All edits via `scripts/40_production_grade_errata.py`
(101 edits, strictly idempotent; rerun = 0 edits, exit 0). Every new/changed number
SymPy-verified first (`/tmp/verify40.py`). Gates: 28 lint 0 broken refs; 33 rigor
33 PASS / 0 FAIL; 39 RC gates ALL PASS; 14, 15, 16 ALL CHECKS PASS; audit10
0 warnings / 0 failures (85,780 words). DOCX verified via LibreOffice headless
conversion (230 pp) with all new sections present in both PDFs. PNG proof p.62
inspected.

## Landmines fixed

- **CH04 §4.3 phasor product blunder:** false "products of sinusoids behave the same
  way" replaced with the correct statement (products create DC + 2ω; hence S = VI*).
  Convention lock tightened in §4.8.11 and CH00 (sine bookkeeping in Ch.0 stats;
  cosine-reference RMS phasors from Ch.4, amplitude only inside explicit waveforms).
- **CH07 §7.6.2 co-energy:** rewritten as Legendre duals with exact signs
  (T = +∂W'/∂θ|i, T = −∂W/∂θ|λ), roles misstatement removed, doubly-excited
  W'(i1,i2,θ) with cross term i1i2·dM/dθ bridge to Ch.9–11.
- **CH02 §2.2.1 Thevenin proof:** circular affine-law assumption replaced with
  superposition + external test-source derivation. §2.3.2 gains MNA/Gaussian pointer;
  unbalanced Δ–Y formulas now printed in Ex.2.10 and App.C C.1 (were phantom-referenced).
- **CH10 §10.3:** R2'/s reflection derived (divide rotor equation by s, refer by a²),
  split R2' + R2'(1−s)/s → s·Pg / (1−s)·Pg. Ex.10.15 no-load: stator Cu separated,
  Rc = 186.7414 Ω declared apparent (core + friction), Xm = 39.3346 Ω downstream.
- **CH08:** §8.4 four-line coupled-coil→T derivation (Lm = M²/L2); §8.5 regulation
  base contradiction fixed (full-load base, second-order note); §8.6 calculus
  derivation of x* = √(Pcore/Pcu,FL); Ex.8.20 Xm exact 272.1655 Ω (was "≈271 Ω").
- **CH05/CH00:** exact half-power roots derived (§5.3.2: ω1,2 = ∓α+√(α²+ω0²),
  Δω = R/L, ω1ω2 = ω0²); Ex.5.8 corrected to 92.3584/108.2739 Hz; App.B Ex.B.6 to
  281.0322/355.8352 Hz. Tank series→parallel Rp = R(1+QL²) ≈ QL²R = L/(RC) with
  Q≫1 boundary stated (§5.4). §5.6.3 gains H(s) pole language.
- **CH00 §0.5.2 + Ex.0.16:** 3×3 Cramer's rule replaced by Gaussian elimination
  with worked steps. CH01 node vs essential-node definition; KVL grounded in
  ∮E·dl = −dΦ/dt ≈ 0.

## Structural / gaps closed

- CH03: ZIR/ZSR framework box; separation-of-variables derivations §3.1.1/§3.2.1;
  Ex.3.20 radians fix (no degrees inside sin) + phasor-borrowing flag; §3.4.4 explicit
  Bu; new parallel-RLC worked example (print Ex.3.17, SymPy-verified identities).
- CH06: copper derivation (0.75× metal at fixed VL) in §6.6; new line-impedance
  Δ-load worked example (print Ex.6.14: I = 12.7075 A, P = 4844.4071 W).
- CH09: §9.2.2 shunt buildup + critical resistance; Ex.9.5 Ra 12 Ω → 1.2 Ω
  (208.3333 A start); P9.19 inverted-flux stem rewritten; P9.16/P10.15/P11.14/P1.15
  upgraded from 1-step trivia; App.C P9.18 given the real M(θ) derivation.
- CH11: salient-pole reluctance term; §11.2.4 OCC/SCC measurement of Xs (+ Ra note).
- CH10 §10.6: double-revolving-field equivalent circuit (s and 2−s branches).
- CH12: §12.7.21 modern digital instrumentation (ADC aliasing, DSO 1 MΩ∥15 pF,
  probe compensation, true-RMS, wattmeter/energy-meter torque laws); TT loop RB note.
- APP_A: Shockley equation + gm derivation (§A.1.1); divider Ex.A.5 now states
  β = 100 and computes IB = 13.9139 µA, IC = 1.3914 mA; MOSFET triode/saturation
  equations (§A.4.3).
- APP_B: L10 prony-brake torque measurement; L11 clamp peak/inrush-hold;
  B.17.3 saturation-curve cite corrected L15 → L8.
- Phantom lab cites removed: CH07 gap lab, CH11 stepper lab (line in §11.4.10)
  and wrong L11 cite; CH01 P1.14 dependent-source problem moved to CH02 as P2.20
  (new independent-source P1.14 written in its place; App.C synced).
- Duplicates rescaled (not deleted — audit10 word floor forbids body deletion):
  CH04 Ex.4.7 fresh branch (25+j60 ∥ XC 120), CH05 Ex.5.13 off-resonance 120 Hz,
  Ex.5.14 selectivity design R ≤ 19.2542 Ω. Ex.1.18 ρ unified 1.68→1.72×10⁻⁸
  (R = 0.344 Ω; audit10 spot-check constant updated to match).
- App.C: √3 symbol restored in P6.7/P6.10/P6.11/P12.17 substitution lines;
  Worked Example Index CH03 → 3.1–3.17 (17), CH06 → 6.1–6.14 (14).

## Reviewer claims investigated and not sustained (documented honestly)

- "Switched-AC Ex.3.4": actually draft Ex.3.20 (§3.2.3); fixed there.
- "App.A Figures A.2/A.3/A.4 misplaced": no App.A figures exist in drafts,
  print pipeline, or PDF — nothing to move. Real App.A gaps (Shockley, MOSFET
  I–V, Ex.A.5 β) were fixed instead.
- "Ex.A.6/A.10 duplicate": mislabelled — op-amp gain vs capacitor-filter ripple,
  different topics. "Ex.A.8 β missing": draft Ex.A.8 is op-amp gain; the real
  β omission was divider Ex.A.5, fixed.
- "§4.8.11 contradicts RMS lock": wording tightened; substance was consistent.
- "271 Ω Xm in Ex.8.9": Ex.8.9 is copper saving; the Xm value sits in Ex.8.20, fixed.
- CH07 "Ex.7.6 needs dot schematic": draft Ex.7.6 is air-gap inductance; dot
  convention now stated explicitly in new §7.6.2 text.
- CH02 supernode/supermesh placement and Ex.2.8 location: already repaired by
  script36 (§2.5.2 heading exists; Ex.2.8 sits in §2.6) — verified, no change needed.

## Deferred (stated, not hidden)

- **App.B L1–L17 schematics/parts lists:** no schematic asset pipeline exists for
  new diagrams this pass; L10 torque and L11 inrush fixes applied, full per-lab
  diagrams remain open work.
- **Book-wide significant-figure reformat:** targeted fixes only (half-power,
  √3 substitutions, trailing-zero gate). A blanket reformat would break the
  verified-answer gates (33 A14) for cosmetic gain.
- **CH12 regional supplement split:** not split (audit10 word floor ≥4500/chapter
  forbids removing the material); digital instrumentation added instead.
- **35% deep-dive cut:** rescales + prior RC-pass structure retained; wholesale
  deletion remains incompatible with the 0-warning word-floor gate.

## Deliverables (229 pages)

- PDF 13,013,014 B · SHA-256 c5c41667f3c6eab762328ed2814dcdbc7064bc006e6fc82d3aadb8a91480e7be
- DOCX 11,700,329 B · SHA-256 61eefc3bbaf0df2fd21d0e3d057c377a4b25397a2c9f7270d4120cfcbe1d642f
- MD 545,285 B · SHA-256 c9e2b89f9fe360b791484ae2a0f35a30a84792ed06fe5002b7ef48b1a01ab582
- Byte-identical copies in `08_FINAL_BOOK_BUILD/` and
  `09_GITHUB_PUBLISH_BUNDLE/docs/downloads/`; `docs/index.html` badge → 229 Pages.
- Ephemeral note: `/tmp/bee_p5_maps.json` P1.14 manifest expression patched to the
  SymPy-verified 25/11 (script31 not rerun — it would clobber App.C edits).
