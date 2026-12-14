# Full Line-by-Line Review — 2026-12-14

Complete review of all 16 manuscript files: four parallel readers read every
file to EOF (CH00–CH03, CH04–CH07, CH08–CH11, CH12+Appendices), recomputing
worked examples and problem stems against Appendix C; central sweeps for
garbled text, notation collisions, duplicate sentences, and false precision;
PDF text-layer scan of all pages. ~85 findings reported; every one verified
centrally (grep/heading check/SymPy) before fixing. Fixes applied via
`scripts/43_full_review_fixes.py` (94 edits, strictly idempotent).

## Confirmed error classes fixed

- **Physics/arithmetic:** CH02 efficiency direction (large loads); CH04
  square-wave meter reads 11.07% high (was "10.7 low"); CH06 floating-neutral
  intermediates (13.4167 − j3.3198); CH06 branch-voltage √3 factor wording;
  CH11 torque-margin range and I²R heating (+23%); CH12 touch voltage rises
  with RE; App.C P8.16 leading regulation −0.7118% (was −0.6107), P8.18
  φ* = 61.3144° (was 61.3265°); CH00 e-folding sign e^(−t/T); CH00 "seven
  signatures" count; CH01 Ex.1.11 stem now states the 100 V supply;
  App.B L4 predictions corrected to the L4 bench values (Vth 8.0 V,
  Rth 0.6667 Ω, IN 12.0 A) with the correct Norton example cite.
- **Convention self-contradictions (v3 leftovers):** CH00 Ex.0.9 now uses the
  locked RMS phasor 35.3553∠−60° end-to-end; CH06 Ex.6.15 duplicated audit
  sentence replaced with a distinct check; CH09 §9.2.2 field line Eg (was Ef);
  CH11 Ex.11.9 E → Ef; CH07 reluctance symbols unified on ℛ/℘ (was R_m/P_m
  in fence, one step, summary).
- **Wrong-topic/nonexistent cross-references (13):** CH02 test-source cite →
  §2.2.2; CH04 per-frequency → §5.5.1; CH05 detuning → §5.6.14, reactances →
  §4.8.10; CH06 starting dip → §10.8.2; CH07 leakage → §7.7.6, fringing →
  §7.7.19, welding → §9.7.8; CH09 compounding → §9.7.8; CH10 locked-rotor →
  §10.8.12; CH12 deflection → §12.1.1, fault-loop ref → Ex.12.6; App.A supply
  cite → App.B L13; App.C prediction pointer. Dangling figure refs deleted
  (Fig. 5.4, Fig. 6.2 ×2, Fig. 12.2 — no such figures exist).
- **Duplicate draft worked-example labels (corrupted print ref mapping):**
  second occurrences relabelled uniquely in CH02 (2.9→2.20), CH04 (4.4→4.20,
  4.5→4.21, 4.7→4.22, 4.8→4.23, stray 3.20→4.19), CH06 (6.17→6.18),
  CH08 (8.21→8.22), CH12 (12.5→12.28), App.A (A.6→A.24); CH00 gap filled
  (0.19→0.18). Post-fix inventory: zero duplicate labels in all 16 files.
  (Out-of-order unique labels deliberately retained: print renumbers by file
  order and the index maps by count — verified by gates C7b/RC2h.)
- **Duplicated content:** CH05 §5.6.10 second paragraph merged; CH10 §10.8.17
  ladder sentences deduplicated; App.A §A.5.8 drift sentence deduplicated;
  App.B duplicated generic Observations lines merged in 8 labs (L2/L3/L6/L8/
  L13/L15/L16/L17); App.B invented B.17.x section cites replaced with the real
  extended-study/example pointers (incl. the B.17.15 bench-set note from the
  cleanup pass, now citing Worked Example B.5); App.B L8 OC-test side corrected
  (HV open, LV energised, HV barricaded); B.18 "twenty questions" → ten.
- **CH09 garbles:** Fleming attribution removed (rules stated in §9.1 itself);
  "synchronous-consistent speed" → Eb·Ia/ω; flux-control shunt-only claim
  corrected (series diverter/tap windings); Ex.9.14 "shaft torque" →
  "developed torque"; brush-drop double-count removed; DC "s extremes" →
  ω = 0 / Eb ≈ V extremes. CH01 deferred topicals corrected (Faraday Ch.7–8,
  Fleming Ch.9; filament pointer → §1.2.3); CH03 source-free case count and
  CH12 damping cite corrected; CH02 Maxwell/Hay Ch.12 cite and P2.20 tag fixed;
  CH08 Dyn assignment corrected; App.A invented −15 V clipping case replaced
  with the real PA.7 −12.0 V case; App.C checklist garble repaired.

## Cleared on recomputation (suspected, verified correct, unchanged)

All P0–P7 problem stems vs App.C (readers recomputed independently);
CH06 P6.14 46∠−60°; CH07 P7.19 reluctance sum; CH04 Ex.4.18 power balance;
CH07 Ex.7.19 mesh solution; Ex.3.21 parallel-RLC identities.

## Verification

- Gates: 28 lint 0 broken; 33 rigor 33 PASS; 39 RC ALL PASS; 14/15/16 ALL
  CHECKS PASS; audit10 0/0 (86,783 words); script43 idempotent (rerun 0).
- PDF text-layer scan (231 pp): no garbled/TODO pages; all fixed strings
  present; proof p.12 (Ex.0.9) visually inspected.
- DOCX via LibreOffice headless (233 pp render): fixed strings present.
- Deliverables: PDF 13,026,032 B (d244140d…f44f3), DOCX 11,702,469 B
  (88e3bcac…ebd6), MD 551,688 B (c0a11fa5…e49a); byte-identical build↔bundle;
  badge 231 Pages.

## Verification pass 1 (fresh rotated readers) — 27 findings, all fixed

