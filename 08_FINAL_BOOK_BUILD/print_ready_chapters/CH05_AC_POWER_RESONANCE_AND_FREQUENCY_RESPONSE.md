# Chapter 5 — AC Power, Resonance and Frequency Response

Average/reactive/apparent power, power factor, series resonance. — power-factor correction, parallel resonance. `[Advanced Extension]` — complex power, quality factor Q0, bandwidth and Bode reading.

### Why This Matters

A transformer, a cable, or a utility bill cares only about apparent power drawn and how much of it does useful work. Separating active, reactive, and apparent power sizes equipment correctly, explains power-factor penalties, and exposes wasted current that heats conductors without turning a shaft. Resonance is the sharp edge of the same physics: a precision tuning tool in radios and filters, yet an overvoltage hazard on power buses when inductance and capacitance conspire. This chapter separates the three powers first, then treats resonance as both instrument and danger.

## 5.0 Power has three faces

Average power does useful work. Resonance also governs magnetic energy exchange, whose circuit form is treated in Chapter 7. Reactive power shuttles energy back and forth. Apparent power sizes the equipment that carries both. Confusing the three faces causes most AC errors. This chapter separates them cleanly, then uses resonance and frequency response.

## 5.1 Average, reactive and apparent power

For rms phasors `V`, `I` with load angle `φ` (voltage minus current):

```
P = V_rms I_rms cos φ        average power, watts
Q = V_rms I_rms sin φ        reactive power, var (positive inductive)
                               (quality factor is Q0 from Section 5.3
                               onward)
S = V_rms I_rms              apparent power, VA
pf = cos φ = P/S
```

Complex power compresses all three:

```
S = V I* = P + jQ
```

The star is the conjugate of current (Chapter 0). Positive `Q` means inductive (lagging) load. Negative `Q` means capacitive (leading) load. Resistor absorbs `P` only. Ideal `L` and `C` absorb and return `Q` only. Inductors and capacitors exchange energy every quarter cycle.

**Worked Example 5.1 — complex power.**

**Problem:** Source `100∠0° V` rms feeds `Z = 30 + j40 Ω`. Find the current I and the complex power S = P + jQ.

```
source 100∠0° V (+)---[Z = 30 + j40 Ω]---+ back to (−)
find I phasor and S = V·I* = P + jQ (passive sign)
```

Plan: Ohm's law in phasors, then complex power.


**Solution:**

1. `Current: I = 100/(30+j40) = 2∠-53.1° A`.

2. `Complex power: S = V I* = 100 × 2∠53.1° = 120 + j160`.

3. So `P = 120 W`, `Q = 160 var` inductive, `|S| = 200 VA`, `pf = 0.6` lagging.

**Engineering check:** `I^2R = 4 × 30 = 120 W` ✓

![Figure 5.1: Series resonance response](../../06_BOOK_ASSETS/figures/fig08_series_resonance.png)


### 5.1.1 Power triangle

All phasors in this chapter are the locked cosine-reference RMS phasors of Section 0.4.1 (`v(t) = Re{√2·V·e^(jωt)}`), so `S = V·I*` needs no factor of ½ anywhere below. `P` and `Q` form legs of a right triangle. Hypotenuse is `S`. Angle at the origin is `φ`. Improve power factor and the triangle narrows. Supply current falls for the same useful watts. Cables, transformers and bills all benefit. Utilities therefore penalise persistently poor power factor.

