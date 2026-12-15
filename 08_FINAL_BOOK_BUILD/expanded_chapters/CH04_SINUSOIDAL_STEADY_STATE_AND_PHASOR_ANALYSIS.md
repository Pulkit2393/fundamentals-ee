# Chapter 4 — Sinusoidal Steady State and Phasor Analysis

AC production, rms/average values, phasor algebra, series-parallel AC circuits. — impedance/admittance fluency. `[Advanced Extension]` — phasor-domain mesh/nodal bookkeeping.

### Why This Matters

Before phasors, every AC network was a stack of coupled differential equations in time, solvable only with patience and luck at one frequency. Steinmetz's insight replaced differentiation with multiplication by jω: at fixed grid frequency, inductors and capacitors become fixed complex impedances, and rotating phasors turn calculus into geometry. Voltages and currents then add as arrows, power factor becomes an angle, and a whole distribution network reduces to complex algebra you can check with a calculator. The chapter builds that mapping carefully, including exactly where it stops working.

## 4.0 Why alternating current won

Generation, transmission and use of sinusoidal AC interlock. Sinusoidal signals are the measures of this chapter: phasors turn them into algebra. A rotating coil in a magnetic field produces a sine wave naturally. Transformers (Chapter 8) change AC voltage levels efficiently. Induction motors (Chapter 10) run from AC with no commutator.

Direct current cannot use transformers at all. That single fact decided the structure of every power system on Earth. This chapter studies one sinusoid of fixed frequency in steady state. Transients from switching AC are handled by phasor-plus-transient thinking in Section 4.8 of this chapter (Worked Example 4.13).

## 4.1 Producing a sinusoid

A coil rotating at angular speed `ω` in a uniform field `B` links flux `λ(t) = λ_m cos(ωt)`. Faraday's law (Chapter 8, Section 8.1) then induces `e(t) = -dλ/dt = ω λ_m sin(ωt)`. The induced emf is sinusoidal because flux linkage is cosinusoidal. Peak emf is `E_m = ω λ_m = ω N B A` for `N` turns of area `A`. Speed sets frequency: `f = ω/(2π)` hertz.

Faraday's law naturally hands us a sine, `e(t) = E_m·sin(ωt)`. This book's lock converts it once, immediately: `sin(ωt) = cos(ωt − 90°)`, so the locked cosine-reference RMS phasor is `(E_m/√2)∠−90°`. From Section 4.3 onward every phasor in this book is that locked form — RMS magnitude, cosine reference — with no exceptions and no mid-derivation switches. Two pole pairs double the electrical frequency for the same shaft speed. Chapter 11 uses that pole idea for alternators.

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

```
one sinusoid, peak Vm = 100 V (waveform only — no circuit)
find rms, half-cycle average, form and peak factors
```

Plan: sine-wave factors from peak value directly.


**Solution:**

1. `V_rms = 100/√2 = 70.7107 V`.

2. `V_avg = 200/π = 63.662 V`.

3. Form factor: `70.7107/63.662 = 1.1107`.

4. Peak factor: `100/70.7107 = 1.4142`.

**Engineering check:** form factor near 1.11 is the textbook sine-wave signature. ✓

**Common trap:** mixing peak, average and rms factors for different wave shapes. (See also the Common Errors Clinic, Section 4.9.)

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

**Why phasors work (the eigenfunction proof).** Take any linear constant-coefficient circuit equation, schematically `L(d/dt)·i(t) = v(t)` where `L(d/dt)` is a polynomial in the derivative (for example `R + L·d/dt` for a series RL loop). Drive it with the complex exponential form of the source, `v(t) = √2·V·e^(jωt)` (the locked RMS phasor **V** rides on `e^(jωt)`; the real waveform is the real part). Try a particular solution of the same shape, `i_p(t) = √2·I·e^(jωt)`. Differentiation acts on this trial function by pure multiplication:

```
d/dt [ e^(jωt) ] = jω · e^(jωt)        d²/dt² [ e^(jωt) ] = (jω)² ·
e^(jωt)
```

The exponential is an *eigenfunction* of differentiation: differentiating changes only its complex amplitude (`× jω`), never its shape. Substituting the trial solution therefore replaces every `d/dt` by `jω` identically, and the differential equation collapses to the algebraic phasor equation `L(jω)·I = V`. That collapse is the entire licence for phasor analysis — proved, not postulated.

Element impedances follow immediately. Resistor (`v = R·i`): `Z_R = R`. Inductor (`v = L·di/dt`): `Z_L = jωL`. Capacitor (`i = C·dv/dt`, i.e. `V = I/(jωC)`): `Z_C = 1/(jωC) = −j/(ωC)`.

