# Chapter 6 — Polyphase and Three-Phase Circuits

Three-phase systems, line/phase relations, balanced power. — phase sequence, two-wattmeter theory. `[Advanced Extension]` — per-phase reduction and unbalanced-load awareness.

### Why This Matters

The world's grids settled on three phases displaced by 120° for one decisive reason: instantaneous power stays constant. A single-phase motor's torque pulsates at twice supply frequency; a three-phase motor's does not, so shafts run smooth and bearings live longer. The same three wires also carry more power with far less copper than three separate single-phase circuits, which is why transmission and industrial motors standardised this way. This chapter develops the balanced-system algebra: line and phase quantities, star and delta, and two-wattmeter measurement, the daily tools of the generation engineer.

## 6.0 Three waves, one machine

A three-phase alternator carries three windings displaced by 120 electrical degrees. Each winding induces a sinusoid of equal magnitude. The three waves are offset by one third of a cycle. Together they deliver smoother power than any single phase. Instantaneous three-phase power of a balanced load is constant in time. That constancy is why heavy industry motors are three-phase. This chapter analyses balanced systems completely. Unbalanced systems are flagged where they change practice.

Phase sequence names the order in which phases peak. The standard sequence is R-Y-B (or A-B-C). Reversing any two leads reverses motor rotation (Section 6.7.11; Chapter 10, Section 10.1). Sequence is therefore a wiring fact, not a detail.

## 6.1 Star connection

In star (Y), one end of each winding joins at a neutral point `N`. Line conductors leave the three free ends. Line voltage is voltage between two lines. Phase voltage is voltage from line to neutral.

For balanced voltages at 120 degrees apart:

```
V_line = √3 × V_phase
I_line = I_phase
```

**Worked Example 6.1 — star voltages.**

**Problem:** Phase voltage is 230 V rms. Find the line voltage.

**Solution:**

1. Line voltage is `√3 × 230 = 398.3717 V`.

2. That is why Indian low-voltage distribution is quoted as 230/400 V.

**Engineering check:** Phase is to neutral. Line is line to line. ✓

**Derivation (line voltage from phase voltages).** With `VR = Vph∠0°`, `VY = Vph∠−120°`, `VB = Vph∠+120°` (balanced positive sequence), subtract phasors: `VRY = VR − VY = Vph·(1 − (−0.5 − j0.866)) = Vph·(1.5 + j0.866) = √3·Vph∠30°`. Magnitude √3 times phase voltage, leading the R-phase voltage by 30° — the origin of every 30° in two-wattmeter work (Section 6.4). Similarly `VYB = √3·Vph∠−90°` and `VBR = √3·Vph∠150°`.

![Figure 6.1: Three-phase waveforms](../../06_BOOK_ASSETS/figures/fig09_three_phase_waves.png)


## 6.2 Delta connection

In delta (Δ), windings join end-to-end in a ring. No neutral is needed. Each delta branch sits directly across a line voltage.

```
V_line = V_phase
I_line = √3 × I_phase
```

**Worked Example 6.2 — delta currents.**

**Problem:** A delta branch carries 10 A. Find the line current.

**Solution:**

1. Line current is `√3 × 10 = 17.3205 A`.

2. Line current exceeds phase current by √3.

**Engineering check:** Branch voltage equals line voltage with no √3 factor. ✓

![Figure 6.2: Two-wattmeter connection](../../06_BOOK_ASSETS/figures/fig15_two_wattmeter.png)


## 6.3 Balanced three-phase power

Total power is three times per-phase power:

```
P = 3 V_ph I_ph cos φ = √3 V_L I_L cos φ
Q = √3 V_L I_L sin φ
S = √3 V_L I_L
```

Either line or phase values may be used, with matching current. Mixing `V_L` with `I_ph` is the classic trap. Per-phase analysis reduces any balanced problem to Chapter 4. Solve one phase. Multiply power by three. Done.

**Worked Example 6.3 — balanced load power.**

**Problem:** `V_L = 400 V`, `I_L = 20 A`, power factor 0.8 lagging. Find the total power absorbed by the load.

**Solution:**

1. `P = √3 × 400 × 20 × 0.8 = 11085.1252 W ≈ 11.0851 kW`.

2. *Check per phase:* `V_ph = 400/√3 = 230.9401 V`, `I_ph = I_L = 20 A` (star).

