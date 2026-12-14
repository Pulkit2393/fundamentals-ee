# v3 Errata Pass — 2026-12-14

Master fix list applied via `scripts/41_v3_errata.py` (126 edits + 1 late §8.4
span fix; strictly idempotent — rerun reports 0 edits, exit 0) plus a targeted
`place_after` figure-placement fix in `scripts/13_clean_manuscript_for_print.py`.
Every new number SymPy-verified first (`/tmp/verify41.py`). Gates: 28 lint
0 broken refs; 33 rigor 33 PASS / 0 FAIL; 39 RC ALL PASS; 14, 15, 16 ALL CHECKS
PASS; audit10 0/0 (87,170 words). DOCX verified via LibreOffice headless
conversion (234 pp); PNG proof p.112 (§8.4 derivation) visually inspected.

## Priority 1 — errors in the v2 pass itself, all confirmed and fixed

- P1.14 / P2.20 KVL sign: stems now say the 5 V / dependent source *opposes*
  clockwise mesh-2 travel; App.C equations (−3i1+4i2=−5 → 2.2727/0.4545;
  −i1+4i2=0 → 2.3529/0.5882) and the /tmp manifest (25/11) remain correct.
- §2.2.1 Thevenin proof step (b): passive-sign correction (V = −Rth·itest for
  current leaving the positive terminal); superposition then yields Voc − Rth·I
  directly.
- §3.0 ZIR/ZSR: false regrouping claim replaced with explicit
  ZIR = x(0+)e^(−t/T), ZSR = x_final(1−e^(−t/T)) and their forced+natural regrouping.
- Ex.4.13 (print) rounding: 1.3611 → exact 1.3609 (230×25/4225); downstream kept.
- §5.6.3 H(s): dimensionally wrong sRC form replaced with s(R/L)/(s²+(R/L)s+1/LC)
  (= 1 at resonance, SymPy-checked).
- §8.4 T-equivalent: algebra replaced with Lm = aM, Ll1 = L1−aM, Ll2' = L2'−aM
  regrouping (exact); duplicated bottom prose derivation deleted. (Caught late:
  span() idempotence guard initially skipped this edit because the first 60
  chars matched the old text; guard fixed to full-block check, edit applied,
  proof p.112 inspected.)
- §9.2.2: Rcrit speed direction reversed to correct physics (slope steepens,
  Rcrit ∝ speed). Ex.9.5: "0.024 percent" → 2.4 percent (6 V on 250 V).
- P10.15/App.C: false 1/9 star-torque claim (introduced in v2) corrected to 1/3
  for both torque and line current, per (1/√3)².
- §11.2.4 Xs formula replaced with Voc,ph/Isc,ph = Voc,L/(√3·Isc,L).
- §12.4.3: TN-S (Rn) vs TT (RB) fault-loop formulas split; RB lumping stated in
  Ex.12.7, P12.14, P12.16; gloss sentence added (fence kept to one equation per
  line for gate C5).
- §12.7.21: induction energy meter correctly separated from co-energy
  (eddy-current J×B drive + speed-proportional braking); wattmeter stays co-energy.
- App.A divider Ex.A.5: RE and β now in the stem; loaded Thevenin Q-point
  (IB = 12.8633 µA, IC = 1.2863 mA, VB = 2.00 V, 5% droop quantified).
- §A.5.3: inverting bandwidth now noise-gain based (51/11 ≈ 4.64×, not 5×).
- L10 brake torque units specified (newtons, or (m1−m2)·g·r for kg balances).
- PA.14 stem/key input matched at 325.2691 V (230√2) → 103.1864 V.

## Priority 2 — cross-references, figures, forward references

