# Chapter 4 — Sinusoidal Steady State and Phasor Analysis

AC production, rms/average values, phasor algebra, series-parallel AC circuits. — impedance/admittance fluency. `[Advanced Extension]` — phasor-domain mesh/nodal bookkeeping.

### Why This Matters

Before phasors, every AC network was a stack of coupled differential equations in time, solvable only with patience and luck at one frequency. Steinmetz's insight replaced differentiation with multiplication by jω: at fixed grid frequency, inductors and capacitors become fixed complex impedances, and rotating phasors turn calculus into geometry. Voltages and currents then add as arrows, power factor becomes an angle, and a whole distribution network reduces to complex algebra you can check with a calculator. The chapter builds that mapping carefully, including exactly where it stops working.

## 4.0 Why alternating current won

Generation, transmission and use of sinusoidal AC interlock. Sinusoidal signals are the measures of this chapter: phasors turn them into algebra.
A rotating coil in a magnetic field produces a sine wave naturally.
Transformers (Chapter 8) change AC voltage levels efficiently.
Induction motors (Chapter 10) run from AC with no commutator.
Direct current cannot use transformers at all.
That single fact decided the structure of every power system on Earth.
This chapter studies one sinusoid of fixed frequency in steady state.
Transients from switching AC are handled by phasor-plus-transient thinking in Chapter 5 notes.

## 4.1 Producing a sinusoid

A coil rotating at angular speed `ω` in a uniform field `B` links flux
`λ(t) = λ_m cos(ωt)`.
Faraday's law (Chapter 1) then induces `e(t) = -dλ/dt = ω λ_m sin(ωt)`.
The induced emf is sinusoidal because flux linkage is cosinusoidal.
Peak emf is `E_m = ω λ_m = ω N B A` for `N` turns of area `A`.
Speed sets frequency: `f = ω/(2π)` hertz.
Two pole pairs double the electrical frequency for the same shaft speed.
Chapter 9 uses that pole idea for alternators.

## 4.2 Peak, rms, average and factors

For `v(t) = V_m sin(ωt)`:

```
peak value        V_m
rms value         V_rms = V_m/√2 = 0.7071 V_m
half-cycle avg    V_avg = 2V_m/π = 0.6366 V_m
form factor       V_rms/V_avg = 1.1107
peak factor       V_m/V_rms = 1.4142
```

Rms earns its place through heating.
Average power in a resistor is `V_rms I_rms cos φ`.
Rms values therefore behave like equivalent DC values for power.
Average (rectified) value matters for rectifier meters and charge transfer.
Form and peak factors describe waveform shape at a glance.

**Worked Example 4.1 — the four values of one wave.**

**Problem:** `V_m = 100 V` sine wave. Find Vrms, Vavg, the form factor and the peak factor.

**Solution:**

1. `V_rms = 100/√2 = 70.7107 V`.

2. `V_avg = 200/π = 63.662 V`.

3. Form factor: `70.7107/63.662 = 1.1107`.

4. Peak factor: `100/70.7107 = 1.4142`.

**Engineering check:** form factor near 1.11 is the textbook sine-wave signature. ✓

## 4.3 Phasors for circuit analysis

Chapter 0 froze a sinusoid into magnitude and angle.
Now the payoff arrives.
Differentiation becomes multiplication by `jω`.
Integration becomes division by `jω`.
KCL and KVL keep their form with phasors replacing instantaneous values.
Ohm's law generalises to `**V** = **Z I**` with impedance `**Z**`.
Every DC method from Chapters 1 and 2 carries over with complex numbers.

Three element impedances cover all linear AC circuits:

```
resistor     Z = R
inductor     Z = jωL = jX_L          X_L = ωL = 2πfL
capacitor    Z = 1/(jωC) = -jX_C     X_C = 1/(ωC) = 1/(2πfC)
```

Admittance `**Y** = 1/**Z**` serves parallel circuits.
Conductance `G` and susceptance `B` are its real and imaginary parts.
Reactance is measured in ohms.
Susceptance is measured in siemens.
Lagging current means inductive load.
Leading current means capacitive load.