**Engineering check:** `3 × 230.9401 × 20 × 0.8 = 11085.1252 W` ✓

**Worked Example 6.4 — per-phase current from power.**

**Problem:** One phase of a balanced star load absorbs 10 kW at 230 V, pf 0.8. Find the phase current.

**Solution:**

1. `I_ph = P/(V_ph × pf) = 10000/(230 × 0.8) = 54.3478 A`.

**Engineering check:** Total load is 30 kW. Line current equals phase current in star. ✓

**Derivation (constant instantaneous power).** Each phase delivers `pR(t) = Vph·Iph·[cosφ + cos(2ωt − φ)]` pulsation at twice line frequency (the Section 5.1.1 form), phase-shifted 120° from its sisters. Adding the three (balanced, same φ):

`p3φ(t) = 3·Vph·Iph·cosφ` — constant.

The three `2ωt` terms are phasors 120° apart and cancel identically, for any load angle φ. That cancellation is the deep reason three-phase machines run without torque pulsation (single-phase torque pulsates at 2ω) and why this chapter's title fact — constant power — needs no flywheel smoothing.

## 6.4 The two-wattmeter method

Two wattmeters measure three-phase power with any load connection. Each wattmeter sees one line voltage and one line current. With the standard connections (W1: current coil in the R line, pressure coil across R–Y; W2: current coil in the B line, pressure coil across B–Y; Y is the common potential node):

```
W1 = V_L I_L cos(30° + φ)
W2 = V_L I_L cos(30° - φ)
W1 + W2 = P_total
tan φ = √3 (W2 - W1) / (W1 + W2)
```

W1 (the R-line meter) reverses (reads negative) when `φ > 60°` lagging, i.e. pf below 0.5 lagging. Reverse its connections to read magnitude, then subtract it from W2 — or equivalently keep the signed (negative) W1 in the sum and difference formulas above. Appendix B L9 turns this theory into bench procedure.

**Worked Example 6.5 — wattmeter pair.**

**Problem:** Balanced three-phase load on a `V_L = 400 V` line with `I_L = 20 A` at pf 0.8. Find both wattmeter readings.

**Solution:**

1. Apparent power: `VL·IL = 400 × 20 = 8000 VA`; from pf = 0.8, `φ = cos^-1(0.8) = 36.87°`.

```
W1 = 8000 cos(30° + 36.8699°) = 8000 cos(66.8699°) = 3142.5626 W
```

```
W2 = 8000 cos(30° - 36.8699°) = 8000 cos(-6.8699°) = 7942.5626 W
```

2. Sum: `11085.1252 W`, matching Worked Example 6.3.

```
Difference check: √3 × (W2 − W1)/(W1 + W2) = √3 × (7942.5626 − 3142.5626)/11085.1252 = 0.75
```

**Engineering check:** `tan^-1(0.75) = 36.8699°`; both readings are positive because pf exceeds 0.5 lagging. ✓

### Core Derivation — two-wattmeter proof for a balanced load

Two wattmeters measure three-phase power with no neutral wire. The connections used here are: W1 has its current coil in the R line and its pressure coil across R–Y; W2 has its current coil in the B line and its pressure coil across B–Y. Phase Y is the common potential node for both pressure coils. A wattmeter reads the real part of its pressure-coil voltage phasor times the conjugate of its current-coil current phasor.

1. Take positive (R–Y–B) sequence with phase voltages `V_R = Vph∠0°`, `V_Y = Vph∠−120°`, `V_B = Vph∠+120°`, where `Vph = VL/√3`. Subtracting phasors: `V_RY = V_R − V_Y = √3·Vph∠30°` (30° ahead of `V_R`), and `V_BY = V_B − V_Y = √3·Vph∠90°` (30° behind `V_B`).

2. For a balanced lagging load each line current lags its own phase voltage by φ: `I_R = IL∠−φ`, `I_B = IL∠(120° − φ)`. W1 multiplies `V_RY` (at +30°) by the conjugate of `I_R`, so the angle between the multiplied phasors is `(30° + φ)`: `W1 = Re{V_RY·I_R*} = VL·IL·cos(30° + φ)`.

3. W2 multiplies `V_BY` (at +90°) by the conjugate of `I_B` (at `120° − φ`): the angle is `(30° − φ)`, so `W2 = Re{V_BY·I_B*} = VL·IL·cos(30° − φ)`. For lagging loads W2 reads larger; for leading loads the inequality reverses.

