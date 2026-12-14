# Chapter 4 — Sinusoidal Steady State and Phasor Analysis

AC production, rms/average values, phasor algebra, series-parallel AC circuits. — impedance/admittance fluency. `[Advanced Extension]` — phasor-domain mesh/nodal bookkeeping.

### Why This Matters

Before phasors, every AC network was a stack of coupled differential equations in time, solvable only with patience and luck at one frequency. Steinmetz's insight replaced differentiation with multiplication by jω: at fixed grid frequency, inductors and capacitors become fixed complex impedances, and rotating phasors turn calculus into geometry. Voltages and currents then add as arrows, power factor becomes an angle, and a whole distribution network reduces to complex algebra you can check with a calculator. The chapter builds that mapping carefully, including exactly where it stops working.

## 4.0 Why alternating current won

Generation, transmission and use of sinusoidal AC interlock. Sinusoidal signals are the measures of this chapter: phasors turn them into algebra. A rotating coil in a magnetic field produces a sine wave naturally. Transformers (Chapter 8) change AC voltage levels efficiently. Induction motors (Chapter 10) run from AC with no commutator.

Direct current cannot use transformers at all. That single fact decided the structure of every power system on Earth. This chapter studies one sinusoid of fixed frequency in steady state. Transients from switching AC are handled by phasor-plus-transient thinking in Section 4.8.19 of this chapter (Worked Example 4.16).

## 4.1 Producing a sinusoid

A coil rotating at angular speed `ω` in a uniform field `B` links flux `λ(t) = λ_m cos(ωt)`. Faraday's law (Chapter 8, Section 8.1) then induces `e(t) = -dλ/dt = ω λ_m sin(ωt)`. The induced emf is sinusoidal because flux linkage is cosinusoidal. Peak emf is `E_m = ω λ_m = ω N B A` for `N` turns of area `A`. Speed sets frequency: `f = ω/(2π)` hertz. Two pole pairs double the electrical frequency for the same shaft speed. Chapter 11 uses that pole idea for alternators.

## 4.2 Peak, rms, average and factors

For `v(t) = V_m sin(ωt)` (waveform statistics are reference-free — any sinusoid gives the same factors; the cosine-reference RMS phasor lock of Section 0.4.1 applies from Section 4.3 onward):

```
peak value        V_m
rms value         V_rms = V_m/√2 = 0.7071 V_m
half-cycle avg    V_avg = 2V_m/π = 0.6366 V_m
form factor       V_rms/V_avg = 1.1107
peak factor       V_m/V_rms = 1.4142
```

Rms earns its place through heating. Average power in a resistor is `V_rms I_rms cos φ`. Rms values therefore behave like equivalent DC values for power. Average (rectified) value matters for rectifier meters and charge transfer. Form and peak factors describe waveform shape at a glance.

**Worked Example 4.1 — the four values of one wave.**

**Problem:** `V_m = 100 V` sine wave. Find Vrms, Vavg, the form factor and the peak factor.

**Solution:**

1. `V_rms = 100/√2 = 70.7107 V`.

2. `V_avg = 200/π = 63.662 V`.

3. Form factor: `70.7107/63.662 = 1.1107`.

4. Peak factor: `100/70.7107 = 1.4142`.

**Engineering check:** form factor near 1.11 is the textbook sine-wave signature. ✓

![Figure 4.1: Phasor diagrams for series RL and RC circuits](../../06_BOOK_ASSETS/figures/fig07_phasor_series_RL_RC.png)


## 4.3 Phasors for circuit analysis

Chapter 0 froze a sinusoid into magnitude and angle. Now the payoff arrives. Differentiation becomes multiplication by `jω`. Integration becomes division by `jω`. KCL and KVL keep their form with phasors replacing instantaneous values. Ohm's law generalises to `V = Z I` with impedance `Z`. Every DC method from Chapters 1 and 2 carries over with complex numbers.

Three element impedances cover all linear AC circuits:

```
resistor     Z = R
inductor     Z = jωL = jX_L
X_L = ωL = 2πfL
capacitor    Z = 1/(jωC) = -jX_C
X_C = 1/(ωC) = 1/(2πfC)
```

Admittance `Y = 1/Z` serves parallel circuits. Conductance `G` and susceptance `B` are its real and imaginary parts. Reactance is measured in ohms. Susceptance is measured in siemens. Lagging current means inductive load. Leading current means capacitive load.