**Derivation (why phasors work).** Write any sinusoid as the real part of a rotating complex exponential: `v(t) = Re{**V**·e^(jωt)}` with constant complex amplitude **V**. Differentiation acts on the exponential alone: `dv/dt = Re{jω·**V**·e^(jωt)}`. Differentiation has become multiplication by `jω` — proved, not asserted — and products of sinusoids at one frequency behave the same way, so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`. Convention lock for this book: phasors below are RMS phasors unless a peak value is written explicitly; the reference direction (current leaving the positive terminal, cosine reference) is fixed in Section 4.0 and never changes mid-example.

## 4.4 Each element alone

### 4.4.1 Resistor: voltage and current in step

Current and voltage peak together.
Average power is `P = V_rms I_rms`.
There is no reactive power.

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

**Engineering check:** `V_rms²/R = 5000/20 = 250 W` ✓

### 4.4.2 Inductor: current lags by 90 degrees

Inductor voltage leads its current by a quarter cycle.
Proof: `v = L di/dt`; differentiating a sine shifts it forward 90 degrees.
Average power is zero.
Energy swaps between source and field each quarter cycle.
Reactive power is `Q = V_rms I_rms` (positive inductive convention).

**Worked Example 4.3 — pure inductance.**

**Problem:** `L = 0.1 H` on 230 V rms, 50 Hz supply (`ω = 314.1593 rad/s`). Find the reactance, the current and the reactive power.

**Solution:**

1. `Reactance: X_L = 314.1593 × 0.1 = 31.4159 Ω`.

2. Current: `I = 230/31.4159 = 7.3211 A`, lagging voltage by 90°.

3. Reactive power: `Q = 230 × 7.3211 = 1683.8593 var`.

**Engineering check:** No average power is consumed by an ideal inductor. ✓

### 4.4.3 Capacitor: current leads by 90 degrees

Capacitor current leads its voltage by a quarter cycle.
Proof: `i = C dv/dt`; differentiating shifts the sine forward.
Average power is again zero.
Reactive power magnitude uses `X_C = 1/(ωC)`.

**Worked Example 4.4 — pure capacitance.**

**Problem:** `C = 100 µF` on the same 230 V, 50 Hz supply. Find the reactance, the current and the reactive power.

**Solution:**

1. `Reactance: X_C = 1/(314.1593 × 100×10^-6) = 31.831 Ω`.

2. Current: `I = 230/31.831 = 7.2257 A`, leading voltage by 90°.

**Engineering check:** Capacitive reactive power is quoted as negative under the inductive-positive convention. ✓

## 4.5 Series AC circuits

Series impedances add as complex numbers:

```
Z = R + j(X_L - X_C)        |Z| = √(R² + (X_L - X_C)²)        φ = tan^-1((X_L - X_C)/R)
```

Current magnitude is `V_rms/|Z|`.
Power factor is `cos φ = R/|Z|`.
Lagging when `X_L > X_C`. Leading when `X_C > X_L`.
Unity when reactances cancel (Chapter 5 resonance).

**Worked Example 4.5 — series RL.**

**Problem:** `R = 30 Ω`, `X_L = 40 Ω`, supply 230 V rms. Find |Z|, the supply current and the resistor and inductor voltages.

**Solution:**

1. `|Z| = √(30² + 40²) = 50 Ω. Current: 230/50 = 4.6 A`.

2. Power factor: `30/50 = 0.6` lagging.

3. Resistor voltage: `4.6 × 30 = 138 V`.

4. Inductor voltage: `4.6 × 40 = 184 V`.

5. Voltages add as vectors, never as scalars. Note 138 + 184 would exceed the supply.

**Engineering check:** `√(138² + 184²) = 230 V` ✓

**Worked Example 4.6 — general series RLC.**

**Problem:** `R = 10 Ω`, `X_L = 50 Ω`, `X_C = 30 Ω`, source `100∠0° V`. Find the impedance in polar form, the current and the power factor.

**Solution:**

1. `Z = 10 + j20 = 22.3607∠63.4349° Ω`.

2. Current: `I = 100/22.3607 = 4.4721 A` at angle `-63.4349°`.

**Engineering check:** Inductive excess makes current lag. ✓

## 4.6 Parallel AC circuits

Parallel admittances add:

```
Y = G + j(B_C - B_L)        branch currents add as phasors
```

Total current is the phasor sum of branch currents.
Magnitudes alone never add unless currents are in phase.

**Worked Example 4.7 — parallel RL branches.**

**Problem:** 230 V feeds a 46 Ω resistor in parallel with a pure inductor (`X_L = 23 Ω`). Find the branch currents and the total supply current.

**Solution:**

1. Resistor current: `230/46 = 5 A` in phase with voltage.

2. Inductor current: `230/23 = 10 A` lagging by 90°.

3. Total current phasor (voltage as reference): `5 - j10 A`.

4. Magnitude: `√125 = 11.1803 A` at angle `-63.4349°`.

5. Scalar addition would wrongly give 15 A.

**Engineering check:** Phasor addition gives the true supply current. ✓

**Worked Example 4.17 — AC nodal analysis.**

**Problem:** A 100∠0° V source feeds node A through j10 Ω. Node A connects to ground through 10 Ω and through (5 − j5) Ω in parallel. Find VA and the current in the 10 Ω branch.

**Solution:**

1. Nodal equation at A (currents leaving sum to zero): `(VA − 100)/(j10) + VA/10 + VA/(5 − j5) = 0`.

2. Admittances: `1/10 = 0.1 S`; `1/(5 − j5) = 0.1 + j0.1 S`; source branch `1/(j10) = −j0.1 S`. Total: `0.2 + j0.0 S` — the susceptances cancel exactly.

3. `VA × 0.2 = 100/(j10) = −j10`, so `VA = −j50 = 50∠−90° V`.

4. 10 Ω branch current: `VA/10 = −j5 = 5∠−90° A`. Source-branch current (leaving A toward the source): `(VA − 100)/(j10) = (−100 − j50)/(j10) = −5 + j10 = 11.1803∠116.5651° A`.

**Engineering check:** KCL at A — currents leaving: source branch `(−5 + j10)`, 10 Ω branch `(−j5)`, (5 − j5) branch `VA/(5 − j5) = −j50 × (0.1 + j0.1) = 5 − j5`. Sum: `(−5 + 5) + j(10 − 5 − 5) = 0`. ✓

**Worked Example 4.18 — AC Thevenin equivalent (full steps).**

**Problem:** A 230∠0° V source feeds node A through (2 + j3) Ω; node A connects to neutral through j4 Ω. Find the Thevenin equivalent at A–neutral, then the current in a (4 − j2) Ω load.

**Solution:**

1. Open-circuit voltage (load removed, voltage-divider over the series/shunt pair): `Vth = 230 × j4/(2 + j3 + j4) = 230 × j4/(2 + j7)`.

2. Rationalise: `j4/(2 + j7) = j4(2 − j7)/53 = (28 + j8)/53`. So `Vth = 230 × (28 + j8)/53 = 121.5094 + j34.7170 = 126.3717∠15.9454° V`.

3. Thevenin impedance (source shorted): `Zth = (2 + j3) ∥ (j4) = (2 + j3)(j4)/(2 + j7) = (−12 + j8)/(2 + j7)`.

4. Rationalise: `(−12 + j8)(2 − j7)/53 = (−24 + 56 + j(84 + 16))/53 = (32 + j100)/53 = 0.6038 + j1.8868 Ω`.

5. Load current: `I = Vth/(Zth + ZL) = (121.5094 + j34.7170)/(4.6038 − j0.1132) = 26.1922 + j8.1851 = 27.4416∠17.3549° A`.

6. Load power: `P = |I|² × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4416 A).

