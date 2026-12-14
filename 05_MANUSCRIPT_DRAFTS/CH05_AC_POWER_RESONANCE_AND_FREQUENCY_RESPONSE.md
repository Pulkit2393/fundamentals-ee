# Chapter 5 — AC Power, Resonance and Frequency Response

Average/reactive/apparent power, power factor, series resonance. — power-factor correction, parallel resonance. `[Advanced Extension]` — complex power, Q factor, bandwidth and Bode reading.

### Why This Matters

A transformer, a cable, or a utility bill cares only about apparent power drawn and how much of it does useful work. Separating active, reactive, and apparent power sizes equipment correctly, explains power-factor penalties, and exposes wasted current that heats conductors without turning a shaft. Resonance is the sharp edge of the same physics: a precision tuning tool in radios and filters, yet an overvoltage hazard on power buses when inductance and capacitance conspire. This chapter separates the three powers first, then treats resonance as both instrument and danger.

## 5.0 Power has three faces

Average power does useful work. Resonance also governs magnetic energy exchange, whose circuit form is treated in Chapter 7.
Reactive power shuttles energy back and forth.
Apparent power sizes the equipment that carries both.
Confusing the three faces causes most AC examination errors.
This chapter separates them cleanly, then uses resonance and frequency response.

## 5.1 Average, reactive and apparent power

For rms phasors `**V**`, `**I**` with load angle `φ` (voltage minus current):

```
P = V_rms I_rms cos φ        average power, watts
Q = V_rms I_rms sin φ        reactive power, var (positive inductive)
S = V_rms I_rms              apparent power, VA
pf = cos φ = P/S
```

Complex power compresses all three:

```
**S** = **V I*** = P + jQ
```

The star is the conjugate of current (Chapter 0).
Positive `Q` means inductive (lagging) load.
Negative `Q` means capacitive (leading) load.
Resistor absorbs `P` only.
Ideal `L` and `C` absorb and return `Q` only.
Inductors and capacitors exchange energy every quarter cycle.

**Worked Example 5.1 — complex power.**

**Problem:** Source `100∠0° V` rms feeds `Z = 30 + j40 Ω`. Find the current I and the complex power S = P + jQ.

**Solution:**

1. `Current: I = 100/(30+j40) = 2∠-53.1301° A`.

2. `Complex power: S = V I* = 100 × 2∠53.1301° = 120 + j160`.

3. So `P = 120 W`, `Q = 160 var` inductive, `|S| = 200 VA`, `pf = 0.6` lagging.

**Engineering check:** `I²R = 4 × 30 = 120 W` ✓

### 5.1.1 Power triangle

`P` and `Q` form legs of a right triangle.
Hypotenuse is `S`.
Angle at the origin is `φ`.
Improve power factor and the triangle narrows.
Supply current falls for the same useful watts.
Cables, transformers and bills all benefit.
Utilities therefore penalise persistently poor power factor.

**Worked Example 5.2 — triangle reading.**

**Problem:** A load takes `P = 1200 W` and `Q = 900 var` inductive. Find |S|, the power factor and the supply current at 230 V.

**Solution:**

1. `S = √(1200² + 900²) = 1500 VA`.

2. `pf = 1200/1500 = 0.8 lagging`.

**Engineering check:** Current at 230 V is `1500/230 = 6.5217 A`. ✓

**Derivation (instantaneous and complex power).** Let `v(t) = Vm·sin(ωt)` and a lagging load draw `i(t) = Im·sin(ωt − φ)`. Multiplying:

`p(t) = v·i = (Vm·Im/2)·[cos φ − cos(2ωt − φ)]`

Expand with `cos(2ωt − φ) = cos2ωt·cosφ + sin2ωt·sinφ` and name `P = Vrms·Irms·cosφ`, `Q = Vrms·Irms·sinφ`:

`p(t) = P·(1 − cos 2ωt) − Q·sin 2ωt`

The oscillation amplitude is `√(P² + Q²) = |S|`, which is why Worked Example 5.7 extrema sit at `P ± |S|`. In phasors, average products pick the conjugate: `**S** = **V**·**I*** = P + jQ`, because `Re{**V**·**I***} = Vrms·Irms·cosφ` while `Im{**V**·**I***} = Vrms·Irms·sinφ` for lagging current — the conjugate is what turns the current angle negative in the product. This one convention (current conjugate, never both) is used book-wide.

## 5.2 Power-factor correction

A capacitor in parallel supplies lagging vars locally.
Load watts stay unchanged.
Line current falls.
Capacitor vars needed:

```
Q_C = P (tan φ1 - tan φ2)
```