**Derivation (why phasors work).** Write any sinusoid as the real part of a rotating complex exponential: `v(t) = Re{V·e^(jωt)}` with constant complex amplitude **V** (a peak-amplitude phasor in this derivation; the locked RMS phasor is V/√2). Differentiation acts on the exponential alone: `dv/dt = Re{jω·V·e^(jωt)}`. Differentiation has become multiplication by `jω` — proved, not asserted — so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`. Only linear operations map this way: sums and derivatives at one frequency are safe, but products are not — `Re{V·e^(jωt)}·Re{I·e^(jωt)}` is not `Re{V·I·e^(j2ωt)}`, because a product of sinusoids creates DC and `2ω` terms. That failure is exactly why average power needs the conjugate product — with the RMS phasors of this book's lock, `S = V·I*` (Chapter 5); with the peak phasors of this derivation, `S = (1/2)V·I*` — and why instantaneous power pulsates at twice the frequency. Convention lock for this book: phasors in Chapter 4 onward are RMS phasors unless peak Vm is explicitly declared, following the passive sign convention (current entering the positive terminal of a passive load).

## 4.4 Each element alone

### 4.4.1 Resistor: voltage and current in step

Current and voltage peak together. Average power is `P = V_rms I_rms`. There is no reactive power.

**Worked Example 4.2 — pure resistance.**

**Problem:** `v(t) = 100 sin(314t) V` across 20 Ω. Find the current and the average power.

**Solution:**

1. Current peak: `100/20 = 5 A`, in phase with voltage.

```
V_rms = 70.7107 V, I_rms = 3.5355 A
```

```
Power: P = 70.7107 × 3.5355 = 250 W
```

**Engineering check:** `V_rms^2/R = 5000/20 = 250 W` ✓

### 4.4.2 Inductor: current lags by 90 degrees

Inductor voltage leads its current by a quarter cycle. Proof: `v = L di/dt`; differentiating a sine shifts it forward 90 degrees. Average power is zero. Energy swaps between source and field each quarter cycle. Reactive power is `Q = V_rms I_rms` (positive inductive convention).

**Worked Example 4.3 — pure inductance.**

**Problem:** `L = 0.1 H` on 230 V rms, 50 Hz supply (`ω = 314.1593 rad/s`). Find the reactance, the current and the reactive power.

**Solution:**

1. `Reactance: X_L = 314.1593 × 0.1 = 31.4159 Ω`.

2. Current: `I = 230/31.4159 = 7.3211 A`, lagging voltage by 90°.

3. Reactive power: `Q = 230 × 7.3211 = 1683.8593 var`.

**Engineering check:** No average power is consumed by an ideal inductor. ✓

### 4.4.3 Capacitor: current leads by 90 degrees

Capacitor current leads its voltage by a quarter cycle. Proof: `i = C dv/dt`; differentiating shifts the sine forward. Average power is again zero. Reactive power magnitude uses `X_C = 1/(ωC)`.

**Worked Example 4.4 — pure capacitance.**

**Problem:** `C = 100 µF` on the same 230 V, 50 Hz supply. Find the reactance, the current and the reactive power.

**Solution:**

1. `Reactance: X_C = 1/(314.1593 × 100×10^-6) = 31.831 Ω`.

2. Current: `I = 230/31.831 = 7.2257 A`, leading voltage by 90°.

3. Reactive power: `Q = −230 × 7.2257 = −1661.9 var` (capacitive, inductive-positive convention).

**Engineering check:** Capacitive reactive power is quoted as negative under the inductive-positive convention. ✓

## 4.5 Series AC circuits

Series impedances add as complex numbers:

```
Z = R + j(X_L - X_C)
|Z| = √(R² + (X_L - X_C)²)
φ = tan^-1((X_L - X_C)/R)
```

Current magnitude is `V_rms/|Z|`. Power factor is `cos φ = R/|Z|`. Lagging when `X_L > X_C`. Leading when `X_C > X_L`. Unity when reactances cancel (Chapter 5 resonance).

**Worked Example 4.5 — series RL.**

**Problem:** `R = 30 Ω`, `X_L = 40 Ω`, supply 230 V rms. Find |Z|, the supply current and the resistor and inductor voltages.

**Solution:**

1. `|Z| = √(30^2 + 40^2) = 50 Ω. Current: 230/50 = 4.6 A`.

2. Power factor: `30/50 = 0.6` lagging.

3. Resistor voltage: `4.6 × 30 = 138 V`.

4. Inductor voltage: `4.6 × 40 = 184 V`.

5. Voltages add as vectors, never as scalars. Note 138 + 184 would exceed the supply.

**Engineering check:** `√(138^2 + 184^2) = 230 V` ✓

**Worked Example 4.6 — general series RLC.**

**Problem:** `R = 10 Ω`, `X_L = 50 Ω`, `X_C = 30 Ω`, source `100∠0° V`. Find the impedance in polar form, the current and the power factor.

**Solution:**

1. `Z = 10 + j20 = 22.3607∠63.4349° Ω`.

2. Current: `I = 100/22.3607 = 4.4721 A` at angle `-63.4349°`.

3. Power factor: `cosφ = 10/22.3607 = cos63.4349° = 0.4472` lagging.

**Engineering check:** Inductive excess makes current lag. ✓

## 4.6 Parallel AC circuits

Parallel admittances add:

```
Y = G + j(B_C - B_L)        branch currents add as phasors  (B_C, B_L positive magnitudes; signed branch susceptances are +jB_C and −jB_L)
```

Total current is the phasor sum of branch currents. Magnitudes alone never add unless currents are in phase.

**Worked Example 4.7 — parallel RL branches.**

**Problem:** 230 V feeds a 46 Ω resistor in parallel with a pure inductor (`X_L = 23 Ω`). Find the branch currents and the total supply current.

**Solution:**

1. Resistor current: `230/46 = 5 A` in phase with voltage.

2. Inductor current: `230/23 = 10 A` lagging by 90°.

3. Total current phasor (voltage as reference): `5 - j10 A`.

4. Magnitude: `√125 = 11.1803 A` at angle `-63.4349°`.

5. Scalar addition would wrongly give 15 A.

**Engineering check:** Phasor addition gives the true supply current. ✓

**Worked Example 4.8 — AC nodal analysis.**

**Problem:** A 100∠0° V source feeds node A through j10 Ω. Node A connects to ground through 10 Ω and through (5 − j5) Ω in parallel. Find VA and the current in the 10 Ω branch.

**Solution:**

1. Nodal equation at A (currents leaving sum to zero): `(VA − 100)/(j10) + VA/10 + VA/(5 − j5) = 0`.

2. Admittances: `1/10 = 0.1 S`; `1/(5 − j5) = 0.1 + j0.1 S`; source branch `1/(j10) = −j0.1 S`. Total: `0.2 + j0.0 S` — the susceptances cancel exactly.

3. `VA × 0.2 = 100/(j10) = −j10`, so `VA = −j50 = 50∠−90° V`.

4. 10 Ω branch current: `VA/10 = −j5 = 5∠−90° A`. Source-branch current (leaving A toward the source): `(VA − 100)/(j10) = (−100 − j50)/(j10) = −5 + j10 = 11.1803∠116.5651° A`.

**Engineering check:** KCL at A — currents leaving: source branch `(−5 + j10)`, 10 Ω branch `(−j5)`, (5 − j5) branch `VA/(5 − j5) = −j50 × (0.1 + j0.1) = 5 − j5`. Sum: `(−5 + 5) + j(10 − 5 − 5) = 0`. ✓

**Worked Example 4.9 — AC Thevenin equivalent (full steps).**

**Problem:** A 230∠0° V source feeds node A through (2 + j3) Ω; node A connects to neutral through j4 Ω. Find the Thevenin equivalent at A–neutral, then the current in a (4 − j2) Ω load.

**Solution:**

1. Open-circuit voltage (load removed, voltage-divider over the series/shunt pair): `Vth = 230 × j4/(2 + j3 + j4) = 230 × j4/(2 + j7)`.

2. Rationalise: `j4/(2 + j7) = j4(2 − j7)/53 = (28 + j8)/53`. So `Vth = 230 × (28 + j8)/53 = 121.5094 + j34.717 = 126.3717∠15.9454° V`.

3. Thevenin impedance (source shorted): `Zth = (2 + j3) ∥ (j4) = (2 + j3)(j4)/(2 + j7) = (−12 + j8)/(2 + j7)`.

4. Rationalise: `(−12 + j8)(2 − j7)/53 = (−24 + 56 + j(84 + 16))/53 = (32 + j100)/53 = 0.6038 + j1.8868 Ω`.

5. Load current: `I = Vth/(Zth + ZL) = (121.5094 + j34.717)/(4.6038 − j0.1132) = 26.1922 + j8.1851 = 27.4413∠17.354° A`.

6. Load power: `P = |I|^2 × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4413 A).