**Engineering check:** Power-balance audit: source current `Is = (230 − VA)/(2 + j3)` with load voltage `VA = I×(4 − j2) = 121.139 − j19.644 V` gives `Is = 21.281 − j22.100 A`; generated `P = 230 × 21.281 = 4894.7 W` equals losses `|Is|²×2 + 3012.1 = 1882.6 + 3012.1 = 4894.7 W`. ✓

## 4.7 Phasor-domain systematic analysis `[Advanced Extension]`

Mesh equations (Chapter 1) keep their shape with `**Z**` in place of `R`
and phasors in place of DC values.
Nodal equations keep their shape with `**Y**` in place of `G`.
Thevenin equivalents carry over with complex `**Z**_th`.
Superposition still needs independent sources alone, one frequency at a time.
Warning: phasors of different frequencies never combine directly.
Solve each frequency separately, then add time-domain results (Chapter 5, Section 5.6).

## 4.8 Deep dives

### 4.8.1 Parallel RC worked

**Worked Example 4.8 — parallel branches.**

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

### 4.8.2 Two-mesh AC network worked `[Advanced Extension]`

Mesh impedances: `Z1 = 30 + j40 Ω` (mesh 1 only), `Z2 = j30 Ω` (shared),
`Z3 = 40 - j30 Ω` (mesh 2 only). Source `100∠0° V` in mesh 1.
Equations: `(Z1+Z2)I1 - Z2 I2 = 100`; `-Z2 I1 + (Z2+Z3) I2 = 0`.
Computer algebra (complex arithmetic) gives:
`I1 = 1.1429∠-53.1301° A`, `I2 = 0.8571∠36.8699° A`.
Voltage across `Z1`: `I1·Z1 = 57.1429∠0.0000° V`.
*Check:* `Z1` drop is in phase with source here, a coincidence of chosen numbers.
Method matters more than the coincidence: mesh rules from DC carry over verbatim with `**Z**`.