**Stability requirement (when steady state exists).** The complete response is `i(t) = i_homogeneous(t) + i_particular(t)`: the homogeneous (natural) part dies away only if every natural mode lies strictly in the left half-plane (negative real part), so `i_homogeneous(t) → 0` as `t → ∞`. Sinusoidal steady state is precisely that surviving particular solution. With an unstable or lossless-undamped mode the transient never dies and "steady-state phasor" amplitudes are incomplete — the switched-AC example promoted into this chapter shows the homogeneous term explicitly before it decays.

**Derivation (why phasors work).** Write any sinusoid as the real part of a rotating complex exponential: `v(t) = Re{V·e^(jωt)}` with constant complex amplitude **V** (a peak-amplitude phasor in this derivation; the locked RMS phasor is V/√2). Differentiation acts on the exponential alone: `dv/dt = Re{jω·V·e^(jωt)}`. Differentiation has become multiplication by `jω` — proved, not asserted — so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`. Only linear operations map this way: sums and derivatives at one frequency are safe, but products are not — `Re{V·e^(jωt)}·Re{I·e^(jωt)}` is not `Re{V·I·e^(j2ωt)}`, because a product of sinusoids creates DC and `2ω` terms. That failure is exactly why average power needs the conjugate product — with the RMS phasors of this book's lock, `S = V·I*` (Chapter 5); with the peak phasors of this derivation, `S = (1/2)V·I*` — and why instantaneous power pulsates at twice the frequency. Convention lock for this book: phasors in Chapter 4 onward are RMS phasors unless peak Vm is explicitly declared, following the passive sign convention (current entering the positive terminal of a passive load).

## 4.4 Each element alone

### 4.4.1 Resistor: voltage and current in step

Current and voltage peak together. Average power is `P = V_rms I_rms`. There is no reactive power.

**Worked Example 4.2 — pure resistance.**

**Problem:** `v(t) = 100cos(314t − 90°) V` across 20 Ω (locked cosine-reference form). Find the rms current phasor, the current waveform and the average power.

```
v(t) = 100cos(314t − 90°) V across [20 Ω] to ground
locked form: RMS phasor 70.7∠−90° V; current in phase (resistor)
```

Plan: divide phasor by R; waveform = √2 × rms phasor readout.


**Solution:**

1. Locked phasor: `V = (100/√2)∠−90° = 70.7107∠−90° V`. Current peak `100/20 = 5 A` in phase with voltage: `I = 3.5355∠−90° A`, i.e. `i(t) = 5cos(314t − 90°) A`.

```
V_rms = 70.7107 V, I_rms = 3.5355 A
```

```
Power: P = 70.7107 × 3.5355 = 250 W
```

**Engineering check:** `V_rms^2/R = 5000/20 = 250 W` ✓

### 4.4.2 Inductor: current lags by 90 degrees

Inductor voltage leads its current by a quarter cycle. Proof: `v = L di/dt`; differentiating a sine shifts it forward 90 degrees. Average power is zero. Energy swaps between source and field each quarter cycle. Reactive power is `Q = V_rms I_rms` (positive inductive convention).

**Common trap:** dividing peak volts by R and calling the result rms current (√2 missing). (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.3 — pure inductance.**

**Problem:** `L = 0.1 H` on 230 V rms, 50 Hz supply (`ω = 314.1593 rad/s`). Find the reactance, the current and the reactive power.

```
230 V rms 50 Hz source (+)---[L = 0.1 H]---+ back to (−)
current lags voltage by 90°; Q absorbed positive (inductive)
```

Plan: XL = ωL, phasor current, reactive power VI sinφ.


**Solution:**

1. `Reactance: X_L = 314.1593 × 0.1 = 31.4159 Ω`.

2. Current: `I = 230/31.4159 = 7.3211 A`, lagging voltage by 90°.

3. Reactive power: `Q = 230 × 7.3211 = 1680 var`.

**Engineering check:** No average power is consumed by an ideal inductor. ✓

### 4.4.3 Capacitor: current leads by 90 degrees

Capacitor current leads its voltage by a quarter cycle. Proof: `i = C dv/dt`; differentiating shifts the sine forward. Average power is again zero. Reactive power magnitude uses `X_C = 1/(ωC)`.

**Common trap:** sign of Q: inductive absorption is positive var; delivered var is negative absorbed. (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.4 — pure capacitance.**

**Problem:** `C = 100 µF` on the same 230 V, 50 Hz supply. Find the reactance, the current and the reactive power.

```
230 V rms 50 Hz source (+)---[C = 100 µF]---+ back to (−)
current leads voltage by 90°; Q negative (capacitive)
```

Plan: XC = 1/(ωC), phasor current, signed reactive power.


**Solution:**

1. `Reactance: X_C = 1/(314.1593 × 100×10^-6) = 31.831 Ω`.

2. Current: `I = 230/31.831 = 7.2257 A`, leading voltage by 90°.

3. Reactive power: `Q = −230 × 7.2257 = −1661.9 var` (capacitive, inductive-positive convention).

**Engineering check:** Capacitive reactive power is quoted as negative under the inductive-positive convention. ✓

**Common trap:** capacitor current leads voltage — a −90° current phasor here is the error to catch. (See also the Common Errors Clinic, Section 4.9.)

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

```
source 230 V rms (+)---[R = 30 Ω]---[XL = 40 Ω]---+ back to (−)
series RL: one current phasor through both elements
```

Plan: Z = 30 + j40; element voltages by Ohm's law per element.


**Solution:**

1. `|Z| = √(30^2 + 40^2) = 50 Ω. Current: 230/50 = 4.6 A`.

2. Power factor: `30/50 = 0.6` lagging.

3. Resistor voltage: `4.6 × 30 = 138 V`.

4. Inductor voltage: `4.6 × 40 = 184 V`.

5. Voltages add as vectors, never as scalars. Note 138 + 184 would exceed the supply.

**Engineering check:** `√(138^2 + 184^2) = 230 V` ✓

**Common trap:** adding element voltage magnitudes (138 + 184) instead of phasor magnitudes (230). (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.6 — general series RLC.**

**Problem:** `R = 10 Ω`, `X_L = 50 Ω`, `X_C = 30 Ω`, source `100∠0° V`. Find the impedance in polar form, the current and the power factor.

```
source 100∠0° V (+)---[R = 10 Ω]---[j50]---[−j30]---+ back to (−)
series RLC at one frequency; Z = 10 + j20 Ω
```

Plan: add reactances with signs, then polar form and pf.


**Solution:**

1. `Z = 10 + j20 = 22.4∠63.4° Ω`.

2. Current: `I = 100/22.4 = 4.4721 A` at angle `-63.4°`.

3. Power factor: `cosφ = 10/22.4 = cos63.4° = 0.4472` lagging.

**Engineering check:** Inductive excess makes current lag. ✓

**Common trap:** reactance subtraction sign: XL − XC with signs kept, never |XL| + |XC|. (See also the Common Errors Clinic, Section 4.9.)

## 4.6 Parallel AC circuits

Parallel admittances add:

```
Y = G + jB        signed susceptance:  B_C = +ωC > 0   (capacitor)
                                     B_L = −1/(ωL) < 0  (inductor)