- P1.15 forward-reference bug (v2's capacitor problem) replaced with a purely
  resistive ladder-design problem (VL = 11.3684 V, η = 20.3008%); App.C synced.
- Switched-AC example moved: §3.2.3 block removed from CH03, inserted as
  §4.8.19 in CH04 (after phasors exist). Print counts CH03 17→16, CH04 15→16;
  App.C index updated.
- Ex.4.9 orphan 72.5594° defined (100 Ω series case, atan verified).
- §7.6.2 dot pointer → Section 7.6.1. §12.7.14 pf pointer → 4.8.13 (+Ch.5).
  §12.7.21 pointers → Section 12.1 and 12.3.1.
- **App.A figures (v2 "phantom" claim overturned):** Figures A.1–A.4 do exist,
  inserted by script13's FIGURE_MAP after worked blocks. place_after overrides
  added (bridge→block 3, op-amp→block 7, BJT→block 6): verified in PDF —
  A.2 in A.1.3, A.4 in A.2.2, A.3 in A.3.1.
- Ex.B.5 half-power numbers updated to Ex.B.6 exact roots (281.0/355.8 Hz);
  B.17.7 transformer cite L17 → L8.
- Already-correct on inspection (no-op, documented): App.C C.1 Δ–Y pointer
  already read Worked Example 2.10 (= print number of the conversion example);
  Worked Example Index CH01 (16) and CH10 (12) already matched print counts.

## Priority 3 — notation lock and structure

- Cosine-reference RMS phasor Re{√2·V·e^(jωt)} locked in §0.4.1 (sine form now a
  conversion), §4.2 note, §4.3 (v2), §5.1.1 sentence. Waveform-statistics sine
  uses retained as reference-free facts.
- CH11 + App.C: Eg → Ef throughout (11 lines CH11, 4 App.C); identity-apology
  parentheticals removed.
- App.A MOSFET threshold renamed VT → Vth (thermal voltage VT unchanged).
- CH02: §2.3.2 (Gv=i) and §2.5.2 (supernode/supermesh) blocks moved into §2.1 as
  2.1.3/2.1.4, before Thevenin/Norton/Maximum-power, heading retitled
  "Superposition and systematic analysis". Full §2.1 renumber cascade avoided
  (zero external refs to 2.3.2/2.5.2 existed; print preserves draft numbering).
- Debris: §0.11.1 intro rewritten (Gaussian), §0.12 bullet updated; Ex.2.10
  duplicated sentence deleted; §6.6 heading de-qualified; §6.7.1 rewritten at
  fixed 400 V (31.25 A single-phase vs 18.0422 A three-phase, 0.75× copper);
  §10.6 "ZIR-style" → "net".

## Priority 4 — dedup, labs, precision

- CH04: duplicate 30+j40 drill (print 4.12) rescaled to fresh 20+j45 numbers
  (deletion avoided to preserve refs/index; pedagogical duplication removed).
- CH06: duplicated Fortescue paragraph block deleted from §6.7.17.
- CH10: print 10.6/10.7/10.8 rescaled to distinct operating points
  (6-pole 970 rpm s=0.03; Pg=7.5 kW, T=71.6197 N·m; 24 A FL, 144/48 A, kVA added).
- CH12: disc-drill twin (draft 12.26) rescaled (1800 rev/kWh, 150 rev/90 s,
  3.33 kW); extending-movement example (draft 12.21) rewritten as dual-range
  10/50 V design (19900/99900 Ω, 2000 Ω/V). Ayrton (12.9) and CT pair (12.15/16)
  verified distinct and kept.
- App.A: small-signal gain rescaled (IE 0.5 mA, Av=−94, Rin 6 kΩ); bias-stiffness
  example converted to a β-sensitivity study (50/100/200 loaded, IC ±7%);
  ripple-quality rescaled to an independent 110 V bridge case (0.519).
  Ex.A.17 pointer made self-contained (values match no single earlier example).
- App.B L1–L17: every lab now carries an inline **Circuit.** topology and
  **Parts (bench values).** block after its Apparatus line (textual schematics;
  no new PNG assets).
- Sig-fig trims: Ex.6.15 (17.11 kW family), fuse 8.70 A, P12.8 6.5217 A,
  P12.17 2771.3 W, CH11 500 rpm table, Ex.B.9 1.33 mA, App.C √3 symbols in
  P6.8/P6.19 (the √3 = 1.7321 definition line in C.1 kept intentionally).

## Deliverables (231 pages)

- PDF 13,028,870 B · SHA-256 c316545659cd6180f28a944eb2fb806d4e3d5a751b752efbaa1f57128d6e8809
- DOCX 11,703,791 B · SHA-256 0329765c18664319b875950879423fc7ffcbdc614cac1b06ed8f483e6276dac0
- MD 553,208 B · SHA-256 052502ab8019bca8e4745011990c36d4183f6f5ecbfc1cd4886a6c26c9265ab7
- Byte-identical in build folder and `09_GITHUB_PUBLISH_BUNDLE/docs/downloads/`;
  badge updated to 231 Pages.

## Final targeted cleanup (script42, same day)

Exact edits only, via `scripts/42_final_cleanup.py` (28 edits, idempotent).
Two v3 substring-guard skips found and completed: §6.6 heading `(qualitative)`
removal and the Ex.2.10 duplicated sentence (step-5 repeat deleted; count = 1).
Also: Figure 2.2 moved into §2.2 after Ex.2.4 (script13 `place_after` = 4);
§4.8.19 leftover parenthetical deleted; §5.6.3 H(s) suffix corrected;
CH10 stale refs retargeted Ex.10.5→Ex.10.2 in §10.8.5, Ex.10.11 (problem+step 4),
nameplate-class example, §10.8.17; CH11 remaining `E_g` → `Ef` (2); App.A divider
header relabelled A.5→A.23 so the A.16 pointer prints as A.8; App.B L4 safety
wording + form pointer, L5 C=47µF alignment, L7 B.17.15 bench note; App.C Eg
restored in Ch.9 handbook + P9.6 (Ef kept in Ch.11), P1.14/P2.20 wording aligned
to stems, C.1 pointer via draft label 2.7 (prints as 2.10).
Print-index ranges CH01/CH10 fixed at pipeline level: script13 now maps a
range end by its parenthetical count when present and joins with en-dash, so
print reads 1.1–1.16 (16) and 10.1–10.12 (12) with draft ends unchanged
(RC2h + C7b both pass; previously hyphenated ends evaded C7b).
User verification greps: App.C Ch.9 Ef = 0 ✓; CH11 E_g/Eg = 0 ✓;
APP_B "shorted through ammeter" = 0 ✓; CH02 dup sentence = 1 ✓.
Final build: 232 pages; PDF 13,030,055 B (28ab7c6c…e1d), DOCX 11,703,869 B,
MD 553,261 B; byte-identical build↔bundle; badge 232 Pages. Gates 28/33/39/
14/15/16/audit10 all pass (87,172 words); DOCX LibreOffice-checked (234 pp).
