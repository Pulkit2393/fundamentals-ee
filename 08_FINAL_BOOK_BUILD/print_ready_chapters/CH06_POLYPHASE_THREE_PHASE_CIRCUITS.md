# Chapter 6 — Polyphase and Three-Phase Circuits

Three-phase systems, line/phase relations, balanced power. — phase sequence, two-wattmeter theory. `[Advanced Extension]` — per-phase reduction and unbalanced-load awareness.

### Why This Matters

The world's grids settled on three phases displaced by 120° for one decisive reason: instantaneous power stays constant. A single-phase motor's torque pulsates at twice supply frequency; a three-phase motor's does not, so shafts run smooth and bearings live longer. The same three wires also carry more power with far less copper than three separate single-phase circuits, which is why transmission and industrial motors standardised this way. This chapter develops the balanced-system algebra: line and phase quantities, star and delta, and two-wattmeter measurement, the daily tools of the generation engineer.

## 6.0 Three waves, one machine

A three-phase alternator carries three windings displaced by 120 electrical degrees. Each winding induces a sinusoid of equal magnitude. The three waves are offset by one third of a cycle. Together they deliver smoother power than any single phase. Instantaneous three-phase power of a balanced load is constant in time. That constancy is why heavy industry motors are three-phase. This chapter analyses balanced systems completely. Unbalanced systems are flagged where they change practice.

Phase sequence names the order in which phases peak. The standard sequence is R-Y-B (or A-B-C). Reversing any two leads reverses motor rotation (Section 6.6.9; Chapter 10, Section 10.1). Sequence is therefore a wiring fact, not a detail.

## 6.1 Star connection

In star (Y), one end of each winding joins at a neutral point `N`. Line conductors leave the three free ends. Line voltage is voltage between two lines. Phase voltage is voltage from line to neutral.

For balanced voltages at 120 degrees apart:

```
V_line = √3 × V_phase
I_line = I_phase
```

**Worked Example 6.1 — star voltages.**

**Problem:** Phase voltage is 230 V rms. Find the line voltage.

```
star source: R, Y, B windings from centre n; phase voltage VRN = 230 V
line voltage VRY = VR − VY (phasor subtraction, √3∠30°)
```

Plan: phasor difference of two 120°-apart phase voltages.


**Solution:**

1. Line voltage is `√3 × 230 = 398 V`.

2. That is why Indian low-voltage distribution is quoted as 230/400 V.

**Engineering check:** Phase is to neutral. Line is line to line. ✓

**Derivation (line voltage from phase voltages).** With `VR = Vph∠0°`, `VY = Vph∠−120°`, `VB = Vph∠+120°` (balanced positive sequence), subtract phasors: `VRY = VR − VY = Vph·(1 − (−0.5 − j0.866)) = Vph·(1.5 + j0.866) = √3·Vph∠30°`. Magnitude √3 times phase voltage, leading the R-phase voltage by 30° — the origin of every 30° in two-wattmeter work (Section 6.4). Similarly `VYB = √3·Vph∠−90°` and `VBR = √3·Vph∠150°`.

**Common trap:** VRY magnitude √3·Vph with +30° shift — forgetting the angle loses the next chapter. (See also the Common Errors Clinic, Section 6.9.)

![Figure 6.1: Three-phase waveforms](../../06_BOOK_ASSETS/figures/fig09_three_phase_waves.png)


## 6.2 Delta connection

In delta (Δ), windings join end-to-end in a ring. No neutral is needed. Each delta branch sits directly across a line voltage.

```
V_line = V_phase
I_line = √3 × I_phase
```

**Worked Example 6.2 — delta currents.**

**Problem:** A delta branch carries 10 A. Find the line current.

```
delta branches R–Y, Y–B, B–R; one branch current given as 10 A
line current = phasor difference of two branch currents (√3×)
```

Plan: balanced delta: IL = √3·Iph, shifted 30°.


**Solution:**

1. Line current is `√3 × 10 = 17.3 A`.

2. Line current exceeds phase current by √3.

**Engineering check:** Branch voltage equals line voltage with no √3 factor. ✓

**Common trap:** delta line current = √3 × branch current (balanced only). (See also the Common Errors Clinic, Section 6.9.)