```

Susceptance carries its sign. `1/(jωL) = −j/(ωL)` gives a negative inductive susceptance automatically, so AC nodal matrices (`Y·V = I`) need no manual subtraction and no sign apologies. If a computed `B` is positive, the net susceptance is capacitive; if negative, inductive — the sign *is* the diagnosis.

Total current is the phasor sum of branch currents. Magnitudes alone never add unless currents are in phase.

**Worked Example 4.7 — parallel RL branches.**

**Problem:** 230 V feeds a 46 Ω resistor in parallel with a pure inductor (`X_L = 23 Ω`). Find the branch currents and the total supply current.

```
230 V source across two parallel branches to ground:
branch 1 [46 Ω] resistive; branch 2 pure inductor XL = 23 Ω
line current = phasor sum of branch currents
```

Plan: branch currents separately, add as phasors — never magnitudes.


**Solution:**

1. Resistor current: `230/46 = 5 A` in phase with voltage.

2. Inductor current: `230/23 = 10 A` lagging by 90°.

3. Total current phasor (voltage as reference): `5 - j10 A`.

4. Magnitude: `√125 = 11.2 A` at angle `-63.4°`.

5. Scalar addition would wrongly give 15 A.

**Engineering check:** Phasor addition gives the true supply current. ✓

**Common trap:** adding branch current magnitudes (5 + 10) instead of phasors (11.2 total). (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.8 — AC nodal analysis.**

**Problem:** A 100∠0° V source feeds node A through j10 Ω. Node A connects to ground through 10 Ω and through (5 − j5) Ω in parallel. Find VA and the current in the 10 Ω branch.

```
100∠0° V source feeds node A through j10 Ω
A to ground: [10 Ω] ∥ [(5 − j5) Ω]; find VA (AC nodal)
```

Plan: Y-matrix at A (signed susceptances), solve for VA.


**Solution:**

1. Nodal equation at A (currents leaving sum to zero): `(VA − 100)/(j10) + VA/10 + VA/(5 − j5) = 0`.

2. Admittances: `1/10 = 0.1 S`; `1/(5 − j5) = 0.1 + j0.1 S`; source branch `1/(j10) = −j0.1 S`. Total: `0.2 + j0.0 S` — the susceptances cancel exactly.

3. `VA × 0.2 = 100/(j10) = −j10`, so `VA = −j50 = 50∠−90° V`.

4. 10 Ω branch current: `VA/10 = −j5 = 5∠−90° A`. Source-branch current (leaving A toward the source): `(VA − 100)/(j10) = (−100 − j50)/(j10) = −5 + j10 = 11.2∠117° A`.

**Engineering check:** KCL at A — currents leaving: source branch `(−5 + j10)`, 10 Ω branch `(−j5)`, (5 − j5) branch `VA/(5 − j5) = −j50 × (0.1 + j0.1) = 5 − j5`. Sum: `(−5 + 5) + j(10 − 5 − 5) = 0`. ✓

**Common trap:** susceptance sign in Y: inductive branch contributes −jB with signed B. (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.9 — AC Thevenin equivalent (full steps).**

**Problem:** A 230∠0° V source feeds node A through (2 + j3) Ω; node A connects to neutral through j4 Ω. Find the Thevenin equivalent at A–neutral, then the current in a (4 − j2) Ω load.

```
230∠0° V source feeds A through (2 + j3) Ω; A-to-neutral [j4 Ω]
Thevenin at A–neutral terminals, then load (4 − j2) Ω connected
```

Plan: Voc = VA open-circuit; Zth by killing source (dependent-free here).


**Solution:**

1. Open-circuit voltage (load removed, voltage-divider over the series/shunt pair): `Vth = 230 × j4/(2 + j3 + j4) = 230 × j4/(2 + j7)`.

2. Rationalise: `j4/(2 + j7) = j4(2 − j7)/53 = (28 + j8)/53`. So `Vth = 230 × (28 + j8)/53 = 122 + j34.717 = 126∠15.9° V`.

3. Thevenin impedance (source shorted): `Zth = (2 + j3) ∥ (j4) = (2 + j3)(j4)/(2 + j7) = (−12 + j8)/(2 + j7)`.

4. Rationalise: `(−12 + j8)(2 − j7)/53 = (−24 + 56 + j(84 + 16))/53 = (32 + j100)/53 = 0.6038 + j1.8868 Ω`.

5. Load current: `I = Vth/(Zth + ZL) = (122 + j34.717)/(4.6038 − j0.1132) = 26.2 + j8.1851 = 27.4∠17.354° A`.

6. Load power: `P = |I|^2 × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4 A).