Pass 1 was NOT clean (counter reset per the two-consecutive-clean rule).
Findings verified centrally and fixed via `scripts/44_pass1_fixes.py`
(33 edits + 2 trailing-zero display trims, idempotent): CH00 P0.19 E12→E24
(no exact E12 pair for 2 ms); CH04 Ex.4.4/4.6 missing asked quantities added
(Q = −1661.9 var; pf = 0.4472 lagging); CH05 Ex.5.4/5.9 drive levels stated in
stems, branch current 1 A added, Ex.5.11 branch cite corrected; CH01 wiring
computation claim softened to the stated rule; CH09 Ex.9.11 Point B added to
stem, E_g→Eg unified in CH09; CH06 polar conversions corrected
(15.786∠6.5869°, 13.0577∠−136.1021°, 9.5817∠130.8934°); CH10 Xm overstated
(not understated); CH07 ℛ_gap/ℛ1/ℛ2 remnants unified, saturation ratio 9.4×,
welding cite deleted; CH11 overexcited = leading vars, bare E → Ef ×2;
CH12 duplicated wet-body sentence deleted; App.A Ex.A.5 RC stated in stem;
App.B meter/generator/wattmeter ranges corrected to the recomputed branch
currents (L2 0–1 A; L4 decade/ammeter for the 0.6667 Ω half-voltage point;
L6 variac ≤30 V; L7 generator from 20 Hz; L9 wattmeters 0–20 A), L4 form cite
→ Ex.2.2 and Norton cite → Ex.2.3, semilog cites → §3.6.12; App.C P8.12
Xm = 234.7428 Ω and P8.16 substitution −0.7118% corrected.
Rebuild: 231 pp, PDF 13,027,462 B (6fca50c7…c3bf9a7); gates 28/33/39/14/15/16/
audit10 all pass (86,897 words). Pass 1 re-runs from zero after this commit.

## Verification pass 1 attempt 2 — 24 findings, all fixed (counter still 0)