Fresh symbols: `φ1` before correction, `φ2` after (zero for unity).
Capacitance follows from `Q_C = ω C V²`.

**Worked Example 5.3 — correction to unity.**

**Problem:** Load: 5 kW at pf 0.8 lagging, 230 V, 50 Hz. Find the compensating capacitor reactive power and capacitance for unity pf.

**Solution:**

1. `tan φ1 = tan(acos 0.8) = 0.75`.

2. `Q_C = 5000 × 0.75 = 3750 var`.

3. `C = 3750 / (314.1593 × 230²) = 225.645 µF`.

4. Line current before: `5000/(230 × 0.8) = 27.1739 A`.

```
After: 5000/230 = 21.7391 A
```

5. Reduction is about 20 percent.

6. Use the nearest standard capacitor size, then recheck pf.

**Engineering check:** Never overcorrect into leading territory without permission. ✓

## 5.3 Series resonance

### 5.3.1 Condition and frequency

Series `RLC` impedance is `Z = R + j(ωL - 1/(ωC))`.
Reactances cancel when `ωL = 1/(ωC)`.
Resonant angular frequency and frequency are:

```
ω0 = 1/√(LC)        f0 = 1/(2π√(LC))
```

At resonance `Z = R`, current is maximal and in phase with supply.
Power factor is unity.
Inductor and capacitor voltages are equal and opposite.
Each can far exceed supply voltage.
That magnification is series resonance's gift and hazard.

### 5.3.2 Quality factor and bandwidth

Quality factor measures selectivity:

```
Q = ω0 L / R = 1/(ω0 C R) = (1/R) √(L/C)
```

Bandwidth (between half-power frequencies) is:

```
BW = f0 / Q = R/(2πL)        in hertz
```

High `Q` means sharp peak and narrow bandwidth.
Low `Q` means broad, forgiving response.
Radio tuning exploits high `Q`.
Power circuits avoid accidental resonance at operating frequency.

**Worked Example 5.4 — series resonance numbers.**

**Problem:** `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF`. Find ω0, f0, Q and the element voltages at resonance.

**Solution:**

1. `ω0 = 1/√(0.1 × 10×10^-6) = 1000 rad/s`.

2. `f0 = 1000/(2π) = 159.1549 Hz`.

3. `Q = ω0 L/R = 1000 × 0.1/20 = 5`.

4. Bandwidth: `f0/Q = 31.831 Hz`.

5. With a 10 V resonant supply, current is `10/20 = 0.5 A`.

6. Inductor voltage magnitude: `0.5 × ω0 L = 0.5 × 100 = 50 V`.

7. That is `Q × 10 V = 50 V`, five times supply.

**Engineering check:** Magnification verified. ✓

## 5.4 Parallel resonance

A parallel `LC` tank resonates at the same `f0 = 1/(2π√(LC))`.
Ideal tank impedance tends to infinity at `f0`.
Real coils carry resistance, so impedance peaks finitely.
Parallel quality factor uses loss resistance `R_p` across the tank:

```
Q_p = R_p / √(L/C)
```

At resonance, line current is minimal (losses only).
Branch currents circulate at `Q` times line current.
Filters and radio front-ends exploit exactly this centred peak.
Motor-starting practice avoids lingering near parallel resonance with supply inductance.

**Worked Example 5.5 — parallel tank quality.**

**Problem:** Tank: `L = 0.1 H`, `C = 10 µF`, loss modelled as `R_p = 1000 Ω` across it. Find f0, Q and the dynamic resistance of the tank.

**Solution:**

1. `f0 = 159.1549 Hz` as in Worked Example 5.4.

2. Characteristic impedance: `√(L/C) = √10000 = 100 Ω`.

```
Q_p = 1000/100 = 10
```

**Engineering check:** Circulating current is roughly ten times the supply current at resonance. ✓

## 5.5 Frequency response `[Advanced Extension]`

Impedance varies with frequency because `X_L` rises and `X_C` falls.
Plotting magnitude and phase against frequency shows selectivity.
Ratios in decibels (Chapter 0, Section 0.10) compress the vertical scale.
A Bode plot draws magnitude (dB) and phase versus log frequency.
Series RLC current peaks at `f0`.
Half-power points sit `BW` apart around the peak.

**Worked Example 5.6 — impedance versus frequency.**

**Problem:** Series RL: `R = 30 Ω`, `L` giving `X_L = 40 Ω` at 50 Hz. Find |Z| and the current as the frequency varies.

**Solution:**

1. `At 25 Hz, X_L = 20 Ω: |Z| = √(30² + 20²) = 36.0555 Ω`.

2. At 50 Hz, `|Z| = 50 Ω`.