### 4.8.3 Waveform values beyond sine

Square wave (±V_m): rms equals `V_m`, half-cycle average equals `V_m`, form factor 1.0000.
Triangular wave: rms is `V_m/√3 = 0.5774 V_m`.
Meters calibrated for sine rms misread non-sine waves unless true-rms.
Chapter 12 instruments return to this trap.
Always ask: rms of what shape?

### 4.8.4 Pioneer spotlight: rotating fields

Nikola Tesla's 1888 polyphase patents turned rotating fields into industry.
Ferraris independently described the rotating field in Europe the same era.
Chapter 6 waves and Chapter 10 motors are their joint legacy.
Write history humbly: simultaneous invention is normal when components ripen together.
The engineering content (120-degree windings, balanced currents) is what examinations test.

### 4.8.5 Common errors clinic

- **Adding voltage magnitudes in series AC.** Add phasors; then magnitude.
- **Mixing peak and rms.** Convert once at the boundary; stay rms inside.
- **Sign of reactance.** `+j` inductive, `-j` capacitive. Draw before computing.
- **Degrees/radians in `ωt`.** `ω` is rad/s. Calculator mode must match.
- **Combining different frequencies.** Chapter 5, Section 5.5. Never.

### 4.8.6 Concept check

**Q1.** Why is inductor current zero-average power? *Answer:* Voltage and current are 90° apart; cos90 = 0.
**Q2.** Lagging pf means which load? *Answer:* Inductive.
**Q3.** Admittance reciprocates impedance how? *Answer:* `Y = 1/Z` (siemens vs ohms).
**Q4.** Mesh analysis in AC differs from DC how? *Answer:* Only `R→Z`, values→phasors.

### Extended study: waveform statistics

RMS value depends on waveform shape, not just peak.
**Worked Example 4.4 — three shapes, one peak each.**

**Problem:** Sine, square, and triangular waves all peak at 311 V. Find the RMS value of each. (For the 325 V peak of Section 4.2, use 229.81 V.)

**Solution:**

1. Sine: RMS `= 311/√2 = 219.90 V`.

2. Square wave ±311 V: RMS equals peak, `311 V`.

3. Triangular wave peak 311 V: RMS `= 311/√3 = 179.5559 V`.

4. Same peak, wildly different heating. Meters and fuses see RMS.

5. Form factor (RMS/average over half cycle) quantifies shape: sine 1.1107, square 1.00, triangular 1.1547.

6. Moving-iron meters read true RMS. Average-responding meters assume sine calibration. Non-sinusoidal loads (rectifiers, drives) punish that assumption.

**Engineering check:** Chapter 4 phasor methods assume sinusoids at one frequency; distorted waveforms decompose into harmonics (Fourier), each phasor-solvable. ✓
### Extended study: series RL phasor worked

**Worked Example 4.5 — coil-resistor branch.**

**Problem:** `R = 30 Ω`, `XL = 40 Ω` across 230 V (rms), 50 Hz. Find the impedance and the complex power drawn from the supply.

**Solution:**

1. `Impedance: Z = 30 + j40 = 50∠53.1301° Ω`.

2. Current: `I = 230/50 = 4.60 A`, lagging voltage by 53.1301°.

3. Power factor: `cos 53.1301° = 0.60` lagging.

4. Active power: `I²R = 21.16 × 30 = 634.80 W`.

5. Reactive power: `I²XL = 846.40 var`.

6. Voltage across R: `4.6 × 30 = 138 V`. Across L: `4.6 × 40 = 184 V`.

7. Phasor sum: `√(138² + 184²) = 230 V`. Component voltages exceed neither law; they add in quadrature.