![Figure 6.2: Two-wattmeter connection](../../06_BOOK_ASSETS/figures/fig15_two_wattmeter.png)


## 6.3 Balanced three-phase power

**Proof that instantaneous total power is constant (balanced load).** Let each phase voltage and current share the same power-factor angle `φ` (current lagging its own phase voltage). One phase's instantaneous power pulsates:

```
p_R(t) = Vph·Iph·[cos φ + cos(2ωt − φ)]
p_Y(t) = Vph·Iph·[cos φ + cos(2ωt − φ − 240°)]
p_B(t) = Vph·Iph·[cos φ + cos(2ωt − φ + 240°)]
```

The three pulsating terms are the same cosine sampled at 120° intervals in its `2ωt` argument. They cancel identically because `cos(α − 120°) + cos(α + 120°) = −cos α` for every `α` (expand with the cosine addition law, or note that three unit vectors at 120° sum to zero). Hence at every instant

```
p_3φ(t) = p_R + p_Y + p_B = 3·Vph·Iph·cos φ = constant
```

Plain picture: while each phase throbs between delivering and absorbing twice per cycle, the three phases take turns handing energy to the shaft — total torque never pulses. That is the deepest reason three-phase won the grid (Section 6.0), and it is also why a single-phase motor needs a starting trick while a three-phase motor self-starts.

Total power is three times per-phase power:

```
P = 3 V_ph I_ph cos φ = √3 V_L I_L cos φ
Q = √3 V_L I_L sin φ
S = √3 V_L I_L
```

Either line or phase values may be used, with matching current. Mixing `V_L` with `I_ph` is the classic trap. Per-phase analysis reduces any balanced problem to Chapter 4. Solve one phase. Multiply power by three. Done.

**Worked Example 6.3 — balanced load power.**

**Problem:** `V_L = 400 V`, `I_L = 20 A`, power factor 0.8 lagging. Find the total power absorbed by the load.

```
balanced load on 400 V lines, IL = 20 A, pf 0.8 lagging
P = √3·VL·IL·cosφ; cross-check per phase (VL/√3)
```

Plan: line formula, then per-phase audit.


**Solution:**

1. `P = √3 × 400 × 20 × 0.8 = 11100 W ≈ 11.1 kW`.

2. *Check per phase:* `V_ph = 400/√3 = 231 V`, `I_ph = I_L = 20 A` (star).

**Engineering check:** `3 × 231 × 20 × 0.8 = 11100 W` ✓

**Common trap:** mixing VL with Iph in √3·VL·IL — pairs must match (line-line or phase-phase). (See also the Common Errors Clinic, Section 6.9.)

## 6.4 The two-wattmeter method

Two wattmeters measure three-phase power with any load connection. Each wattmeter sees one line voltage and one line current. With the standard connections (W1: current coil in the R line, pressure coil across R–Y; W2: current coil in the B line, pressure coil across B–Y; Y is the common potential node):

```
W1 = V_L I_L cos(30° + φ)
W2 = V_L I_L cos(30° - φ)
W1 + W2 = P_total
tan φ = √3 (W2 - W1) / (W1 + W2)
```

W1 (the R-line meter) reverses (reads negative) when `φ > 60°` lagging, i.e. pf below 0.5 lagging. Reverse its connections to read magnitude, then subtract it from W2 — or equivalently keep the signed (negative) W1 in the sum and difference formulas above. Appendix B L9 turns this theory into bench procedure.

**Worked Example 6.4 — wattmeter pair.**

**Problem:** Balanced three-phase load on a `V_L = 400 V` line with `I_L = 20 A` at pf 0.8. Find both wattmeter readings.

```
two wattmeters: W1 current coil in R line, pressure coil R–Y;
W2 current coil in B line, pressure coil B–Y (common Y)
use W1 = VL·IL·cos(30°+φ), W2 = VL·IL·cos(30°−φ)
```

Plan: readings from the balanced formulas; sum must equal Ex. 6.3 power.


**Solution:**

1. Apparent power: `VL·IL = 400 × 20 = 8000 VA`; from pf = 0.8, `φ = cos^-1(0.8) = 36.87°`.