```
At 100 Hz, X_L = 80 Ω: |Z| = √(30² + 80²) = 85.44 Ω
```

3. Impedance climbs with frequency for this inductive circuit.

**Engineering check:** Current for fixed voltage falls correspondingly. ✓

### 5.5.1 Different frequencies never mix phasors

Phasors assume one frequency.
A distorted source needs one phasor solution per harmonic.
Add the time-domain results afterwards.
Power adds per harmonic: total `P` is the sum of harmonic powers.
Chapter 12 uses that rule for meter readings on distorted waves.

## 5.6 Deep dives

### 5.6.1 Instantaneous power pulsates `[Advanced Extension]`

Average power hides violent oscillation.
For `v = V_m sin(ωt)` and lagging current, instantaneous power swings between positive and negative values.
Energy flows to the load, then partly back to the source.
Reactive power is the amplitude of that shuttle.

**Worked Example 5.7 — pulsation envelope.**

**Problem:** Load of Worked Example 5.1: average power 120 W. Find the peak and minimum instantaneous power over a cycle.

**Solution:**

1. From Worked Example 5.1: `P = 120 W`, `Q = 160 var`, so `|S| = √(120² + 160²) = 200 VA` at angle `φs = tan⁻¹(160/120) = 53.1301°`.

2. Instantaneous power regroups as `p(t) = P − |S|·cos(2ωt − φs)`: the oscillation amplitude is |S| itself (derived in Section 5.2). The average over a cycle is P.

3. Peak: `p_max = P + |S| = 120 + 200 = 320.0 W`, when the cosine equals −1.

4. Minimum: `p_min = P − |S| = 120 − 200 = −80.0 W`. For part of each cycle the load returns energy to the source.

5. Peak-to-average swing explains why rotating machines vibrate at twice supply frequency under unbalanced reactive duty.

**Engineering check:** Extrema sit symmetric about the average: `120 ± 200` gives `320.0 W` and `−80.0 W`. ✓



### 5.6.2 Conjugate matching (extension) `[Advanced Extension]`

Maximum average power from a reactive source needs complex conjugate load: `Z_L = R_th - jX_th`. Resistance matches; reactance cancels. For `Z_th = 30 + j40 Ω`, optimal load is `30 - j40 Ω`. Plain `R_L = R_th` rule from DC is the resistive special case. Communications receivers care. Power systems avoid both rules.
**Derivation (conjugate matching).** With load `ZL = RL + jXL` on a Thevenin source `Zth = Rth + jXth`, average load power is `PL = |Vth|²·RL / [(Rth + RL)² + (Xth + XL)²]`. The denominator is minimised over XL when `XL = −Xth` (reactances cancel; any residue only adds loss). With XL fixed at cancellation, `PL = |Vth|²·RL/(Rth + RL)²`, whose derivative over RL vanishes at `RL = Rth`. Hence `ZL = Rth − jXth = Zth*`: resistance matches for magnitude, reactance conjugates for cancellation. Plain `RL = Rth` (the DC rule) is the special case `Xth = 0`.


### 5.6.3 Reading Bode magnitudes `[Advanced Extension]`

Worked Example 5.8 impedance values convert to decibels relative to 50 Hz (50 Ω): 25 Hz: `20 log10(50/36.0555) = +2.8400 dB` (lower impedance, higher current). 100 Hz: `20 log10(50/85.4400) = -4.6538 dB`. Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave. Sketch slopes before plotting points.
Transfer-function view: with `H(jω) = **V**out/**V**in`, magnitude and phase versus log frequency (Figure 5.4) replace point-by-point phasor arithmetic. For the first-order RC low-pass `H(jω) = 1/(1 + jω/ωc)`: flat at 0 dB below `ωc`, falling at −20 dB/decade (6.02 dB per octave) above, phase 0° → −45° at `ωc` → −90°. For the second-order series RLC band-pass across R (Section 5.3 values): asymptotes rise at +20 dB/decade to the 0 dB peak at `ω0` and fall at −20 dB/decade beyond, phase swinging +90° → 0° → −90° through resonance. Sketch the asymptotes first; the exact curves round the corners.
 Examiners reward slope reasoning.

### 5.6.4 Pioneer spotlight: Steinmetz system

Chapter 0 credited Steinmetz with phasors. His 1890s papers made AC design calculable by hand. Complex power `S = VI*` is his bookkeeping perfected. Resonance magnification and Q entered engineering language through the same school. Every Bode plot in modern laboratories descends from that algebra.

### 5.6.5 Common errors clinic