**Engineering check:** Power-balance audit: source current `Is = (230 − VA)/(2 + j3)` with load voltage `VA = I×(4 − j2) = 121 − j19.644 V` gives `Is = 21.281 − j22.1 A`; generated `P = 230 × 21.281 = 4894.7 W` equals losses `|Is|^2×2 + 3012.1 = 1882.6 + 3012.1 = 4894.7 W`. ✓

**Common trap:** using Voc measured with the dependent source killed — it stays alive (none here, but habit matters). (See also the Common Errors Clinic, Section 4.9.)

## 4.7 Phasor-domain systematic analysis `[Advanced Extension]`

Mesh equations (Chapter 1) keep their shape with `Z` in place of `R` and phasors in place of DC values. Nodal equations keep their shape with `Y` in place of `G`. Thevenin equivalents carry over with complex `Z_th`. Superposition still needs independent sources alone, one frequency at a time. Warning: phasors of different frequencies never combine directly. Solve each frequency separately, then add time-domain results (Chapter 5, Section 5.5.1).



### 4.7.1 Two-mesh phasor analysis worked

Mesh impedances: `Z1 = 30 + j40 Ω` (mesh 1 only), `Z2 = j30 Ω` (shared), `Z3 = 40 - j30 Ω` (mesh 2 only). Source `100∠0° V` in mesh 1. Equations: `(Z1+Z2)I1 - Z2 I2 = 100`; `-Z2 I1 + (Z2+Z3) I2 = 0`, i.e. `(30+j70)I1 - j30 I2 = 100` and `-j30 I1 + 40 I2 = 0`.

Determinant: `Δ = (30+j70)(40) − (−j30)(−j30) = 1200 + j2800 + 900 = 2100 + j2800`. Cramer numerators: `Δ1 = 100×40 − (−j30)×0 = 4000`; `Δ2 = (30+j70)×0 − 100×(−j30) = j3000`. Hence: `I1 = 1.1429∠-53.1° A`, `I2 = 0.8571∠36.9° A`. Voltage across `Z1`: `I1·Z1 = 57.1∠0.0000° V`.
*Check:* `Z1` drop is in phase with source here, a coincidence of chosen numbers.
Method matters more than the coincidence: mesh rules from DC carry over verbatim with `Z`.

### 4.7.2 Pioneer spotlight: rotating fields

Nikola Tesla's 1888 polyphase patents turned rotating fields into industry. Ferraris independently described the rotating field in Europe the same era. Chapter 6 waves and Chapter 10 motors are their joint legacy. Write history humbly: simultaneous invention is normal when components ripen together. The engineering content (120-degree windings, balanced currents) is the engineering content that matters.

### 4.7.3 Average-reading instruments