**Common trap:** conjugate forgotten: S = V·I* not V·I (sign of Q flips). (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.2 — triangle reading.**

**Problem:** A load takes `P = 1200 W` and `Q = 900 var` inductive. Find |S|, the power factor and the supply current at 230 V.

```
load absorbs P = 1200 W, Q = 900 var inductive at 230 V
power triangle: |S| hypotenuse, pf = P/|S|, I = |S|/V
```

Plan: triangle geometry; current from apparent power.


**Solution:**

1. `S = √(1200^2 + 900^2) = 1500 VA`.

2. `pf = 1200/1500 = 0.8 lagging`.

**Engineering check:** Current at 230 V is `1500/230 = 6.5217 A`. ✓

**Derivation (instantaneous and complex power).** Let `v(t) = Vm·cos(ωt)` and a lagging load draw `i(t) = Im·cos(ωt − φ)` (the locked cosine reference). Multiplying:

`p(t) = v·i = (Vm·Im/2)·[cos φ + cos(2ωt − φ)]`

Expand with `cos(2ωt − φ) = cos2ωt·cosφ + sin2ωt·sinφ` and name `P = Vrms·Irms·cosφ`, `Q = Vrms·Irms·sinφ`:

`p(t) = P·(1 + cos 2ωt) + Q·sin 2ωt`

The oscillation amplitude is `√(P^2 + Q^2) = |S|`, which is why Worked Example 5.8 extrema sit at `P ± |S|`. In phasors, average products pick the conjugate: `S = V·I* = P + jQ`, because `Re{V·I*} = Vrms·Irms·cosφ` while `Im{V·I*} = Vrms·Irms·sinφ` for lagging current — the conjugate is what turns the current angle negative in the product. This one convention (current conjugate, never both) is used book-wide.

**Common trap:** pf angle beyond 90° handling — cosφ = P/|S| with φ from the triangle, not arcsin alone. (See also the Common Errors Clinic, Section 5.6.)

![Figure 5.2: Power triangle](../../06_BOOK_ASSETS/figures/fig14_power_triangle.png)


## 5.2 Power-factor correction

A capacitor in parallel supplies lagging vars locally. Load watts stay unchanged. Line current falls. Capacitor vars needed:

```
Q_C = P (tan φ1 - tan φ2)
```

Fresh symbols: `φ1` before correction, `φ2` after (zero for unity). Capacitance follows from `Q_C = ω C V^2`.

**Worked Example 5.3 — correction to unity.**

**Problem:** Load: 5 kW at pf 0.8 lagging, 230 V, 50 Hz. Find the compensating capacitor reactive power and capacitance for unity pf.

```
load 5 kW at 0.8 pf lagging + parallel compensating capacitor (to be
sized)
capacitor connected ACROSS load (parallel), at fixed 230 V
```

Plan: vars to cancel = P·(tanφ1 − tanφ2); C from Qc = ωCV<sup>2</sup>.


**Solution:**

1. `tan φ1 = tan(acos 0.8) = 0.75`.

2. `Q_C = 5000 × 0.75 = 3750 var`.

3. `C = 3750 / (314.1593 × 230^2) = 226 µF`.

4. Line current before: `5000/(230 × 0.8) = 27.2 A`.

```
After: 5000/230 = 21.7 A
```

5. Reduction is about 20 percent.

6. Use the nearest standard capacitor size, then recheck pf.

**Engineering check:** Never overcorrect into leading territory without permission. ✓

**Common trap:** sizing C from Qc = ωCV<sup>2</sup> with V the load voltage (parallel), not the source short-circuit value. (See also the Common Errors Clinic, Section 5.6.)

![Figure 5.3: Frequency response](../../06_BOOK_ASSETS/figures/fig19_frequency_response.png)


## 5.3 Series resonance

### 5.3.1 Condition and frequency

Series `RLC` impedance is `Z = R + j(ωL - 1/(ωC))`. Reactances cancel when `ωL = 1/(ωC)`. Resonant angular frequency and frequency are:

```
ω0 = 1/√(LC)
f0 = 1/(2π√(LC))
```

At resonance `Z = R`, current is maximal and in phase with supply. Power factor is unity. Inductor and capacitor voltages are equal and opposite. Each can far exceed supply voltage. That magnification is series resonance's gift and hazard.

### 5.3.2 Quality factor and bandwidth

Quality factor `Q0` (dimensionless, not reactive power `Q`) measures selectivity:

```
Q0 = ω0 L / R = 1/(ω0 C R) = (1/R) √(L/C)   (Q0 = quality factor,
dimensionless)
```

**Derivation of `Q0` from energy (why the formula is what it is).** `Q0` is defined physically as

```
Q0 = 2π × (peak energy stored in L and C at ω0) / (energy dissipated in
R per cycle at ω0)
```

At series resonance the current is `i(t) = I_m·cos(ω0·t)` (peak `I_m`). The inductor's stored energy `½·L·i^2` peaks at `½·L·I_m^2` — and at that instant the capacitor energy is zero, having just handed all its energy to the inductor; half a cycle later the roles swap, the *total* stored energy `½·L·I_m^2` remaining constant (ideal tank: energy just sloshes L ↔ C). Energy dissipated in `R` per cycle is average power times period: `(½·I_m^2·R)·(2π/ω0)`. Therefore

```
Q0 = 2π · (½·L·I_m²) / (½·I_m²·R·2π/ω0) = ω0·L/R = 1/(ω0·C·R) =
(1/R)·√(L/C)
```

The dual parallel-tank proof is identical with voltage peak `V_m`: peak stored `½·C·V_m^2`, dissipated per cycle `(½·V_m^2/Rp)·(2π/ω0)`, giving `Q_p = Rp·ω0·C = Rp/(ω0·L) = Rp/√(L/C)`. One energy ratio explains all three faces of high `Q0`: sharp frequency peaks (little energy lost per cycle, so the response builds narrowly), huge voltage/current magnification (the same sloshing energy appears as `Q0`× terminal quantities), and long ring-down (stored energy leaks away slowly when only `1/Q0` of it dies per cycle — the transient twin of the sharp peak).

Derivation: half power means `|Z|^2 = 2R^2`, i.e. `(ωL − 1/(ωC))^2 = R^2`. Taking roots, `ωL − 1/(ωC) = ±R`; multiplying by `ω/L`-form `ω^2 ∓ (R/L)·ω − 1/(LC) = 0` gives the exact half-power angular frequencies `ω1,2 = ∓α + √(α^2 + ω0^2)` with `α = R/(2L)`. Subtracting the roots, `Δω = R/L = ω0/Q0`, hence `BW = Δf = R/(2πL) = f0/Q0` in hertz. The product `ω1·ω2 = ω0^2` (geometric mean at `ω0`) is the exact statement behind every "symmetric approximation": arithmetic symmetry `f0 ± Δf/2` errs increasingly as Q falls.

Bandwidth (between half-power frequencies) is:

```
BW = f0 / Q0 = R/(2πL)
in hertz
```

High `Q0` means sharp peak and narrow bandwidth. Low `Q0` means broad, forgiving response. Radio tuning exploits high `Q0`. Power circuits avoid accidental resonance at operating frequency.

**Worked Example 5.4 — series resonance numbers.**

**Problem:** `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF`, driven by 10 V rms at resonance. Find ω0, f0, Q0 and the element voltages at resonance.

```
series loop [R = 20 Ω]—[L = 0.1 H]—[C = 10 µF], 10 V rms drive
at ω0 reactances cancel: voltages across L, C magnify Q0×
```

Plan: ω0, Q0 = ω0L/R, then element voltages at resonance current.


**Solution:**

1. `ω0 = 1/√(0.1 × 10×10^-6) = 1000 rad/s`.

2. `f0 = 1000/(2π) = 159 Hz`.

3. `Q0 = ω0 L/R = 1000 × 0.1/20 = 5`.

4. Bandwidth: `f0/Q0 = 31.831 Hz`.

5. With a 10 V resonant supply, current is `10/20 = 0.5 A`.

6. Inductor voltage magnitude: `0.5 × ω0 L = 0.5 × 100 = 50 V`.

7. That is `Q0 × 10 V = 50 V`, five times supply.

**Engineering check:** Magnification verified. ✓

**Common trap:** voltage magnification is Q0× source voltage only at resonance, only across L or C alone. (See also the Common Errors Clinic, Section 5.6.)

## 5.4 Parallel resonance

A parallel `LC` tank resonates at the same `f0 = 1/(2π√(LC))`. Ideal tank impedance tends to infinity at `f0`. Real coils carry resistance, so impedance peaks finitely. Parallel quality factor uses loss resistance `R_p` across the tank:

```
Q_p = R_p / √(L/C)
```

At resonance, line current is minimal (losses only). Branch currents circulate at `Q0` times line current. Filters and radio front-ends exploit exactly this centred peak. Motor-starting practice avoids lingering near parallel resonance with supply inductance. A tank whose loss sits in series with the coil (the practical coil) shifts its unity-power-factor anti-resonance slightly below `f0` to `fp`; Worked Example 5.6 derives that shift and the exact `Rd` there.

**Worked Example 5.5 — parallel tank quality.**

**Problem:** Tank: `L = 0.1 H`, `C = 10 µF`, loss modelled as `R_p = 1000 Ω` across it. Find f0, Q0 and the dynamic resistance of the tank.

```
parallel tank to ground: [L = 0.1 H] ∥ [C = 10 µF] ∥ [Rp = 1000 Ω loss]
at f0 the tank presents Rd = Rp; branch currents circulate Q0×
```

Plan: Qp = Rp/√(L/C); Rd from the parallel-loss model.


**Solution:**

1. `f0 = 159 Hz` as in Worked Example 5.4.

2. Characteristic impedance: `√(L/C) = √10000 = 100 Ω`.

```
Q_p = 1000/100 = 10
```

3. Dynamic resistance at resonance: `Rd = Rp = 1000 Ω` (the parallel loss resistor across the tank).

**Engineering check:** Circulating current is roughly ten times the supply current at resonance. ✓

A *practical* tank puts the coil loss `R` in series with `L`, in parallel with `C`. Three frequencies must then be kept apart — confusing them is the classic parallel-resonance error:

| Frequency | Definition | Meaning |
|---|---|---|
| `f0 = 1/(2π√(LC))` | lossless tank resonance | L and C reactances equal; reference only |
| `fp = (1/2π)·√(1/(LC) − (R/L)^2)` | exact unity power factor | susceptance vanishes; `Z(jωp) = Rd = L/(RC)` exactly, purely resistive |
| `fm` | maximum impedance magnitude (minimum line current) | sits between `fp` and `f0` |

For `Q0 ≥ 10` all three practically merge (separations are of order `1/(2Q0^2)`). Below `Q0 ≈ 10` they separate measurably and the distinctions matter — protection and tuning that assume "resonance = minimum current = unity pf" all at one frequency go wrong.

**Common trap:** Rd is the parallel-equivalent loss resistance, not the series coil R (orders apart). (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.6 — dynamic resistance of a practical tank.**

**Problem:** Coil `L = 0.1 H` with series loss `R = 10 Ω` parallels `C = 25.3 µF`, across 10 V. Find unity-pf anti-resonance `fp`, exact `Rd` there, `Q0` and bandwidth.

```
practical tank: branch 1 = [R = 10 Ω in series with L = 0.1 H]; branch 2
= [C = 25.3 µF]
both across 10 V; unity-pf fp where Im(Y) = 0, Z = L/(RC) exactly
```

Plan: admittance zero-imaginary condition; keep fp, fm, f0 apart.


**Solution:**
1. Tank admittance `Y = 1/(R + jωL) + jωC`. `Im(Y) = 0` gives `ωp^2 = 1/(LC) − (R/L)^2` (`fp = 98.73 Hz`). There `Re(Y) = R/(R^2 + ωp^2L^2) = RC/L` exactly (the `R^2` terms cancel: `ωp^2L^2 = L/C − R^2`), so `Z(jωp) = Rd = L/(RC) = 395 Ω`, purely resistive, no approximation.
2. At fp line current is `V/Rd` (25.33 mA at 10 V) in phase — not minimal: `|Z|` peaks at `fm = 99.98 Hz` (`|Z| = 399.75 Ω`, 25.02 mA). Keep `fp` (unity pf), `fm` (max |Z|) and `f0` (lossless) apart. `Q0 = ω0L/R = 6.2832`; `Δf ≈ fp/Q0 = 15.71 Hz`.
3. Branch currents at fp (10 V): coil `10/62.8319 = 159.2 mA` (`Q0 × Iline`); capacitor `10·ωp·C = 157.1 mA` (`√(Q0^2−1) × Iline`).
4. At `f0 = 100 Hz`: `Z = 395 − j62.832 Ω` — `Re(Z) = Rd` but net capacitive (9.04° lead).

**Engineering check:** Cross-check `Rd = Q0·ω0L = (ω0L)^2/R` ties Rd, Q0 and bandwidth together. ✓

**Common trap:** evaluating the practical tank at f0 instead of fp and apologising for the mismatch. (See also the Common Errors Clinic, Section 5.6.)

## 5.5 Frequency response and Bode plots `[Advanced Extension]`

A transfer function compresses a whole frequency sweep into one ratio of phasors: `H(jω) = Vout(jω)/Vin(jω)`. Its magnitude in decibels is `20·log10|H(jω)|` (20 because phasor ratios are voltage-like; power ratios use 10·log<sub>10</sub>, and 200·log<sub>10</sub>|Z|/|Zref| etc. follow the same rule), and its phase is `∠H(jω)`. A Bode plot draws both against log frequency.

Asymptotic (straight-line) Bode plotting is a 60-second hand skill once the slope rules are memorised as physics, not ritual: *each real pole adds −20 dB/decade above its corner, each real zero adds +20 dB/decade; phase bends by 45° per decade near the corner, reaching ∓45° exactly at the corner for a single pole/zero.*

**First-order RC sections.** Low-pass `H(jω) = 1/(1 + jω/ωc)`: flat 0 dB below `ωc`, −3.01 dB exactly at `ωc`, falling at −20 dB/decade (−6.02 dB/octave) above; phase 0° → −45° at `ωc` → −90°, approximated as a straight −45°/decade run from `0.1ωc` to `10ωc`. High-pass `H(jω) = (jω/ωc)/(1 + jω/ωc)`: mirror image — rising +20 dB/decade below `ωc`, 0 dB above, phase +90° → +45° at `ωc` → 0°. The corners meet their asymptotes at the **−3.01 dB** points, never at 0 dB: the asymptote intersection always over-reads a single pole by 3.01 dB.

**Series RLC band-pass (output across R).** `H(jω) = (R/L)·jω / (ω0^2 − ω^2 + j(R/L)ω)` peaks at exactly 0 dB at `ω0`. Its low-frequency asymptote `|H| ≈ ω/(Q0·ω0)` rises at +20 dB/decade; the high-frequency asymptote `|H| ≈ ω0/(Q0·ω)` falls at −20 dB/decade. Setting them equal, the asymptotes intersect *at `ω0` itself*, at level `1/Q0`, i.e. **`−20·log10(Q0)` dB** — not at 0 dB. For `Q0 = 10` the asymptotes cross 20 dB below the true peak. That gap is the whole lesson: sharpness (`Q0`) is literally the distance between the lazy sketch and the truth.

**Series RLC low-pass (output across C).** With `ζ = 1/(2Q0) = α/ω0`:

```
H(jω) = 1 / [1 − (ω/ω0)² + j·2ζ·(ω/ω0)]
```

Roll-off is −40 dB/decade above `ω0` (two poles). Resonant peaking — `|H| > 1` somewhere — occurs **whenever `ζ < 1/√2 ≈ 0.707`, i.e. `Q0 > 0.707`**, with peak at `ω_peak = ω0·√(1 − 2ζ^2)` and peak magnitude `1/(2ζ·√(1−ζ^2))`. Even a modest `Q0 = 2` filter overshoots its passband; check peaking before blaming the source.

**Worked Example 5.7 — read a band-pass Bode plot before computing.**

```
series RLC band-pass, output across R: [L]—[C]—[R=20 Ω] tapped
H(jω) peaks 0 dB at ω0 = 1000; asymptotes meet at −20log₁₀(Q0) dB
```

Plan: sketch asymptotes first, then exact values at three frequencies. Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF` (the Section 5.3 values: `ω0 = 1000 rad/s`, `Q0 = 5`). Sketch the asymptotes and quote exact values at `ω = 100, 1000, 10000 rad/s`.

1. Asymptotes intersect at `ω0 = 1000` at `−20·log10(5) = −13.98 dB`, rising +20 dB/decade below, falling −20 dB/decade above.
2. At `ω = 100` (one decade below): asymptote reads `−13.98 − 20 = −33.98 dB`. Exact: `|H(j100)| = (200×100)/|10^6 − 10^4 + j2×10^4| = 20000/990202 = 0.0202` → `−33.9 dB` ✓ (asymptote accurate far from corners).
3. At `ω0`: exact `|H| = 1` → `0 dB`, phase `0°` — the peak towers `13.98 dB` above the asymptote crossing. Corner region is where asymptotes lie; far away they are exact.

**Engineering check:** half-power frequencies `ω0 ± Δω/2` (`Δω = ω0/Q0 = 200`) sit where `|H| = −3.01 dB` — on the exact curve near the peak, never on the asymptote corner. ✓

### 5.5.1 Different frequencies never mix phasors

Phasors assume one frequency. A distorted source needs one phasor solution per harmonic. Add the time-domain results afterwards. Power adds per harmonic: total `P` is the sum of harmonic powers. Chapter 4 (Sections 4.7.9 and 4.7.3) treats that per-harmonic analysis and its meter consequences.


### 5.5.2 Instantaneous power pulsates `[Advanced Extension]`

Average power hides violent oscillation. For `v = V_m cos(ωt)` and lagging current, instantaneous power swings between positive and negative values. Energy flows to the load, then partly back to the source. The shuttle amplitude is `|S| = √(P^2+Q^2)` (Worked Example 5.8); Q is the amplitude of its quadrature component alone.

**Common trap:** asymptotes meeting at 0 dB instead of −20log<sub>10</sub>(Q0) dB. (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.8 — pulsation envelope (compact drill).**

**Problem:** Load of Worked Example 5.1: average power 120 W. Find peak and minimum instantaneous power.

```
load of Example 5.1 (P = 120 W average): p(t) pulsates P(1+cos2ωt) + Q
sin2ωt
extrema P ± |S| over one cycle
```

Plan: instantaneous-power extrema from P and |S|.



**Answer:** `p(t) = P + |S|cos(2ωt − φs)` with `|S| = 200 VA`: peak `320.0 W`, minimum `−80.0 W` (energy returns to source part-cycle).

**Engineering check:** Extrema sit symmetric about the average: 120 ± 200.

![Figure 5.4: Bode magnitude and phase for RC low-pass and series RLC band-pass](../../06_BOOK_ASSETS/figures/fig31_bode_curves.png)

### 5.5.3 Conjugate matching (extension) `[Advanced Extension]`

Maximum average power from a reactive source needs complex conjugate load: `Z_L = R_th - jX_th`. Resistance matches; reactance cancels. For `Z_th = 30 + j40 Ω`, optimal load is `30 - j40 Ω`. Plain `R_L = R_th` rule from DC is the resistive special case. Communications receivers care. Power systems avoid both rules.
**Derivation (conjugate matching).** With load `ZL = RL + jXL` on a Thevenin source `Zth = Rth + jXth`, average load power is `PL = |Vth|^2·RL / [(Rth + RL)^2 + (Xth + XL)^2]`. The denominator is minimised over XL when `XL = −Xth` (reactances cancel; any residue only adds loss). With XL fixed at cancellation, `PL = |Vth|^2·RL/(Rth + RL)^2`, whose derivative over RL vanishes at `RL = Rth`. Hence `ZL = Rth − jXth = Zth*`: resistance matches for magnitude, reactance conjugates for cancellation. Plain `RL = Rth` (the DC rule) is the special case `Xth = 0`.


### 5.5.4 Pioneer spotlight: Steinmetz system

Chapter 0 credited Steinmetz with phasors. His 1890s papers made AC design calculable by hand. Complex power `S = VI*` is his bookkeeping perfected. Resonance magnification and Q0 entered engineering language through the same school. Every Bode plot in modern laboratories descends from that algebra.

### 5.5.5 Coupling in filters `[Advanced Extension]`

Cascaded tuned sections interact through loading unless buffered. Chebyshev filter theory staggers section resonances to shape flat passbands with steep skirts, trading ripple for selectivity. Insertion-loss design couples source and load resistances into the ladder from the start — the Chapter 2 loading lesson at system scale. BEE scope is recognition: coupled resonators, staggered tuning vocabulary, buffer necessity. Power-supply LC filters cascade sections for conducted-emission compliance (the filter survey of this section).


### 5.5.6 Concept check

**Q1.** Unity pf load: `Q` equals? **Answer:** Zero.
**Q2.** Series resonance current is limited by? **Answer:** Resistance only.
**Q3.** Parallel resonance line current is? **Answer:** Minimum (loss component only; zero for a lossless ideal tank).
**Q4.** Doubling power ratio in dB? **Answer:** +3.01 dB.

### 5.5.7 Series Resonance Quantified

**Common trap:** instantaneous-power extrema are P ± |S|, not P ± Q. (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.9 — a 100 Hz tuned branch.**

**Problem:** `R = 10 Ω`, `L = 0.1 H`, `C = 25.3 µF`, driven by 10 V rms at resonance. Find ω0, f0 and the branch currents at resonance.

```
series branch [R = 10 Ω]—[L = 0.1 H]—[C = 25.3 µF] on 10 V at resonance
(100 Hz)
branch currents at resonance: loop current magnified voltages
```

Plan: resonance current = V/R; element voltages = Q0×V.


**Solution:**

1. Resonant angular frequency: `ω0 = 1/√(LC) = 628.3185 rad/s`.

2. Resonant frequency: `f0 = ω0/(2π) = 100 Hz`.

3. Reactances at resonance: `XL = ω0L = 62.8319 Ω`; `XC = 1/(ω0C) = 62.8319 Ω`. Equal and opposite.

4. Quality factor: `Q0 = ω0L/R = 62.8319/10 = 6.2832`.

5. Bandwidth: `Δω = R/L = 100 rad/s`, i.e. `Δf = 15.9 Hz`.

6. Half-power frequencies (exact roots, Section 5.3.2): `f1 = 92.4 Hz`, `f2 = 108 Hz` — geometrically centred (`f1·f2 = 10000 = f0^2`), not arithmetically symmetric.

7. Voltage magnification: component voltage at resonance is Q0 times supply voltage.

8. With 10 V supply, branch current is `I = 10/10 = 1 A`; coil and capacitor each see `62.8319 V`.

9. That magnification overheats tuning capacitors in careless designs.

**Engineering check:** Series resonance magnifies component voltage at fixed supply current; a voltage-driven parallel tank magnifies circulating branch current at fixed line voltage. ✓


### 5.5.8 Radio tuning by variable capacitance

Radio tuners are variable-capacitor resonance circuits. Turn the knob; capacitance changes; `f0` tracks the desired station. Q0 sets station separation ability. Bandwidth sets audio fidelity trade-off. Too-high Q slices sidebands and distorts speech. Too-low Q admits neighbouring stations as interference. Filter designers balance Q against loss from the start. Crystal filters push Q into the thousands for channel selection. BEE scope: compute f0, Q and bandwidth, and interpret the response curve. Appendix B L7 measures the half-power points on a bench network.




### 5.5.9 Coupled coils and reflected impedance

Two coils sharing flux exchange energy at resonance frequencies that split apart, and a loaded secondary reflects an impedance into the primary. The derivation belongs with coupled coils (Chapter 7, Section 7.6.1) and the transformer T-equivalent built from it (Chapter 8, Section 8.4); only the result is needed here: `Z_reflected = (ωM)^2/Z_secondary`, resistive when the secondary is resistive — which is why a tuned secondary can damp, or at critical coupling optimally load, the primary tank.

Tuned transformers in radio exploited that reflection for selectivity. Power transformers (Chapter 8) operate far from tuning, where flat response is the goal. Mutual inductance `M = k√(L1L2)` (Chapter 7) quantifies coupling tightness.

Critical coupling occurs near the point where the response just flattens to a single maximum: over-coupling double-peaks, under-coupling single-peaks below maximum transfer. Radio IF transformers exploited controlled double-tuning for bandwidth shaping.



### 5.5.10 Damping and transient resonance link

Chapter 3 ring frequency `ωd = √(ω0^2 − α^2)` and Chapter 5 resonance frequency `ω0 = 1/√(LC)` differ by the damping term — equal only as `α → 0` (Worked Example 3.7: `ω0 = 316 rad/s` but `ωd = 300 rad/s`). Q0 measures both ringing persistence and steady-state sharpness.

Switching a capacitor bank onto an inductive supply rings at network resonance. Capacitor-bank switching transients damage contacts for this reason. Detuning reactors move resonance away from harmonic frequencies. One parameter set (L, C, R) thus governs transients, resonance and filtering alike. Master `ω0 = 1/√(LC)` and `Q0 = ω0L/R`; the rest is commentary.

### 5.5.11 Resonance hazards and ratings

Series resonance magnifies component voltages Q0-fold. Tuning capacitors in transmitters fail explosively when Q0 is misjudged. Parallel resonance magnifies circulating currents Q0-fold. Busbars near tuned banks carry hidden ampacity demands. Power-system capacitor banks resonate with supply inductance, amplifying harmonic currents into overheating or protective trips. Detuning reactors move the bank resonance below dangerous harmonics. Ferroresonance with transformer magnetising inductance and cable capacitance produces bizarre overvoltages in lightly loaded networks.

The unifying lesson: resonance is energy storage exchanging at high circulation. Storage elements need ratings for circulation, not just throughput. Appendix B L7 measures magnification safely at bench voltages. Industrial apparatus applies the same numbers with respect. Always ask where `ω0` falls in any LC installation before energising. Five seconds of arithmetic prevents the classic accidents.



### 5.5.12 Bandwidth arithmetic cross-checks

**Common trap:** resonance current is V/R only at exact resonance (reactances cancel). (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.10 — half-power frequencies locate the edges (compact drill).**

**Problem:** Series branch of Worked Example 5.9: `f0 = 100 Hz`, `Δf = 15.9 Hz`. Find f1, f2 and Q0.

```
same series branch swept in frequency: |I| falls to 1/√2 at f1, f2
Δf = f0/Q0 bandwidth between half-power points
```

Plan: exact roots ω1,2 = ∓α + √(α<sup>2</sup>+ω0<sup>2</sup>), not arithmetic shortcut.


**Answer:** Exact roots `ω1,2 = ∓50 + √(50^2 + 628.3185^2)`: `f1 = 92.4 Hz`, `f2 = 108 Hz` (arithmetic shortcut errs by 0.32 Hz); `Q0 = 6.2832`.

**Engineering check:** Current at f1/f2 is 0.7071 of resonant peak (App. B L7 sweeps these edges).
### 5.5.13 Tank current minimum in numbers

**Common trap:** arithmetic-mean half-power frequencies instead of exact roots ∓α + √(α<sup>2</sup>+ω0<sup>2</sup>). (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.11 — parallel tank line current (compact drill).**

**Problem:** Tank of Worked Example 5.6 (`Rd = 395 Ω`). Line current at 230 V at fp, contrasted with 100 Hz; branch currents at 100 V.

```
practical tank (Ex. 5.6) across 230 V: at fp line current in phase;
at 100 Hz terminal voltage leads current (capacitive side)
```

Plan: line current = V/Rd at fp; contrast Z at f0.


**Answer:** At fp: `0.5826 A` in phase (unity pf, not minimum — `fm = 99.98 Hz` gives `0.5754 A`); at 100 Hz `Z = 395 − j62.832 Ω`. At 100 V/fp: coil `1.5915 A`, capacitor `1.5713 A`, line `0.2533 A`; circulation ratio `Q0 = 6.2832`. Vars at 230 V ≈ 842 vs 831, leaving 134 W loss.

**Engineering check:** Unity pf (fp) and minimum current (fm) are different frequencies.

**Common trap:** calling unity-pf current minimum — min-current frequency fm sits between fp and f0. (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.12 — branch current in the Worked Example 5.11 tank (compact drill).**

**Problem:** Tank of Example 5.11 (`L = 0.1 H`, `R = 10 Ω`, `C = 25.3 µF`) at 230 V, `fp = 98.73 Hz`. Find coil/capacitor branch currents and ratios to line current.

```
same tank at 230 V, fp = 98.73 Hz: coil branch [10 Ω + L] and [C] branch
currents
ratios to line current = branch magnification (Q0 and √(Q0²−1))
```

Plan: branch currents from branch impedances at fp — never at f0.


**Answer:** Coil `3.6606 A` (ratio `Q0 = 6.2832`); capacitor `3.6139 A` (ratio `√(Q0^2 − 1) = 6.2031`); line `0.5826 A`.

**Engineering check:** Size tank components by branch current, never line current.

**Common trap:** branch currents evaluated at 100 Hz numbers while quoting the fp ratio. (See also the Common Errors Clinic, Section 5.6.)

**Worked Example 5.13 — selectivity design: choosing R (compact drill).**

**Problem:** Pass 100 Hz but halve current at 130 Hz (series branch of Example 5.9 elements). Find largest R and resulting Q0.

```
series branch (Ex. 5.9 elements) passes 100 Hz, must halve current at
130 Hz
choose R: at 130 Hz net reactance fixed, |Z| must double
```

Plan: |Z(130)| = 2|Z(100)| condition on R; then Q0.


**Answer:** At 130 Hz net `X = 33.3 Ω`; halving needs `X^2 = 3R^2` → `Rmax = 19.3 Ω`; `Q0 = 3.2633`, fractional bandwidth 30.6%.

**Engineering check:** Audit: `|Z(130)| = 38.5 Ω = 2R` exactly halved.

**Common trap:** solving for R from the 130 Hz condition, not from resonance at 100 Hz. (See also the Common Errors Clinic, Section 5.6.)

## 5.6 Common errors clinic

- **Printing `Q` in watts.** Reactive power unit is var. Apparent is VA. Only `P` is W.
- **Correcting pf with series capacitor.** Correction capacitors connect in parallel.
- **Resonance voltage blindness.** Coil/capacitor voltages can reach `Q0` times supply.
- **Bandwidth in rad/s versus Hz.** `BW_Hz = f0/Q0`. Keep units attached.
- **Mixing frequencies in phasors.** Solve per frequency (Section 5.5.1).





## 5.7 Chapter summary

- `S = VI* = P + jQ`. `pf = P/|S| = cos φ`.
- Correction capacitor: `Q_C = P(tan φ1 - tan φ2)`, `C = Q_C/(ωV^2)`.
- Series resonance: `f0 = 1/(2π√(LC))`, `Q0 = (1/R)√(L/C)`, `BW = f0/Q0`.
- Parallel resonance peaks impedance; `Q_p = R_p/√(L/C)`.
- Solve each frequency separately. Never add phasors of different frequencies.

## 5.8 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P5.1** A load takes 230 V rms and 5 A rms at power factor 0.85. Find average power. `[A]`
- **P5.2** Find resonant frequency for `L = 50 mH`, `C = 20 µF`. `[A]`
- **P5.3** Limiting case: average power absorbed by a pure inductor over a cycle? And by a pure capacitor? `[A]`
- **P5.4** At parallel resonance the line current is minimum. Which physical exchange supplies the large branch currents? `[A]`

**Section B — standard.**
- **P5.5** A load absorbs 3000 W and 4000 var inductive. Find apparent power and power factor. `[B]`
- **P5.6** Correct a 4 kW, pf 0.8 lagging load at 230 V, 50 Hz to unity power factor. Find capacitance. `[B]`
### Tier B — Standard university mastery `[B]`

- **P5.7** Find `Q0` for series `R = 10 Ω`, `L = 50 mH`, `C = 20 µF` at resonance. `[B]`
- **P5.8** Find reactance and current for 47 µF on 230 V rms, 50 Hz. `[B]`
- **P5.9** Practical tank: `L = 0.05 H` with series loss `R = 5 Ω` in parallel with `C = 20 µF`. Find `fp` (unity-pf anti-resonance), `Rd` and `Qp`. `[B]`
- **P5.10** Power-factor correction: a 5 kW load at 0.7 pf lagging on 230 V (50 Hz) is corrected to 0.95. Find the capacitor var rating and capacitance. `[B]`
- **P5.11** A resonator has f0 = 200 Hz and bandwidth 25 Hz (half-power). Find Q0. `[B]`

**Section C — extension.**
- **P5.12** For the circuit of P5.7, find resonant bandwidth. `[C]`
- **P5.13** A series resonant circuit has `Q0 = 5`. With 20 V rms at resonance, find inductor voltage magnitude. `[C]`
- **P5.14** A parallel tank has `L = 0.2 H`, `C = 5 µF`. Find resonant frequency. Comment on the LC product versus P5.2. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P5.15** A 10 kW load at 230 V has pf 0.7071 lagging. Find supply current before correction and capacitor vars for unity correction. `[C]`
- **P5.16** Derive from `p(t) = P(1 + cos2ωt) + Q sin2ωt` that the extrema are `P ± |S|`. `[C]`
- **P5.17** Design: choose C for a parallel tank with `L = 10 µH` resonant at 1 MHz. `[C]`

- **P5.18** Design: coil `L = 47 mH` with series loss `R = 2 Ω` must unity-pf anti-resonate at `fp = 1 kHz` with a parallel capacitor. Choose C, and find Rd there. `[C]`
- **P5.19** Bode reading: an RC low-pass `H(jω) = 1/(1 + jω/ωc)` has `fc = 1 kHz`. Find the exact magnitude (dB) and phase at `f = 10 kHz`, and the asymptotic magnitude there. `[C]`
- **P5.20** RLC low-pass peaking: series loop `R = 6.32 Ω`, `L = 10 mH`, `C = 10 µF`, output across `C`. Find `ω0`, `ζ`, `Q0`; does the magnitude peak above 0 dB? If so give `ω_peak` and the peak magnitude in dB. `[C]`
- **P5.21** Series RLC band-pass across R has `Q0 = 8`. Find the Bode asymptote intersection level, and the exact |H| in dB at `f0/10` (compare the asymptote there). `[C]`
Answers to all problems are in Appendix C.