- **Printing `Q` in watts.** Reactive power unit is var. Apparent is VA. Only `P` is W.
- **Correcting pf with series capacitor.** Correction capacitors connect in parallel.
- **Resonance voltage blindness.** Coil/capacitor voltages can reach `Q` times supply.
- **Bandwidth in rad/s versus Hz.** `BW_Hz = f0/Q`. Keep units attached.
- **Mixing frequencies in phasors.** Solve per frequency (Section 5.5.1).

### 5.6.6 Concept check

**Q1.** Unity pf load: `Q` equals? *Answer:* Zero.
**Q2.** Series resonance current is limited by? *Answer:* Resistance only.
**Q3.** Parallel resonance line current is? *Answer:* Minimum (loss component only, ideal tank).
**Q4.** Doubling power ratio in dB? *Answer:* +3.01 dB.

### 5.6.7 Series Resonance Quantified

**Worked Example 5.9 — a 100 Hz tuned branch.**

**Problem:** `R = 10 Ω`, `L = 0.1 H`, `C = 25.3303 µF`. Find ω0, f0 and the branch currents at resonance.

**Solution:**

1. Resonant angular frequency: `ω0 = 1/√(LC) = 628.3185 rad/s`.

2. Resonant frequency: `f0 = ω0/(2π) = 100 Hz`.

3. Reactances at resonance: `XL = ω0L = 62.8319 Ω`; `XC = 1/(ω0C) = 62.8319 Ω`. Equal and opposite.

4. Quality factor: `Q = ω0L/R = 62.8319/10 = 6.2832`.

5. Bandwidth: `Δω = R/L = 100 rad/s`, i.e. `Δf = 15.9155 Hz`.

6. Half-power frequencies: `100 ± 7.9577 Hz`.

7. Voltage magnification: component voltage at resonance is Q times supply voltage.

8. With 10 V supply, coil and capacitor each see `62.8319 V`.

9. That magnification overheats tuning capacitors in careless designs.

**Engineering check:** Series resonance magnifies component voltage at fixed supply current; a voltage-driven parallel tank magnifies circulating branch current at fixed line voltage. ✓

### 5.6.8 Selectivity in Practice

Radio tuners are variable-capacitor resonance circuits. Turn the knob; capacitance changes; `f0` tracks the desired station. Q sets station separation ability. Bandwidth sets audio fidelity trade-off. Too-high Q slices sidebands and distorts speech. Too-low Q admits neighbouring stations as interference. Filter designers balance Q against loss from the start. Crystal filters push Q into the thousands for channel selection. BEE scope: compute f0, Q and bandwidth, and interpret the response curve. Appendix B L8 measures the half-power points on a bench network.

### 5.6.9 Power-Factor Correction Sized

**Worked Example 5.10 — capacitor for 0.8 to 0.95.**

**Problem:** Load: 5 kW at 230 V, 50 Hz, pf 0.8 lagging. Find the capacitor reactive power and capacitance to raise the pf to 0.95.

**Solution:**

1. Initial reactive power: `Q1 = P·tan(acos 0.8) = 5000 × 0.75 = 3750 var`.

```
Target pf 0.95: Q2 = 5000 × tan(acos 0.95) = 5000 × 0.3287 = 1643.4205 var
```

2. Capacitor must supply: `Qc = Q1 - Q2 = 2106.5795 var`.

```
Capacitance: C = Qc/(ωV²) = 2106.58/(314.159 × 52900) = 126.7571 µF
```

3. Standard size: 125 µF (nearest commercial value), giving pf ≈ 0.949.

4. Line current falls from `27.1739 A` to `22.9106 A`.

5. Feeder losses fall with current squared: saving ≈ 29 percent of feeder loss.

6. Correction never targets unity exactly; leading vars at light load cause voltage rise.

**Engineering check:** Detuned capacitor banks avoid harmonic resonance with supply inductance. ✓

### 5.6.10 Parallel Resonance Contrast

Parallel RLC at resonance: impedance peaks (pure resistance `R` in the parallel-R form). Supply current minimises. Branch currents circulate at Q times line current. Tank circuits in oscillators exploit that circulating current. Duality with series resonance is exact: swap current and voltage roles. Anti-resonance is the older name for the parallel case. Coil resistance in practical inductors shifts and lowers the peak slightly. BEE examinations test both forms; write the dual explicitly to avoid mix-ups. Supplier current minimum is the parallel signature. Current maximum is series.

### 5.6.11 Coupled Circuits Preview `[Advanced Extension]`