**Engineering check:** Power-balance audit: source current `Is = (230 − VA)/(2 + j3)` with load voltage `VA = I×(4 − j2) = 121.139 − j19.644 V` gives `Is = 21.281 − j22.1 A`; generated `P = 230 × 21.281 = 4894.7 W` equals losses `|Is|^2×2 + 3012.1 = 1882.6 + 3012.1 = 4894.7 W`. ✓

## 4.7 Phasor-domain systematic analysis `[Advanced Extension]`

Mesh equations (Chapter 1) keep their shape with `Z` in place of `R` and phasors in place of DC values. Nodal equations keep their shape with `Y` in place of `G`. Thevenin equivalents carry over with complex `Z_th`. Superposition still needs independent sources alone, one frequency at a time. Warning: phasors of different frequencies never combine directly. Solve each frequency separately, then add time-domain results (Chapter 5, Section 5.5.1).

## 4.8 Deep dives


### 4.8.1 Parallel branches worked

**Worked Example 4.10 — parallel branches.**

**Problem:** 230 V rms feeds 46 Ω in parallel with capacitance `X_C = 23 Ω`. Find the branch currents and the total supply current.

**Solution:**

1. Resistor current: 5 A in phase.

2. Capacitor current: 10 A leading by 90°.

```
Total: 5 + j10 = 11.1803∠63.4349° A
```