8. That quadrature (not arithmetic) addition is the chapter's central skill.

**Engineering check:** Apparent power: `230 × 4.6 = 1058 VA`. Check: `√(634.8² + 846.4²) = 1058.0`. ✓

### Extended study: average reading instruments

PMMC deflection follows average current. On AC it reads zero.
Moving-iron deflection follows mean-square, hence RMS.
Rectifier meters rectify, then average, then scale by 1.1107 form factor.
Square-wave input to a sine-calibrated rectifier meter reads 10.7 percent low.
Digital meters sample and compute true RMS directly.
Instrument choice must match waveform knowledge.
Laboratory Appendix B flags which bench meters are true-RMS.
Heating and fuse behaviour always follow true RMS regardless of meter.

### Extended study: phase measurement intuition

Current lagging voltage means inductive load dominates.
Current leading voltage means capacitive load dominates.
Unity power factor aligns the phasors exactly.
Phase disappears the moment frequency or values break resonance conditions (Chapter 5).
Oscilloscope dual traces show phase as horizontal shift divided by period, times 360°.
A 2 ms shift on a 20 ms period is 36°.
That single conversion (time shift to degrees) serves every lab session.
Lissajous figures remain a bench curiosity worth one demonstration.

### Extended study: complex power discipline `[Advanced Extension]`

Complex power `S = V·I*` (conjugate current) packages P and Q together.
`S = P + jQ` with Q positive for inductive (lagging) loads by convention here.
Magnitudes: `|S| = V_rms × I_rms`.
Angles: angle of S equals voltage angle minus current angle.
Conjugate mistakes flip Q sign and invert conclusions.
Write the convention on the rough-work page before computing.
Capacitor compensation (Chapter 5) subtracts vars algebraically in this language.
Power factor correction sizing becomes one subtraction, as Example 5.6 shows.

### Extended study: frequency matters

Reactances scale with frequency: `XL` proportional to f; `XC` inversely proportional.
At 50 Hz a 0.1 H coil is `j31.416 Ω`. At 100 Hz it doubles.
The same capacitor halves its reactance when frequency doubles.
Aviation 400 Hz systems therefore use smaller magnetics.
Railway 25 Hz and historic 16⅔ Hz tracts yield bulkier apparatus.
Every reactance quoted without frequency is meaningless.
State the frequency with every impedance in examinations.
Chapter 5 builds resonance on exactly this scaling.

### Extended study: series RC phasor worked

**Worked Example 4.6 — capacitor-resistor branch.**

**Problem:** `R = 100 Ω`, `C = 10 µF` at 50 Hz across 230 V. Find the capacitive reactance, the impedance and the current.

**Solution:**

1. Capacitive reactance: `XC = 1/(2πfC) = 1/(314.1593 × 10×10⁻⁶) = 318.3099 Ω`.

2. Impedance: `Z = 100 − j318.3099 Ω`.

```
Magnitude: |Z| = √(100² + 318.3099²) = 333.6483 Ω
```

```
Angle: atan(−318.3099/100) = −72.5594°
```

3. Current: `I = 230/333.6483 = 0.6893 A`, leading voltage by 72.5594°.

4. Power factor: `cos(72.5594°) = 0.2997` leading. Active power: `I²R = 0.6893² × 100 = 47.5202 W`.

5. Reactive power magnitude: `I²XC = 151.28 var` capacitive.

6. Component voltages: across R, 68.93 V in phase with current; across C, 219.43 V lagging current by 90°. Their quadrature sum returns 230 V.

**Engineering check:** Note how a modest capacitor dominates this branch impedance at 50 Hz. Microfarads at mains frequency are serious reactive elements, which is why motor capacitors and correction banks live in the tens-to-hundreds of microfarads (Example 5.6). ✓

### Extended study: parallel branches and admittance

Parallel analysis inverts each branch impedance into admittance `Y = 1/Z`, then adds admittances directly because all branches share the same voltage. Resistance contributes conductance G; reactance contributes susceptance B. The total current phasor is `I = V·(G + jB_total)` with sign discipline for inductive versus capacitive susceptance.
**Method drill.** Branch 1: 30 Ω resistor. Branch 2: pure inductor `j40 Ω`. Branch 3: pure capacitor `−j60 Ω`, all across a common voltage. Conductance `G = 1/30 = 0.0333 S`. Susceptances: inductor `−1/40 = −0.0250 S` (inductive, negative in load convention), capacitor `+1/60 = 0.0167 S`. Net susceptance: `−0.0083 S` (still net inductive). Total current magnitude and angle follow from `|Y| = √(0.0333² + 0.0083²) = 0.0343 S`.
Parallel resonance (Chapter 5) is the special case where net susceptance cancels to zero. Series resonance is its dual. Admittance language is the natural home of parallel work, exactly as impedance language owns series work.
Choosing the right reciprocal representation halves algebraic labour in most examination networks. Impedance adds in series; admittance adds in parallel. Memorise that sentence.