Two coils sharing flux exchange energy at resonance frequencies that split apart. Reflected impedance appears in the primary: `Z_reflected = (ωM)²/Z_secondary`. Tuned transformers in radio exploited that reflection for selectivity. Power transformers (Chapter 8) operate far from tuning: flat response is the goal. Mutual inductance `M = k√(L1L2)` (Chapter 7) quantifies coupling tightness. Loose coupling (k small) suits signal transfer. Tight coupling (k → 1) suits power. Resonant wireless power transfer revives these equations in modern products. BEE scope stops at recognising reflected reactance/resistance signs.

### 5.6.12 Damping and Transient Resonance Link `[Advanced Extension]`

Chapter 3 ring frequency and Chapter 5 resonance frequency are the same `ω0`. Q measures both ringing persistence and steady-state sharpness. Switching a capacitor bank onto an inductive supply rings at network resonance. Capacitor-bank switching transients damage contacts for this reason. Detuning reactors move resonance away from harmonic frequencies. One parameter set (L, C, R) thus governs transients, resonance and filtering alike. Master `ω0 = 1/√(LC)` and `Q = ω0L/R`; the rest is commentary.

### 5.6.13 Parallel Resonance Quantified

**Worked Example 5.11 — dynamic resistance of a practical tank.**

**Problem:** A coil `L = 0.1 H` with series loss `R = 10 Ω` parallels a lossless capacitor `C = 25.3303 µF` (the Section 5.5 branch values regrouped). Resonance remains near `f0 = 100 Hz`. Find Rd, Q and the bandwidth of the tank.

**Solution:**

1. At anti-resonance the tank presents a purely resistive impedance, the dynamic resistance:

```
Rd = L/(R·C) = 0.1/(10 × 25.3303×10⁻⁶) = 394.7841 Ω
```

2. Supply current at resonance is minimal: line current is just `V/Rd`.

