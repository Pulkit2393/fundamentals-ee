# Chapter 6 — Polyphase and Three-Phase Circuits

Three-phase systems, line/phase relations, balanced power. — phase sequence, two-wattmeter theory. `[Advanced Extension]` — per-phase reduction and unbalanced-load awareness.

### Why This Matters

The world's grids settled on three phases displaced by 120° for one decisive reason: instantaneous power stays constant. A single-phase motor's torque pulsates at twice supply frequency; a three-phase motor's does not, so shafts run smooth and bearings live longer. The same three wires also carry more power with far less copper than three separate single-phase circuits, which is why transmission and industrial motors standardised this way. This chapter develops the balanced-system algebra: line and phase quantities, star and delta, and two-wattmeter measurement, the daily tools of the generation engineer.

## 6.0 Three waves, one machine

A three-phase alternator carries three windings displaced by 120 electrical degrees.
Each winding induces a sinusoid of equal magnitude.
The three waves are offset by one third of a cycle.
Together they deliver smoother power than any single phase.
Instantaneous three-phase power of a balanced load is constant in time.
That constancy is why heavy industry motors are three-phase.
This chapter analyses balanced systems completely.
Unbalanced systems are flagged where they change practice.

Phase sequence names the order in which phases peak.
The standard sequence is R-Y-B (or A-B-C).
Reversing any two leads reverses motor rotation (Chapter 10).
Sequence is therefore a wiring fact, not a detail.

## 6.1 Star connection

In star (Y), one end of each winding joins at a neutral point `N`.
Line conductors leave the three free ends.
Line voltage is voltage between two lines.
Phase voltage is voltage from line to neutral.

For balanced voltages at 120 degrees apart:

```
V_line = √3 × V_phase        I_line = I_phase
```

**Worked Example 6.1 — star voltages.**

**Problem:** Phase voltage is 230 V rms. Find the line voltage.

**Solution:**

1. Line voltage is `√3 × 230 = 398.3717 V`.

2. That is why Indian low-voltage distribution is quoted as 230/400 V.

**Engineering check:** Phase is to neutral. Line is line to line. ✓

**Derivation (line voltage from phase voltages).** With `VR = Vph∠0°`, `VY = Vph∠−120°`, `VB = Vph∠+120°` (balanced positive sequence), subtract phasors: `VRY = VR − VY = Vph·(1 − (−0.5 − j0.866)) = Vph·(1.5 + j0.866) = √3·Vph∠30°`. Magnitude √3 times phase voltage, leading the R-phase voltage by 30° — the origin of every 30° in two-wattmeter work (Section 6.4). Similarly `VYB = √3·Vph∠−90°` and `VBR = √3·Vph∠150°`.

## 6.2 Delta connection

In delta (Δ), windings join end-to-end in a ring.
No neutral is needed.
Each delta branch sits directly across a line voltage.

```
V_line = V_phase        I_line = √3 × I_phase
```

**Worked Example 6.2 — delta currents.**

**Problem:** A delta branch carries 10 A. Find the line current.

**Solution:**

1. Line current is `√3 × 10 = 17.3205 A`.

2. Line current exceeds phase current by √3.

**Engineering check:** Branch voltage equals line voltage with no √3 factor. ✓

## 6.3 Balanced three-phase power

Total power is three times per-phase power:

```
P = 3 V_ph I_ph cos φ = √3 V_L I_L cos φ
Q = √3 V_L I_L sin φ        S = √3 V_L I_L
```

Either line or phase values may be used, with matching current.
Mixing `V_L` with `I_ph` is the classic examination trap.
Per-phase analysis reduces any balanced problem to Chapter 4.
Solve one phase. Multiply power by three. Done.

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

**Derivation (constant instantaneous power).** Each phase delivers `pR(t) = Vph·Iph·[1 − cos(2ωt − 2φ)]`-type pulsation at twice line frequency, phase-shifted 120° from its sisters. Adding the three (balanced, same φ):

`p3φ(t) = 3·Vph·Iph·cosφ` — constant.

The three `2ωt` terms are phasors 120° apart and cancel identically, for any load angle φ. That cancellation is the deep reason three-phase machines run without torque pulsation (single-phase torque pulsates at 2ω) and why this chapter's title fact — constant power — needs no flywheel smoothing.

## 6.4 The two-wattmeter method

Two wattmeters measure three-phase power with any load connection.
Each wattmeter sees one line voltage and one line current.
With the standard connections of Figure 6.2 (W1: current coil in the R line, pressure coil across R–Y; W2: current coil in the B line, pressure coil across B–Y; Y is the common potential node):