3. Power factor: `5/11.1803 = 0.4472` leading.

4. Scalar addition (15 A) would be wrong. Phasor addition is compulsory.

**Engineering check:** Supply sees mostly reactive current. Chapter 5 correction applies directly here. ✓


### 4.8.2 Two-mesh phasor analysis worked

Mesh impedances: `Z1 = 30 + j40 Ω` (mesh 1 only), `Z2 = j30 Ω` (shared), `Z3 = 40 - j30 Ω` (mesh 2 only). Source `100∠0° V` in mesh 1. Equations: `(Z1+Z2)I1 - Z2 I2 = 100`; `-Z2 I1 + (Z2+Z3) I2 = 0`, i.e. `(30+j70)I1 - j30 I2 = 100` and `-j30 I1 + 40 I2 = 0`.

Determinant: `Δ = (30+j70)(40) − (−j30)(−j30) = 1200 + j2800 + 900 = 2100 + j2800`. Cramer numerators: `Δ1 = 100×40 − (−j30)×0 = 4000`; `Δ2 = (30+j70)×0 − 100×(−j30) = j3000`. Hence: `I1 = 1.1429∠-53.1301° A`, `I2 = 0.8571∠36.8699° A`. Voltage across `Z1`: `I1·Z1 = 57.1429∠0.0000° V`.
*Check:* `Z1` drop is in phase with source here, a coincidence of chosen numbers.
Method matters more than the coincidence: mesh rules from DC carry over verbatim with `Z`.

### 4.8.3 Pioneer spotlight: rotating fields

Nikola Tesla's 1888 polyphase patents turned rotating fields into industry. Ferraris independently described the rotating field in Europe the same era. Chapter 6 waves and Chapter 10 motors are their joint legacy. Write history humbly: simultaneous invention is normal when components ripen together. The engineering content (120-degree windings, balanced currents) is the engineering content that matters.

### 4.8.4 Common errors clinic

- **Adding voltage magnitudes in series AC.** Add phasors; then magnitude.
- **Mixing peak and rms.** Convert once at the boundary; stay rms inside.
- **Sign of reactance.** `+j` inductive, `-j` capacitive. Draw before computing.
- **Degrees/radians in `ωt`.** `ω` is rad/s. Calculator mode must match.
- **Combining different frequencies.** Chapter 5, Section 5.5. Never.

### 4.8.5 Average-reading instruments

PMMC deflection follows average current. On AC it reads zero. Moving-iron deflection follows mean-square, hence RMS. Rectifier meters rectify, then average, then scale by 1.1107 form factor. Square-wave input to a sine-calibrated rectifier meter reads 11.07 percent high. True-RMS digital meters sample and compute true RMS directly; average-responding digital meters rectify, average and scale by 1.1107 like rectifier meters, and read distorted waves wrongly. Instrument choice must match waveform knowledge. Laboratory Appendix B flags which bench meters are true-RMS. Heating and fuse behaviour always follow true RMS regardless of meter.




### 4.8.6 Concept check

**Q1.** Why is inductor current zero-average power? **Answer:** Voltage and current are 90° apart; cos90 = 0.
**Q2.** Lagging pf means which load? **Answer:** Inductive.
**Q3.** Admittance reciprocates impedance how? **Answer:** `Y = 1/Z` (siemens vs ohms).
**Q4.** Mesh analysis in AC differs from DC how? **Answer:** Only `R→Z`, values→phasors.

### 4.8.7 Waveform statistics