4. Add the readings: `W1 + W2 = VL·IL·[cos(30° + φ) + cos(30° − φ)] = VL·IL·2cos30°·cosφ = √3·VL·IL·cosφ`, which is exactly the total three-phase power `P`.

5. Subtract: `W2 − W1 = VL·IL·2sin30°·sinφ = VL·IL·sinφ`. Dividing by the sum gives `(W2 − W1)/(W1 + W2) = tanφ/√3`, hence `tanφ = √3·(W2 − W1)/(W1 + W2)`.

6. When `φ > 60°` lagging (pf below 0.5), `cos(30° + φ)` turns negative and W1 reads backwards; reverse its connections to read the magnitude, then subtract that magnitude from W2 — equivalently, keep the signed W1 in steps 4 and 5.

Labelling discipline: state which line each meter sits in and which phase is common before writing any formula. Swapping the meter labels swaps the sign of the difference.


## 6.5 Unbalanced loads: awareness `[Advanced Extension]`

Real feeders are never perfectly balanced. Neutral current then flows in four-wire star systems. Per-phase analysis still works phase by phase with neutral shift accounted. Delta unbalanced loads hide neutral issues but stress individual branches. This book solves balanced cases fully and flags unbalanced practice. General circuit sizing and protection are treated in Chapter 12, Sections 12.4.1–12.4.2; neutral sizing for unbalance and load-balancing practice are beyond this chapter's balanced scope. Never apply `√3 V_L I_L` formulas to unbalanced loads without per-phase checks.

**Millman's theorem (floating neutral).** For an unbalanced star load whose neutral is NOT wired to the source neutral, the load-star point N shifts by `VNn = (VA/ZA + VB/ZB + VC/ZC) / (1/ZA + 1/ZB + 1/ZC)` (admittance-weighted average of source phase voltages). Each load then sees `VA − VNn` etc., not the nominal phase voltage — the mechanism behind neutral-displacement overvoltage on one phase when another phase opens.

**Worked Example 6.6 — floating-neutral shift.**

**Problem:** Balanced 230 V phase source (phases to source neutral) feeds an unbalanced star load `ZA = 10 Ω`, `ZB = 20 Ω`, `ZC = 30 Ω` with floating neutral. Find the neutral displacement voltage and the three load currents.

**Solution:**

1. Admittances: `1/10 = 0.1`, `1/20 = 0.05`, `1/30 = 0.0333 S`; sum `0.1833 S`.