```
W1 = V_L I_L cos(30° + φ)
W2 = V_L I_L cos(30° - φ)
W1 + W2 = P_total
tan φ = √3 (W2 - W1) / (W1 + W2)
```

W1 (the R-line meter) reverses (reads negative) when `φ > 60°` lagging, i.e. pf below 0.5 lagging.
Reverse its connections to read magnitude, then subtract it from W2 — or equivalently keep the signed (negative) W1 in the sum and difference formulas above.
Chapter 12 turns this theory into bench procedure.

**Worked Example 6.5 — wattmeter pair.**

**Problem:** Balanced three-phase load on a `V_L = 400 V` line with `I_L = 20 A` at pf 0.8. Find both wattmeter readings.

**Solution:**

1. Apparent power: `VL·IL = 400 × 20 = 8000 VA`; from pf = 0.8, `φ = cos⁻¹(0.8) = 36.87°`.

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

Two wattmeters measure three-phase power with no neutral wire.
Figure 6.2 shows the connections used here: W1 has its current coil in the R line and its pressure coil across R–Y; W2 has its current coil in the B line and its pressure coil across B–Y.
Phase Y is the common potential node for both pressure coils.
A wattmeter reads the real part of its pressure-coil voltage phasor times the conjugate of its current-coil current phasor.

1. Take positive (R–Y–B) sequence with phase voltages `V_R = Vph∠0°`, `V_Y = Vph∠−120°`, `V_B = Vph∠+120°`, where `Vph = VL/√3`. Subtracting phasors: `V_RY = V_R − V_Y = √3·Vph∠30°` (30° ahead of `V_R`), and `V_BY = V_B − V_Y = √3·Vph∠90°` (30° behind `V_B`).

2. For a balanced lagging load each line current lags its own phase voltage by φ: `I_R = IL∠−φ`, `I_B = IL∠(120° − φ)`. W1 multiplies `V_RY` (at +30°) by the conjugate of `I_R`, so the angle between the multiplied phasors is `(30° + φ)`: `W1 = Re{V_RY·I_R*} = VL·IL·cos(30° + φ)`.

3. W2 multiplies `V_BY` (at +90°) by the conjugate of `I_B` (at `120° − φ`): the angle is `(30° − φ)`, so `W2 = Re{V_BY·I_B*} = VL·IL·cos(30° − φ)`. For lagging loads W2 reads larger; for leading loads the inequality reverses.

4. Add the readings: `W1 + W2 = VL·IL·[cos(30° + φ) + cos(30° − φ)] = VL·IL·2cos30°·cosφ = √3·VL·IL·cosφ`, which is exactly the total three-phase power `P`.

5. Subtract: `W2 − W1 = VL·IL·2sin30°·sinφ = VL·IL·sinφ`. Dividing by the sum gives `(W2 − W1)/(W1 + W2) = tanφ/√3`, hence `tanφ = √3·(W2 − W1)/(W1 + W2)`.

6. When `φ > 60°` lagging (pf below 0.5), `cos(30° + φ)` turns negative and W1 reads backwards; reverse its connections to read the magnitude, then subtract that magnitude from W2 — equivalently, keep the signed W1 in steps 4 and 5.

Labelling discipline: state which line each meter sits in and which phase is common before writing any formula. Swapping the meter labels swaps the sign of the difference.


## 6.5 Unbalanced loads: awareness `[Advanced Extension]`

Real feeders are never perfectly balanced.
Neutral current then flows in four-wire star systems.
Per-phase analysis still works phase by phase with neutral shift accounted.
Delta unbalanced loads hide neutral issues but stress individual branches.
This book solves balanced cases fully and flags unbalanced practice.
Chapter 12 covers neutral sizing and load balancing habits.
Never apply `√3 V_L I_L` formulas to unbalanced loads without per-phase checks.

**Millman's theorem (floating neutral).** For an unbalanced star load whose neutral is NOT wired to the source neutral, the load-star point N shifts by `VNn = (VA/ZA + VB/ZB + VC/ZC) / (1/ZA + 1/ZB + 1/ZC)` (admittance-weighted average of source phase voltages). Each load then sees `VA − VNn` etc., not the nominal phase voltage — the mechanism behind neutral-displacement overvoltage on one phase when another phase opens.

**Worked Example 6.17 — floating-neutral shift.**

**Problem:** Balanced 230 V phase source (phases to source neutral) feeds an unbalanced star load `ZA = 10 Ω`, `ZB = 20 Ω`, `ZC = 30 Ω` with floating neutral. Find the neutral displacement voltage and the three load currents.

**Solution:**

1. Admittances: `1/10 = 0.1`, `1/20 = 0.05`, `1/30 = 0.0333 S`; sum `0.1833 S`.