Fresh rotated 4-reader workflow; findings verified centrally before fixing
(two CH05 findings overturned on inspection: Ex.5.4 step 7 and Ex.5.11 step 5
already state the values). Fixed via `scripts/45_pass1_retry_fixes.py`
(idempotent, rerun 0 edits): CH01 wiring claim → stated rule; CH02 false
Appendix A citation → §2.10.3; CH03 series-aiding `Leq = L1+L2+2M` (coupled),
bench rows relabelled illustrative; CH04 alternator chapter 9→11, Ex.4.18 polar
`27.4413∠17.354°`, phasor-generation cite → §0.4.1; CH05 Ex.5.5 Rd step 3 added,
Ex.5.6 stem frequencies stated; CH07 Ex.7.1 H step added (`H = 1000 A/m`);
CH08 Ex.8.4/Ex.8.20 readings moved into stems; CH09 coupled-chain constant
7.1078 / coef 1.40974, Ex.9.6 losses and Ex.9.8 Ra/brush drop and Ex.9.11 Point B
into stems; CH11 Ex.11.6 single-phase equivalent stated; CH12 Ex.12.12
revolutions and Ex.12.15 UF/MF into stems, "two minutes" → ninety seconds
(§12.7.19 heading + Ex.12.26); App.A Ex.A.17 divider/source into stem; App.B L2
reversed-branch currents (0.68 in / 0.28 reversed / 0.40 out), L17 unjoined-pair
wording, semilog cites → §3.6.12; App.C Eph→Ef handbook line.
Rebuild: 231 pp (badge already 231), PDF 13,029,425 B (daff164a…c9),
DOCX 11,702,972 B (ead2667c…af7), MD 553,187 B (9bf343a8…375);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(87,066 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 3 runs from zero after this commit.

## Verification pass 1 attempt 3 — 35 findings, 30 confirmed and fixed (counter still 0)

Fresh strided-rotation 4-reader workflow; every finding verified centrally
(python3 recomputation + source reads) before fixing via
`scripts/46_pass1_attempt3_fixes.py` (idempotent, rerun 0 edits): CH00 Ex.0.4/
Ex.0.11 stem inputs added; CH01 Ex.1.18 stem gains 16 A/230 V; CH02 Voc/Isc
criterion restated as Isc ≠ 0; CH03 Ex.3.5 stem C = 10 µF, Ex.3.12 percents
labelled; CH04 §4.8.19 switching statement corrected (transient zero at
ωt_switch = φ), Ex.4.20 325 V parenthetical corrected to 325.27 V/230 V,
§4.8.11 Chapter 0 phasor output corrected (already RMS); CH05 §5.1.1 derivation
converted to the locked cosine reference (`p(t) = P(1+cos2ωt) + Q sin2ωt`),
Ex.5.7 regrouped form and peak condition, P5.18, Ex.5.11 stem 10 V + bandwidth
15.9155 Hz stated, Ex.5.12 exact-100 Hz value 0.5754 A noted, Ex.5.10 branch
qualifier; CH06 §6.3 pR sign to cosine form; CH07 three self-citations removed;
CH09 Ex.9.7 stem base speed, P9.16 shaft→developed power, Ex.9.17 separation
wording quantified (37%/27%, factor 2.7); CH10 §10.8.1 pull-up/crawl sentence
added; CH11 §11.4.8 motor-convention sign, P11.9 stem kw = 1; CH12 §12.1.2
shaped-vane square-law corrected; App.A Ex.A.17 step-6 pointer corrected;
App.B L4 parts ratings (50 W/10 W arms, ≥25 W decade, RL > 3.33 Ω slope range),
L13 capacitor switching clarified and half-wave figure scoped; App.C P2.6
correct answer Vth = 24.0 V, Rth = 6.0 Ω (key previously kept the load
connected), worked-example index rewritten with the true label sets for
CH01/02/03/04/06/07/08/09/10/12/App.A. Overturned on inspection: CH10
Figures 10.2/10.3 (placed by script13 in print) and example-number ordering
(labels are stable IDs; gaps are retired duplicate numbers, now indexed
truthfully rather than renumbered book-wide).
Rebuild: 230 pp (badge 231→230), PDF 13,032,770 B (fb46dc93…825),
DOCX 11,704,103 B (a8a1403a…d9a), MD 555,740 B (d6bf6987…726);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(87,505 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 4 runs from zero after this commit.

## Verification pass 1 attempt 4 — 14 findings, all fixed (counter still 0)

Fresh contiguous-rotation readers (labels noted as stable IDs, print figures
checked before calling references dangling). Verified centrally and fixed via
`scripts/47_pass1_attempt4_fixes.py` (idempotent, rerun 0 edits): CH00
time-constant `T` → `τ` throughout (temperature/dimension `T` kept, §0.8.1
disambiguated); CH02 Ex.2.10 Appendix A pointer → generic chain §A.5.19,
Tellegen pointer corrected (Chapter 4 independent), Ex.2.8 "transfer
impedance" → transfer admittance 0.096774 S; CH03 Ex.3.6/Ex.3.18 sign labels
corrected to the passive reference direction; CH04 Faraday pointer Chapter
1→7 (§1.6 defers it), §4.8.15 locus axes made consistent (R horizontal,
X vertical); CH05 §5.6.11 ring ωd vs resonance ω0 distinguished, §5.6.7 Q3
wording scoped; CH06 Ex.6.15 stem now carries the 28 A/415 V inputs behind
17107.5 W; CH08 notation collision resolved book-wide in CH08+App.C: R%/X%
exclusively percent resistance/reactance, %Reg for regulation (value 4.5518%
unchanged); CH11 §11.3.2 + summary: VR formula restricted to VR machines,
hybrid (unipolar or bipolar) takes 360/(2·m·Nr); CH12 Ex.12.21 multiplier
wording → per-range totals (added 50 V section 80000 Ω noted); App.A Ex.A.18
ripple made convention-consistent (drop-corrected Vrms 108.7412 V, ripple
0.4904 vs 0.4867 at 230 V same basis; verified by waveform integration).
Rebuild: 230 pp (badge unchanged), PDF 13,034,243 B (1d2b32cd…528),
DOCX 11,704,473 B (ecffd35f…b56), MD 556,563 B (6308ff36…5c);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(87,634 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 5 runs from zero after this commit.

## Verification pass 1 attempt 5 — 21 findings, 20 fixed (counter still 0)

Fresh reversed-partition readers. Verified centrally and fixed via
`scripts/48_pass1_attempt5_fixes.py` (idempotent, rerun 0 edits): CH00 §0.8.1
template `T` → `τ` and §0.10.1 `5T` → `5τ` (completing the τ unification);
CH04 §4.0 transient pointer → §4.8.19; CH07 Ex.7.8 stem gains μr = 1000/knee,
§7.7.11 core-loss scope corrected (Chapter 8 measures sum Pc only); CH08
§8.8.11 zero-sequence path corrected (five-limb only), Ex.8.7 parenthetical →
transformed VA, Ex.8.10/Ex.8.15 stems gain their impedance values; CH09 §9.1
reluctance wording scoped to rotor conductors; CH10 Ex.10.14 stem gains
s = 0.04; CH11 Ex.11.4 stem gains Xs = 5 Ω, §11.4.26 voltage scaling split
(damper squared, pull-in linear at fixed field); CH12 §12.4.1 gains the
5 percent/3 percent drop limits behind Worked Example 1.18; App.A §A.1.1
gm chain corrected (`1/gm = VT/IC`; `re' = VT/IE = α/gm`); App.B L5 switch →
changeover SPDT (single series switch could never discharge through R),
L5 calculations `T` → `τ`, L6 dissipation 3.82 → 3.81 W (recomputed
I²R = 3.8137 W), L7 drive level ≤2 V rms stated for the 200 mA meter (10 V
drive needs 1 A range, ≈63 V coil), L16 three-way ×3 → intermediate
(crossover) ×1; App.C C.1 stepper grouping aligned with §11.3.2. Overturned:
CH07 Ex.7.3 currents are explicit hypotheticals at point of use with the stem
ask complete.
Rebuild: 231 pp (badge 230→231), PDF 13,036,913 B (390241af…cfe),
DOCX 11,705,020 B (20ab745d…ec9), MD 557,763 B (3d4e71f8…e7b);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(87,836 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 6 runs from zero after this commit.

## Verification pass 1 attempt 6 — 7 findings, all fixed (counter still 0)

Fresh rotated readers; verified centrally, fixed via
`scripts/49_pass1_attempt6_fixes.py` (idempotent, rerun 0 edits): App.B L9
wattmeter connections corrected (current coils in R and B lines, pressure
coils referenced to common Y — matching §6.4); CH02 Ex.2.18 stem gains the
12 V source polarity/arm, §2.2.1 family Voc/Isc wording unified to the
`Isc ≠ 0` condition at all four sites; CH07 Ex.7.3 stem gains the 1.5 A/2 A
currents behind the titled stored-energy results (settling the attempt-5
hypothetical reading by stating them in the stem); CH10 §10.8.17 diagnostics
pointer corrected to §10.8.5 (which precedes, not follows); CH11 Ex.11.9
step 8 saliency claim corrected (90° ceiling survives resistance/saturation
only; saliency shifts pull-out below 90° toward 45°, per §11.2.3); CH12
§12.7.14 drill wording kWh/kVA → kWh/kW (what Example 12.12 drills); App.A
§A.5.6 "rounding" → "ratings".
Rebuild: 231 pp (badge unchanged), PDF 13,037,341 B (c8fc8c18…54),
DOCX 11,705,139 B (f694893b…112), MD 557,944 B (21ed3d70…35);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(87,883 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 7 runs from zero after this commit.

## Verification pass 1 attempt 7 — 14 findings, all fixed (counter still 0)

Fresh rotated readers; verified centrally, fixed via
`scripts/50_pass1_attempt7_fixes.py` (idempotent, rerun 0 edits): App.C C.1
time-constant `T` → `τ` (two bullets, completing the book-wide τ lock);
CH05 Ex.5.12 branch currents split (capacitor 1.5915 A, coil 1.5718 A),
Q-overload disambiguated at §5.1/§5.3.2; CH04 §4.3 peak phasor declared
explicitly against the RMS lock; CH12 Ex.12.24 stem gains CT 1000/5 A, 10 VA
rating; App.B L1 micrometer + wire diameter added, L7 voltmeter placement
corrected (across L and C individually, not the L–C pair); App.A Ex.A.16
stiffness spread corrected to −7.8/+4.4 percent (was ±7); CH01 §1.4.1 KCL
sign convention stated; CH06 Ex.6.8 step 6 wire-count qualified (three
wattmeters mandatory only for four-wire loaded neutral), §6.7.16 dip fraction
wording fixed to ΔV/V ≈ S_start/S_fault; CH02 §2.10.2 absorption reason
corrected (VA exceeds emf, reversing branch current); CH11 §11.2.3 reactive
control rewritten (fixed load = fixed P, δ falls as Ef rises; V-curves plot
Ia vs If, Q not an axis), §11.3.1 "solid core laminations" self-contradiction
fixed; CH07 §7.7.13 same-direction qualifier added to the attraction claim.
Rebuild: 231 pp (badge unchanged), PDF 13,038,877 B (439dafa1…9e9a5),
DOCX 11,705,518 B (66ba6547…bb42ff), MD 558,850 B (a00c3634…efb2);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(88,019 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 8 runs from zero after this commit.

## Verification pass 1 attempt 8 — 10 findings, 9 fixed (counter still 0)

Fresh rotated readers (QA reported NO ERRORS FOUND for CH03/CH06/CH08/App.A);
verified centrally, fixed via `scripts/51_pass1_attempt8_fixes.py`
(idempotent, rerun 0 edits): CH07 Ex.7.19 i2 angle corrected to 134.1872°
(exact solve) and audit terms to 20.3344 ± j4.2131; CH12 §12.4.1 attribution
scoped to the 5 percent power-circuit limit Example 1.18 uses, §12.4.3 TT
narrative corrected (quoted 19.3/2.48 A already include RB inside the 2.0 Ω
lump of Worked Example 12.6 — no further lowering); CH04 §4.8.17 stem gains
230 V rms; App.B L6 parenthetical scoped per run (RC: 0.0932 A, 0.409 W at
30 V), L10 two spring balances (one per brake end) throughout; CH09 §9.3
`P_in` scoped to the armature circuit (shunt overall adds `V·I_f`); CH05
§5.6.3 lead phrase corrected to current decibels; CH10 Ex.10.7 gains the
current-relay changeover sentence behind §10.8.2's pointer. Overturned:
App.C C.1 pointer to Worked Example 2.7 is correct in draft numbering (its
step 5 holds the corner-product formulas; the reader used print numbering).
Rebuild: 231 pp (badge unchanged), PDF 13,039,670 B (d7571ea2…aa8f7),
DOCX 11,705,716 B (bcc0a0bb…4f9ea), MD 559,367 B (6ccd2d93…a889);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(88,103 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 9 runs from zero after this commit.

## Verification pass 1 attempt 9 — 8 findings, all fixed (counter still 0)

Fresh rotated readers (QD reported NO ERRORS FOUND for CH00/CH06/CH09/App.C);
verified centrally, fixed via `scripts/52_pass1_attempt9_fixes.py`
(idempotent, rerun 0 edits): CH12 §12.6 universal alternator claim corrected
(solar/fuel cells generate DC directly — the section's own bullets); App.B
Ex.B.4 stem gains the measured slope −2.1277 s⁻¹; CH08 Ex.8.4 stem gains the
5 kVA, 2300/230 V unit citation from Worked Example 8.3; CH10 Ex.10.2 stem
gains 50 Hz (4-pole) (Ex.10.11 inherits through its citation), §10.2 speed
claim scoped to motoring, §10.4 stator-side sentence rewritten, §10.6
double-revolving branches halved to the standard `jXm/2` ∥ `R2'/(2s) + jX2'/2`
form; CH02 P2.20 stem gains the aiding-polarity statement matching the key.
Rebuild: 231 pp (badge unchanged), PDF 13,040,535 B (6ce09816…4703b),
DOCX 11,705,903 B (7dc71984…30a00), MD 559,890 B (84ad7cbc…e1a);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(88,186 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 10 runs from zero after this commit.

## Verification pass 1 attempt 10 — 14 findings, all fixed (counter still 0)

Fresh rotated readers; verified centrally, fixed via
`scripts/53_pass1_attempt10_fixes.py` (idempotent, rerun 0 edits): App.A
Ex.A.5 stem gains "emitter fully bypassed", Ex.A.12/Ex.A.15 stems gain their
0.7 V silicon drop; CH03 time-constant `T` unified to `τ` chapter-wide
(20 sites incl. fence and §3.0 unicode-exponent forms, completing the CH00
lock); CH06 Ex.6.16 parenthetical corrected (exactly 6889 W unrounded),
Ex.6.18 displayed I² corrected to 161.4802 (exact-fraction chain, final
4844.4071 W stands); CH00 Ex.0.4 capacitor dimension chain added
(`(C/V)·V² = C·V = J`); CH05 §5.6.1 shuttle amplitude corrected to
`|S| = √(P²+Q²)`; CH11 Ex.11.9 now evaluates the asked given-angle power
(1840.0 W at δ = 8.7462°); CH12 §12.7.21 "crest factor" → "peak (crest)
factor", §12.4.1 lighting limit presented as this chapter's customary companion; CH10 §10.8.5/§10.8.12 L11 claims scoped to what L11 and its
extended-study care points actually contain (protection factors repointed to
§10.5/Chapter 12); CH07 §7.7.13 `T = Φ·Ia` → `T = kΦ·Ia`, Ex.7.3 linear-model
caveat added (B = 3.02 T at 1.5 A is past the §7.4 knee); CH09 Ex.9.11 step-6
pointer §9.7.3 → §9.7.7; App.B B.0/extended-study table claims scoped to
where predictions are actually made.
Rebuild: 231 pp (badge unchanged), PDF 13,042,282 B (b9bfb032…43943),
DOCX 11,706,413 B (9a33f6fd…df46cd), MD 560,895 B (b4cc93bd…ec6);
byte-identical build↔bundle; gates 28/33/39/14/15/16/audit10 all exit 0
(88,355 words); DOCX converts cleanly via LibreOffice headless.
Pass 1 attempt 11 runs from zero after this commit.

## Verification pass 1 attempt 11 — CLEAN (counter 1 of 2)

All four fresh rotated readers (QA CH01/CH07/CH09/App.A; QB
CH02/CH06/CH08/App.B; QC CH03/CH04/CH10/App.C; QD CH00/CH05/CH11/CH12)
reported NO ERRORS FOUND after complete reads and python3 recomputation.
No manuscript changes. Clean-pass counter: 1 of 2 consecutive.
Pass 2 runs identically from zero after this record commit; "done" is
declared only if pass 2 also returns zero errors.

## Pass 2 attempt 1 — 6 findings, counter reset to 0 (scripts/54)

Fresh rotated readers (QA: App.B/CH02/CH06/CH08; QB: CH00/CH07/CH04/App.A;
QC: CH01/CH08/CH11/App.C; QD: CH02/CH03/CH09/CH10). QB clean. 6 findings,
all verified centrally before fixing:
- QA1 CONFIRMED App.B L4: 0.1-ohm decade steps cannot dial RL=Rth=0.6667 ohm
  (nearest settings give 3.7895 V / 4.0976 V, never Vth/2=4.0000 V). Parts now
  0.01-ohm increments (dial 0.67 ohm, trim to exactly Vth/2); procedure "Trim".
- QA2 UNCERTAIN CH12 12.7.21: electrodynamometer torque i1*i2*dM/dtheta is
  instantaneous; sentence now distinguishes instantaneous torque from its
  cycle mean (dM/dtheta)*<i1*i2> (numerically confirmed: mean = 12.0000).
- QC1 CONFIRMED CH01 1.7.9: "zero resistance, arbitrary current" replaced —
  current is set by source EMF and remaining loop resistance (P1.4: 12 A).
- QC2 UNCERTAIN CH08 8.3: "copper loss vanishes" -> negligible (primary draws
  I0; I0^2*Req = 0.254 W vs 80 W core loss on the chapter unit).
- QD1 CONFIRMED CH10 10.3: Core Derivation redefined E2 as standstill emf
  while the derivation above defines E2 = s*E20 running. Standstill emf
  renamed E20 in Core Derivation steps 1/3/5 + closing warning. No numbers change.
- QD2 UNCERTAIN CH05 Ex 5.10/5.12/5.15: ratio 6.2832 mixed the ideal-100 Hz
  branch current with the Rd anti-resonance line current. Exact values:
  6.2031 at true fp = 98.7254 Hz; 6.3618 at exactly 100 Hz. Ideal-frequency
  qualifiers added at the four ratio sites (Ex 5.10 steps 2-3, Ex 5.12 steps
  2-3, Ex 5.15 step 2); the 100 V exact line current 0.2502 A stated inline.

Rebuilt: PDF 232 pp (was 231; badge updated), 13,043,939 B,
SHA-256 543e969e...58937; DOCX 11,706,739 B a5a4c182...03b4c (LibreOffice
headless conversion clean); MD 561,739 B d63bca20...50b994. Byte-identical
build <-> bundle (root + docs/downloads). Gates 28/33/39/14/15/16 all exit 0;
audit10 88,488 words, 0 warnings 0 failures. script54 rerun: 0 edits.
Clean-pass counter: 0 of 2 consecutive. Next: full pass 1, then pass 2.

## Pass 1 run 2 — 1 uncertain citation-scope finding (script55)

Sequential readers QA CH00-CH03, QB CH04-CH07, QD CH12/App.A/App.B/App.C:
NO ERRORS FOUND. QC CH08-CH11: one UNCERTAIN finding in CH08 Sec. 8.8.4.
The percent-impedance readout parenthetical cited Sections 8.8.8 and 8.8.17,
while the following clause cited Sections 8.8.9 and 8.8.17 for both regulation
and fault division. Central recomputation confirmed 40/400*100 = 10%,
regulation 5*0.8 + 8.6603*0.6 = 9.1962%, and fault multiplier 1/0.08 = 12.5.
The citations are now scoped explicitly: readout to Section 8.8.8, regulation
to Section 8.8.9, and fault division to Sections 8.8.14 and 8.8.17. No values
changed. script55 rerun made 0 further edits.

Rebuilt after script55: PDF 232 pages, 13,043,928 bytes, SHA-256
e351700283005b60bee03b15378b589d79cba0789ee7415a74a8a6d38c0a167a; DOCX
11,706,731 bytes, SHA-256 c467556c8ae5ef308a363a561f56367b6c5da9b0b4871b2ba02de4ba76398869;
MD 561,734 bytes, SHA-256 1c68efc091232e4bbb0b61ef6ed005af9c9ae8f8dc161cb872417e9e872f50bd.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,487 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter remains 0 of 2.
Next: rerun pass 1; only a clean pass 1 followed by a clean pass 2 can
satisfy the stopping rule.

## Pass 1 run 3 — 10 findings, counter remains 0 (script56)

Rotated readers QA CH00/CH04/CH08/CH12, QB CH01/CH05/CH09/App.A,
QC CH02/CH06/CH10/App.B, QD CH03/CH07/CH11/App.C. QD clean; QA 5, QB 2 and
QC 3 findings, all verified centrally:
- CH00 Sec. 0.5.2 no longer credits Chapter 2 with three-mesh circuits; it now
  cites Sec. 2.1.3 stacked nodal systems `Gv = i` and MNA. Sec. 0.11.1 states
  Chapter 2 works the two-mesh pattern while Worked Example 0.16 works three unknowns.
- CH04 Sec. 4.1 now points Faraday's winding law to Chapter 8, Section 8.1;
  the derivative -d(lambda_m cos wt)/dt = omega lambda_m sin(wt) was recomputed.
  The unsupported "(Chapter 6 context)" pointer was removed from Sec. 4.8.12.
- CH12 Ex. 12.27 spacing rules now cite Sec. 12.7.11 / Worked Example 12.15,
  where spacing-to-height guidance actually appears.
- CH05 Ex. 5.12 step 1 now attaches WE 5.11 step 4 only to the ideal-frequency
  approximation caveat. Exact 100 Hz impedance/current recomputed:
  394.784-j62.832 ohm, |Z|=399.7528 ohm, 0.5754 A.
- CH05 Ex. 5.14 step 2 no longer claims increased insertion loss when R falls:
  in the stated fixed-voltage model, I/V rises from 0.0519 A/V at 19.2542 ohm
  to 0.1000 A/V at 10 ohm. The supported price is component voltage stress.
- CH06 Sec. 6.5 and Sec. 6.7.2 no longer claim Chapter 12 sizes neutrals for
  unbalance or teaches load balancing; both now scope Chapter 12 Secs.
  12.4.1-12.4.2 to general circuit sizing and protection. Neutral phasor sum
  recomputed as 3.4641 A.
- CH10 Ex. 10.2 stem now labels 1500/1440 rpm as the full-load nameplate point,
  making the Sec. 10.8.5 citation exact. Slip recomputed as 4.0000%.
No numerical answers changed. script56 rerun made 0 further edits.

Rebuilt after script56: PDF 232 pages, 13,044,469 bytes, SHA-256
172eaa9aa4fae5df1f5616f7a5950c8690d2a7cb9178b50b522931f4a43d5e69; DOCX
11,706,859 bytes, SHA-256 824dc4b435c17832ba125ffb8da587edc6fae9a68ab77b948d17a9a0509c4c14;
MD 562,099 bytes, SHA-256 c22db16a0ffd10fda73a245cc32308c984a7410992fa91e284d74827c802bb70.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,536 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; a clean pass 2 is required immediately after it.

## Pass 1 run 4 — 9 findings (QA only), counter remains 0 (script57)

Rotated readers QA CH00/CH05/CH10/App.B, QB CH01/CH06/CH11/App.C,
QC CH02/CH07/CH12/App.A, QD CH03/CH04/CH08/CH09. QB/QC/QD clean; QA reported
9 findings, all verified centrally:
- App.B no longer credits Appendix C with bench predicted landmarks (3 sites:
  report-writing study, pre-lab checklist, WE B.5 check); predictions now cite
  chapter theory/worked examples and WE B.5-B.6. Landmarks recomputed:
  f0=316.2296 Hz, Q=4.2275, BW=74.803 Hz, roots 281.0323/355.8351 Hz.
- App.B uncertainty example corrected: class-1 on 10 V full scale is
  +/-0.10 V (CH12 Sec. 12.7.9), not +/-0.05 V.
- Photograph-wiring citation moved from Sec. B.0 to Extended study: writing
  the laboratory report. Semilog citations moved from CH03 Sec. 3.6.12
  (landmarks only, no semilog method) to WE B.4; slope -1/0.47 = -2.1277 s^-1
  recomputed. CT never-open citation moved to Sec. 12.7.3 clinic.
- CH00 Ex. 0.4 limiting cases separated: i=0 kills only w_L; w_C = 0.5 J at
  C=100 uF, v=100 V even when i=0. Sec. 0.11.1 now cites CH01 Sec. 1.5.1 for
  the basic two-mesh pattern.
- CH05 Sec. 5.5.1 per-harmonic citation moved from Chapter 12 to Chapter 4
  Secs. 4.8.12/4.8.5. CH10 Sec. 10.6 dropped the Sec. 10.1 pointer for the
  F/2 split (identity cos* cos = (1/2)[cos sum + cos diff] verified; Sec. 10.1
  derives the 3-phase wave only).
No worked-example answers change. script57 rerun made 0 further edits.

Rebuilt after script57: PDF 232 pages, 13,044,480 bytes, SHA-256
f1be1f0eae50ef9fb0589be4a04eadf2f8c2b2f425431c26bf2108c3d55f90a1; DOCX
11,706,915 bytes, SHA-256 a33d475666333588474992db82646ddeaf8e092da46997c969bbe2e5490bc571;
MD 562,162 bytes, SHA-256 1cd99e673dd4b132ad9d844da78ebfc53405b37d455bd7c8ca9bd7d8a4f2e760.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,545 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 5 — 9 findings (QA 6, QC 2, QD 1; QB clean), counter remains 0 (script58)

Rotated readers QA CH03/CH06/CH09/CH12, QB CH00/CH07/CH10/App.A,
QC CH01/CH04/CH08/App.B, QD CH02/CH05/CH11/App.C. All findings verified
centrally before fixing:
- CH12 Sec. 12.4.3: boxed TN-S line now explicitly labelled the lumped loop of
  WE 12.6 (2.0 ohm external lump already contains the PE return); a split
  TN-S loop puts the PE return in parallel with the electrode branch and
  touch voltage across the PE portion. Lumped numbers unchanged (TN-S 92 A /
  46 V; TT 19.3261 A / 2.4755 A recomputed). Sec. 12.4.1: WE 1.18 attribution
  now attaches only to the 5% power limit; the 3% lighting limit stands as a
  separate customary clause.
- CH06 Sec. 6.7.2 now claims only the general Sec. 12.4.2 conductor rule
  (rating above load, below damage), not neutral-specific sizing.
- CH09 Sec. 9.7.12 points to App.B L10 precautions + machine care points (not
  Sec. B.0); Ex. 9.17 cites Sec. 9.7.15 alone for kPhi = 1.4069 N*m/A
  (63.3118/45 recomputed).
- CH03 Sec. 3.1.1: separation of variables is this chapter's own integration
  giving the Chapter 0 standard shape (CH00 has no separation integration).
- CH04 Sec. 4.8.11 aligned with the Sec. 4.3 lock (explicit declaration of
  peak amplitude suffices; Ex. 4.23 sum 11.1803<3.4349 deg recomputed).
  Sec. 4.8.13: WE 5.3 completed the current before/after step only
  (27.1739 -> 21.7391 A; squared ratio 0.6400).
- CH11 Sec. 11.2.1: winding factor is a Chapter 11 extension of the Chapter 8
  EMF equation (kw = 1 recovers the Ch. 8 form; CH08 has no kw).
No worked-example answers change. script58 rerun made 0 further edits.

Rebuilt after script58: PDF 232 pages, 13,045,627 bytes, SHA-256
de56d5a655a0eed28316c34144d08cace2d9fea7566d79daec3b2e09d0f29baa; DOCX
11,707,108 bytes, SHA-256 6f028c4767a538c8ee9aa6c65625f3910ed95be03bf924d65c21cbd834e8a9cd;
MD 562,774 bytes, SHA-256 e0ef733e7bda180e1d7e2214ac38e014f9886c2e7b8bb886fbe1431655a43a3e.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,643 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 6 — 6 findings, counter remains 0 (script59)

Sequential readers QA CH00-CH03, QB CH04-CH07, QC CH08-CH11, QD CH12/App.A/
App.B/App.C. QA 2 rounding findings, QB 1 uncertain, QC 1 uncertain, QD 2.
All verified centrally:
- CH00 Ex. 0.17: 50/e = 18.3940 -> printed as 18.394 V (gate-16 form: no
  trailing-zero decimals inside worked blocks). CH03 Ex. 3.19 bracket:
  components 0.7074 + 3.325 = 4.0324 (exact C2 = 10/3; was 3.3251/4.0325);
  step 5 chains unrounded values 0.60653 x 4.03236 to the unchanged 7.5543 V.
- CH07 Sec. 7.6.1 now declares dotted-positive voltage references and gives
  the one-reversed-current pair (v1 = L1di1 - Mdi2, v2 = Mdi1 - L2di2;
  numeric check M-L2 = -0.25 with the Sec. 7.7 values).
- CH10 Sec. 10.8.5 citation split: starter -> Sec. 10.8.12, dip -> Sec. 10.8.9.
- CH12 Sec. 12.4.3 TN-S rewritten to the parallel PE-return form:
  Ifault (TN-S) = Vph/[Rsource+Rline+(Rn // (RB+(RE//Rbody)))];
  Vtouch split by system; lumped metallic loop gives Ifault approx
  230/2.0 = 115 A (was series 92 A / 46 V) in both Sec. 12.4.3 and Ex. 12.6
  step 4. TT numbers unchanged and recomputed (19.3261 A / 191.3478 V;
  2.4755 A / 225.0489 V). App.B L17 theory link now adds CH08 Sec. 8.8.5.
script59 rerun made 0 further edits (gate-16 trailing-zero forms included).

Rebuilt after script59: PDF 232 pages, 13,045,789 bytes, SHA-256
28cb975e3b35e7d1be25dd9b1d8c46a9d5111f4d2aaf78fbc146fe25bcc49528; DOCX
11,707,231 bytes, SHA-256 2ddeb32a3ca81cdff341e5f620133785491518b8f02c61329d1e4cdf519c616f;
MD 563,024 bytes, SHA-256 44f37c0b88bcd681b0f02535c9a4fd0c099b2e028a5b43856340433d17335547.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,674 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 7 — 2 uncertain findings, counter remains 0 (script60)

Rotated readers QA CH00/CH04/CH08/CH12, QB CH01/CH05/CH09/App.A,
QC CH02/CH06/CH10/App.B, QD CH03/CH07/CH11/App.C. QB/QD clean; QA/QC one
uncertain finding each, both verified centrally:
- CH04 Ex. 4.9 step 2: reactive power now computed directly as
  230^2/318.3099 = 166.19 var (exact 166.190251 var; the printed 166.198 var
  was the chained product of the rounded 0.7226 A). The 2-decimal form also
  respects gate 16 (no trailing-zero decimals in worked blocks).
- App.B L7 Parts: current/coil-voltage clauses now labelled main-set only,
  with alternative B.5-set values stated (I = V/47, 0.2 A allows approx
  9.4 V drive; approx 42 V across the coil at 10 V drive on the B.5 set vs
  approx 63 V on the main set; both recomputed).
script60 rerun made 0 further edits.

Rebuilt after script60: PDF 232 pages, 13,046,033 bytes, SHA-256
2ff0df0fd9fe5ea30b9ff90e3da841be12b9f06d1007bbda65b8fbaaa6c7ff21; DOCX
11,707,281 bytes, SHA-256 7002e47b0f10b62586f263c01c408147f47382b5b23e81925110fb7c182cbe80;
MD 563,140 bytes, SHA-256 42b4c0a1bf082594f7b5aeab5ea2cc1d4bb198e06db2ab6d8658c682695d421b.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,700 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 8 — 3 rounding findings (QA only), counter remains 0 (script61)

Rotated readers QA CH03/CH06/CH09/CH12, QB CH00/CH07/CH10/App.A,
QC CH01/CH04/CH08/App.B, QD CH02/CH05/CH11/App.C. QB/QC/QD clean; QA reported
three last-digit rounding items, all recomputed centrally:
- CH09 Ex. 9.17 step 3: 158.10836 rad/s = 1509.8236 rpm -> 1509.8 rpm
  (was 1509.9 rpm).
- CH06 Ex. 6.15 step 3: W2 = 11614.3403 W -> 11614.3 W (was 11614.4 W from
  the rounded-intermediate chain); solve block now chains unrounded
  intermediates (17107.4658, 6121.2148) and W1 = 5493.1 W is unchanged.
- CH06 Ex. 6.16 steps 1-2 + check: Vph^2 = 415^2/3 = 57408.33 (was 57408.35
  from 239.6004^2); Pph = 2296.33 W (was 2296.34 W); total 6889 W unchanged.
script61 rerun made 0 further edits.

Rebuilt after script61: PDF 232 pages, 13,046,066 bytes, SHA-256
e7658b5c83bb77909d396994649bd1d0af716fba22c4732ffbac45efefcbdfb1; DOCX
11,707,292 bytes, SHA-256 c0c201a873dd2722513d123c66b704c555819567c1f65b7df05628fc970e982f;
MD 563,158 bytes, SHA-256 c5c10a3c64146af584cab7de739b22b134893d9f9a81664bf11097e857ca313f.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,702 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 9 — 4 uncertain findings, counter remains 0 (script62)

Rotated readers QA CH00/CH05/CH10/App.B, QB CH01/CH06/CH11/App.C,
QC CH02/CH07/CH12/App.A, QD CH03/CH04/CH08/CH09. QB clean; QA 2, QC 1 and
QD 1 uncertain findings, all recomputed centrally:
- CH05 Ex. 5.14: Q = 62.8319/19.2542 = 3.26328282 -> 3.2633 (was 3.2632);
  1/Q = 30.6% unchanged.
- App.B WE B.6: exact roots f1 = 281.0323 Hz, f2 = 355.8351 Hz (were
  281.0322 / 355.8352); bandwidth 74.803 Hz unchanged.
- CH04 Ex. 4.20: 311/sqrt(2) = 219.9102 -> 219.91 V (was 219.90 V).
- CH12 TN-S lump definition aligned with the parallel-return formula:
  Rext = 2.0 ohm is now explicitly the already-combined loop equivalent
  Rsource+Rline+(Rn // (RB+(RE//Rbody))) in Sec. 12.4.3, the Ex. 12.6 stem
  and Ex. 12.6 step 4, so Ifault = 230/2.0 = 115 A exactly under that
  definition. TT numbers unchanged.
script62 rerun made 0 further edits.

Rebuilt after script62: PDF 232 pages, 13,046,220 bytes, SHA-256
d7a80ce63c13da187a9991647692ea341a49375419731caa0b2cf18f8b0c74cb; DOCX
11,707,312 bytes, SHA-256 45901be4537357e40035d00420b1c1a87e446a3c709174f04e886b62584efb54;
MD 563,251 bytes, SHA-256 18ac6aaa78e114b86fbc4c4ad29d82a4b71c828c2b967c376b0e198549345b7f.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,718 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1 run 10 — 2 uncertain findings, counter remains 0 (script63)

Sequential readers QA CH00-CH03, QB CH04-CH07, QC CH08-CH11, QD CH12/App.A/
App.B/App.C. QC/QD clean; QA/QB one uncertain finding each, both verified:
- CH03 Sec. 3.6.10: the extraction pair now matches Appendix B L5's actual
  methods (63.2% crossing + semilog slope -1/tau = -2.1277 s^-1 on the bench
  network; tangent-at-origin math verified but absent from Appendix B).
- CH04 Sec. 4.8.5: "Digital meters sample and compute true RMS directly"
  qualified — true-RMS digital meters do; average-responding digital meters
  rectify/average/scale by 1.1107 like rectifier meters (square-wave
  counter-example: 100 V true RMS reads 111.07 V), consistent with CH12
  Sec. 12.7.21 and Sec. 4.8.12.
script63 rerun made 0 further edits.

Rebuilt after script63: PDF 232 pages, 13,046,442 bytes, SHA-256
d777e796fd35f4444c7bd1da1940efa52127c4a29aa1502cc2dad30df51c75f6; DOCX
11,707,361 bytes, SHA-256 64beca2dc651d0304fe0b7b630ebe32a4d01a086e2fabb99cda1399866e1dbff;
MD 563,377 bytes, SHA-256 82b1985f02d03d3e912783333f950501e1059a947e64eed0adc2c3554efeb266.
Copies are byte-identical in the build folder, bundle root, and
docs/downloads. Page badge remains 232 Pages. Gates 28/33/39/14/15/16 exit 0;
audit10 reports 88,736 words with 0 warnings and 0 failures. LibreOffice
headless DOCX conversion succeeded. Clean-pass counter: 0 of 2 consecutive.
Next: rerun pass 1 from zero; only a clean pass 1 followed by a clean pass 2
satisfies the stopping rule.

## Pass 1, run 11 (post-compaction) — 9 findings (QA 2 uncertain, QB 1 uncertain, QC 1 confirmed + 1 uncertain, QD 2 confirmed + 2 uncertain), all verified by central recomputation and fixed via scripts/64_pass1_run11_fixes.py (idempotent)
- QA (CH04, Sec. 4.3): citation "average power needs the conjugate product `S = V·I*`" contradicted the peak-phasor derivation on the same page (Re{V e^{jωt}} gives S = (1/2)V·I*) — the sentence now distinguishes the RMS lock form from the peak-derivation form.
- QA (CH04, Sec. 4.6 drill): signed susceptances (−0.0160 S inductive branch, +0.0250 S capacitive branch) vs positive magnitudes B_C/B_L — the drill line now states B_C, B_L are positive magnitudes with signed branch susceptances +jB_C / −jB_L.
- QB (CH09, Sec. 9.1 + front matter): F = Bil and e = Blv stated without the perpendicular precondition — both now carry "mutually perpendicular" plus the general sinθ forms.
- QC (CH06, Sec. 6.3 closing): bench procedure attributed to Chapter 12 — pointer now Appendix B L9; lead-swap rotation pointer now Section 6.7.11 / Chapter 10 Section 10.1.
- QD (CH07): Φ = 3.5908×10^−4 Wb typo → 3.5904×10^−4 Wb (recomputed 400/1114084.6016 = 3.5903916e−4).
- QD (App. C, P10.13): I2′ = 14.2778 A → 14.2784 A (recomputed: 200/sqrt(13.8333² + 2.2²) = 14.278424 A); torque 51.9157 N·m unchanged (exact I2′ gives it).
- QD (CH03, Sec. 3.7.2): semilog slope −1/τ stated for both charge and discharge — now qualified to the discharge fall, with ln(Vs − v) named for the charging rise.
- QD (CH11, Sec. 11.3.2): "energise each phase in both polarities" was said of unipolar hybrid too — clause now restricted to bipolar drive; unipolar named as centre-tapped half-winding sequencing; the 360°/(2·m·Nr) count itself unchanged.
Rebuilt: 232 pp (unchanged); PDF 13049113 B SHA-256 66c50eb2...; DOCX 11707622 B; MD 563976 B; byte-identical build/bundle/downloads; LibreOffice DOCX conversion OK; gates 28/33/39/14/15/16 exit 0; audit10 88828 words 0/0. Two-consecutive-clean counter: 0 of 2.

## Pass 1, run 12 — 10 findings reported (QA 4, QB 2, QC 4, QD 0): 4 numbering findings overturned, 6 confirmed and fixed via scripts/65_pass1_run12_fixes.py (idempotent)
- OVERTURNED (QA x3, QB x1): draft Worked Example numbers gapped/out of reading order in CH01, CH02, CH03, CH06 (and noted in CH07-CH09). Settled doctrine stands: draft labels are stable IDs, gaps are retired duplicate numbers, script13 renumbers sequentially for print, and Appendix C's example index is auto-verified against actual headings. Every cited number resolves to existing content (QA and QC both confirmed this in their own notes), so no renumber cascade.
- QA (CH01, Sec. 1.7.14): "parallel cells average EMF but divide internal resistance" was unqualified and wrong for unequal cells — now restricted to identical cells, with the conductance-weighted mean `Eeq = (E1/r1 + E2/r2)/(1/r1 + 1/r2)`, `req = r1∥r2`, and the unloaded circulating-current warning (centrally recomputed: 12 V/0.5 ohm // 10 V/1.0 ohm gives 11.3333 V, 0.3333 ohm, 1.3333 A circulating).
- QB (CH06, Sec. 6.7.12, Ex. 6.9 Step 2): open-delta units were said to deliver "28.8675 kVA, 86.60 percent of rating, stranding 13.4 percent". Central phasor recomputation: S1 = 28.8675 + j16.6667 kVA (|S1| = 33.3333 kVA at +30 deg), S2 mirrored at -30 deg, bank 57.735 kVA. 28.8675 is kW per unit (per-unit pf 0.866); each winding still carries its full 33.3333 kVA rating, so no capacity is stranded per unit. Consistent with App. C P6.12.
- QC (CH07, Why This Matters): "an air gap, which dominates the MMF however small" — false below lg = le/mur (0.4 mm for the Ex. 7.1 core; 1 mm gap share 71.4286 percent, verified). Now qualified.
- QC (CH08, Why This Matters): "direct current cannot change voltage at all" narrowed to "cannot be transformed at all" (DC-DC conversion exists; the passive transformer is what steady DC defeats).
- QC (CH08, Sec. 8.4): cantilever parenthetical now names the neglected drop correctly — across the primary series arm `R1 + jωLl1` that the move bypasses, not across the shunt branch.
- QC (CH08, Sec. 8.7): "one three-phase core with three limb pairs" corrected to three wound limbs, one HV/LV winding pair per limb.
Rebuilt: 232 pp (unchanged); PDF 13050218 B SHA-256 7a90d738...; DOCX 11707932 B; MD 564594 B; byte-identical build/bundle/downloads; LibreOffice DOCX conversion OK; gates 28/33/39/14/15/16 exit 0; audit10 88934 words 0/0. Two-consecutive-clean counter: 0 of 2.

## Pass 1, run 13 — CLEAN (all four readers ZERO ERRORS, all 16 files read to EOF, no gaps)
Partitions: QA CH04/CH08/CH12/App.B; QB CH01/CH05/CH09/App.C; QC CH02/CH06/CH10/App.A; QD CH00/CH03/CH07/CH11. Readers recomputed the worked-example numbers in their partitions and verified every cross-reference target; no arithmetic, unit, sign, convention, duplication, or reference errors found. No content change; book identical to the script65 build (232 pp, PDF SHA-256 7a90d738...). Two-consecutive-clean counter: 1 of 2. Pass 2 follows immediately; "done" only if pass 2 is also clean.

## Pass 2, attempt 2 — CLEAN (all four readers ZERO ERRORS, all 16 files read to EOF, no gaps)
Partitions: QA CH00/CH04/CH08/App.A; QB CH01/CH05/CH09/App.B; QC CH02/CH06/CH10/App.C; QD CH03/CH07/CH11/CH12. Every worked-example, problem-stem and Appendix C number in scope was recomputed and matched; conventions (cosine-reference RMS phasors, tau, VT = 25 mV, TN-S/TT forms, two-wattmeter signs) consistent; every cross-reference resolves (QC's out-of-partition targets were spot-checked by QA/QD and are covered mechanically by gates 28/33/39). This is the SECOND consecutive zero-error run after pass-1 run-13, on the unchanged script65 build (232 pp; PDF 13050218 B SHA-256 7a90d738f4681120708d96a0fc47f02f6cd25b8734946af5095b9f79d356861c; DOCX 11707932 B; MD 564594 B; gates 28/33/39/14/15/16 exit 0; audit10 88934 words 0/0). Two-consecutive-clean rule MET — book declared DONE.