PMMC deflection follows average current. On AC it reads zero. Moving-iron deflection follows mean-square, hence RMS. Rectifier meters rectify, then average, then scale by 1.1107 form factor. Square-wave input to a sine-calibrated rectifier meter reads 11.07 percent high. True-RMS digital meters sample and compute true RMS directly; average-responding digital meters rectify, average and scale by 1.1107 like rectifier meters, and read distorted waves wrongly. Instrument choice must match waveform knowledge. Laboratory Appendix B flags which bench meters are true-RMS. Heating and fuse behaviour always follow true RMS regardless of meter.




### 4.7.4 Concept check

**Q1.** Why is inductor current zero-average power? **Answer:** Voltage and current are 90° apart; cos90 = 0.
**Q2.** Lagging pf means which load? **Answer:** Inductive.
**Q3.** Admittance reciprocates impedance how? **Answer:** `Y = 1/Z` (siemens vs ohms).
**Q4.** Mesh analysis in AC differs from DC how? **Answer:** Only `R→Z`, values→phasors.

### 4.7.5 Waveform statistics

RMS value depends on waveform shape, not just peak.
**Worked Example 4.10 — three shapes, one peak each (compact drill).**

**Problem:** Sine, square and triangular waves all peak at 311 V. Find RMS of each.

```
three waves, same peak 311 V: sine / square / triangular
RMS differs by shape: compare against 311/√2 reference
```

Plan: shape factors — square = peak, triangle = peak/√3.


**Answer:** Sine `219.91 V`; square `311 V`; triangular `179.56 V`. Form factors 1.1107 / 1.00 / 1.1547 — same peak, different heating.

**Engineering check:** Meters and fuses see RMS, not peak.
### 4.7.6 Complex power packaged

Complex power `S = V·I*` (conjugate current) packages P and Q together. `S = P + jQ` with Q positive for inductive (lagging) loads by convention here. Magnitudes: `|S| = V_rms × I_rms`. Angles: angle of S equals voltage angle minus current angle. Conjugate mistakes flip Q sign and invert conclusions. Write the convention on the rough-work page before computing. Capacitor compensation (Chapter 5) subtracts vars algebraically in this language. Power factor correction sizing becomes one subtraction, as Worked Example 5.3 shows.


### 4.7.7 Frequency scaling of reactances

Reactances scale with frequency: `XL` proportional to f; `XC` inversely proportional. At 50 Hz a 0.1 H coil is `j31.416 Ω`. At 100 Hz it doubles. The same capacitor halves its reactance when frequency doubles. Aviation 400 Hz systems therefore use smaller magnetics. Railway 25 Hz and historic 16⅔ Hz tracts yield bulkier apparatus. Every reactance quoted without frequency is meaningless. State the frequency with every impedance, every time. Chapter 5 builds resonance on exactly this scaling.

### 4.7.8 RMS phasors versus amplitude phasors `[Advanced Extension]`

Two phasor conventions coexist: amplitude phasors use peak values (natural for differential equations and Laplace work), RMS phasors use effective values (natural for power engineering). Power formulas differ by the factor ½ between conventions: amplitude form `P = ½VmIm·cosφ`; RMS form `P = Vrms·Irms·cosφ`. Mixing conventions mid-calculation is a reliable error generator. This book defaults to RMS phasors throughout Chapters 4–8; amplitude (peak) phasors appear only where peak amplitude is explicitly declared (for example inside a written waveform equation `v(t) = Re{V e^(jωt)}` or a labelled amplitude addition), and the factor ½ in `P = ½VmIm·cosφ` must then be carried through every power step.

Declaring the convention on the rough page costs one line and prevents the confusion. Section 0.4.1 generates the locked RMS phasor directly from a time function (peak divided by √2). To draw the waveform itself, multiply the RMS phasor by √2 to restate it in amplitude form inside `v(t) = Re{√2·V·e^(jωt)}`. Angle information is convention-independent. Magnitudes scale; phases do not. Laboratory oscilloscopes display amplitude (peak-to-peak); power analysers report RMS. Translating between bench reading and calculation is a daily professional act.

### 4.7.9 Harmonics awareness

Real supplies distort under nonlinear loads such as rectifiers, variable-speed drives and LED drivers. The distorted waveform decomposes into the fundamental (50 Hz) plus harmonics at integer multiples. Third, fifth and seventh harmonics dominate typical industrial distortion. Phasor analysis applies independently at each harmonic frequency because reactances scale with frequency (Section 4.7.7). Currents at harmonics heat conductors and transformers without delivering useful fundamental power.

Neutral conductors in three-phase systems carry triplen harmonics in phase from all three phases, so neutral current can exceed phase current in bad installations. Transformer derating for harmonic-rich loads (K-factor ratings) exists precisely because eddy losses scale with harmonic frequency squared (Section 7.6.4). Meters: true-RMS instruments read distorted waveforms honestly; average-responding meters misread (Section 4.7.3). BEE scope is awareness: named harmonics, heating consequences, meter honesty. Fourier analysis is a later course owning the mathematics.