RMS value depends on waveform shape, not just peak.
**Worked Example 4.11 — three shapes, one peak each.**

**Problem:** Sine, square, and triangular waves all peak at 311 V. Find the RMS value of each. (Worked Example 0.2 peaks at 325.27 V for 230 V rms.)

**Solution:**

1. Sine: RMS `= 311/√2 = 219.91 V`.

2. Square wave ±311 V: RMS equals peak, `311 V`.

3. Triangular wave peak 311 V: RMS `= 311/√3 = 179.5559 V`.

4. Same peak, wildly different heating. Meters and fuses see RMS.

5. Form factor (RMS/average over half cycle) quantifies shape: sine 1.1107, square 1.00, triangular 1.1547.

6. Moving-iron meters read true RMS. Average-responding meters assume sine calibration. Non-sinusoidal loads (rectifiers, drives) punish that assumption.

**Engineering check:** Chapter 4 phasor methods assume sinusoids at one frequency; distorted waveforms decompose into harmonics (Fourier), each phasor-solvable. ✓
### 4.8.8 Series RL phasor worked

**Worked Example 4.12 — coil-resistor branch.**

**Problem:** `R = 20 Ω`, `XL = 45 Ω` across 230 V (rms), 50 Hz. Find the impedance and the complex power drawn from the supply.

**Solution:**

1. `Impedance: Z = 20 + j45 = 49.2443∠66.0375° Ω`.

2. Current: `I = 230/49.2443 = 4.6706 A`, lagging voltage by 66.0375°.

3. Power factor: `cos 66.0375° = 0.4061` lagging.

4. Active power: `I^2R = 21.8145 × 20 = 436.29 W`.

5. Reactive power: `I^2XL = 21.8145 × 45 = 981.65 var`.

6. Voltage across R: `4.6706 × 20 = 93.41 V`. Across L: `4.6706 × 45 = 210.18 V`.

7. Phasor sum: `√(93.41^2 + 210.18^2) = 230.0 V`. Component voltages add in quadrature, never arithmetically.

8. That quadrature (not arithmetic) addition is the chapter's central skill.

**Engineering check:** Apparent power: `230 × 4.6706 = 1074.24 VA`. Check: `√(436.29^2 + 981.65^2) = 1074.2 VA`. ✓


### 4.8.9 Complex power packaged

Complex power `S = V·I*` (conjugate current) packages P and Q together. `S = P + jQ` with Q positive for inductive (lagging) loads by convention here. Magnitudes: `|S| = V_rms × I_rms`. Angles: angle of S equals voltage angle minus current angle. Conjugate mistakes flip Q sign and invert conclusions. Write the convention on the rough-work page before computing. Capacitor compensation (Chapter 5) subtracts vars algebraically in this language. Power factor correction sizing becomes one subtraction, as Worked Example 5.3 shows.


### 4.8.10 Frequency scaling of reactances

Reactances scale with frequency: `XL` proportional to f; `XC` inversely proportional. At 50 Hz a 0.1 H coil is `j31.416 Ω`. At 100 Hz it doubles. The same capacitor halves its reactance when frequency doubles. Aviation 400 Hz systems therefore use smaller magnetics. Railway 25 Hz and historic 16⅔ Hz tracts yield bulkier apparatus. Every reactance quoted without frequency is meaningless. State the frequency with every impedance, every time. Chapter 5 builds resonance on exactly this scaling.

### 4.8.11 RMS phasors versus amplitude phasors `[Advanced Extension]`

Two phasor conventions coexist: amplitude phasors use peak values (natural for differential equations and Laplace work), RMS phasors use effective values (natural for power engineering). Power formulas differ by the factor ½ between conventions: amplitude form `P = ½VmIm·cosφ`; RMS form `P = Vrms·Irms·cosφ`. Mixing conventions mid-calculation is a reliable error generator. This book defaults to RMS phasors throughout Chapters 4–8; amplitude (peak) phasors appear only where peak amplitude is explicitly declared (for example inside a written waveform equation `v(t) = Re{V e^(jωt)}` or a labelled amplitude addition), and the factor ½ in `P = ½VmIm·cosφ` must then be carried through every power step.

Declaring the convention on the rough page costs one line and prevents the confusion. Section 0.4.1 generates the locked RMS phasor directly from a time function (peak divided by √2). To draw the waveform itself, multiply the RMS phasor by √2 to restate it in amplitude form inside `v(t) = Re{√2·V·e^(jωt)}`. Angle information is convention-independent. Magnitudes scale; phases do not. Laboratory oscilloscopes display amplitude (peak-to-peak); power analysers report RMS. Translating between bench reading and calculation is a daily professional act.