```
W1 = 8000 cos(30° + 36.9°) = 8000 cos(66.9°) = 3140 W
```

```
W2 = 8000 cos(30° - 36.9°) = 8000 cos(-6.8699°) = 7940 W
```

2. Sum: `11100 W`, matching Worked Example 6.3.

```
Difference check: √3 × (W2 − W1)/(W1 + W2) = √3 × (7940 − 3140)/11100 =
0.75
```

**Engineering check:** `tan^-1(0.75) = 36.9°`; both readings are positive because pf exceeds 0.5 lagging. ✓

**General proof first (Blondel's theorem, any 3-wire load).** The two-wattmeter result is far more general than the balanced formulas below. Take *any* three-wire load — balanced or unbalanced, linear or nonlinear — with no neutral conductor. KCL at the load star point forces `i_Y = −(i_R + i_B)` at every instant. Instantaneous power absorbed is

```
p(t) = v_R·i_R + v_Y·i_Y + v_B·i_B
     = v_R·i_R − v_Y·(i_R + i_B) + v_B·i_B
     = (v_R − v_Y)·i_R + (v_B − v_Y)·i_B
     = v_RY·i_R + v_BY·i_B
```

Exactly two wattmeters — current coil in R with pressure coil across R–Y, current coil in B with pressure coil across B–Y — measure those two products, and cycle-averaging preserves the sum. Therefore `W1 + W2 = P_total` **unconditionally for any 3-wire load**. Contrast the domains, because they differ:

- `W1 + W2 = P_total` — valid for any 3-wire load (balanced or unbalanced, sinusoidal or distorted).
- `tan φ = √3·(W2 − W1)/(W1 + W2)` — valid **only** for balanced sinusoidal loads, with the meter roles of Section 6.4 and R–Y–B sequence, because the derivation below assumes one `φ` shared by all phases.

Believing the second formula on an unbalanced load is a classic commissioning error.

### Core Derivation — two-wattmeter proof for a balanced load

Two wattmeters measure three-phase power with no neutral wire. The connections used here are: W1 has its current coil in the R line and its pressure coil across R–Y; W2 has its current coil in the B line and its pressure coil across B–Y. Phase Y is the common potential node for both pressure coils. A wattmeter reads the real part of its pressure-coil voltage phasor times the conjugate of its current-coil current phasor.

1. Take positive (R–Y–B) sequence with phase voltages `V_R = Vph∠0°`, `V_Y = Vph∠−120°`, `V_B = Vph∠+120°`, where `Vph = VL/√3`. Subtracting phasors: `V_RY = V_R − V_Y = √3·Vph∠30°` (30° ahead of `V_R`), and `V_BY = V_B − V_Y = √3·Vph∠90°` (30° behind `V_B`).

2. For a balanced lagging load each line current lags its own phase voltage by φ: `I_R = IL∠−φ`, `I_B = IL∠(120° − φ)`. W1 multiplies `V_RY` (at +30°) by the conjugate of `I_R`, so the angle between the multiplied phasors is `(30° + φ)`: `W1 = Re{V_RY·I_R*} = VL·IL·cos(30° + φ)`.

3. W2 multiplies `V_BY` (at +90°) by the conjugate of `I_B` (at `120° − φ`): the angle is `(30° − φ)`, so `W2 = Re{V_BY·I_B*} = VL·IL·cos(30° − φ)`. For lagging loads W2 reads larger; for leading loads the inequality reverses.

4. Add the readings: `W1 + W2 = VL·IL·[cos(30° + φ) + cos(30° − φ)] = VL·IL·2cos30°·cosφ = √3·VL·IL·cosφ`, which is exactly the total three-phase power `P`.

5. Subtract: `W2 − W1 = VL·IL·2sin30°·sinφ = VL·IL·sinφ`. Dividing by the sum gives `(W2 − W1)/(W1 + W2) = tanφ/√3`, hence `tanφ = √3·(W2 − W1)/(W1 + W2)`.

6. When `φ > 60°` lagging (pf below 0.5), `cos(30° + φ)` turns negative and W1 reads backwards; reverse its connections to read the magnitude, then subtract that magnitude from W2 — equivalently, keep the signed W1 in steps 4 and 5.

Labelling discipline: state which line each meter sits in and which phase is common before writing any formula. Swapping the meter labels swaps the sign of the difference.

**Common trap:** swapping W1/W2 roles flips the sign of tanφ. (See also the Common Errors Clinic, Section 6.9.)

## 6.5 Unbalanced loads: awareness `[Advanced Extension]`

Real feeders are never perfectly balanced. Neutral current then flows in four-wire star systems. Per-phase analysis still works phase by phase with neutral shift accounted. Delta unbalanced loads hide neutral issues but stress individual branches. This book solves balanced cases fully and flags unbalanced practice. General circuit sizing and protection are treated in Chapter 12, Sections 12.4.1–12.4.2; neutral sizing for unbalance and load-balancing practice are beyond this chapter's balanced scope. Never apply `√3 V_L I_L` formulas to unbalanced loads without per-phase checks.

**Millman's theorem (floating neutral).** For an unbalanced star load whose neutral is NOT wired to the source neutral, the load-star point N shifts by `VNn = (VA/ZA + VB/ZB + VC/ZC) / (1/ZA + 1/ZB + 1/ZC)` (admittance-weighted average of source phase voltages). Each load then sees `VA − VNn` etc., not the nominal phase voltage — the mechanism behind neutral-displacement overvoltage on one phase when another phase opens.

**Worked Example 6.5 — floating-neutral shift.**

**Problem:** Balanced 230 V phase source (phases to source neutral) feeds an unbalanced star load `ZA = 10 Ω`, `ZB = 20 Ω`, `ZC = 30 Ω` with floating neutral. Find the neutral displacement voltage and the three load currents.

```
balanced 230 V source phases to source neutral n; star load ZA=10,
ZB=20, ZC=30 Ω
load neutral N NOT wired to n (floating): Millman shift VNn
```

Plan: admittance-weighted average for VNn, then per-phase voltages.


**Solution:**

1. Admittances: `1/10 = 0.1`, `1/20 = 0.05`, `1/30 = 0.0333 S`; sum `0.1833 S`.

2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9593) + (−3.8333 + j6.6395) = 13.4 − j3.3198`.

3. `VNn = (13.4 − j3.3198)/0.1833 = 73.2 − j18.1 = 75.4∠−13.9° V`.

4. Load currents (phase voltage minus VNn, over each impedance): `IA = (230 − 73.2 + j18.1)/10 = 15.7 + j1.8108 = 15.786∠6.5869° A`; `IB = (230∠−120° − VNn)/20 = (−115 − j199 − 73.2 + j18.1)/20 = −9.4091 − j9.0539 = 13.1∠−136° A`; `IC = (230∠120° − VNn)/30 = (−115 + j199 − 73.2 + j18.1)/30 = −6.2727 + j7.2431 = 9.5817∠131° A`.

**Engineering check:** Sum `IA + IB + IC = (15.7 − 9.4091 − 6.2727) + j(1.8108 − 9.0539 + 7.2431) = 0 + j0` — with a floating neutral the three currents must sum to zero, and they do. ✓

**Common trap:** assuming VNn = 0 (solid neutral) for the floating-neutral load. (See also the Common Errors Clinic, Section 6.9.)

## 6.6 Why three phases save copper

For the same transmitted power, distance and loss limits, a three-phase system needs less conductor metal than a single-phase system. Constant instantaneous power also removes torque pulsation in motors. Those two advantages, plus transformer compatibility (Chapter 8), explain the universal choice of three-phase transmission. The copper claim quantifies in four lines. Fix line voltage `VL`, transmitted power `P`, power factor, distance `l`, and allowed loss.

Single-phase (two wires): `I1 = P/(VL·pf)`, loss `2·I1^2·ρl/A1`. Three-phase star (three wires): `I3 = P/(√3·VL·pf) = I1/√3`, loss `3·I3^2·ρl/A3`. Equal loss at equal distance gives `A3 = A1/2` per conductor, so total metal `3·A3 = 1.5·A1` against single-phase `2·A1`: three-phase needs 0.75 of the copper (a 25 percent saving) at the same line voltage — the comparison must hold `VL` fixed, never 230 V against 400 V.



### 6.6.1 Neutral current by phasor sum

Star load, four-wire. Phase currents (rms phasors, R reference): `I_R = 12∠0° A`, `I_Y = 8∠-120° A`, `I_B = 10∠120° A`. Neutral current is their phasor sum: `12 + 8(-0.5 - j0.866) + 10(-0.5 + j0.866) = 3 + j1.7320 A`. Magnitude: `3.4641 A`. Balanced currents would give zero neutral current. Unbalance of a few amperes per phase already drives neutral current. Neutral conductors are therefore sized and protected deliberately under the general circuit-conductor rule (Chapter 12, Section 12.4.2): protection rating above load current and below conductor damage current.

### 6.6.2 Pioneer spotlight: Westinghouse and Tesla

George Westinghouse backed polyphase AC commercially in the early 1890s. Tesla's motor patents gave it a practical load. Niagara-scale hydroelectric transmission proved long-distance AC economics. DC systems of the era could not transform voltage and lost the contest. Chapter 8 transformers are the enabling device in that story.

### 6.6.3 Concept check

**Q1.** Star line current equals? **Answer:** Phase current.
**Q2.** Delta branch voltage equals? **Answer:** Line voltage.
**Q3.** Balanced three-phase instantaneous power? **Answer:** Constant.
**Q4.** Two-wattmeter difference gives? **Answer:** Reactive-related quantity via tan φ formula.

### 6.6.4 Balanced star worked

**Worked Example 6.6 — per-phase reduction (compact drill).**

**Problem:** 400 V line, star load, `Z = 16 + j12 Ω` per phase. Find phase voltage, phase current, total power.

```
400 V line star load, Z = 16 + j12 Ω per phase to load neutral
per-phase reduction: Vph = 400/√3, Iph = Vph/|Z|
```

Plan: solve one phase (Chapter 4), triple the power.


**Answer:** `Vph = 231 V`; `Iph = IL = 11.547 A`; `P = 6400 W`, `Q = 4800 var`, `S = 8000 VA` (line-formula cross-check agrees).

**Engineering check:** Every balanced problem reduces to one phase, then ×3.
### 6.6.5 Balanced delta worked

**Comparison — same impedances, star vs delta.** Worked Example 6.6 solved `16 + j12 Ω` per branch in star at 400 V lines: branch voltage 230.94 V, line current 11.55 A, total 6400 W. Reconnect the identical branches in delta at the same 400 V lines: branch voltage rises to 400 V (×√3), branch current to 20 A (×√3), total power triples to 19200 W and line current triples to 34.64 A. Delta-vs-star is a ×3 power decision at fixed line voltage — state the connection with every three-phase power figure (Worked Example 6.9 prices the branch/line heating split).

### 6.6.6 Two-wattmeter worked

**Common trap:** solving one phase with VL instead of Vph = VL/√3. (See also the Common Errors Clinic, Section 6.9.)

**Worked Example 6.7 — readings from power and pf (compact drill).**

**Problem:** Balanced load absorbs 6.4 kW at pf 0.8 lagging (tanφ = 0.75). Find W1, W2.

```
balanced load, P = 6.4 kW, pf 0.8 lagging (φ: tanφ = 0.75)
find W1, W2 from sum and difference formulas (Section 6.4 roles)
```

Plan: W1+W2 = P; tanφ difference splits them.


**Answer:** `W1 + W2 = 6400 W`; `W2 − W1 = P·tanφ/√3 = 2770 W` → `W2 = 4590 W`, `W1 = 1810 W`. At pf 0.5, W1 = 0; below 0.5 lagging W1 reads negative (reverse leads, subtract magnitude). `tanφ = √3(W2−W1)/(W1+W2)` recovers pf with no voltage measurement.

**Engineering check:** Four-wire unbalanced loads need three wattmeters; two-wattmeter sums still total three-wire unbalanced power.
### 6.6.7 Unbalanced star without neutral

Unbalanced star without neutral: the load neutral shifts from supply neutral. Phase voltages at the load become unequal even with balanced supply. Single-phase loads on different phases then see different voltages. That is why distribution uses four-wire systems: neutral clamps displacement to zero. Broken neutral in a four-wire system re-creates displacement violently.

Example: heavy load on R, light on B; B-phase voltage can approach line voltage. Protective devices and balanced phase allocation prevent appliance damage. Per-phase analysis with neutral current phasor sum (Section 6.6.1) handles normal cases. Three-wire unbalanced analysis uses two-wattmeter or mesh methods per phase pair.


### 6.6.8 Three-phase power triangle

`P = √3·VL·IL·cosφ`; `Q = √3·VL·IL·sinφ`; `S = √3·VL·IL`. The triangle scales identically from single-phase arithmetic. Capacitor banks per phase correct Q the same way as Chapter 5. Utility tariffs penalise lagging pf below contractual thresholds. Industrial correction therefore pays twice: lower current, avoided penalties. Delta-connected capacitor banks use smaller capacitances per var at line voltage. Star banks need three times the capacitance rating per unit for the same vars. Always verify bank voltage rating against connection: delta sees VL, star sees Vph.


### 6.6.9 Phase sequence detection

Sequence indicators use miniature three-phase RC networks: lamp brightness reveals order. Motor rotation test is the industrial detector: bump-start and observe shaft direction. Electronic sequence relays supervise continuously on critical drives. Reversed sequence on pumps runs them backwards: flow reverses, seals may cavitate. Reversed sequence on compressors can destroy them in seconds. Commissioning checklists therefore include a rotation verification step. Swapping any two supply leads restores correct sequence. Protective relays assume sequence may change after maintenance. So must engineers.

### 6.6.10 Open-delta (V-V) connection

**Common trap:** using tanφ formula on unbalanced readings (valid only balanced). (See also the Common Errors Clinic, Section 6.9.)

**Worked Example 6.8 — two transformers carry three-phase load (compact drill).**

**Problem:** Closed-delta 100 kVA bank loses one transformer. Open-delta capacity and per-unit real powers at 0.8 lagging pf.

```
closed-delta bank 100 kVA (three units) loses one → open-delta (V–V) on
two units
capacity falls to 57.7% at same loading; per-unit powers at 0.8 lagging
```

Plan: open-delta total = √3 ratio; unit powers by cos(30°±φ).


**Answer:** Capacity `100/√3 = 57.735 kVA`. Each surviving unit (33.3 kVA) delivers `33.3·cos(30° ± φ)`: at φ = 36.87°, `13.09 kW` and `33.09 kW`, total `46.19 kW`.

**Engineering check:** State the 0.577 factor and emergency-duty limitation together.
### 6.6.11 Delta-star conversion caution

Load-flow engineers convert delta loads to star equivalents for single-phase-equivalent network models. The conversion preserves line currents and total power, not branch quantities. Audit trail: line current magnitude, total P, total Q must match before and after conversion. Branch currents deliberately change meaning. Motor nameplates quote both connections with dual current ratings for this reason. Transformer vector groups (Section 8.7.10) embed conversion plus 30°-class phase shifts. Working method: convert, solve per-phase, convert back only if branch quantities are asked.

### 6.6.12 Delta load audit

**Common trap:** open-delta unit loading at non-unity pf: cos(30° ± φ) per unit, not cos30° flat. (See also the Common Errors Clinic, Section 6.9.)

**Worked Example 6.9 — branch versus line heating (compact drill).**

**Problem:** Delta `Z = 15 + j20 Ω`/branch at 400 V lines. Branch/line currents and powers; then one branch fused open.

```
delta load Z = 15 + j20 Ω per branch across 400 V lines
then one branch fused open: line currents unbalance (neutral-free delta)
```

Plan: branch currents first; open-branch case by surviving two branches.


**Answer:** Balanced: branch `16 A`, `3840 W`/branch, total `11520 W`, line `27.713 A`. One branch open: total `7680 W`; common line stays `27.713 A`, other lines `16 A` (balance-based protection from total power reads only 13.86 A). Star reconnect: one-third power.

**Engineering check:** Cables heat by line current, windings by branch current.
### 6.6.13 Voltage dip on motor starting

Motor starting kVA dips bus voltage by roughly the fraction starting-kVA/fault-kVA (`ΔV/V ≈ S_start/S_fault`). Weak supplies dip deeply; utilities restrict DOL starting on feeders accordingly (Section 10.7.2 quantities). Star-delta, soft starters and drives are dip-management technologies as much as motor technologies. Sensitive loads (contactors, electronics) ride through dips per immunity curves; ASD ride-through settings are commissioning data. Voltage dip studies belong to power-quality engineering built on Chapter 6 phasors.

**Common trap:** after a delta branch opens, the common line current does not rise by √3 — it stays balanced-valued. (See also the Common Errors Clinic, Section 6.9.)

## 6.7 Per-unit quantities

Power engineers normalise every quantity to a chosen base: `pu value = actual/base`. Base VA is chosen once per zone; base voltage follows turns ratios; base current and impedance derive from those. Calculations become multiplication-light and machine-independent. A transformer impedance of 8 percent is 0.08 pu on its own base, whatever its kVA rating.

Chapter 8 percent impedance is per-unit thinking in embryo. Fault calculations in power-systems courses live entirely in per-unit. BEE scope: recognise pu statements and convert single values. Conversion rule: `pu_new = pu_old × (base_old/base_new)` for the same physical quantity, with VA and voltage bases changing together across transformers. Three-phase per-unit uses line quantities consistently; the √3 factors cancel by construction.

**Worked Example 6.10 — one impedance, two bases.**

```
50 kVA transformer, Z = 8% on own base
same iron on 100 kVA base: pu scales inversely with base VA
```

Plan: pu<sub>new</sub> = 0.08 × (100/50) — only the ruler changed. A 50 kVA transformer has 8 percent impedance on its own base. On a 100 kVA base (same voltage base, carried through the turns ratio) its per-unit impedance is `0.08 × (100/50) = 0.16 pu`. Nothing physical changed; only the ruler did.

Fault current on the 400 V side (base current `100000/(√3 × 400) = 144.34 A` on 100 kVA) is then `144.34/0.16 = 902 A` — the same prospective current the 50 kVA unit gives as `72.17/0.08 = 902 A` on its own base. Per-unit values always travel with their VA base; quoting `0.16 pu` without it is the standard base-confusion trap.

## 6.8 Sequence components (Fortescue)

Any unbalanced three-phase set decomposes into three balanced sets: positive sequence (R-Y-B rotation), negative sequence (R-B-Y rotation), and zero sequence (all in phase). Each set is solved with balanced formulas (Section 6.3 per-phase reduction) using sequence impedances of generators, transformers and lines. Negative-sequence currents spin induction rotors backward relative to the field, heating rotor bars at double frequency — the physical root of phase-loss protection urgency. Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.

**Worked Example 6.11 — sequence components of a sagged phase.**

```
sequence sets: Van = 230∠0°, Vbn = 230∠−120°, Vcn = 200∠120° V (sagged
phase C)
decompose with a = e^(j120°): V0, V1, V2 formulas
```

Plan: apply the three Fortescue formulas directly. `Van = 230∠0°`, `Vbn = 230∠−120°`, `Vcn = 200∠120°` V. With `a = e^{j120°}`: `V0 = (Van+Vbn+Vcn)/3 = 10.00∠−60° V`; `V1 = (Van+aVbn+a^2Vcn)/3 = 220∠0° V`; `V2 = (Van+a^2Vbn+aVcn)/3 = 10.00∠60° V`.

A 30 V sag on one phase costs 10 V of positive-sequence voltage and creates 10 V each of zero- and negative-sequence voltage — negative sequence is why one-phasing overheats rotors: it drives a backward-rotating field against the rotor while the relay sees only 10 V of it. Fortescue's decomposition is superposition (Chapter 2) applied to phasor sets. That is the whole doorway into the method. BEE scope: name the three sets, their rotations, and the rotor-heating consequence. Numerical decomposition belongs to power-system analysis courses.

**Common trap:** sequence magnitudes from a sag: V0 and V2 equal here only because the sag pattern is symmetric — check, do not assume. (See also the Common Errors Clinic, Section 6.9.)

## 6.9 Common errors clinic

- **Mixing `V_L` with `I_ph`.** Pair line with line, phase with phase.
- **Using √3 formulas unbalanced.** Per-phase analysis only.
- **Forgetting neutral current.** Balanced formulas hide it; reality has it.
- **Wattmeter sign blindness.** Negative reading means reverse and subtract.
- **Sequence-free wiring.** Labels lie after maintenance. Verify rotation.





## 6.10 Chapter summary

- Star: `V_L = √3 V_ph`, `I_L = I_ph`. Delta: `V_L = V_ph`, `I_L = √3 I_ph`.
- Balanced power: `P = √3 V_L I_L cos φ = 3 V_ph I_ph cos φ`.
- Solve one phase, multiply power by three.
- Two wattmeters: sum is power; `tan φ = √3(W2 - W1)/(W1 + W2)`.

## 6.11 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P6.1** A balanced star has phase voltage 240 V. Find line voltage. `[A]`
- **P6.2** A balanced delta at 400 V has 40 Ω per branch. Find phase current. `[A]`
- **P6.3** A balanced load takes `V_L = 230 V`, `I_L = 10 A` at unity pf. Find total power. `[A]`
- **P6.4** At pf 0.5 lagging (φ = 60°), which wattmeter reads zero with the Section 6.4 connections, and why? `[A]`
- **P6.5** What is the neutral current in a balanced four-wire star load? State the phasor reason. `[A]`

**Section B — standard.**
- **P6.6** Balanced load: `V_L = 415 V`, `I_L = 30 A`, pf 0.85. Find power in kW. `[B]`
### Tier B — Standard university mastery `[B]`

- **P6.7** Two wattmeters on a balanced load (W1 current coil in the R line, common Y node) read `W1 = 1200 W`, `W2 = 3600 W`. Find total power, power factor angle and pf. `[B]`
- **P6.8** A balanced delta branch (50 Ω) sits across 400 V. Find line current. `[B]`
- **P6.9** Find apparent power in kVA for `V_L = 400 V`, `I_L = 25 A` balanced. `[B]`
- **P6.10** Open-delta bank: two single-phase transformers each rated 10 kVA are connected V–V. Find the three-phase bank capacity. `[B]`
- **P6.11** Unbalanced star line currents: `IA = 10∠0° A`, `IB = 10∠−120° A`, `IC = 5∠120° A`. Find the neutral current magnitude. `[B]`
- **P6.12** Floating neutral: balanced 230 V phases feed `ZA = 10 Ω`, `ZB = 10 Ω`, `ZC = 20 Ω` (resistive). Find the neutral displacement voltage by Millman's formula. `[B]`

**Section C — extension.**
- **P6.13** A single-phase 5 kW load (pf 0.8) connects between one phase (230 V to neutral) and neutral. Find current in that phase conductor due to this load alone. `[C]`
- **P6.14** Two wattmeters on a balanced load have `V_L I_L = 8000` and pf 0.6. Find both readings and their sum. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P6.15** A balanced star load totals 20 kW at pf 0.8 with `V_ph = 230 V`. Find phase (line) current. `[C]`
- **P6.16** Derive `VL = √3·Vph∠30°` (relative to VR) by phasor subtraction for R–Y–B sequence, and give VL for Vph = 230 V. `[C]`
- **P6.17** Design: find the line current for a 100 kW three-phase load at 400 V, pf 0.8. `[C]`

- **P6.18** Open-delta bank: two 20 kVA units supply a 0.8 pf lagging load. Find each unit's real power, total real power and bank kVA capacity. `[C]`
- **P6.19** Per-unit fault level: a 5 MVA transformer (132/11 kV) has 10% impedance on its own base. On a 100 MVA base (11 kV), find the per-unit impedance, the three-phase fault MVA at the 11 kV bus, and the fault current in amperes. `[C]`
- **P6.20** Symmetrical components: a sagged set reads `Van = 230∠0°`, `Vbn = 230∠−120°`, `Vcn = 170∠120°` V. Find `V0`, `V1`, `V2` with `a = e^(j120°)`, and state which sequence a phase-to-earth fault primarily excites. `[C]`
- **P6.21** Floating-neutral star load (no neutral conductor): `Za = Zb = 20 + j15 Ω`, `Zc = 40 + j30 Ω` on 230 V phase voltages. Find VNn, the three phase currents and total power (Millman). `[C]`
Answers to all problems are in Appendix C.