2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9618) + (−3.8333 + j6.6390) = 13.4167 − j3.3228`.

3. `VNn = (13.4167 − j3.3228)/0.1833 = 73.1818 − j18.1078 = 75.3888∠−13.8979° V`.

4. Load currents (phase voltage minus VNn, over each impedance): `IA = (230 − 73.1818 + j18.1078)/10 = 15.6818 + j1.8108 = 15.7860∠6.5817° A`; `IB = (230∠−120° − VNn)/20 = (−115 − j199.1859 − 73.1818 + j18.1078)/20 = −9.4091 − j9.0539 = 13.0537∠−136.0851° A`; `IC = (230∠120° − VNn)/30 = (−115 + j199.1859 − 73.1818 + j18.1078)/30 = −6.2727 + j7.2431 = 9.5758∠130.8793° A`.

**Engineering check:** Sum `IA + IB + IC = (15.6818 − 9.4091 − 6.2727) + j(1.8108 − 9.0539 + 7.2431) = 0 + j0` — with a floating neutral the three currents must sum to zero, and they do. ✓

## 6.6 Why three phases save copper (qualitative)

For the same transmitted power, distance and loss limits,
a three-phase system needs less conductor metal than a single-phase system.
Constant instantaneous power also removes torque pulsation in motors.
Those two advantages, plus transformer compatibility (Chapter 8),
explain the universal choice of three-phase transmission.
Quantitative copper comparisons belong to power-system courses.
Here the qualitative reasons suffice for BEE scope.

## 6.7 Deep dives

### 6.7.1 Copper comparison worked

Same 10 kW at pf 0.8:
- Single-phase at 230 V: `I = 10000/(230 × 0.8) = 54.3478 A` in each of two wires.
- Three-phase at 400 V line: `I_L = 10000/(√3 × 400 × 0.8) = 18.0422 A` in each of three wires.
Higher voltage and three-way sharing slash current.
Conductor heating (`I²R`) falls dramatically.
That arithmetic, repeated at transmission scale, built the grid.

### 6.7.2 Unbalanced neutral current worked `[Advanced Extension]`

Star load, four-wire. Phase currents (rms phasors, R reference):
`I_R = 12∠0° A`, `I_Y = 8∠-120° A`, `I_B = 10∠120° A`.
Neutral current is their phasor sum:
`12 + 8(-0.5 - j0.866) + 10(-0.5 + j0.866) = 3 + j1.7320 A`.
Magnitude: `3.4641 A`.
Balanced currents would give zero neutral current.
Unbalance of a few amperes per phase already drives neutral current.
Neutral conductors are therefore sized and protected deliberately (Chapter 12).

### 6.7.3 Sequence and rotation

Phase sequence R-Y-B reverses when any two leads swap.
Induction motor rotation reverses with it (Chapter 10).
Modern sequence relays guard rotating machinery against reversed supply.
Brightness or rotation checks during commissioning confirm sequence physically.
Never assume terminal labels survived maintenance.

### 6.7.4 Pioneer spotlight: Westinghouse and Tesla

George Westinghouse backed polyphase AC commercially in the early 1890s.
Tesla's motor patents gave it a practical load.
Niagara-scale hydroelectric transmission proved long-distance AC economics.
DC systems of the era could not transform voltage and lost the contest.
Chapter 8 transformers are the enabling device in that story.

### 6.7.5 Common errors clinic

- **Mixing `V_L` with `I_ph`.** Pair line with line, phase with phase.
- **Using √3 formulas unbalanced.** Per-phase analysis only.
- **Forgetting neutral current.** Balanced formulas hide it; reality has it.
- **Wattmeter sign blindness.** Negative reading means reverse and subtract.
- **Sequence-free wiring.** Labels lie after maintenance. Verify rotation.

### 6.7.6 Concept check

**Q1.** Star line current equals? *Answer:* Phase current.
**Q2.** Delta branch voltage equals? *Answer:* Line voltage.
**Q3.** Balanced three-phase instantaneous power? *Answer:* Constant.
**Q4.** Two-wattmeter difference gives? *Answer:* Reactive-related quantity via tan φ formula.

### Extended study: balanced star worked

**Worked Example 6.6 — per-phase reduction.**

**Problem:** 400 V line, star load, each phase `Z = 16 + j12 Ω` (magnitude 20 Ω, pf 0.8 lagging). Find the phase voltage, the phase current and the total power.

**Solution:**

1. Phase voltage: `Vph = 400/√3 = 230.9401 V`.

2. Phase current: `Iph = 230.9401/20 = 11.547 A`.

3. Star line current equals phase current: `IL = 11.547 A`.

```
Total power: P = 3 × Iph² × R = 3 × 133.3333 × 16 = 6400 W
```

4. Reactive power: `3 × Iph² × 12 = 4800 var`.

5. Apparent power: `√3 × 400 × 11.547 = 8000 VA`.

6. Every balanced problem reduces to one phase, then multiplies by three.

**Engineering check:** Cross-check by line formula: `√3 × 400 × 11.547 × 0.8 = 6400 W`. ✓

### Extended study: balanced delta worked

**Worked Example 6.7 — delta branches.**

**Problem:** Same impedances (`|Z| = 20 Ω`) reconnected in delta across 400 V lines. Find the delta branch voltage, branch current, branch power and line current.

**Solution:**

1. Branch voltage: `Vbranch = VL = 400 V`.

2. Branch current: `400/20 = 20 A`.

3. Line current: `IL = √3 × 20 = 34.641 A`.

4. Power: `3 × 20² × 16 = 19200 W` — triple the star value at identical impedance.

5. Voltage applied per branch tripled in power terms (voltage doubled-ish, current likewise).

6. Motors start star, run delta precisely to exploit that 3:1 step (Chapter 10).

7. Branch currents lag branch voltages by `atan(12/16) = 36.8699°` each.

8. Line current phasor is the difference of two branch currents, 30° displaced.

**Engineering check:** That 30° is geometry, not error. ✓

### Extended study: two-wattmeter worked

**Worked Example 6.8 — readings from power and pf.**

**Problem:** Balanced load absorbs 6.4 kW at pf 0.8 lagging (φ = 36.8699°, tan φ = 0.75). Find both wattmeter readings W1 and W2.

**Solution:**

1. Sum of readings: `W1 + W2 = 6400 W`.

```
Difference: W2 - W1 = P·tanφ/√3 = 6400 × 0.75/1.7321 = 2771.2813 W
```

```
Solve: W2 = (6400 + 2771.2813)/2 = 4585.6406 W; W1 = 6400 − 4585.6406 = 1814.3594 W
```

2. Both positive: pf above 0.5 lagging.

3. At pf 0.5 exactly (φ = 60°), `W1 = VL·IL·cos90° = 0`. Below 0.5 lagging, W1 reads negative; reverse its leads and subtract the magnitude from W2.

4. Leading pf swaps which meter reads larger.

5. The ratio `tanφ = √3·(W2−W1)/(W1+W2)` recovers pf without any voltage measurement.

6. Single-phase wattmeter on unbalanced loads needs the three-wattmeter method instead.

**Engineering check:** Appendix B L9 performs this experiment with lamp loads. ✓

### Extended study: neutral displacement `[Advanced Extension]`

Unbalanced star without neutral: the load neutral shifts from supply neutral.
Phase voltages at the load become unequal even with balanced supply.
Single-phase loads on different phases then see different voltages.
That is why distribution uses four-wire systems: neutral clamps displacement to zero.
Broken neutral in a four-wire system re-creates displacement violently.
Example: heavy load on R, light on B; B-phase voltage can approach line voltage.
Protective devices and balanced phase allocation prevent appliance damage.
Per-phase analysis with neutral current phasor sum (Section 6.7.2) handles normal cases.
Three-wire unbalanced analysis uses two-wattmeter or mesh methods per phase pair.

### Extended study: three-phase power triangle

`P = √3·VL·IL·cosφ`; `Q = √3·VL·IL·sinφ`; `S = √3·VL·IL`.
The triangle scales identically from single-phase arithmetic.
Capacitor banks per phase correct Q the same way as Chapter 5.
Utility tariffs penalise lagging pf below contractual thresholds.
Industrial correction therefore pays twice: lower current, avoided penalties.
Delta-connected capacitor banks use smaller capacitances per var at line voltage.
Star banks need three times the capacitance rating per unit for the same vars.
Always verify bank voltage rating against connection: delta sees VL, star sees Vph.

### Extended study: phase sequence detection

Sequence indicators use miniature three-phase RC networks: lamp brightness reveals order.
Motor rotation test is the industrial detector: bump-start and observe shaft direction.
Electronic sequence relays supervise continuously on critical drives.
Reversed sequence on pumps runs them backwards: flow reverses, seals may cavitate.
Reversed sequence on compressors can destroy them in seconds.
Commissioning checklists therefore include a rotation verification step.
Swapping any two supply leads restores correct sequence.
Protective relays assume sequence may change after maintenance. So must engineers.

### Extended study: open-delta (V-V) connection

**Worked Example 6.9 — two transformers carry three-phase load.**

**Problem:** A closed-delta bank rated 100 kVA loses one transformer. Open-delta operation continues supply with two units. Find the open-delta capacity available after losing one transformer.

**Solution:**

1. Capacity factor: `1/√3 = 0.5774`. Available output falls to `57.735 kVA`.

2. Each closed-delta unit is rated 100/3 = 33.3333 kVA. In open-delta service each surviving unit delivers `57.735/2 = 28.8675 kVA`, i.e. 86.60 percent of its own rating. The bank therefore strands 13.4 percent of each transformer's capacity while losing 42.3 percent of bank output — the geometric price of the missing limb.

3. Voltage regulation worsens and load-angle sensitivity grows, since the missing limb removes a stiffness path.

4. Open delta survives in rural distribution and emergency restoration because partial supply beats no supply.

5. Motors derate correspondingly; starting torque under open delta falls with available kVA stiffness.

6. Protection settings must adapt: mutual backup between remaining units changes fault shares.

**Engineering check:** Examinations compute the 0.577 factor and state the emergency-duty limitation. Series 6.7.2 neutral-current arithmetic and this capacity question form a favourite pair. ✓

### Extended study: per-unit thinking introduction `[Advanced Extension]`

Power engineers normalise every quantity to a chosen base: `pu value = actual/base`. Base VA is chosen once per zone; base voltage follows turns ratios; base current and impedance derive from those.
Calculations become multiplication-light and machine-independent. A transformer impedance of 8 percent is 0.08 pu on its own base, whatever its kVA rating.
Chapter 8 percent impedance is per-unit thinking in embryo.
Fault calculations in power-systems courses live entirely in per-unit.
BEE scope: recognise pu statements and convert single values.
Conversion rule: `pu_new = pu_old × (base_old/base_new)` for the same physical quantity, with VA and voltage bases changing together across transformers.
Three-phase per-unit uses line quantities consistently; the √3 factors cancel by construction.

### Extended study: unbalanced neutral current with fresh numbers `[Advanced Extension]`

**Worked Example 6.10 — four-wire star, unequal phases.**

**Problem:** Phase currents (rms phasors): `IR = 14∠0° A`, `IY = 6∠−120° A`, `IB = 8∠120° A`. Find the neutral current magnitude.

**Solution:**

1. Rectangular forms: `IR = 14`, `IY = −3 − j5.1962`, `IB = −4 + j6.9282`.

2. Neutral current is the phasor sum: `IN = 14 − 3 − 4 + j(−5.1962 + 6.9282) = 7 + j1.7321 A`.

```
Magnitude: |IN| = √(49 + 3) = 7.2111 A
```

3. Compare with the Section 6.7.2 trio (12, 8, 10 A giving 3.4641 A): heavier R-phase loading here drives neutral current above 7 A even though no phase exceeds 14 A. Neutral loading is therefore not bounded by intuitive "difference" guesses; only the phasor sum is honest.

4. Balanced allocation of single-phase loads across R, Y, B is a daily distribution-engineering task precisely because of this sum. Load surveys measure phase currents and rebalance periodically as estates grow.

**Engineering check:** Harmonics (Section 4.4 extended study) add triplen neutral components arithmetically rather than phasor-cancelling, worsening the same conductor. Oversized neutrals in office feeders descend from this paragraph plus that one. ✓

### Extended study: two-wattmeter pitfalls

The two-wattmeter method assumes a three-wire system. On four-wire systems with loaded neutral, three wattmeters (or per-phase products) are required; two-wattmeter sums then mislead by the neutral-current voltage product term.
Connection errors swap W1 and W2 roles and invert the leading/lagging conclusion while leaving total power correct. Mark the meter attached to the middle (common) conductor permanently.
At pf below 0.5, one meter reads negative. Reversing its connections is standard; forgetting the sign correction doubles the error instead of cancelling it.
Instrument transformers multiply readings by their ratios; forgetting CT/VT factors is the largest magnification error in switchboard metering.
Modern power analysers compute P, Q, pf and harmonics simultaneously from sampled waveforms, retiring manual wattmeter gymnastics in new labs. The two-wattmeter algebra remains examination core because it teaches phasor power geometry.

### Extended study: star-delta transformation in three-phase practice

Chapter 2 conversions reappear as load-connection analysis. A delta load measured branch-wise converts to an equivalent star for line-current calculations, saving square-root phasor subtractions. Conversely, star measurements convert to delta for branch heating assessments.
Motor connections exploit the same algebra: star starting divides per-phase voltage by √3, hence current and torque by three (Section 10.7 extended study). The √3 is geometry, not empiricism.
Transformer winding connections (Chapter 8) choose star on high-voltage sides to insulate phases at phase voltage and delta on low-voltage sides to trap triplens and provide a circulating path.
Every "why star here, delta there" examination answer reduces to insulation cost, harmonic paths and neutral availability. Name two of the three reasons and the physics follows.
Phase displacement between star and delta line voltages (30° class effects) further governs paralleling choices in Chapter 8 groups.

### Extended study: hexagonal symmetry viewpoint `[Advanced Extension]`

Three-phase phasors form a symmetric hexagon on the phasor diagram. Rotating-frame thinking (next courses) rides one phasor and freezes the hexagon. Space-vector methods in drive control are this picture algebraised.
Sequence components decompose unbalanced systems into positive, negative and zero rotating sets — each behaving like a balanced system. Negative-sequence currents heat induction rotors at double frequency effects, which is why phase-loss protection matters (Section 10.6 extended study).
Zero-sequence currents need a neutral path; their absence or presence diagnoses earthing arrangements.
BEE scope stops at naming the three sequence sets and their rotation directions.
Recognising decomposition as "balanced systems, solved separately, then added" connects Chapter 2 superposition to Chapter 6 practice in one line.

### Extended study: 415 V system arithmetic

Indian low-voltage three-phase distribution standardises on 415 V line-to-line (400 V nominal class).
**Worked Example 6.11 — phase voltage and branch current.**

**Problem:** Star load on a 415 V line. Find the phase voltage and the branch current.

**Solution:**

1. Star phase voltage: `Vph = 415/√3 = 239.6004 V` — the familiar "230 V class" per phase.

2. Delta motor drawing line current 30 A: branch (phase) current `= 30/√3 = 17.3205 A`.

3. Winding heating follows branch current; cable heating follows line current. Both checks are mandatory because they differ by √3.

4. Starter sizing (Section 10.7 extended study) works from line currents; motor thermal protection from phase-equivalent values the relay reconstructs.

5. Single-phase loads tapped line-to-neutral see 239.6 V class, never 415 V — a wiring-error hazard the examination clinic (Section 6.7.5) flags.

**Engineering check:** Voltage tolerances (±6 percent class bands) move all these figures proportionally; design at nominal, verify at extremes. ✓

### Extended study: 415 V star load worked

**Worked Example 6.12 — full three-phase chain.**

**Problem:** Star load on 415 V lines, per-phase `Z = 16 + j12 Ω` (|Z| = 20 Ω, pf 0.8). Find the phase voltage, the line current and the total power.

**Solution:**

1. Phase voltage: `239.6004 V` (Example 6.11).

2. Phase (= line) current: `Iph = 239.6004/20 = 11.98 A`.

```
Total active power: P = 3 × Iph² × 16 = 3 × 143.5204 × 16 = 6889 W
```

3. Apparent power: `√3 × 415 × 11.98 = 8611.25 VA`.

4. Reactive power: `6889 × 0.75 = 5166.75 var`.

5. This is the Example 6.6 computation at the standard Indian voltage — same method, current class values.

6. Cable sizing uses 11.98 A line current; winding/element heating uses the same here (star), unlike delta (Example 6.7).

**Engineering check:** Line-formula check: `√3 × 415 × 11.98 × 0.8 = 6889.0 W`. ✓

### Extended study: delta-star equivalence audit `[Advanced Extension]`

Load-flow engineers convert delta loads to star equivalents for single-phase-equivalent network models. The conversion preserves line currents and total power, not branch quantities.
Audit trail: line current magnitude, total P, total Q must match before and after conversion. Branch currents deliberately change meaning.
Motor nameplates quote both connections with dual current ratings for this reason.
Transformer vector groups (Section 8.8 extended study) embed conversion plus 30°-class phase shifts.
Examination method: convert, solve per-phase, convert back only if branch quantities are asked.

### Extended study: delta load audit

**Worked Example 6.13 — branch versus line heating.**

**Problem:** Delta load, `|Z| = 20 Ω` per branch (16 + j12), 400 V lines (Example 6.7). Find the branch current and the branch power.

**Solution:**

1. Branch current: `400/20 = 20 A`. Branch power: `I²R = 400 × 16 = 6400 W` per branch.

2. Total: `19200 W`. Line current: `34.641 A` (√3 × 20) — cables heat by line current, windings by branch current.

3. Fuse selection per line uses 34.641 A class; motor thermal models reconstruct branch stress internally.

4. Star reconnection of identical impedances drops total power to one-third (6400 W, Example 6.12 at 415 V scaled): connection is a power decision, not wiring taste.

**Engineering check:** Nameplate dual-voltage motors (230 Δ / 400 Y class) encode exactly this arithmetic in copper. ✓

### Extended study: supply stiffness and dips

Motor starting kVA dips bus voltage by roughly starting-kVA divided by fault-kVA fraction. Weak supplies dip deeply; utilities restrict DOL starting on feeders accordingly (Section 10.7 extended study quantities).
Star-delta, soft starters and drives are dip-management technologies as much as motor technologies.
Sensitive loads (contactors, electronics) ride through dips per immunity curves; ASD ride-through settings are commissioning data.
Voltage dip studies belong to power-quality engineering built on Chapter 6 phasors.

### Extended study: delta motor at 415 V

**Worked Example 6.14 — branch current and absorbed power.**

**Problem:** Delta-connected motor on 415 V lines draws line current 28 A at pf 0.85. Find the branch current and the total absorbed power.

**Solution:**

1. Branch (phase) current: `Iph = 28/√3 = 16.1658 A`.

```
Absorbed power: P = √3 × VL × IL × cosφ = 1.7321 × 415 × 28 × 0.85 = 17107.4658 W
```

2. Per-branch power: `17107.4658/3 = 5702.4886 W` (sanity: `Vbranch²·cosφ/|Z|` forms agree when |Z| is back-solved).

3. Star reconnection at the same line current class would halve branch stress lines — never confuse the two ratings on dual-connection plates (Section 6.13 extended study).

4. Cable ampacity follows 28 A line current with installation derating; overload relay setting follows motor plate full-load current in the running connection.

**Engineering check:** Phase-loss sensitivity: loss of one line raises remaining branch currents sharply — protection watches line currents for exactly this (Section 10.6 extended study). ✓

### Extended study: sequence components in one page `[Advanced Extension]`

Any unbalanced three-phase set decomposes into three balanced sets: positive sequence (R-Y-B rotation), negative sequence (R-B-Y rotation), and zero sequence (all in phase).
Each set is solved with balanced formulas (Section 6.6 extended study per-phase reduction) using sequence impedances of generators, transformers and lines.
Negative-sequence currents spin induction rotors backward relative to the field, heating rotor bars at double frequency — the physical root of phase-loss protection urgency.
Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.
Fortescue's decomposition is superposition (Chapter 2) applied to phasor sets. That is the whole doorway into the method.
BEE scope: name the three sets, their rotations, and the rotor-heating consequence. Numerical decomposition belongs to power-system analysis courses.

### Extended study: two-wattmeter at pf 0.85

**Worked Example 6.15 — readings for the Example 6.14 motor.**

**Problem:** Balanced load absorbs `P = 17107.4658 W` at pf 0.85 (415 V delta motor). Find both wattmeter readings for this load.

**Solution:**

1. `Load angle: φ = acos(0.85) = 31.7883°; tanφ = 0.6197`.

2. `Sum: W1 + W2 = 17107.4658 W`.

3. Difference: `W2 − W1 = P·tanφ/√3 = 17107.4658 × 0.6197/1.7321 = 6121.2148 W`.

```
Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3403 W; W1 = 17107.4658 − 11614.3403 = 5493.1255 W
```

4. Both meters read positive: pf above 0.5 (Section 6.8 extended study rules).

5. Bench parallel: Appendix B L9 lamp loads at lower voltage rehearse the same connection discipline. Meter-ratio multipliers (CT/VT) scale both readings identically, preserving the ratio — pf recovery survives instrument transformers.

6. Audit: `√3·(W2 − W1)/(W1 + W2) = 1.7321 × 6121.2148/17107.4658 = 0.6197 = tanφ` — the √3 belongs in the difference, and omitting it is the classic arithmetic trap in this calculation.

**Engineering check:** Audit by ratio: `(W1 − W2)/(W1 + W2) = 10602.255/17107.4658 = 0.6197 = tanφ`. ✓

### Extended study: unbalanced three-wire metering `[Advanced Extension]`

Two-wattmeter sums total power correctly on any three-wire load, balanced or not. The tanφ recovery, however, presumes balance.
Unbalanced three-wire loads need per-phase products or a three-phase analyser.
Four-wire loads add neutral-current products: three wattmeters (one per phase to neutral) are mandatory.
Modern analysers sample all channels simultaneously and compute per-phase and total quantities — the algebraic traps of this section become firmware, but connection discipline (CT polarity, neutral reference) remains human responsibility.

### Extended study: per-phase power audit

**Worked Example 6.16 — third route to the same watts.**

**Problem:** Star load of Example 6.12 (415 V, per-phase 16 + j12 Ω). Find per-phase power by the voltage-squared form and the total three-phase power.

**Solution:**

1. Star load of Example 6.12 (415 V, per-phase 16 + j12 Ω): per-phase power via voltage-squared form: `Pph = Vph²·R/|Z|² = 239.6004² × 16/400`.

2. `239.6004² = 57408.35`; per-phase P = `57408.4 × 16/400 = 2296.34 W`.

3. Three independent routes (line formula, I²R per phase, V²R/|Z|² per phase) converge — the audit habit this book teaches.

4. Reactive twin: `Qph = Vph²·X/|Z|²`, total likewise ×3.

**Engineering check:** Total: `3 × 2296.34 = 6889 W` (6889.0022 with unrounded intermediates). ✓ Matches Examples 6.6/6.12 line-formula results. ✓

### Extended study: connection conversion caution

Converting delta measurements to star equivalents preserves line quantities only (Section 6.8 extended study). Branch currents after conversion are fictitious equivalents, never winding currents.
Nameplate dual ratings (Section 6.13 extended study) exist because both connections are real operating modes with different branch stresses.
Examiners penalise branch-current answers drawn from converted equivalents. Label equivalents as equivalents.

### Extended study: open-delta unit loading audit

**Worked Example 6.17 — utilisation of survivors.**

**Problem:** Closed-delta bank 100 kVA. Find the rating of each unit.

**Solution:**

1. Closed-delta bank 100 kVA: each unit rated `100/3 = 33.3333 kVA`.

2. Open-delta service (Example 6.9): bank delivers 57.735 kVA; each surviving unit carries `57.735/2 = 28.8675 kVA`.

3. Unit utilisation: `28.8675/33.3333 × 100 = 86.6026%`.

4. Each transformer therefore runs at 86.6 percent of its own nameplate while the bank delivers only 57.7 percent of closed-delta capacity (factor `1/√3 = 0.5774` from Example 6.9).

5. Thermal loading follows unit kVA (86.6 percent — comfortable); system capacity follows bank geometry (57.7 percent — constrained). Both statements are simultaneously true; examinations test the distinction.

6. Voltage regulation under open delta degrades asymmetrically per phase. Motor derating follows available bank kVA stiffness (Section 6.9 extended study).

**Engineering check:** Restoration practice accepts the penalty because partial supply beats outage. ✓

### Extended study: neutral conductor heating

**Worked Example 6.18 — neutral loss.**

**Problem:** Neutral current of Example 6.10: `|IN| = 7.2111 A`. Neutral conductor resistance (illustrative run): 0.10 Ω. Find the neutral heating loss.

**Solution:**

1. Neutral heating: `P = IN²·R = 7.2111² × 0.10 = 5.20 W` dissipated along the neutral run.

2. Small here, but neutral currents in harmonic-rich office feeders reach phase-current magnitudes (Section 6.10 extended study triplen note), multiplying this loss by the square.

**Engineering check:** Neutral sizing therefore follows measured neutral current, never an assumed fraction of phase current. ✓

## 6.8 Chapter summary

- Star: `V_L = √3 V_ph`, `I_L = I_ph`. Delta: `V_L = V_ph`, `I_L = √3 I_ph`.
- Balanced power: `P = √3 V_L I_L cos φ = 3 V_ph I_ph cos φ`.
- Solve one phase, multiply power by three.
- Two wattmeters: sum is power; `tan φ = √3(W1-W2)/(W1+W2)`.

## 6.9 Problems

**Section A — conceptual.**
- **P6.1** A balanced star has phase voltage 240 V. Find line voltage. `[A]`
- **P6.2** A balanced delta at 400 V has 40 Ω per branch. Find phase current. `[A]`
- **P6.6** A balanced load takes `V_L = 230 V`, `I_L = 10 A` at unity pf. Find total power. `[A]`
- **P6.8** Find the phase angle for power factor 0.6. `[A]`

**Section B — standard.**
- **P6.3** Balanced load: `V_L = 415 V`, `I_L = 30 A`, pf 0.85. Find power in kW. `[B]`
- **P6.4** One phase of a balanced star load absorbs 15 kW at 230 V, pf 0.9. Find phase current. `[B]`
- **P6.5** A balanced delta branch (50 Ω) sits across 400 V. Find line current. `[B]`
- **P6.10** A balanced star has phase voltage 415 V. Find line voltage. `[B]`
- **P6.12** Find apparent power in kVA for `V_L = 400 V`, `I_L = 25 A` balanced. `[B]`

**Section C — extension.**
- **P6.7** A single-phase 5 kW load (pf 0.8) connects between one phase (230 V to neutral) and neutral. Find current in that phase conductor due to this load alone. `[C]`
- **P6.9** Two wattmeters on a balanced load have `V_L I_L = 8000` and pf 0.6. Find both readings and their sum. `[C]`
- **P6.11** A balanced star load totals 20 kW at pf 0.8 with `V_ph = 230 V`. Find phase (line) current. `[C]`

Answers to all problems are in Appendix C.