### Extended study: RMS phasors versus amplitude phasors `[Advanced Extension]`

Two phasor conventions coexist: amplitude phasors use peak values (natural for differential equations and Laplace work), RMS phasors use effective values (natural for power engineering). Power formulas differ by the factor ½ between conventions: amplitude form `P = ½VmIm·cosφ`; RMS form `P = Vrms·Irms·cosφ`.
Mixing conventions mid-calculation is a reliable error generator. This book defaults to RMS phasors for power chapters and amplitude phasors where waveforms are drawn. Declaring the convention on the rough page costs one line and prevents the confusion.
Chapter 0 drills (Drill 0.2 pattern) generate amplitude phasors from time functions. Divide by √2 to restate in RMS, or multiply RMS phasors by √2 to restate in amplitude.
Angle information is convention-independent. Magnitudes scale; phases do not.
Laboratory oscilloscopes display amplitude (peak-to-peak); power analysers report RMS. Translating between bench reading and calculation is a daily professional act.

### Extended study: harmonics awareness

Real supplies distort under nonlinear loads such as rectifiers, variable-speed drives and LED drivers. The distorted waveform decomposes into the fundamental (50 Hz) plus harmonics at integer multiples. Third, fifth and seventh harmonics dominate typical industrial distortion.
Phasor analysis applies independently at each harmonic frequency because reactances scale with frequency (Section 4.6 extended study). Currents at harmonics heat conductors and transformers without delivering useful fundamental power.
Neutral conductors in three-phase systems carry triplen harmonics in phase from all three phases, so neutral current can exceed phase current in bad installations (Chapter 6 context).
Transformer derating for harmonic-rich loads (K-factor ratings) exists precisely because eddy losses scale with harmonic frequency squared (Section 7.7.2).
Meters: true-RMS instruments read distorted waveforms honestly; average-responding meters misread (Section 4.4 extended study).
BEE scope is awareness: named harmonics, heating consequences, meter honesty. Fourier analysis is a later course owning the mathematics.

### Extended study: power factor penalties in tariffs

Utilities bill industrial consumers partly on maximum demand (kVA) and partly on energy (kWh), with power-factor incentives or penalties around contractual thresholds. A lagging installation forces the utility to carry extra current for the same delivered watts, heating feeders and consuming transformer capacity.
Correction capacitors (Example 5.6, Chapter 5 method) repay themselves through both channels: demand charges fall with current, and feeder losses fall with current squared.
Over-correction is penalised symmetrically at leading pf in many tariffs, and light-load leading vars raise bus voltage. Automatic correction banks switch capacitor steps with load to track a target pf band.
Detuning reactors in banks prevent harmonic resonance with supply inductance (Section 5.6 extended study).
Domestic consumers historically ignore pf; only their energy (kWh) is billed, with modern smart meters adding demand and pf recording.
Examination arithmetic mirrors the tariff logic: compute current before and after correction, then losses. Example 5.6 completed that chain.

### Extended study: parallel branches phasor sum

**Worked Example 4.7 — RL branch paralleled with a capacitor.**

**Problem:** Branch 1 of Example 4.5 (`30 + j40 Ω`) across 230 V, paralleled with a pure capacitor `XC = 100 Ω`. Find the total line current and the improved power factor.

**Solution:**

1. Branch 1 (Example 4.5): `30 + j40 Ω` across 230 V draws `I1 = 4.60∠−53.1301° A = 2.76 − j3.68 A`.

2. Branch 2: pure capacitor `XC = 100 Ω` draws `I2 = 230/100 ∠90° = 2.30∠90° A = j2.30 A`.

3. Total line current: `I = I1 + I2 = 2.76 − j1.38 A`.

```
Magnitude: |I| = √(2.76² + 1.38²) = 3.0858 A. Angle: atan(−1.38/2.76) = −26.565°
```