3. The 10 V source fixes the tank voltage at 10 V: parallel elements share the line voltage. What magnifies is branch current: the circulating current is approximately `Q × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop, while the source supplies only the 25.33 mA loss component through Rd.

4. With coil resistance in the inductive branch, true anti-resonance shifts slightly to `fp = (1/2π)√(1/(LC) − (R/L)²) = 98.73 Hz`, just below the ideal 100 Hz; the Rd formula above uses the ideal-frequency approximation.

5. That current magnification at fixed voltage is the dual of series behaviour and the working principle of tuned amplifiers and RF tanks.

6. Coil loss caps Rd in practice. Superconducting or air-core coils raise Rd toward the lossless ideal.

**Engineering check:** Cross-checks: `Rd = Q·ω0L = (ω0L)²/R` ties Rd, Q and bandwidth together; compute one and verify with another. ✓

### Extended study: filter families survey `[Advanced Extension]`

Low-pass filters pass DC to a cut-off and reject above. High-pass mirrors them. Band-pass selects a channel (resonance centred). Band-stop rejects a notch, used against known interference frequencies such as 50 Hz hum.
Passive LC filters built from this chapter's elements remain in switch-mode power supply inputs, where they attenuate conducted emissions toward regulatory limits.
Active RC filters add op-amps (Appendix A) to buffer impedance interactions.
Digital filters in firmware have displaced most signal filtering but not power filtering, where currents and voltages are too large for silicon.
Cut-off steepness grows with filter order (number of reactive sections).
Component losses blunt every theoretical skirt; Q sets real-world selectivity.
BEE scope: classify by response shape, state one application each. Design optimisation belongs to filter courses.

### Extended study: resonance hazards

Series resonance magnifies component voltages Q-fold. Tuning capacitors in transmitters fail explosively when Q is misjudged.
Parallel resonance magnifies circulating currents Q-fold. Busbars near tuned banks carry hidden ampacity demands.
Power-system capacitor banks resonate with supply inductance, amplifying harmonic currents into overheating or protective trips. Detuning reactors move the bank resonance below dangerous harmonics.
Ferroresonance with transformer magnetising inductance and cable capacitance produces bizarre overvoltages in lightly loaded networks.
The unifying lesson: resonance is energy storage exchanging at high circulation. Storage elements need ratings for circulation, not just throughput.
Appendix B L7 measures magnification safely at bench voltages. Industrial apparatus applies the same numbers with respect.
Always ask where `ω0` falls in any LC installation before energising. Five seconds of arithmetic prevents the classic accidents.

### Extended study: coupled resonance preview `[Advanced Extension]`

Two tuned circuits coupled at coefficient k split into two resonance peaks when coupling is tight. Critical coupling occurs near the point where the response just flattens to a single maximum. Over-coupling double-peaks; under-coupling single-peaks below maximum transfer.
Radio IF transformers exploited controlled double-tuning for bandwidth shaping.
Wireless power pads tune both sides to one frequency and accept the split-mode design space.
Reflected impedance (Section 5.6 extended study) is the analysis tool: the secondary presents resistance and reactance to the primary at each frequency.
BEE scope is recognition of the phenomena and the reflection formula.

### Extended study: bandwidth arithmetic cross-checks

**Worked Example 5.8 — half-power frequencies locate the edges.**

**Problem:** Series branch of Example 5.5: `f0 = 100 Hz`, bandwidth `Δf = 15.9155 Hz`. Find the half-power frequencies f1 and f2 and the quality factor Q.

**Solution:**

1. Half-power (3 dB) frequencies: `f1 = 100 − 7.9577 = 92.0423 Hz`; `f2 = 100 + 7.9577 = 107.9577 Hz`. (For high Q the edges sit symmetrically in angular frequency; exact roots differ negligibly here.)

2. At f1 and f2 the current falls to `1/√2 = 0.7071` of its resonant peak and power to half.

3. Appendix B L7 sweeps frequency hunting these edges with a signal generator.

4. Selectivity specifications quote bandwidth at stated attenuation decades (−3 dB, −20 dB). Shape factor (ratio of −20 dB to −3 dB widths) quality-grades filters.

5. Crystal and ceramic filters achieve shape factors near unity; simple LC tanks remain sloppy and cheap. Application chooses.

**Engineering check:** Quality factor by definition: `Q = f0/Δf = 100/15.9155 = 6.2832`. ✓ Matches `ω0L/R` from Section 5.5. Two routes, one number — the expected examination verification. ✓

### Extended study: resonance in power systems

Network resonance between cable capacitance and transformer inductance inverts during light-load switching, producing sustained overvoltages (ferroresonance family, Section 5.5 extended study hazards).
Harmonic currents from drives amplify through capacitor banks whose resonance aligns with a harmonic order. Detuning reactors retune banks below the fifth harmonic typically.
series-compensated transmission lines cancel line reactance at fundamental to transfer more power — deliberate utility-scale resonance management.
The Chapter 5 vocabulary (f0, Q, magnification) operates at every voltage level here.
Protection philosophy: detect, detune locally, or ride through with rated margins.
BEE scope: name the phenomenon and the detuning remedy in one line each.

### Extended study: tank current minimum in numbers

**Worked Example 5.9 — parallel tank line current.**

**Problem:** Tank of Example 5.7: dynamic resistance `Rd = 394.7841 Ω` at 100 Hz anti-resonance. Find the line current at 230 V excitation.

**Solution:**

1. Excited at 230 V: line current is minimal, `I = 230/394.7841 = 0.5826 A`.

2. The same tank at 100 V excitation circulates branch current `100/62.8319 = 1.5915 A` through coil and capacitor while drawing only `100/394.7841 = 0.2533 A` from the source.

3. Circulating-to-line ratio ≈ Q = 6.2832, the parallel dual of series voltage magnification (Section 5.5 extended study).

4. Component voltage ratings must respect circulation: capacitors across tanks see full tank voltage continuously.

5. Off-resonance, tank impedance collapses toward the lower reactance branch and line current climbs steeply — the selectivity mechanism of Example 5.8.

**Engineering check:** Q measurement from tank impedance peak width repeats the series bandwidth arithmetic exactly. ✓

### Extended study: tank circulation at mains voltage

**Worked Example 5.10 — branch current in the Example 5.7 tank.**

**Problem:** Tank elements `L = 0.1 H` (XL = 62.8319 Ω at 100 Hz) and `C = 25.3303 µF` (XC = 62.8319 Ω), excited at 230 V. Find the branch circulating current and its ratio to the line current.

**Solution:**

1. Branch circulating current: `Ibranch = 230/62.8319 = 3.6606 A`.

2. Line current at anti-resonance: `230/394.7841 = 0.5826 A` (Example 5.9).

3. Ratio 6.2832 = Q, as duality demands.

4. Capacitor voltage rating must exceed 230 V peak considerations with margin — the tank sustains full excitation across each element continuously.

5. Coil current rating likewise follows branch, not line, current. Undersizing by line current is the tank-circuit design blunder.

**Engineering check:** Transmitter tank capacitors are physically large for exactly this thermal reason. ✓

### Extended study: measurement of Q

Three bench routes: bandwidth ratio `Q = f0/Δf` (Example 5.8); voltage magnification ratio at resonance (Section 5.5); impedance peak width on the tank (Example 5.9).
Each reveals different instrument demands: frequency sweep, voltmeter ranges, impedance bridge.
Lossy coils in iron-core inductors lower Q through hysteresis and eddy terms (Section 7.7.2 scalings) — frequency-dependent Q follows.
Air-core RF coils reach Q in the hundreds; power-frequency iron chokes sit far lower.
State measurement frequency with every quoted Q, as Section 4.6 extended study demands for reactances.

### Extended study: off-resonance behaviour at twice f0

**Worked Example 5.11 — the skirt in numbers.**

**Problem:** Series branch of Example 5.5 (`R = 10 Ω`, L = 0.1 H, C = 25.3303 µF, f0 = 100 Hz) driven at 200 Hz (2f0) with 10 V. Find the reactances, impedance and current at twice the resonant frequency.

**Solution:**

1. `Reactances: XL = 2ω0L = 125.6637 Ω; XC = 1/(2ω0C) = 31.416 Ω`.

2. Net reactance: `X = 125.6637 − 31.416 = 94.2478 Ω` inductive.

3. Impedance: `|Z| = √(10² + 94.2478²) = 94.7769 Ω`... precisely `√(100 + 8882.6) = 94.7769 Ω` (94.2478² = 8882.64).

```
Angle: atan(94.2478/10) = 83.9434°
```

4. Current: `I = 10/94.7769 = 0.1055 A` — barely a tenth of the 1 A resonant current.

5. Selectivity made quantitative: one octave away, the tank rejects 89 percent of its resonant current.

6. Half-power edges (Example 5.8) sit much closer (±8 Hz); the skirt beyond them falls smoothly.

7. Log-frequency response plots (decades) display this symmetry-professionally; linear plots compress the action near f0.

**Engineering check:** Appendix B L7 sweeps across these landmarks deliberately. ✓

### Extended study: coupling in filters `[Advanced Extension]`

Cascaded tuned sections interact through loading unless buffered. Chebyshev filter theory staggers section resonances to shape flat passbands with steep skirts, trading ripple for selectivity.
Insertion-loss design couples source and load resistances into the ladder from the start — the Chapter 2 loading lesson at system scale.
BEE scope is recognition: coupled resonators, staggered tuning vocabulary, buffer necessity.
Power-supply LC filters cascade sections for conducted-emission compliance (Section 5.5 extended study filter survey).

### Extended study: below-resonance skirt

**Worked Example 5.12 — half the resonant frequency.**

**Problem:** Series branch of Example 5.5 (`R = 10 Ω`, L = 0.1 H, C = 25.3303 µF, f0 = 100 Hz) driven at 50 Hz (f0/2) with 10 V. Find the reactances, impedance and current at half the resonant frequency.

**Solution:**

1. `Reactances: XL = ω0L/2 = 31.416 Ω; XC = 2/(ω0C) = 125.6637 Ω`.

2. Net reactance: `X = 31.416 − 125.6637 = −94.2478 Ω` (capacitive).

```
Impedance: |Z| = √(10² + 94.2478²) = 94.7768 Ω, angle −83.9434°
```

```
Current: I = 10/94.7768 = 0.1055 A
```

3. Compare Example 5.11 at 2f0: X = +94.2478 Ω, |Z| = 94.7769 Ω, I = 0.1055 A. The magnitudes match mirror-symmetrically while signs oppose — the classic series-resonance symmetry about f0 on a logarithmic frequency axis.

4. Component voltages remain lopsided: VC dominates below resonance, VL above it. Capacitor stress peaks on the low side in this topology.

**Engineering check:** Examiners pair the two skirt points in single questions. Compute X at each side; R never changes. ✓

### Extended study: magnification at higher drive

**Worked Example 5.13 — hundred-volt drive.**

**Problem:** Same branch at resonance (pure 10 Ω) driven by 100 V. Find the current.

**Solution:**

1. Same branch at resonance (pure 10 Ω) driven by 100 V: current `I = 100/10 = 10 A`; coil and capacitor voltages each `10 × 62.8319 = 628.319 V`.

2. Supply 100 V produces 628 V across storage elements — magnification Q = 6.2832 applied directly.

3. Insulation and capacitor voltage ratings must cover resonance transients during sweep or tuning, even when steady operating voltage is modest.

4. Radio transmitters manage this with tapped coils and careful drive sequencing. Power-factor banks detune deliberately to avoid operating near magnification at harmonic frequencies (Sections 5.5–5.6 extended studies hazards).

**Engineering check:** Resonance is energy circulation; ratings follow circulation. ✓

### Extended study: bandwidth as a percentage

**Worked Example 5.14 — fractional bandwidth.**

**Problem:** Series branch of Example 5.5: resonance at `f0 = 100 Hz` with quality factor `Q = 6.2832`. Find the fractional bandwidth in percent.

**Solution:**

1. Bandwidth: `Δf = f0/Q = 100/6.2832 = 15.9155 Hz`.

2. Fractional bandwidth: `Δf/f0 × 100 = 15.9155%`.

3. Filter datasheets quote fractional bandwidth when centre frequencies vary across a product family; Q then reads off directly.

4. Narrowband RF channels live below 1 percent fractional bandwidth (crystal territory). Audio tone controls live at tens of percent. Power-frequency correction banks avoid the resonance band altogether by detuning (Sections 5.6, 5.8 extended studies).

**Engineering check:** Since `Q = f0/Δf`, fractional bandwidth is simply `100/Q` percent: `100/6.2832 = 15.9155%`. Both routes agree. ✓
### Extended study: circulating var rating

**Worked Example 5.15 — tank var circulation.**

**Problem:** Tank of Example 5.10 at 230 V: branch current `3.6606 A`. Find the circulating reactive power in the tank.

**Solution:**

1. Circulating reactive power: `230 × 3.6606 = 841.938 var`.

2. The source supplies only `230 × 0.5826 = 133.998 W`-class real power at anti-resonance (resistive component), while internal circulation exceeds 800 var.

3. Capacitor var ratings, coil heating ratings and busbar ampacity all follow the 841.938 var circulation, not the line quantities.

**Engineering check:** Design reviews that size tank components from line current fail thermally. Circulation-first sizing is the professional rule repeated from Example 5.10 with energy units attached. ✓

### Extended study: half-power current landmark

**Worked Example 5.16 — current at the band edges.**

**Problem:** Series branch of Example 5.5 driven at resonance by 10 V. Find the peak current.

**Solution:**

1. Series branch of Example 5.5 driven at resonance by 10 V: peak current `I0 = 10/10 = 1 A`.

2. At half-power frequencies f1/f2 (Example 5.8: 92.0423 Hz and 107.9577 Hz), current falls to `I0/√2 = 0.7071 A` and resistive power halves.

3. Bench procedure (Appendix B L7): peak-hunt first, then walk frequency until the ammeter reads 0.7071 of peak on each side. Bandwidth is the distance between those two crossings — no formula needed at the bench, every formula behind it.

4. Parallel-tank dual: line current at anti-resonance with 100 V excitation is `100/394.7841 = 0.2533 A` (Example 5.7 tank), rising √2-fold at its own half-power edges.

**Engineering check:** Examiners define bandwidth by these crossings. State the 0.7071 factor explicitly; it is the definition, not a detail. ✓

## 5.7 Chapter summary

- `S = VI* = P + jQ`. `pf = P/|S| = cos φ`.
- Correction capacitor: `Q_C = P(tan φ1 - tan φ2)`, `C = Q_C/(ωV²)`.
- Series resonance: `f0 = 1/(2π√(LC))`, `Q = (1/R)√(L/C)`, `BW = f0/Q`.
- Parallel resonance peaks impedance; `Q_p = R_p/√(L/C)`.
- Solve each frequency separately. Never add phasors of different frequencies.

## 5.8 Problems

**Section A — conceptual.**
- **P5.1** A load takes 230 V rms and 5 A rms at power factor 0.85. Find average power. `[A]`
- **P5.2** Find the phase angle for power factor 0.8. `[A]`
- **P5.5** Find resonant frequency for `L = 50 mH`, `C = 20 µF`. `[A]`

**Section B — standard.**
- **P5.3** A load absorbs 3000 W and 4000 var inductive. Find apparent power and power factor. `[B]`
- **P5.4** Correct a 4 kW, pf 0.8 lagging load at 230 V, 50 Hz to unity power factor. Find capacitance. `[B]`
- **P5.6** Find `Q` for series `R = 10 Ω`, `L = 50 mH`, `C = 20 µF` at resonance. `[B]`
- **P5.9** Voltage is 50 V rms, current 2 A rms, phase angle 30 degrees (current lagging). Find average power. `[B]`
- **P5.10** Find reactance and current for 47 µF on 230 V rms, 50 Hz. `[B]`

**Section C — extension.**
- **P5.7** For the circuit of P5.5 and P5.6 taken together, find resonant bandwidth. `[C]`
- **P5.8** A series resonant circuit has `Q = 5`. With 20 V rms at resonance, find inductor voltage magnitude. `[C]`
- **P5.11** A parallel tank has `L = 0.2 H`, `C = 5 µF`. Find resonant frequency. Comment on the LC product versus P5.5. `[C]`
- **P5.12** A 10 kW load at 230 V has pf 0.7071 lagging. Find supply current before correction and capacitor vars for unity correction. `[C]`

Answers to all problems are in Appendix C.