### 4.7.10 Power factor penalties in tariffs

Utilities bill industrial consumers partly on maximum demand (kVA) and partly on energy (kWh), with power-factor incentives or penalties around contractual thresholds. A lagging installation forces the utility to carry extra current for the same delivered watts, heating feeders and consuming transformer capacity. Correction capacitors (Worked Example 5.3, Chapter 5 method) repay themselves through both channels: demand charges fall with current, and feeder losses fall with current squared. Over-correction is penalised symmetrically at leading pf in many tariffs, and light-load leading vars raise bus voltage.

Automatic correction banks switch capacitor steps with load to track a target pf band. Detuning reactors in banks prevent harmonic resonance with supply inductance (Section 5.5.11). Domestic consumers historically ignore pf; only their energy (kWh) is billed, with modern smart meters adding demand and pf recording. Tariff arithmetic mirrors the same logic: compute current before and after correction, then losses. Worked Example 5.3 completed the current before/after step; the loss step then follows from the squared current ratio.

### 4.7.11 Locus and phasor-addition drills

Plotting impedance as frequency sweeps draws a locus: resistance horizontal, reactance vertical. Series RL loci climb as frequency rises; series RC loci rise toward the resistance axis (their negative reactance shrinks in magnitude). Resonance (Chapter 5) is the locus crossing the real axis. Phasor diagrams rotate along the locus.

Smith charts (later courses) fold this locus onto a circle for transmission lines. Bench LCR meters report the moving point numerically. Graphical locus reading prevents algebraic slips: if the computed angle sign contradicts the locus quadrant, stop and find the error. Locus sketching is rarely required, but the picture disciplines every phasor answer.