4. Power factor improves from 0.60 to `cos(26.565°) = 0.8944` lagging without any wattage change (capacitor consumes none).

5. Reactive balance: inductive 846.4 var against capacitive `230 × 2.3 = 529.0 var`, net 317.4 var lagging.

6. This is power-factor correction in embryo (sized properly in Example 5.6). Partial correction is often the economic optimum.

7. Series thinking fails here: each branch keeps full voltage. Parallels add currents phasorially; that is the entire method.

**Engineering check:** Active power stays 634.80 W: check `230 × 3.0858 × 0.8944 = 634.8 W`. ✓

### Extended study: impedance locus intuition `[Advanced Extension]`

Plotting impedance as frequency sweeps draws a locus: resistance verticals, reactance horizontals. Series RC loci drop vertically as frequency rises; series RL loci climb.
Resonance (Chapter 5) is the locus crossing the real axis. Phasor diagrams rotate along the locus.
Smith charts (later courses) fold this locus onto a circle for transmission lines.
Bench LCR meters report the moving point numerically.
Graphical locus reading prevents algebraic slips: if the computed angle sign contradicts the locus quadrant, stop and find the error.
Examinations rarely require loci, but the picture disciplines every phasor answer.

### Extended study: phasor addition drill

**Worked Example 4.8 — add two phasors honestly.**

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

**Engineering check:** Calculator polar-rectangular keys exist, but examinations without calculators reward this manual route. Practise until the rectangle conversion is reflex. ✓

### Extended study: pure-reactance branch currents

**Worked Example 4.9 — capacitor alone on mains.**

**Problem:** `C = 10 µF` across 230 V, 50 Hz. Reactance `XC = 318.3099 Ω` (Example 4.6). Find the branch current and the reactive power.

**Solution:**

1. Branch current: `I = 230/318.3099 = 0.7226 A`, leading voltage by exactly 90°.

2. Active power: zero (ideal capacitor). Reactive power: `230 × 0.7226 = 166.198 var` capacitive.

3. Real capacitors add ESR losses; datasheets state dissipation factor for exactly this reason.

4. The 90° lead is the reference direction against which inductive lag is measured in every phasor diagram.

**Engineering check:** Series connection with resistance (Example 4.6) rotated that pure lead back by 72.5594° of resistive opposition. ✓

### Extended study: reactive power circulation `[Advanced Extension]`

Reactive power sloshes between source and storage elements twice per cycle without net delivery. Lines and transformers carry that sloshing current and heat for it (I²R) without product.
Local correction (Chapter 5) parks the slosh at the load, shortening its journey.
Utility var support from synchronous condensers (Section 11.6 extended study) injects controllable slosh at bus level.
Voltage regulation couples to var flows because reactance drops dominate network voltage profiles.
Amps are the currency; watts are the goods; vars are the transport cost.
Examinations compute all three quantities distinctly. Conflating VA with W is the classic zero-mark error (Section 8.8.5 clinic echoes it).

### Extended study: series RC component voltages

**Worked Example 4.10 — quadrature voltage audit.**

**Problem:** Branch of Example 4.6: `R = 100 Ω`, `C = 10 µF` (XC = 318.3099 Ω) at 230 V, current `I = 0.6893 A` (0.68939 A unrounded). Find the resistor and capacitor voltages and verify KVL.

**Solution:**

1. Resistor voltage: `VR = I·R = 68.9349 V` (in phase with current).

2. Capacitor voltage: `VC = I·XC = 219.4265 V` (lagging current by 90°).

3. Note VC approaches supply voltage while VR stays modest: the capacitor, not the resistor, sustains most of the branch voltage at this frequency.

4. Raise frequency and XC falls: VC share shrinks, VR share grows. Chapter 5 sweep curves are this voltage-divider ratio sliding.

5. Oscilloscope probes across each element display the 90° relationships directly (Appendix B L6 works at bench voltages with the same ratios).

6. Measuring VR with a true-RMS meter and computing I = VR/R is a standard indirect current measurement — loading caveats from Example B.2 apply.

**Engineering check:** Quadrature sum: `√(68.9349² + 219.4265²) = 230 V`. ✓ Kirchhoff survives — components add phasorially, never arithmetically. ✓

### Extended study: frequency as a design dial