### 4.8.12 Harmonics awareness

Real supplies distort under nonlinear loads such as rectifiers, variable-speed drives and LED drivers. The distorted waveform decomposes into the fundamental (50 Hz) plus harmonics at integer multiples. Third, fifth and seventh harmonics dominate typical industrial distortion. Phasor analysis applies independently at each harmonic frequency because reactances scale with frequency (Section 4.8.10). Currents at harmonics heat conductors and transformers without delivering useful fundamental power.

Neutral conductors in three-phase systems carry triplen harmonics in phase from all three phases, so neutral current can exceed phase current in bad installations. Transformer derating for harmonic-rich loads (K-factor ratings) exists precisely because eddy losses scale with harmonic frequency squared (Section 7.7.2). Meters: true-RMS instruments read distorted waveforms honestly; average-responding meters misread (Section 4.8.5). BEE scope is awareness: named harmonics, heating consequences, meter honesty. Fourier analysis is a later course owning the mathematics.

### 4.8.13 Power factor penalties in tariffs

Utilities bill industrial consumers partly on maximum demand (kVA) and partly on energy (kWh), with power-factor incentives or penalties around contractual thresholds. A lagging installation forces the utility to carry extra current for the same delivered watts, heating feeders and consuming transformer capacity. Correction capacitors (Worked Example 5.3, Chapter 5 method) repay themselves through both channels: demand charges fall with current, and feeder losses fall with current squared. Over-correction is penalised symmetrically at leading pf in many tariffs, and light-load leading vars raise bus voltage.

Automatic correction banks switch capacitor steps with load to track a target pf band. Detuning reactors in banks prevent harmonic resonance with supply inductance (Section 5.6.14). Domestic consumers historically ignore pf; only their energy (kWh) is billed, with modern smart meters adding demand and pf recording. Tariff arithmetic mirrors the same logic: compute current before and after correction, then losses. Worked Example 5.3 completed the current before/after step; the loss step then follows from the squared current ratio.

### 4.8.14 Parallel branches phasor sum

**Worked Example 4.13 — RL branch paralleled with a capacitor (fresh numbers).**