2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9593) + (−3.8333 + j6.6395) = 13.4167 − j3.3198`.

3. `VNn = (13.4167 − j3.3198)/0.1833 = 73.1818 − j18.1078 = 75.3888∠−13.8979° V`.

4. Load currents (phase voltage minus VNn, over each impedance): `IA = (230 − 73.1818 + j18.1078)/10 = 15.6818 + j1.8108 = 15.786∠6.5869° A`; `IB = (230∠−120° − VNn)/20 = (−115 − j199.1859 − 73.1818 + j18.1078)/20 = −9.4091 − j9.0539 = 13.0577∠−136.1021° A`; `IC = (230∠120° − VNn)/30 = (−115 + j199.1859 − 73.1818 + j18.1078)/30 = −6.2727 + j7.2431 = 9.5817∠130.8934° A`.

**Engineering check:** Sum `IA + IB + IC = (15.6818 − 9.4091 − 6.2727) + j(1.8108 − 9.0539 + 7.2431) = 0 + j0` — with a floating neutral the three currents must sum to zero, and they do. ✓

## 6.6 Why three phases save copper

For the same transmitted power, distance and loss limits, a three-phase system needs less conductor metal than a single-phase system. Constant instantaneous power also removes torque pulsation in motors. Those two advantages, plus transformer compatibility (Chapter 8), explain the universal choice of three-phase transmission. The copper claim quantifies in four lines. Fix line voltage `VL`, transmitted power `P`, power factor, distance `l`, and allowed loss.

Single-phase (two wires): `I1 = P/(VL·pf)`, loss `2·I1^2·ρl/A1`. Three-phase star (three wires): `I3 = P/(√3·VL·pf) = I1/√3`, loss `3·I3^2·ρl/A3`. Equal loss at equal distance gives `A3 = A1/2` per conductor, so total metal `3·A3 = 1.5·A1` against single-phase `2·A1`: three-phase needs 0.75 of the copper (a 25 percent saving) at the same line voltage — the comparison must hold `VL` fixed, never 230 V against 400 V.

## 6.7 Deep dives


### 6.7.1 Single-phase versus three-phase conductor economy

Same 10 kW, same pf 0.8, same 400 V line voltage (the fixed-VL comparison Section 6.6 derives):
- Single-phase at 400 V: `I = 10000/(400 × 0.8) = 31.25 A` in each of two wires.
- Three-phase at 400 V line: `I_L = 10000/(√3 × 400 × 0.8) = 18.0422 A` in each of three wires.
Per Section 6.6, equal loss then needs half the cross-section per conductor in three-phase: total metal `3 × A/2 = 1.5A` against `2A` — three-phase carries the same load on 0.75 of the copper. (Comparing 230 V single-phase against 400 V three-phase, as careless texts do, credits the voltage change to the phase count; Section 6.6 warns against exactly that.)


### 6.7.2 Neutral current by phasor sum

Star load, four-wire. Phase currents (rms phasors, R reference): `I_R = 12∠0° A`, `I_Y = 8∠-120° A`, `I_B = 10∠120° A`. Neutral current is their phasor sum: `12 + 8(-0.5 - j0.866) + 10(-0.5 + j0.866) = 3 + j1.7320 A`. Magnitude: `3.4641 A`. Balanced currents would give zero neutral current. Unbalance of a few amperes per phase already drives neutral current. Neutral conductors are therefore sized and protected deliberately under the general circuit-conductor rule (Chapter 12, Section 12.4.2): protection rating above load current and below conductor damage current.

### 6.7.3 Pioneer spotlight: Westinghouse and Tesla

George Westinghouse backed polyphase AC commercially in the early 1890s. Tesla's motor patents gave it a practical load. Niagara-scale hydroelectric transmission proved long-distance AC economics. DC systems of the era could not transform voltage and lost the contest. Chapter 8 transformers are the enabling device in that story.

### 6.7.4 Common errors clinic

- **Mixing `V_L` with `I_ph`.** Pair line with line, phase with phase.
- **Using √3 formulas unbalanced.** Per-phase analysis only.
- **Forgetting neutral current.** Balanced formulas hide it; reality has it.
- **Wattmeter sign blindness.** Negative reading means reverse and subtract.
- **Sequence-free wiring.** Labels lie after maintenance. Verify rotation.




### 6.7.5 Concept check

**Q1.** Star line current equals? **Answer:** Phase current.
**Q2.** Delta branch voltage equals? **Answer:** Line voltage.
**Q3.** Balanced three-phase instantaneous power? **Answer:** Constant.
**Q4.** Two-wattmeter difference gives? **Answer:** Reactive-related quantity via tan φ formula.

### 6.7.6 Balanced star worked

**Worked Example 6.7 — per-phase reduction.**

**Problem:** 400 V line, star load, each phase `Z = 16 + j12 Ω` (magnitude 20 Ω, pf 0.8 lagging). Find the phase voltage, the phase current and the total power.

**Solution:**

1. Phase voltage: `Vph = 400/√3 = 230.9401 V`.

2. Phase current: `Iph = 230.9401/20 = 11.547 A`.

3. Star line current equals phase current: `IL = 11.547 A`.

```
Total power: P = 3 × Iph² × R = 3 × 133.3333 × 16 = 6400 W
```

4. Reactive power: `3 × Iph^2 × 12 = 4800 var`.

5. Apparent power: `√3 × 400 × 11.547 = 8000 VA`.

6. Every balanced problem reduces to one phase, then multiplies by three.

**Engineering check:** Cross-check by line formula: `√3 × 400 × 11.547 × 0.8 = 6400 W`. ✓

### 6.7.7 Balanced delta worked

**Worked Example 6.8 — delta branches.**

**Problem:** Same impedances (`|Z| = 20 Ω`) reconnected in delta across 400 V lines. Find the delta branch voltage, branch current, branch power and line current.

**Solution:**

1. Branch voltage: `Vbranch = VL = 400 V`.

2. Branch current: `400/20 = 20 A`.

3. Line current: `IL = √3 × 20 = 34.641 A`.

4. Power: `3 × 20^2 × 16 = 19200 W` — triple the star value at identical impedance.

5. Voltage applied per branch rises by √3 and branch current likewise, so power triples (`400/230.9401 = √3`).

6. Motors start star, run delta precisely to exploit that 3:1 step (Chapter 10).

7. Branch currents lag branch voltages by `atan(12/16) = 36.8699°` each.

8. Line current phasor is the difference of two branch currents, 30° displaced.

**Engineering check:** That 30° is geometry, not error. ✓

### 6.7.8 Two-wattmeter worked

**Worked Example 6.9 — readings from power and pf.**

**Problem:** Balanced load absorbs 6.4 kW at pf 0.8 lagging (φ = 36.8699°, tan φ = 0.75). Find both wattmeter readings W1 and W2.

**Solution:**

1. Sum of readings: `W1 + W2 = 6400 W`.

```
Difference: W2 - W1 = P·tanφ/√3 = 6400 × 0.75/1.7321 = 2771.2813 W
```

```
Solve: W2 = (6400 + 2771.2813)/2 = 4585.6406 W
W1 = 6400 − 4585.6406 = 1814.3594 W
```

2. Both positive: pf above 0.5 lagging.

3. At pf 0.5 exactly (φ = 60°), `W1 = VL·IL·cos90° = 0`. Below 0.5 lagging, W1 reads negative; reverse its leads and subtract the magnitude from W2.

4. Leading pf swaps which meter reads larger.

5. The ratio `tanφ = √3·(W2−W1)/(W1+W2)` recovers pf without any voltage measurement.

6. On four-wire unbalanced loads (loaded neutral) three single-phase wattmeters referenced to neutral are required instead; on three-wire unbalanced loads two wattmeters still total power correctly (only the tanφ recovery presumes balance).

**Engineering check:** Appendix B L9 performs this experiment with lamp loads. ✓

The two-wattmeter method assumes a three-wire system. On four-wire systems with loaded neutral, three wattmeters (or per-phase products) are required; two-wattmeter sums then mislead by the neutral-current voltage product term. Connection errors swap W1 and W2 roles and invert the leading/lagging conclusion while leaving total power correct. Mark the meter attached to the middle (common) conductor permanently. At pf below 0.5, one meter reads negative.

Reversing its connections is standard; forgetting the sign correction doubles the error instead of cancelling it. Instrument transformers multiply readings by their ratios; forgetting CT/VT factors is the largest magnification error in switchboard metering. Modern power analysers compute P, Q, pf and harmonics simultaneously from sampled waveforms, retiring manual wattmeter gymnastics in new labs. The two-wattmeter algebra remains core material because it teaches phasor power geometry.



### 6.7.9 Unbalanced star without neutral

Unbalanced star without neutral: the load neutral shifts from supply neutral. Phase voltages at the load become unequal even with balanced supply. Single-phase loads on different phases then see different voltages. That is why distribution uses four-wire systems: neutral clamps displacement to zero. Broken neutral in a four-wire system re-creates displacement violently.

Example: heavy load on R, light on B; B-phase voltage can approach line voltage. Protective devices and balanced phase allocation prevent appliance damage. Per-phase analysis with neutral current phasor sum (Section 6.7.2) handles normal cases. Three-wire unbalanced analysis uses two-wattmeter or mesh methods per phase pair.


### 6.7.10 Three-phase power triangle

`P = √3·VL·IL·cosφ`; `Q = √3·VL·IL·sinφ`; `S = √3·VL·IL`. The triangle scales identically from single-phase arithmetic. Capacitor banks per phase correct Q the same way as Chapter 5. Utility tariffs penalise lagging pf below contractual thresholds. Industrial correction therefore pays twice: lower current, avoided penalties. Delta-connected capacitor banks use smaller capacitances per var at line voltage. Star banks need three times the capacitance rating per unit for the same vars. Always verify bank voltage rating against connection: delta sees VL, star sees Vph.


### 6.7.11 Phase sequence detection

Sequence indicators use miniature three-phase RC networks: lamp brightness reveals order. Motor rotation test is the industrial detector: bump-start and observe shaft direction. Electronic sequence relays supervise continuously on critical drives. Reversed sequence on pumps runs them backwards: flow reverses, seals may cavitate. Reversed sequence on compressors can destroy them in seconds. Commissioning checklists therefore include a rotation verification step. Swapping any two supply leads restores correct sequence. Protective relays assume sequence may change after maintenance. So must engineers.

### 6.7.12 Open-delta (V-V) connection

**Worked Example 6.10 — two transformers carry three-phase load.**

**Problem:** A closed-delta bank rated 100 kVA loses one transformer. Open-delta operation continues supply with two units. Find the open-delta capacity available after losing one transformer.

**Solution:**

1. Capacity factor: `1/√3 = 0.5774`. Available output falls to `57.735 kVA`.

2. Each closed-delta unit is rated 100/3 = 33.3333 kVA. In open-delta service each surviving winding still carries the full line voltage times the full line current — its whole 33.3333 kVA rating — but the two units' complex powers stand ±30° about the bank phasor, so each unit's real delivery is `33.3333 × cos30° = 28.8675 kW` (per-unit pf 0.866) while the pair vector-sum to the 57.735 kVA of step 1. No unit is stranded under-loaded; the bank nonetheless loses 42.3 percent of closed-delta output — the geometric price of the missing limb.

3. Voltage regulation worsens and load-angle sensitivity grows, since the missing limb removes a stiffness path.

4. Open delta survives in rural distribution and emergency restoration because partial supply beats no supply.

5. Motors derate correspondingly; starting torque under open delta falls with available kVA stiffness.

6. Protection settings must adapt: mutual backup between remaining units changes fault shares.

**Engineering check:** State the 0.577 factor and the emergency-duty limitation together. Series 6.7.2 neutral-current arithmetic and this capacity question form a favourite pair. ✓


### 6.7.13 Per-unit quantities

Power engineers normalise every quantity to a chosen base: `pu value = actual/base`. Base VA is chosen once per zone; base voltage follows turns ratios; base current and impedance derive from those. Calculations become multiplication-light and machine-independent. A transformer impedance of 8 percent is 0.08 pu on its own base, whatever its kVA rating.

Chapter 8 percent impedance is per-unit thinking in embryo. Fault calculations in power-systems courses live entirely in per-unit. BEE scope: recognise pu statements and convert single values. Conversion rule: `pu_new = pu_old × (base_old/base_new)` for the same physical quantity, with VA and voltage bases changing together across transformers. Three-phase per-unit uses line quantities consistently; the √3 factors cancel by construction.






### 6.7.14 Delta-star conversion caution

Load-flow engineers convert delta loads to star equivalents for single-phase-equivalent network models. The conversion preserves line currents and total power, not branch quantities. Audit trail: line current magnitude, total P, total Q must match before and after conversion. Branch currents deliberately change meaning. Motor nameplates quote both connections with dual current ratings for this reason. Transformer vector groups (Section 8.8.11) embed conversion plus 30°-class phase shifts. Working method: convert, solve per-phase, convert back only if branch quantities are asked.

### 6.7.15 Delta load audit

**Worked Example 6.11 — branch versus line heating.**

**Problem:** Delta load, `|Z| = 20 Ω` per branch (16 + j12), 400 V lines (Example 6.8). Find the branch current and the branch power.

**Solution:**

1. Branch current: `400/20 = 20 A`. Branch power: `I^2R = 400 × 16 = 6400 W` per branch.

2. Total: `19200 W`. Line current: `34.641 A` (√3 × 20) — cables heat by line current, windings by branch current.

3. Fuse selection per line uses 34.641 A class; motor thermal models reconstruct branch stress internally.

4. Star reconnection of identical impedances drops total power to one-third: star at 400 V yields `6400 W` (Worked Example 6.7), while star at 415 V yields `6889 W` as in Worked Example 6.13. Connection is a power decision, not wiring taste.

**Engineering check:** Nameplate dual-voltage motors (230 Δ / 400 Y class) encode exactly this arithmetic in copper. ✓


### 6.7.16 Voltage dip on motor starting

Motor starting kVA dips bus voltage by roughly the fraction starting-kVA/fault-kVA (`ΔV/V ≈ S_start/S_fault`). Weak supplies dip deeply; utilities restrict DOL starting on feeders accordingly (Section 10.8.2 quantities). Star-delta, soft starters and drives are dip-management technologies as much as motor technologies. Sensitive loads (contactors, electronics) ride through dips per immunity curves; ASD ride-through settings are commissioning data. Voltage dip studies belong to power-quality engineering built on Chapter 6 phasors.


### 6.7.17 Sequence components (Fortescue)

Any unbalanced three-phase set decomposes into three balanced sets: positive sequence (R-Y-B rotation), negative sequence (R-B-Y rotation), and zero sequence (all in phase). Each set is solved with balanced formulas (Section 6.3 per-phase reduction) using sequence impedances of generators, transformers and lines. Negative-sequence currents spin induction rotors backward relative to the field, heating rotor bars at double frequency — the physical root of phase-loss protection urgency.

Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight. Fortescue's decomposition is superposition (Chapter 2) applied to phasor sets. That is the whole doorway into the method. BEE scope: name the three sets, their rotations, and the rotor-heating consequence. Numerical decomposition belongs to power-system analysis courses.

### 6.7.18 Two-wattmeter at pf 0.85

**Worked Example 6.12 — readings for the motor example.**

**Problem:** Balanced load on 415 V draws 28 A at pf 0.85 (delta-connected motor load); absorbed power is 17.1075 kW. Find both wattmeter readings for this load.

**Solution:**

1. `Load angle: φ = acos(0.85) = 31.7883°; tanφ = 0.6197`.

2. `Sum: W1 + W2 = 17107.5 W`.

3. Difference: `W2 − W1 = P·tanφ/√3 = 17107.5 × 0.6197/√3 = 6121.2 W`.

```
Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3 W
W1 = 17107.4658 − 11614.3403 = 5493.1 W
```

4. Both meters read positive: pf above 0.5 (Section 6.4 rules).

5. Bench parallel: Appendix B L9 lamp loads at lower voltage rehearse the same connection discipline. Meter-ratio multipliers (CT/VT) scale both readings identically, preserving the ratio — pf recovery survives instrument transformers.

6. Audit: `√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2/17107.5 = 0.6197 = tanφ` — the √3 belongs in the difference, and omitting it is the classic arithmetic trap in this calculation.

**Engineering check:** Both readings positive (pf above 0.5, lagging) and the step-6 ratio audit recovers `tanφ = 0.6197`. ✓


Two-wattmeter sums total power correctly on any three-wire load, balanced or not. The tanφ recovery, however, presumes balance. Unbalanced three-wire loads need per-phase products or a three-phase analyser. Four-wire loads add neutral-current products: three wattmeters (one per phase to neutral) are mandatory. Modern analysers sample all channels simultaneously and compute per-phase and total quantities — the algebraic traps of this section become firmware, but connection discipline (CT polarity, neutral reference) remains human responsibility.

### 6.7.19 Per-phase power audit

**Worked Example 6.13 — third route to the same watts.**

**Problem:** Star load of Worked Example 6.7 (per-phase 16 + j12 Ω) at 415 V. Find per-phase power by the voltage-squared form and the total three-phase power.

**Solution:**

1. Star load of Worked Example 6.7 (per-phase 16 + j12 Ω) at 415 V: per-phase power via voltage-squared form: `Pph = Vph^2·R/|Z|^2 = 239.6004^2 × 16/400`.

2. `Vph^2 = 415^2/3 = 57408.33`; per-phase P = `57408.33 × 16/400 = 2296.33 W`.

3. Three independent routes (line formula, I<sup>2</sup>R per phase, V<sup>2</sup>R/|Z|<sup>2</sup> per phase) converge — the audit habit this book teaches.

4. Reactive twin: `Qph = Vph^2·X/|Z|^2`, total likewise ×3.

**Engineering check:** Total: `3 × 2296.33 = 6889 W` (exactly 6889 W with unrounded intermediates). ✓ Matches the Worked Example 6.7 line-formula result scaled to 415 V. ✓

**Worked Example 6.14 — feeding a delta load through line impedance.** Every balanced example so far assumed `Zline = 0`; real feeders do not oblige, and the delta load then forces a `Δ→Y` conversion before the per-phase circuit exists.

**Problem:** A 400 V (line) balanced source feeds a balanced delta load (branch impedance `30 + j40 Ω`) through line impedance `0.5 + j1.5 Ω` per conductor. Find the line current, the load phase voltage, and the power delivered to the load.

**Solution:**

1. Convert the load: `ZY = ZΔ/3 = 10 + j13.3333 Ω` per phase (Section 2.7). The source phase voltage is `400/√3 = 230.9401 V`.

2. Per-phase loop: `Ztot = (0.5 + j1.5) + (10 + j13.3333) = 10.5 + j14.8333 Ω`, `|Ztot| = 18.173 Ω`. Line (phase) current: `I = 230.9401/18.173 = 12.7075 A`.

3. Load phase voltage: `Vph,load = I·|ZY| = 12.7075 × 16.6667 = 211.7915 V` — the line impedance has already dropped about 19 V per phase before the load sees anything.

4. Power to the load: `P = 3 × I^2 × 10 = 3 × 161.4802 × 10 = 4844.4071 W`. Line loss (`3 × I^2 × 0.5 = 242.2 W`) is spent delivering it: end-to-end efficiency `4844.4/(4844.4 + 242.2) = 95.24%`.

**Engineering check:** With `Zline = 0` the load would take `3 × (230.9401^2 × 10/277.7778) = 5760 W`; the feeder impedance both starves the load voltage and taxes the transfer — exactly why delta loads are never analysed from the source terminals alone. ✓

## 6.8 Chapter summary

- Star: `V_L = √3 V_ph`, `I_L = I_ph`. Delta: `V_L = V_ph`, `I_L = √3 I_ph`.
- Balanced power: `P = √3 V_L I_L cos φ = 3 V_ph I_ph cos φ`.
- Solve one phase, multiply power by three.
- Two wattmeters: sum is power; `tan φ = √3(W2 - W1)/(W1 + W2)`.

## 6.9 Problems

**Section A — conceptual.**
- **P6.1** A balanced star has phase voltage 240 V. Find line voltage. `[A]`
- **P6.2** A balanced delta at 400 V has 40 Ω per branch. Find phase current. `[A]`
- **P6.3** A balanced load takes `V_L = 230 V`, `I_L = 10 A` at unity pf. Find total power. `[A]`
- **P6.4** Find the phase angle for power factor 0.6. `[A]`
- **P6.5** At pf 0.5 lagging (φ = 60°), which wattmeter reads zero with the Section 6.4 connections, and why? `[A]`
- **P6.6** What is the neutral current in a balanced four-wire star load? State the phasor reason. `[A]`

**Section B — standard.**
- **P6.7** Balanced load: `V_L = 415 V`, `I_L = 30 A`, pf 0.85. Find power in kW. `[B]`
- **P6.8** Two wattmeters on a balanced load (W1 current coil in the R line, common Y node) read `W1 = 1200 W`, `W2 = 3600 W`. Find total power, power factor angle and pf. `[B]`
- **P6.9** A balanced delta branch (50 Ω) sits across 400 V. Find line current. `[B]`
- **P6.10** A balanced star has phase voltage 415 V. Find line voltage. `[B]`
- **P6.11** Find apparent power in kVA for `V_L = 400 V`, `I_L = 25 A` balanced. `[B]`
- **P6.12** Open-delta bank: two single-phase transformers each rated 10 kVA are connected V–V. Find the three-phase bank capacity. `[B]`
- **P6.13** Unbalanced star line currents: `IA = 10∠0° A`, `IB = 10∠−120° A`, `IC = 5∠120° A`. Find the neutral current magnitude. `[B]`
- **P6.14** Floating neutral: balanced 230 V phases feed `ZA = 10 Ω`, `ZB = 10 Ω`, `ZC = 20 Ω` (resistive). Find the neutral displacement voltage by Millman's formula. `[B]`

**Section C — extension.**
- **P6.15** A single-phase 5 kW load (pf 0.8) connects between one phase (230 V to neutral) and neutral. Find current in that phase conductor due to this load alone. `[C]`
- **P6.16** Two wattmeters on a balanced load have `V_L I_L = 8000` and pf 0.6. Find both readings and their sum. `[C]`
- **P6.17** A balanced star load totals 20 kW at pf 0.8 with `V_ph = 230 V`. Find phase (line) current. `[C]`
- **P6.18** Derive `VL = √3·Vph∠30°` (relative to VR) by phasor subtraction for R–Y–B sequence, and give VL for Vph = 230 V. `[C]`
- **P6.19** Design: find the line current for a 100 kW three-phase load at 400 V, pf 0.8. `[C]`

Answers to all problems are in Appendix C.