Reactance tables at multiple frequencies belong in every design notebook. An inductor chosen at 50 Hz behaves entirely differently at drive frequencies to 400 Hz (Section 4.6 extended study), pulling resonance points with it.
Filter corners, motor slip frequencies (Chapter 10: 2 Hz rotor), and harmonic orders all live on this dial.
Rule of thumb anchors: at 50 Hz, 1 mH ≈ j0.3142 Ω; 1 µF ≈ −j3183.1 Ω. Scale linearly or inversely from there.
Examinations state frequency in every stem; answers omitting it are incomplete by definition.

### Extended study: over-compensated parallel load

**Worked Example 4.11 — when the capacitor wins.**

**Problem:** Branch 1 of Example 4.5 (`30 + j40 Ω` at 230 V) draws `I1 = 2.76 − j3.68 A`. Find the capacitor-branch current and the total supply current.

**Solution:**

1. Branch 2 is a pure capacitor of `XC = 40 Ω`: `I2 = 230/40 ∠90° = j5.75 A`.

```
Total current: I = 2.76 + j2.07 A = 3.45∠36.8699° A
```

2. The sign flipped: total current now LEADS voltage by 36.8699°, power factor 0.80 leading.

3. Active power is unchanged at 634.80 W (capacitor consumes none); the installation now exports vars instead of importing them.

4. Over-correction is therefore a measurable, sign-flipping condition — not a free improvement. Utilities penalise leading pf in many tariffs precisely because exported vars raise bus voltage at light load.

5. Correction procedure: add capacitance in steps, watch the wattmeter-plus-ammeter combination, stop just lagging of unity. Chapter 5 sizes the step analytically.

**Engineering check:** Phasor discipline note: branch currents add; branch voltages were never summed here because parallels share one voltage. ✓

### Extended study: admittance arithmetic drill

Branch 1 admittance: `Y1 = 1/(30 + j40) = (30 − j40)/2500 = 0.0120 − j0.0160 S`.
Branch 2 admittance: `Y2 = 1/(−j40) = +j0.0250 S`.
Total: `Y = 0.0120 + j0.0090 S`, magnitude `0.0150 S`, angle `36.8699°`.
Line current: `I = V·Y = 230 × 0.0150 = 3.4500 A`. ✓ Same answer, reciprocal route.
Conductance 0.0120 S carries all the wattage: `P = V²G = 52900 × 0.0120 = 634.8000 W`. ✓
Susceptance net +0.0090 S (capacitive) sets the leading angle.
Two independent routes converging is the verification habit of this book. Parallels belong to admittance; series belong to impedance; mixed networks convert once at the boundary.

Sketch-first discipline closes this chapter's method: draw the phasor diagram with lengths to a stated scale and the reference direction marked, predict the quadrant of the result current, and only then substitute numbers. Most sign errors in AC steady-state work are visible on the sketch before any arithmetic exists — a current drawn lagging where the load is capacitive, or a voltage triangle that refuses to close. The sketch also exposes which quantities the question holds fixed: supply phasor, load angle, or branch current. State the held quantity, draw, predict, compute, and finally check the computed phasor against the sketch. That five-step rhythm, applied uniformly, converts phasor analysis from symbol pushing into a verifiable design habit that transfers unchanged to three-phase work.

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

**Section B — standard.**
- **P4.5** Series circuit: `R = 24 Ω`, `X_L = 32 Ω`, 100 V rms. Find `|Z|`, current and power factor. `[B]`
- **P4.6** Series circuit: `R = 8 Ω`, `X_L = 6 Ω`, `X_C = 14 Ω`, source `50∠0° V`. Find `**Z**` and `**I**` in polar form. `[B]`
- **P4.7** Find current when 230 V rms, 50 Hz feeds a pure 0.2 H inductor. `[B]`
- **P4.8** Find current when 230 V rms, 50 Hz feeds a pure 50 µF capacitor. `[B]`
- **P4.9** For a 200 V peak sine wave, find rms and half-cycle average values. `[B]`
- **P4.10** Series RL has `R = 15 Ω`, `X_L = 20 Ω`. Source is `100∠0° V` rms. Find current phasor in polar form. `[B]`

**Section C — extension.**
- **P4.11** Find the resonant frequency of `L = 0.1 H` with `C = 10 µF`. (Method in Chapter 5.) `[C]`
- **P4.12** A pure 0.1 H inductor takes 230 V rms at 50 Hz. Find reactive power and current. `[C]`

Answers to all problems are in Appendix C.