**Problem:** Branch 1: `25 + j60 Ω` (a fresh branch, not Example 4.5's) across 230 V, paralleled with a pure capacitor `XC = 120 Ω`. Find the total line current and the improved power factor.

**Solution:**

1. Branch 1: `25 + j60 Ω` across 230 V draws `I1 = 230/65 ∠−67.3801° = 3.5385∠−67.3801° A = 1.3609 − j3.2663 A` (starting pf `25/65 = 0.3846` lagging).

2. Branch 2: pure capacitor `XC = 120 Ω` draws `I2 = 230/120 ∠90° = 1.9167∠90° A = j1.9167 A`.

3. Total line current: `I = I1 + I2 = 1.3609 − j1.3496 A`.

```
Magnitude: |I| = √(1.3609² + 1.3496²) = 1.9167 A. Angle: atan(−1.3496/1.3609) = −44.7603°
```

4. Power factor improves from 0.3846 to `cos(44.7603°) = 0.7101` lagging without any wattage change (capacitor consumes none).

5. Reactive balance: inductive `230 × 3.2663 = 751.2 var` against capacitive `230 × 1.9167 = 440.8 var`, net 310.4 var lagging.

6. This is power-factor correction in embryo (sized properly in Worked Example 5.3). Partial correction is often the economic optimum.

7. Series thinking fails here: each branch keeps full voltage. Parallels add currents phasorially; that is the entire method.

**Engineering check:** Active power stays 313.0 W: check `230 × 1.9167 × 0.7101 = 313.0 W` against branch 1 alone, `230 × 3.5385 × 0.3846 = 313.0 W`. ✓


### 4.8.15 Locus and phasor-addition drills

Plotting impedance as frequency sweeps draws a locus: resistance horizontal, reactance vertical. Series RL loci climb as frequency rises; series RC loci rise toward the resistance axis (their negative reactance shrinks in magnitude). Resonance (Chapter 5) is the locus crossing the real axis. Phasor diagrams rotate along the locus.

Smith charts (later courses) fold this locus onto a circle for transmission lines. Bench LCR meters report the moving point numerically. Graphical locus reading prevents algebraic slips: if the computed angle sign contradicts the locus quadrant, stop and find the error. Locus sketching is rarely required, but the picture disciplines every phasor answer.


**Worked Example 4.14 — add two phasors honestly.**

**Problem:** Add `10∠30°` and `5∠−60°` (amplitudes, degrees).

**Solution:**

1. `Rectangular: 10∠30° = 8.6603 + j5; 5∠−60° = 2.50 − j4.3301`.

2. Sum: `11.1603 + j0.6699`.

```
Magnitude: √(11.1603² + 0.6699²) = 11.1803. Angle: atan(0.6699/11.1603) = 3.4349°
```

3. Result: `11.1803∠3.4349°`.

4. Sanity: magnitudes partially oppose in the imaginary channel; the sum's angle lands nearer the larger phasor. Angles never average; components add.

5. Subtraction flips the second phasor by 180° before adding — equivalent to negating both components.

6. Chapter 6 neutral currents and Chapter 11 generated-emf sums are this drill with engineering costumes.

**Engineering check:** Calculator polar-rectangular keys exist, but the manual route remains worth practising. Practise until the rectangle conversion is reflex. ✓


**Worked Example 4.15 — capacitor alone on mains.**

**Problem:** `C = 10 µF` across 230 V, 50 Hz. Reactance `XC = 318.3099 Ω`. Find the branch current and the reactive power.

**Solution:**

1. Branch current: `I = 230/318.3099 = 0.7226 A`, leading voltage by exactly 90°.

2. Active power: zero (ideal capacitor). Reactive power: `230^2/318.3099 = 166.19 var` capacitive.

3. Real capacitors add ESR losses; datasheets state dissipation factor for exactly this reason.

4. The 90° lead is the reference direction against which inductive lag is measured in every phasor diagram.

**Engineering check:** Put 100 Ω in series with this capacitor: `Z = 100 − j318.3099 Ω`, so current leads voltage by `atan(318.3099/100) = 72.5594°` instead of the pure 90° — resistance rotates the lead back by exactly the drop the capacitor's own angle loses. ✓


### 4.8.16 Reactive power circulation

Reactive power sloshes between source and storage elements twice per cycle without net delivery. Lines and transformers carry that sloshing current and heat for it (I<sup>2</sup>R) without product. Local correction (Chapter 5) parks the slosh at the load, shortening its journey. Utility var support from synchronous condensers (Section 11.4.7) injects controllable slosh at bus level.

Voltage regulation couples to var flows because reactance drops dominate network voltage profiles. Amps are the currency; watts are the goods; vars are the transport cost. Compute all three quantities distinctly. Conflating VA with W is the classic error (Section 8.8.3 clinic echoes it).



### 4.8.17 Admittance arithmetic drill

230 V rms across the paralleled branches. Branch 1 admittance: `Y1 = 1/(30 + j40) = (30 − j40)/2500 = 0.0120 − j0.0160 S`. Branch 2 admittance: `Y2 = 1/(−j40) = +j0.0250 S`. Total: `Y = 0.0120 + j0.0090 S`, magnitude `0.0150 S`, angle `36.8699°`. Line current: `I = V·Y = 230 × 0.0150 = 3.4500 A`.

✓ Direct impedance-parallel arithmetic gives the same 3.4500 A. Conductance 0.0120 S carries all the wattage: `P = V^2G = 52900 × 0.0120 = 634.8000 W`. ✓ Susceptance net +0.0090 S (capacitive) sets the leading angle. Two independent routes converging is the verification habit of this book. Parallels belong to admittance; series belong to impedance; mixed networks convert once at the boundary.

### 4.8.18 Sketch-first discipline

Sketch-first discipline closes this chapter's method: draw the phasor diagram with lengths to a stated scale and the reference direction marked, predict the quadrant of the result current, and only then substitute numbers. Most sign errors in AC steady-state work are visible on the sketch before any arithmetic exists — a current drawn lagging where the load is capacitive, or a voltage triangle that refuses to close.

The sketch also exposes which quantities the question holds fixed: supply phasor, load angle, or branch current. State the held quantity, draw, predict, compute, and finally check the computed phasor against the sketch. That five-step rhythm, applied uniformly, converts phasor analysis from symbol pushing into a verifiable design habit that transfers unchanged to three-phase work.

### 4.8.19 Switching onto AC: the transient term

An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution.

The switching instant decides how large the transient is: the decaying term starts by cancelling the steady-state current at the switching instant, so its initial size is `|Im·sin(ωt_switch − φ)|` — zero when switching at `ωt_switch = φ` (steady-state current itself zero) and largest at `ωt_switch = φ ± 90°`. Switching at the voltage zero in Worked Example 4.16 is near that worst case only because φ = 72.3432° is close to 90°.

**Worked Example 4.16 — switched-AC RL transient.**

**Problem:** Series RL: `R = 10 Ω`, `L = 0.1 H`, switched onto `230 V rms, 50 Hz` at the voltage zero crossing, with zero initial current. Find the current expression and the transient magnitude.

**Solution:**

1. Steady-state impedance: `Z = 10 + j31.4159 Ω`, `|Z| = 32.9691 Ω`, angle `72.3432°`. Steady current: `Iss = 230/32.9691 = 6.9762 A rms` lagging by `72.3432°`; peak value `9.8659 A`.

2. Time constant: `τ = L/R = 0.01 s` (decay rate `R/L = 100 s^-1`).

3. Complete response: `i(t) = 9.8659·sin(314.1593t − 1.2626) + K·e^(−100t) A` (the 72.3432° lag written in radians, as a sine argument demands: 72.3432° = 1.2626 rad). Initial condition `i(0+) = 0`: `K = −9.8659·sin(−1.2626) = +9.4011 A`.

4. So `i(t) = 9.8659·sin(314.1593t − 1.2626) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.

**Engineering check:** At `t = 0`: `9.8659·sin(−1.2626) = −9.4011 A` cancels the transient term exactly. ✓

## 4.9 Chapter summary

- `V_rms = V_m/√2`, `V_avg = 2V_m/π`, form factor 1.1107, peak factor 1.4142 (sine).
- `Z_R = R`, `Z_L = jωL`, `Z_C = -j/(ωC)`.
- Series: impedances add. Parallel: admittances add. Currents/voltages add as phasors.
- Power factor `cos φ = R/|Z|` for series RL/RC. Lagging inductive, leading capacitive.

## 4.10 Problems

**Section A — conceptual.**
- **P4.1** Find the rms value of a sine wave with 170 V peak. `[A]`
- **P4.2** Find inductive reactance of 50 mH at 50 Hz. `[A]`
- **P4.3** Find capacitive reactance of 20 µF at 50 Hz. `[A]`
- **P4.4** A 120 V rms supply feeds a pure 20 Ω resistor. Find current magnitude and phase relative to voltage. `[A]`
- **P4.5** Limiting case ω → 0: a series RL impedance tends to what? A series RC impedance? `[A]`
- **P4.6** For a pure capacitor, current leads voltage. By how many degrees, and what is the sign of the reactive power absorbed? `[A]`

**Section B — standard.**
- **P4.7** Series circuit: `R = 24 Ω`, `X_L = 32 Ω`, 100 V rms. Find `|Z|`, current and power factor. `[B]`
- **P4.8** Series circuit: `R = 8 Ω`, `X_L = 6 Ω`, `X_C = 14 Ω`, source `50∠0° V`. Find `Z` and `I` in polar form. `[B]`
- **P4.9** Find current when 230 V rms, 50 Hz feeds a pure 0.2 H inductor. `[B]`
- **P4.10** Find current when 230 V rms, 50 Hz feeds a pure 50 µF capacitor. `[B]`
- **P4.11** For a 200 V peak sine wave, find rms and half-cycle average values. `[B]`
- **P4.12** Series RL has `R = 15 Ω`, `X_L = 20 Ω`. Source is `100∠0° V` rms. Find current phasor in polar form. `[B]`
- **P4.13** Series RLC at 50 Hz: `R = 30 Ω`, `L = 0.1 H`, `C = 25.3303 µF`, supply 230∠0° V. Find the current magnitude and angle. `[B]`
- **P4.14** Parallel branches across 100∠0° V: branch 1 is (3 + j4) Ω, branch 2 is (6 − j8) Ω. Find the total line current. `[B]`
- **P4.15** AC Thevenin: 120∠0° V source via 6 Ω to node A; (3 + j4) Ω from A to neutral. Find Vth and Zth at A, then the current in a (4 − j3) Ω load. `[B]`

**Section C — extension.**
- **P4.16** Find the resonant frequency of `L = 0.1 H` with `C = 10 µF`. (Method in Chapter 5.) `[C]`
- **P4.17** AC nodal: a 100∠0° V source feeds node A through (10 + j10) Ω. Node A connects to ground through 20 Ω and through j20 Ω in parallel. Find VA. `[C]`
- **P4.18** Derive the series RLC impedance angle formula θ = tan<sup>-1</sup>[(ωL − 1/(ωC))/R] and state its value at resonance. `[C]`
- **P4.19** Design: choose C so a series loop with `R = 25 Ω`, `L = 0.15 H` is at unity power factor at 50 Hz. `[C]`

Answers to all problems are in Appendix C.