**Common trap:** applying sine form/peak factors to square/triangle waves. (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.11 — add two phasors honestly (compact drill).**

**Problem:** Add `10∠30°` and `5∠−60°`.

```
phasor addition on the complex plane: 10∠30° + 5∠−60°
convert to rectangular, add components, return to polar
```

Plan: rectangular addition only; polar shortcut does not exist.


**Answer:** `(8.6603 + j5) + (2.50 − j4.3301) = 11.2∠3.4349°`. Components add; angles never average.

**Engineering check:** Subtraction flips the second phasor 180° first.

**Common trap:** adding polar magnitudes and angles directly (8.66 + j5.00 components must add). (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.12 — capacitor alone on mains (compact drill).**

**Problem:** `C = 10 µF` across 230 V, 50 Hz (`XC = 318 Ω`). Find branch current and reactive power.

```
C = 10 µF directly across 230 V 50 Hz (XC = 318 Ω)
branch current leads by 90°; reactive power magnitude VI
```

Plan: I = V/XC; Q = −V·I (capacitive sign).


**Answer:** `I = 0.7226 A` leading 90°; `P = 0`, `Q = 166.19 var` capacitive. In series with 100 Ω the lead falls to 72.6°.

**Engineering check:** Point of `(100 − j318) Ω` against the pure-capacitor 90° reference.
### 4.7.12 Reactive power circulation

Reactive power sloshes between source and storage elements twice per cycle without net delivery. Lines and transformers carry that sloshing current and heat for it (I<sup>2</sup>R) without product. Local correction (Chapter 5) parks the slosh at the load, shortening its journey. Utility var support from synchronous condensers (Section 11.3.8) injects controllable slosh at bus level.

Voltage regulation couples to var flows because reactance drops dominate network voltage profiles. Amps are the currency; watts are the goods; vars are the transport cost. Compute all three quantities distinctly. Conflating VA with W is the classic error (Section 8.8 clinic echoes it).



## 4.8 Switching onto AC: the transient term, multi-frequency drive, and AC dependent sources

An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution.

In locked cosine-reference form (Section 0.4.1) the source voltage switched at its zero is `Vm·cos(ωt − 90°)`, the steady current is `i_ss(t) = Im·cos(ωt − 90° − φ)`, and the transient starts at `K = −i_ss(t_switch)`: zero when `t_switch` makes `i_ss` itself zero (`ωt_switch = 90° + φ`), largest when `|i_ss(t_switch)| = Im`. Switching at the voltage zero in Worked Example 4.13 is near worst case only because `φ = 72.3°` puts `cos(−90° − 72.3°)` near its extreme.

**Worked Example 4.13 — switched-AC RL transient.**

**Problem:** Series RL: `R = 10 Ω`, `L = 0.1 H`, switched onto `230 V rms, 50 Hz` at the voltage zero crossing, with zero initial current. Find the current expression and the transient magnitude.

```
series [R = 10 Ω]—[L = 0.1 H]; source 230 V rms 50 Hz closes at voltage
zero
cosine-locked: v = 230√2·cos(314.16t − 90°), i(0+) = 0
```

Plan: steady phasor response + decaying homogeneous term from i(0+)=0.


**Solution:**

1. Steady-state impedance: `Z = 10 + j31.4159 Ω`, `|Z| = 33 Ω`, angle `72.3°`. Steady current: `Iss = 230/33 = 6.9762 A rms` lagging by `72.3°`; peak value `9.8659 A`.

2. Time constant: `τ = L/R = 0.01 s` (decay rate `R/L = 100 s^-1`).

3. Complete response (cosine-reference, locked form): `i(t) = 9.8659·cos(314.1593t − 162°) + K·e^(−100t) A` (source `230√2·cos(314.1593t − 90°)` lagged by `φ = 72.3°`). Initial condition `i(0+) = 0`: `K = −9.8659·cos(−162°) = +9.4011 A`.

4. So `i(t) = 9.8659·cos(314.1593t − 162°) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.
5. Peak asymmetric current (the quantity protection must survive): the first steady-state crest occurs at `ωt = 162°`, `t = 9.02 ms`, where the transient still contributes `9.4011·e^(−0.902) = 3.81 A` in the same direction, giving `9.8659 + 3.81 = 13.68 A`. The true crest shifts slightly earlier, to 13.76 A at `t = 8.61 ms` — 1.39 times the steady-state peak and 1.97 times the steady-state rms current. Breaker making-current ratings (peak, Section 12.4) are set against this asymmetric figure, never against the 9.8659 A steady peak.

**Engineering check:** At `t = 0`: `9.8659·cos(−162°) = −9.4011 A` cancels the transient term exactly. ✓

**Common trap:** peak asymmetric current occurs before the steady-state crest (transient already decaying). (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.14 — two frequencies, solved one frequency at a time.**

**Problem:** A series RL loop (`R = 10 Ω`, `L = 50 mH`) is driven by `100cos(314.16t) + 30cos(942.48t)` V (50 Hz and 150 Hz components, cosine-reference). Find the current waveform.

```
series [R = 10 Ω]—[L = 50 mH] driven by two cosine components:
100·cos(314.16t) V (50 Hz) + 30·cos(942.48t) V (150 Hz)
solve per frequency with locked RMS phasors, add waveforms
```

Plan: one impedance per frequency; never one phasor for two frequencies.


**Solution:**

1. Phasors never mix frequencies (Section 5.5.1): solve each component with its own impedance. Locked RMS convention (Section 0.4.1): the 100 V and 30 V amplitudes give rms phasors `70.71∠0° V` and `21.21∠0° V`.
2. 50 Hz: `Z50 = 10 + j15.71 Ω`, `I50 = 70.71∠0°/Z50 = 3.7974∠−57.52° A` (rms).
3. 150 Hz: `Z150 = 10 + j47.12 Ω`, `I150 = 21.21∠0°/Z150 = 0.4404∠−78.02° A` (rms).
4. Sum in the time domain only (peak = √2 × rms magnitude per component): `i(t) = 5.3703cos(314.16t − 57.52°) + 0.6228cos(942.48t − 78.02°) A`.

**Engineering check:** At 150 Hz the inductor reactance triples, so the 30 V component drives barely an eighth of the 50 Hz current (0.6228 A against 5.3703 A) — frequency-by-frequency solution makes that reading unavoidable. ✓

**Common trap:** adding phasors of different frequencies — solve per frequency, add waveforms. (See also the Common Errors Clinic, Section 4.9.)

**Worked Example 4.15 — AC Thevenin with a dependent source.**

**Problem:** Node A receives `100∠0° V` through `(10 + j10) Ω`. From A to ground hang a 20 Ω load and a dependent current source drawing `0.1·VA` (VA in volts) from A to ground. Find `Vth`, `Zth` at the load terminals and the load current.

```
100∠0° V feeds A via (10 + j10) Ω; A to ground: [20 Ω load] ∥ dependent
source 0.1·VA drawing down
test-source Zth with independent source killed, dependent alive
```

Plan: Voc by nodal; Zth by test source; cross-check by direct nodal.


**Solution:**

1. Open-circuit (load removed): KCL at A, `VAoc/(10+j10) + 0.1·VAoc = 100/(10+j10)`, so `Vth = VAoc = 40 − j20 = 44.72∠−26.57° V`.
2. `Zth` by test source (independent source killed, dependent alive): `Yth = 1/(10+j10) + 0.1 = 0.15 − j0.05 S`, `Zth = 1/Yth = 6 + j2 Ω`.
3. Load current: `I = Vth/(Zth + 20) = (40 − j20)/(26 + j2) = 1.4706 − j0.8824 = 1.7150∠−30.96° A`.

**Engineering check:** Direct nodal with the load connected: `VA = (5 − j5)/(0.20 − j0.05) = 29.41 − j17.65 V`, and `VA/20 = 1.4706 − j0.8824 A` — identical. The dependent source lowered `Zth` from `10 + j10 Ω` (source branch alone) to `6 + j2 Ω`: test-source measurement prices it exactly. ✓

**Common trap:** test-source numerator/denominator scaling (use 100 V test consistently) and dependent source alive. (See also the Common Errors Clinic, Section 4.9.)

## 4.9 Common errors clinic

- **Adding voltage magnitudes in series AC.** Add phasors; then magnitude.
- **Mixing peak and rms.** Convert once at the boundary; stay rms inside.
- **Sign of reactance.** `+j` inductive, `-j` capacitive. Draw before computing.
- **Degrees/radians in `ωt`.** `ω` is rad/s. Calculator mode must match.
- **Combining different frequencies.** Chapter 5, Section 5.5. Never.


## 4.10 Chapter summary

- `V_rms = V_m/√2`, `V_avg = 2V_m/π`, form factor 1.1107, peak factor 1.4142 (sine).
- `Z_R = R`, `Z_L = jωL`, `Z_C = -j/(ωC)`.
- Series: impedances add. Parallel: admittances add. Currents/voltages add as phasors.
- Power factor `cos φ = R/|Z|` for series RL/RC. Lagging inductive, leading capacitive.

## 4.11 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P4.1** Find the rms value of a sine wave with 170 V peak. `[A]`
- **P4.2** Find inductive reactance of 50 mH at 50 Hz. `[A]`
- **P4.3** Find capacitive reactance of 20 µF at 50 Hz. `[A]`
- **P4.4** A 120 V rms supply feeds a pure 20 Ω resistor. Find current magnitude and phase relative to voltage. `[A]`
- **P4.5** Limiting case ω → 0: a series RL impedance tends to what? A series RC impedance? `[A]`
- **P4.6** For a pure capacitor, current leads voltage. By how many degrees, and what is the sign of the reactive power absorbed? `[A]`

**Section B — standard.**
### Tier B — Standard university mastery `[B]`

- **P4.7** Series circuit: `R = 24 Ω`, `X_L = 32 Ω`, 100 V rms. Find `|Z|`, current and power factor. `[B]`
- **P4.8** Series circuit: `R = 8 Ω`, `X_L = 6 Ω`, `X_C = 14 Ω`, source `50∠0° V`. Find `Z` and `I` in polar form. `[B]`
- **P4.9** Find current when 230 V rms, 50 Hz feeds a pure 0.2 H inductor. `[B]`
- **P4.10** Find current when 230 V rms, 50 Hz feeds a pure 50 µF capacitor. `[B]`
- **P4.11** For a 200 V peak sine wave, find rms and half-cycle average values. `[B]`
- **P4.12** Series RL has `R = 15 Ω`, `X_L = 20 Ω`. Source is `100∠0° V` rms. Find current phasor in polar form. `[B]`
- **P4.13** Series RLC at 50 Hz: `R = 30 Ω`, `L = 0.1 H`, `C = 25.3 µF`, supply 230∠0° V. Find the current magnitude and angle. `[B]`
- **P4.14** Parallel branches across 100∠0° V: branch 1 is (3 + j4) Ω, branch 2 is (6 − j8) Ω. Find the total line current. `[B]`
- **P4.15** AC Thevenin: 120∠0° V source via 6 Ω to node A; (3 + j4) Ω from A to neutral. Find Vth and Zth at A, then the current in a (4 − j3) Ω load. `[B]`

**Section C — extension.**
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P4.16** Find the resonant frequency of `L = 0.1 H` with `C = 10 µF`. (Method in Chapter 5.) `[C]`
- **P4.17** AC nodal: a 100∠0° V source feeds node A through (10 + j10) Ω. Node A connects to ground through 20 Ω and through j20 Ω in parallel. Find VA. `[C]`
- **P4.18** Derive the series RLC impedance angle formula θ = tan<sup>-1</sup>[(ωL − 1/(ωC))/R] and state its value at resonance. `[C]`
- **P4.19** Design: choose C so a series loop with `R = 25 Ω`, `L = 0.15 H` is at unity power factor at 50 Hz. `[C]`

- **P4.20** Source (rms components) 100 V at 50 Hz plus 40 V at 100 Hz drives series `R = 8 Ω`, `L = 0.1 H`. Find average power at each frequency and the total. `[C]`
- **P4.21** Series `R = 20 Ω`, `L = 0.2 H` is switched at `t = 0` onto `v(t) = 230√2·cos(314.16t − 90°)` V (cosine-reference RMS phasor `230∠−90°` V, zero voltage at switching). Zero initial current. Find the peak asymmetric current and its instant. `[C]`
Answers to all problems are in Appendix C.
