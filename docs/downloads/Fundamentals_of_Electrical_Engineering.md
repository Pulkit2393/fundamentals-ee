# Fundamentals of Electrical Engineering

## First-Principles Theory, Electromechanical Systems & Interactive Circuit Labs

Interactive QR Edition • First Edition

**Pulkit Tiwari**

Copyright © 2027 Pulkit Tiwari. All rights reserved.

Licence — book content. The textbook text, figures and QR-linked learning materials in this book are published under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International licence (CC BY-NC-ND 4.0). You may share (copy and redistribute) the material in any medium or format under the same licence, with attribution to Pulkit Tiwari, a link to the licence, and an indication if changes were made. You may not use the material for commercial purposes or circulate modified versions.

Licence — code. The interactive HTML5 simulators, quizzes and verification/build scripts accompanying this book are published under the MIT licence.

ISBN: 978-93-XXXXX-XX-X [Pending Registration]. Govt. of India ISBN and DPIIT copyright registration are to be assigned/filed by the publisher; the identifier above is a placeholder and must not be used for ordering.

Companion Portal: https://pulkit2393.github.io/fundamentals-ee

![Master Portal QR code](../06_BOOK_ASSETS/qrcodes/master_portal.png)

Scan the Master Portal QR code (or open the portal URL) to reach the simulators, chapter quizzes and audio revision scripts linked throughout the book. Every chapter QR shortcode also works as https://pulkit2393.github.io/fundamentals-ee/?qr=<SHORTCODE>.

## Table of Contents

- [Notation, Units & Sign Conventions](#notation-units--sign-conventions)
- [Chapter 0 — Mathematical and Physical Toolkit for Electrical Engineers](#chapter-0--mathematical-and-physical-toolkit-for-electrical-engineers)
- [Chapter 1 — Fundamental Laws and DC Circuits](#chapter-1--fundamental-laws-and-dc-circuits)
- [Chapter 2 — DC Network Theorems and Systematic Analysis](#chapter-2--dc-network-theorems-and-systematic-analysis)
- [Chapter 3 — Energy Storage and Transient Response](#chapter-3--energy-storage-and-transient-response)
- [Chapter 4 — Sinusoidal Steady State and Phasor Analysis](#chapter-4--sinusoidal-steady-state-and-phasor-analysis)
- [Chapter 5 — AC Power, Resonance and Frequency Response](#chapter-5--ac-power-resonance-and-frequency-response)
- [Chapter 6 — Polyphase and Three-Phase Circuits](#chapter-6--polyphase-and-three-phase-circuits)
- [Chapter 7 — Magnetic Circuits and Coupled Inductance](#chapter-7--magnetic-circuits-and-coupled-inductance)
- [Chapter 8 — Single-Phase and Three-Phase Transformers](#chapter-8--single-phase-and-three-phase-transformers)
- [Chapter 9 — Electromechanical Energy Conversion and DC Machines](#chapter-9--electromechanical-energy-conversion-and-dc-machines)
- [Chapter 10 — Three-Phase and Single-Phase Induction Motors](#chapter-10--three-phase-and-single-phase-induction-motors)
- [Chapter 11 — Synchronous Machines and Special Motors](#chapter-11--synchronous-machines-and-special-motors)
- [Chapter 12 — Electrical Measurements, Installations and Safety](#chapter-12--electrical-measurements-installations-and-safety)
- [Appendix A — Combined BEEE Bridge: Semiconductors, Analog and Digital Electronics](#appendix-a--combined-beee-bridge-semiconductors-analog-and-digital-electronics)
- [Appendix B — Complete Laboratory Manual and Bench Procedures](#appendix-b--complete-laboratory-manual-and-bench-procedures)
- [Appendix C — Formula Handbook and Solved Answer Key](#appendix-c--formula-handbook-and-solved-answer-key)

## Notation, Units & Sign Conventions

Every chapter uses the four conventions below without exception. Angles are in degrees unless radians are stated. RMS unless stated. If a formula in the book looks sign-flipped against another text, check this page first: the convention, not the physics, differs.

### Four governing conventions

| Convention | Rule used in this book | First used |
|---|---|---|
| Passive sign convention | Current enters the positive (+) terminal of a passive load. p = v·i > 0 absorbed; p < 0 delivered (generated). | Chapter 1 |
| Phasor reference | RMS phasors V, I in AC power, polyphase, transformer and machine chapters: P = Vrms·Irms·cosφ. Peak phasors Vm∠θ declared when plotting v(t) = Vm·sin(ωt + θ). | Chapter 4 |
| Complex power sign | S = V·I* = P + jQ. +Q (var) inductive, lagging; −Q capacitive, leading. | Chapter 5 |
| Phase sequence | Positive R–Y–B (A–B–C), 120° electrical displacement, counterclockwise rotation at ω = 2πf. | Chapter 6 |

### Core symbols and SI units

| Symbol | Meaning | SI unit |
|---|---|---|
| v, i | Voltage, current | V, A |
| R, G | Resistance, conductance | Ω, S |
| L, C | Inductance, capacitance | H, F |
| Z, Y | Impedance, admittance | Ω, S |
| XL, XC | Inductive, capacitive reactance | Ω |
| P, Q, S | Active, reactive, apparent power | W, var, VA |
| Φ, B, H | Flux, flux density, field strength | Wb, T, A/m |
| ℛ | Reluctance | A-t/Wb |
| Eb | Back EMF (DC machine) | V |
| s | Induction-motor slip | — (per unit) |
| ns | Synchronous speed | rpm |
| δ | Load (torque) angle, synchronous machine | degrees |

Subscripts follow the text: rms, m (peak), ph (phase), L (line), th (Thevenin), eq (equivalent). Reactance and reluctance are spelled out at first use in every chapter, so this sheet is a check, not a prerequisite.

# Chapter 0 — Mathematical and Physical Toolkit for Electrical Engineers

Prerequisite toolkit, taught in full so that no earlier mathematics is assumed.

### Why This Matters

Every result in this book is a number with a unit, an angle, or a decaying exponential, so the toolkit comes first. On the bench, a misplaced decimal or a degree-radian slip can destroy a component before theory is tested. Complex algebra turns sine-wave calculus into rotation arithmetic, phasors compress steady-state AC behaviour into one complex division, and standard templates solve RC and RL switching directly. Dimensional and order-of-magnitude checks then run through every chapter as cheap insurance: unbalanced units or absurd sizes mean the answer is wrong whatever the algebra says.

## 0.0 How to use this chapter

Electrical engineering uses a small set of mathematical ideas again and again. This chapter is a **self-contained survival kit and reference bench** for those ideas: it reviews each tool just before Chapters 1–12 first need it, so no later chapter has to stop and teach mathematics from zero.

It does not pretend calculus can be learned in two pages — partial derivatives, line integrals, eigenvalues, expectation notation such as `⟨x^2⟩`, and traveling waves are introduced honestly where they first appear (Sections 0.7.2 and 0.7.3, Chapter 8) and used with their meanings stated. Treat this chapter as the bench you return to: every symbol is defined where it first appears, and every later use can be traced back to a definition here. Read the sections in order the first time. Later, return only to the section you need.

Each section follows the same pattern. First comes a plain idea in everyday words. Then comes the symbol and the equation. Then comes a worked example with numbers checked by computer algebra. Finally comes a short check you can do yourself.

Symbols used in this chapter are defined where they first appear. Units are stated with every numerical result. Angles are in degrees unless the word radian is stated.

## 0.1 SI units, prefixes and symbols

### 0.1.1 The seven base units you will meet

Physics measurements are built from base units. Only a few base units appear in this book.

| Quantity | Symbol | SI unit | Unit symbol |
|---|---|---|---|
| length | `l` | metre | m |
| mass | `m` | kilogram | kg |
| time | `t` | second | s |
| electric current | `i` | ampere | A |
| temperature | `T` | kelvin | K |
| amount of substance | `n` | mole | mol |
| luminous intensity | `I_v` | candela | cd |

Every other electrical unit is made from these. Voltage is energy per unit charge. Its unit is the volt, symbol V. Resistance is voltage per unit current. Its unit is the ohm, symbol Ω. Power is energy per unit time. Its unit is the watt, symbol W.

### 0.1.2 Prefixes for very large and very small values

Electrical values span an enormous range. A laboratory current may be milliamperes. A transmission voltage may be hundreds of kilovolts. Prefixes keep the numbers readable.

| Prefix | Symbol | Means | Example |
|---|---|---|---|
| mega | M | 10⁶ | 2 MW = 2 × 10⁶ W |
| kilo | k | 10³ | 47 kΩ = 47 × 10³ Ω |
| milli | m | 10⁻³ | 250 mA = 0.250 A |
| micro | µ | 10⁻⁶ | 10 µF = 10 × 10⁻⁶ F |
| nano | n | 10⁻⁹ | 47 nF = 47 × 10⁻⁹ F |
| pico | p | 10⁻¹² | 100 pF = 100 × 10⁻¹² F |

A common slip is to confuse `M` with `m`. Capital `M` means mega, a million. Lower-case `m` means milli, a thousandth. Write `MW` for megawatt and `mW` for milliwatt. They differ by a factor of one billion.

**Worked Example 0.1 — prefix conversion.**

**Problem:** A capacitor is marked 4700 pF. Find its value in microfarads.

```
capacitor marking 4700 pF -> microfarads
ladder: pF ->(÷1000) nF ->(÷1000) µF
```

Plan: climb the prefix ladder pF→nF→µF, dividing by 1000 each step.


**Solution:**

1. 4700 pF = 4700 × 10⁻¹² F = 4.7 × 10⁻⁹ F.

2. In microfarads this is 0.0047 µF.

**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF, and 0.0047 µF agrees with that expectation. ✓

![Figure 0.1: Complex plane and phasor representation](../06_BOOK_ASSETS/figures/fig01_complex_plane.png)


### 0.1.3 RMS voltage of the supply mains

Household supply is quoted as an rms value.
**Definition (physical):** `V_rms = √[(1/T)·∫₀^T v^2(t) dt]` — the *square root of the mean square*. In words: the DC voltage that produces exactly the same average heating in a resistor. That is why rms is the voltage printed on every socket and rating plate: power calculations can treat AC like DC.
**Derivation for a sinusoid (4 lines).** Let `v(t) = V_m·cos(θ)`, `θ = ωt`, period `T` ↔ `2π`:

```
V_rms² = (1/2π)·∫₀^{2π} V_m²·cos²θ dθ
       = (V_m²/2π)·∫₀^{2π} (1 + cos2θ)/2 dθ   (cos²θ = (1+cos2θ)/2)
       = (V_m²/4π)·[θ + (sin2θ)/2]₀^{2π} = (V_m²/4π)·(2π) = V_m²/2
```

The cosine term integrates to zero over a full period. Hence `V_rms = V_m/√2` — derived, not memorised. Chapter 4 builds phasors on exactly this number.

**Common trap:** dividing by 1000 the wrong number of times between pF, nF and µF. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.2 — peak from rms.**

**Problem:** Indian household supply is 230 V rms. Find the peak voltage.

```
sine wave peak ±Vm, Indian mains 230 V rms
v(t) = Vm·cos(ωt), Vm = √2 × Vrms
```

Plan: peak is √2 times the rms quote for a sinusoid.


**Solution:**

1. Its peak voltage is 230 × √2 = 325.27 V.

2. The voltage actually reaches ±325.27 V twice in every cycle.

**Engineering check:** Insulation and capacitor ratings must exceed the peak, not the rms figure. ✓

**Common trap:** quoting Vm when the supply rating is rms (or the reverse). (See also the Common Errors Clinic, Section 0.11.)

![Figure 0.2: Sinusoid and rotating phasor](../06_BOOK_ASSETS/figures/fig02_sinusoid_phasor.png)


## 0.2 Dimensions: a free error detector

Every physical quantity has dimensions. Length is `L`, time is `T`, and current is `I` in dimension notation. Voltage has dimensions of energy divided by charge. Energy is power times time. Charge is current times time. So voltage dimensions reduce to power divided by current.

With mass `M`, length `L`, time `T` and current `I` as the fundamentals, the seven working signatures are: energy `[M L^2 T^-2]`; charge `[I T]`; voltage `V` = energy/charge = `[M L^2 T^-3 I^-1]`; resistance `Ω` = V/I = `[M L^2 T^-3 I^-2]`; power `W` = energy/time = `[M L^2 T^-3]`; inductance `H` (from `v = L di/dt`) = `[M L^2 T^-2 I^-2]`; capacitance `F` = charge/voltage = `[M^-1 L^-2 T^4 I^2]`. Every formula in this book can be audited against these signatures.

A correct equation has identical dimensions on both sides. This gives a powerful checking habit. After deriving any formula, compare the dimensions of both sides. If they differ, the formula is wrong. No calculation can rescue a dimensionally wrong formula.

**Worked Example 0.3 — dimension check of `P = VI`.**

**Problem:** Power dimensions: watts = joules per second. Find the dimensions of power and check that `V I` has the same dimensions.

```
power P = V·I: dimensions [V]=kg·m²/(A·s³), [I]=A
product: kg·m²/s³ = joule/second = watt ✓
```

Plan: multiply standard dimension sets and compare with watt.


**Solution:**

1. Voltage times current: (joules per coulomb) × (coulombs per second) = joules per second.

2. Both sides are joules per second.

**Engineering check:** The formula passes the dimension check. ✓

**Common trap:** dropping the second (watt's) dimension check — units here are a proof, not decoration. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.4 — stored energy dimensions.**

**Problem:** An inductor stores energy `w_L = (1/2) L i^2` (take `L = 0.5 H`, `i = 2 A` for the numeric check) and a capacitor stores `w_C = (1/2) C v^2` (take `C = 100 µF`, `v = 100 V`). Find the dimensions of the stored-energy expressions and their values at these points.

```
w_L = ½Li² and w_C = ½Cv² as dimension expressions
[L]=kg·m²/(A²·s²), [C]=A²·s⁴/(kg·m²) -> both give kg·m²/s² = joule
```

Plan: check each formula's dimensions separately, then numerically.


**Solution:**

1. Inductance has unit henry = volt-second per ampere.

2. So `L i^2` has units (V·s/A) × A² = V·A·s = W·s = J.

3. Energy units match on both sides.

4. For `L = 0.5 H` and `i = 2 A`, energy is `(1/2)(0.5)(2^2) = 1.0 J`.

5. A capacitor stores `w_C = (1/2) C v^2`; capacitance has units farad = coulomb per volt, so `C v^2` has units (C/V) × V² = C·V = J, matching the inductor chain.

```
For C = 100 µF and v = 100 V, energy is (1/2)(100 × 10^-6)(100^2) = 0.5
J
```

**Engineering check:** Limiting cases: at i = 0 the inductor energy vanishes, and at v = 0 the capacitor energy vanishes; the unit chain henry·A² = (V·s/A)·A² = J confirms no hidden dimensionless factor ✓.

**Common trap:** forgetting the ½ in ½Li² and ½Cv² when checking the numeric energy. (See also the Common Errors Clinic, Section 0.11.)

## 0.3 Complex numbers: two numbers in one symbol

### 0.3.1 Why complex numbers appear in circuits

Alternating quantities have a size and a phase. A single ordinary number cannot carry both facts. A complex number carries both facts at once. That is its only job in this book.

A complex number is written `a + jb`. Here `a` is the real part and `b` is the imaginary part. The symbol `j` means √−1. Engineers write `j` because `i` is already used for current. No physical wire carries an "imaginary" current. The `j` part simply records a 90-degree phase shift.

### 0.3.2 Rectangular form and polar form

Rectangular form lists the two parts directly: `a + jb`. Polar form lists a magnitude and an angle: `M∠θ`. The magnitude is `M = √(a^2 + b^2)`. The angle is `θ = tan^-1(b/a)`, with care about the quadrant. Conversion back to rectangular form uses:

```
a = M cos θ
b = M sin θ
```


**Four-Quadrant Angle Rule (the calculator trap).** `θ = tan^-1(b/a)` is blind: a calculator returns only angles in `(-90°, +90°)`, but `b/a` is identical in Quadrants I and III (both components same sign) and in II and IV. Whenever `a < 0` (Quadrants II and III, left half-plane), `tan^-1(b/a)` lies by exactly `180°` — add or subtract `180°` to land in the correct half-plane (sign chosen so the result sits in `(-180°, 180°]`).

```
          b (imag)
          ^   QII (-,+)      QI (+,+)
          |      -3+j4 = 5∠126.9°
   -------•------------------> a (real)
          |      -3-j4 = 5∠-126.9°
          v   QIII (-,-)     QIV (+,-)
   tan⁻¹(4/-3) = -53.1° (wrong half)  ->  +180°  ->  126.9° ✓
   tan⁻¹(-4/-3) = +53.1° (wrong half) ->  -180°  -> -126.9° ✓
```

Worked conversions: `-3 + j4`: magnitude `√(9+16) = 5`; `tan^-1(4/-3) = -53.1°` points into Quadrant IV but `a = -3 < 0`, so add `180°`: `5∠126.9°` (check: `5cos126.9° = -3.0`, `5sin126.9° = +4.0` ✓). `-3 - j4`: magnitude 5; `tan^-1(-4/-3) = +53.1°` points into Quadrant I but `a < 0`, so subtract `180°`: `5∠-126.9°` ✓. Every phasor angle in Chapters 4–12 follows this rule; skipping it flips a phasor by half a turn and silently reverses a current.

Euler's relation links the two forms in one line:

```
M∠θ  =  M (cos θ + j sin θ)  =  M e^(jθ)
```

**Worked Example 0.5 — polar to rectangular and back.**

**Problem:** Convert `100∠30°` to rectangular form.

```
Argand sketch: 100∠30° in Quadrant I (a>0, b>0)
rectangular: a = 100cos30°, b = 100sin30°
```

Plan: project the polar phasor onto real/imaginary axes.


**Solution:**

1. `a = 100 cos 30° = 86.60 and b = 100 sin 30° = 50.00`.

2. `So 100∠30° = 86.60 + j50.00`.

3. Check by magnitude: √(86.60² + 50.00²) = 100.

4. Check by angle: tan⁻¹(50.00/86.60) = 30°.

**Engineering check:** Both checks pass. ✓

### 0.3.3 Arithmetic rules

Addition and subtraction are easiest in rectangular form. Add the real parts together. Add the imaginary parts together. Multiplication and division are easiest in polar form. Magnitudes multiply or divide. Angles add or subtract.

**Common trap:** reading the angle from tan⁻¹(b/a) without the four-quadrant check. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.6 — addition in rectangular form.**

**Problem:** Add `3∠50°` and `4∠-30°`.

```
two phasors added tip-to-tail: 3∠50° + 4∠−30°
convert both to rectangular, add components
```

Plan: phasors add in rectangular form only.


**Solution:**

1. Rectangular parts: `3∠50° = 1.9284 + j2.2981` and `4∠-30° = 3.4641 - j2`.

```
Sum: (1.9284 + 3.4641) + j(2.2981 - 2) = 5.3925 + j0.2981
```

2. Back to polar form: magnitude 5.4007, angle 3.16°.

3. So the sum is `5.4007∠3.16°`.

**Engineering check:** both inputs point mostly to the right, so the sum must point mostly to the right with a small positive angle — and the sum does point mostly right. ✓

**Common trap:** adding polar angles of phasors that must first be added rectangularly. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.7 — multiplication in polar form.**

**Problem:** Multiply `(2 + 3j)` by `(1 - j)`.

```
(2+3j) × (1−j): expand as complex arithmetic
or convert both to polar, multiply magnitudes, add angles
```

Plan: polar multiplication is magnitude×magnitude, angle+angle.


**Solution:**

1. Magnitudes: |2 + 3j| = √13 = 3.6055 at angle 56.31°.

2. |1 - j| = √2 = 1.4142 at angle -45°.

3. Product magnitude: 3.6055 × 1.4142 = 5.099.

4. Product angle: 56.31° - 45° = 11.31°.

5. So the product is `5.099∠11.31° = 5 + j1`.

6. Direct expansion confirms it: `(2 + 3j)(1 - j) = 2 - 2j + 3j - 3j^2 = 5 + j`,

**Engineering check:** because `j^2 = -1`. ✓

### 0.3.4 The conjugate

The conjugate of `a + jb` is `a - jb`. Its angle has the opposite sign. Its magnitude is unchanged. Conjugates appear when power is computed from phasors in Chapter 5. Division by a complex number uses its conjugate:

```
1/(a + jb) = (a - jb) / (a² + b²)
```

**Common trap:** multiplying rectangular components term-by-term instead of converting to polar. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.8 — reciprocal.**

**Problem:** Find `1/(3 + j4)`.

```
reciprocal of (3+j4): multiply top and bottom by conjugate (3−j4)
denominator becomes 3²+4² = 25 (real)
```

Plan: rationalise with the conjugate to get a real denominator.


**Solution:**

1. Denominator magnitude squared: 3² + 4² = 25.

```
1/(3 + j4) = (3 - j4)/25 = 0.12 - j0.16
```

2. In polar form this is `0.2∠-53.13°`.

**Engineering check:** multiply back: `(3 + j4)(0.12 - j0.16) = 0.36 + 0.64 + j(-0.48 + 0.48) = 1`. ✓

**Common trap:** forgetting the conjugate: 1/(3+j4) needs (3−j4)/25, not division by components. (See also the Common Errors Clinic, Section 0.11.)

## 0.4 Phasors: freezing a rotating arrow

### 0.4.1 From sine wave to phasor

A sinusoid has the form `v(t) = V_m cos(ωt + θ)`. Here `V_m` is the peak value, `ω` the angular frequency in radians per second, `θ` the phase angle at time zero. This book locks one phasor convention from here on: cosine reference with RMS values, `v(t) = Re{√2·V·e^(jωt)}` where the RMS phasor is `V = (V_m/√2)∠θ`.

Sine-written waves convert by `sin(ωt+θ) = cos(ωt+θ−90°)`, so a sine-form wave `V_m sin(ωt+θ)` has RMS phasor `(V_m/√2)∠(θ−90°)`. All sinusoids in one circuit share the same `ω`. So their phasors can be added and divided like complex numbers. Differentiation becomes multiplication by `jω`. Integration becomes division by `jω`. Chapter 4 uses these two facts on every page.

Worked conversion: `v(t) = 50 sin(ωt + 30°)` equals `50 cos(ωt − 60°)` (since `sin(x) = cos(x − 90°)`), so its locked RMS phasor is `(50/√2)∠−60° = 35.3553∠−60°`. State the reference once, then never change it mid-problem.

**Worked Example 0.9 — sine phasor to cosine phasor.**

**Problem:** Wave: `v(t) = 50 sin(ωt + 30°)`. Find the cosine-reference form of the wave.

```
v(t) = 50 sin(ωt + 30°) -> cosine reference: sin(x) = cos(x − 90°)
locked form: 50·cos(ωt − 60°), RMS phasor 35.4∠−60° V
```

Plan: shift sine to cosine by −90°, then read off the phasor.


**Solution:**

1. Sine-reference phasor: `50∠30°`.

2. Cosine form: `v(t) = 50 cos(ωt - 60°)`.

3. Cosine-reference RMS phasor (locked convention): `(50/√2)∠-60° = 35.3553∠-60°`.

4. The 50 is a peak amplitude; the locked RMS phasor divides by √2 (Section 0.4.1), giving the rms value `50/√2 = 35.3553 V` used in step 3.

5. Instantaneous value at `t = 0`: the cosine form gives `50 cos(−60°) = 25 V`.

6. Both forms agree, as they must.

**Engineering check:** at `t = 0` the wave value is `50 sin 30° = 25 V`. ✓

### 0.4.2 Impedance in one paragraph

Impedance `Z` is phasor voltage divided by phasor current. A resistor has impedance `R`, a pure real number. An inductor has impedance `jωL`, purely imaginary and positive. A capacitor has impedance `1/(jωC) = -j/(ωC)`, purely imaginary and negative. Chapter 4 derives each of these results. Here they are stated only so the symbols are not strangers later.

**Common trap:** shifting sin to cos the wrong way (+90° instead of −90°), flipping the phasor quadrant. (See also the Common Errors Clinic, Section 0.11.)

## 0.5 Determinants and Cramer's rule

### 0.5.1 Solving two equations at once

Many circuit steps produce two unknown quantities at once. The unknowns might be two mesh currents. Or a voltage together with a current. Cramer's rule solves such pairs by determinants. Residual checking by substitution then confirms the answer.

For equations `a1 x + b1 y = c1` and `a2 x + b2 y = c2`, define `D = a1 b2 - a2 b1`. If `D` is not zero, the solution is:

```
x = (c1 b2 - c2 b1) / D
y = (a1 c2 - a2 c1) / D
```

If `D = 0`, the equations are either dependent or contradictory. Dependent equations describe the same line. Contradictory equations describe parallel lines that never meet. In circuits, `D = 0` usually signals a degenerate circuit model worth re-examining, not a number to force through the formula.

**Worked Example 0.10 — Cramer's rule for two unknowns.**

**Problem:** Solve `3x + 2y = 12` and `x + 4y = 12`.

```
two lines: 3x + 2y = 12 and x + 4y = 12
Cramer: x = Dx/D, y = Dy/D with D = 3·4 − 2·1
```

Plan: 2×2 determinants, then divide.


**Solution:**

1. `D = 3(4) - 1(2) = 10`.

2. `x = (12×4 - 12×2)/10 = 24/10 = 2.4`.

3. `y = (3×12 - 1×12)/10 = 24/10 = 2.4`.

**Engineering check:** *Check by substitution:* `3(2.4) + 2(2.4) = 12` ✓ and `2.4 + 4(2.4) = 12` ✓

### 0.5.2 Three unknowns

With three or more unknowns, determinants stop paying: four 3×3 determinants mean dozens of multiplications, and rounding hides inside each. Gaussian elimination is the book's method beyond 2×2. Stack the equations, then eliminate one unknown at a time: subtract a multiple of the first equation from each later equation to push zeros under the diagonal, then a multiple of the second from the third. The result is triangular; back-substitution then reads the unknowns off from last to first.

The operations are reversible, so the solution set never changes, and the row count tells you at a glance whether the system is singular, dependent, or inconsistent. Chapter 2 (Section 2.1.3) writes stacked nodal systems exactly this way, as `Gv = i`, and Modified Nodal Analysis generalises the stacking to whole networks. Set up the array correctly, eliminate systematically, and still check by substitution in the original equations.

**Common trap:** swapping Dx and Dy numerators — x uses the y-column replaced, y the x-column. (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.11 — three unknowns by Gaussian elimination.** Solve

```
 2x +  y -  z =  4
  x + 3y + 2z = 12
 3x -  y +  z =  5
```

**Plan:** Eliminate `x` from equations 2 and 3, then `y` from equation 3; back-substitute. No determinants.

**Solution:**

1. Eliminate `x`: Eq2 − (1/2)·Eq1: `(3 − 1/2)y + (2 + 1/2)z = 12 − 2` → `2.5y + 2.5z = 10`. Eq3 − (3/2)·Eq1: `(-1 − 3/2)y + (1 + 3/2)z = 5 − 6` → `-2.5y + 2.5z = -1`.
2. Eliminate `y`: add the two reduced equations: `5z = 9` → `z = 1.8`.
3. Back-substitute: `2.5y = 10 − 2.5(1.8) = 5.5` → `y = 2.2`. Then Eq1: `2x = 4 − y + z = 4 − 2.2 + 1.8 = 3.6` → `x = 1.8`.

**Engineering check (substitution into the originals):** Eq1: `2(1.8) + 2.2 − 1.8 = 4.0` ✓. Eq2: `1.8 + 3(2.2) + 2(1.8) = 1.8 + 6.6 + 3.6 = 12.0` ✓. Eq3: `3(1.8) − 2.2 + 1.8 = 5.4 − 2.2 + 1.8 = 5.0` ✓.

**Common trap:** row operations must be applied to *both sides* of an equation (right-hand constant included), and swapping or scaling rows is allowed but changing a single entry in isolation destroys the system. Cramer's rule would need four 3×3 determinants here — elimination needs one triangular pass.

## 0.6 Differentiation: measuring the rate of change

### 0.6.1 The derivative as a slope

Differentiation measures how fast a quantity changes. The derivative of `f(t)` is written `df/dt`. For a power, `d(t^n)/dt = n t^(n-1)`. Differentiation is linear. The derivative of a sum is the sum of derivatives. Constants vanish: the derivative of a constant is zero.

Three derivative facts carry the whole book:

```
d/dt [sin(ωt)] = ω cos(ωt)
d/dt [cos(ωt)] = -ω sin(ωt)
d/dt [e^(t/τ)] = (1/τ) e^(t/τ)
```

The chain rule handles an inner function. If `y = g(u)` and `u` depends on `t`, then `dy/dt = (dg/du)(du/dt)`. In words: multiply the outer rate by the inner rate.

**Worked Example 0.12 — slope of a sine wave.**

**Problem:** Let `v(t) = 5 sin(20t)` volts, with `t` in seconds. Find `dv/dt` as a function of time and its value at `t = 0.1 s`.

```
v(t) = 5 sin(20t): derivative is a cosine scaled by 20
slope at t = 0.1 s from dv/dt = 100·cos(20t)
```

Plan: differentiate termwise; 20t = 2 rad at t = 0.1 s.


**Solution:**

1. Then `dv/dt = 100 cos(20t)` volts per second.

2. At `t = 0.1 s`, the argument is `20 × 0.1 = 2` radians.

```
So dv/dt = 100 cos(2) = -41.61 V/s
```

3. The negative sign means the voltage is falling at that instant.

4. A negative slope is correct.

**Engineering check:** sine peaks at π/2 ≈ 1.57, so by argument 2 the wave is descending. ✓

### 0.6.2 Where derivatives appear in circuits

An inductor obeys `v = L di/dt`. A capacitor obeys `i = C dv/dt`. Both laws say a voltage or current is a rate of change. Chapter 3 is built entirely on these two laws.

**Common trap:** evaluating cos(20t) at t in milliseconds without converting to seconds/radians. (See also the Common Errors Clinic, Section 0.11.)

## 0.7 Integration: accumulation and area

### 0.7.1 The integral as an accumulated amount

Integration undoes differentiation. The integral of `f(t)` is written `∫ f(t) dt`. A definite integral accumulates between two times. Charge is the prime example: `q = ∫ i dt`. Energy is likewise accumulated power: `w = ∫ p dt`. Units confirm the meaning. Ampere-seconds are coulombs of charge. Watt-seconds are joules of energy.

Useful integrals mirror the derivatives of Section 0.6:

```
∫ sin(ωt) dt = -cos(ωt)/ω
∫ cos(ωt) dt = sin(ωt)/ω
∫ e^(-t/τ) dt = -τ e^(-t/τ)
```

**Worked Example 0.13 — definite integral over an interval.**

**Problem:** Evaluate `∫ from 0 to 0.5 of 4 cos(10t) dt`.

```
integral of 4cos(10t) from 0 to 0.5: antiderivative (4/10)sin(10t)
evaluate sin(5) − sin(0) at the limits
```

Plan: antiderivative first, limits second.


**Solution:**

1. Antiderivative: `(4/10) sin(10t) = 0.4 sin(10t)`.

```
At t = 0.5: 0.4 sin(5)
```

```
At t = 0: 0.4 sin(0) = 0
```

```
Result: 0.4 sin(5) = -0.3836
```

2. The negative sign is legitimate.

**Engineering check:** Cosine turns negative after π/2; most of this interval lies beyond it. ✓

**Common trap:** sign error from the antiderivative limits (sin(5) is negative — that is correct, not a mistake). (See also the Common Errors Clinic, Section 0.11.)

**Worked Example 0.14 — total charge from a decaying current.**

**Problem:** A current `i(t) = 2 e^(-t)` amperes flows for `t ≥ 0`. Find the total charge delivered.

```
i(t) = 2e^(−t) A for t ≥ 0: charge = ∫₀^∞ i dt
area under the decaying exponential
```

Plan: integrate the exponential to infinity.


**Solution:**

1. Total charge is `∫ from 0 to infinity of 2 e^(-t) dt`.

2. The antiderivative is `-2 e^(-t)`.

3. At infinity this is 0.

4. At zero it is -2.

5. Total charge = 0 - (-2) = 2 coulombs.

6. Average current near 0.7 A over 3 s gives about 2 C.

7. The exact value 2 C is plausible.

**Engineering check:** current starts at 2 A, decaying on a 1-second scale over roughly 3 seconds. ✓

![Figure 0.3: Series RLC circuit and its underdamped current response](../06_BOOK_ASSETS/figures/fig28_series_rlc_underdamped.png)


### 0.7.2 Notation used from Chapter 7 onward: partials, loop integrals, traveling waves

Three notations appear later without further warning, so they are fixed here. Partial derivative `∂W'm/∂θ|i` means: differentiate with respect to rotor angle `θ` while holding current `i` fixed (the `|i` subscript names what is held). The torque formulas of Chapters 7, 9 and 11 are partial derivatives of this kind. Loop integral `∮E·dl` means: walk once round a closed path and add `E` dotted with each small step `dl`.

Its value is minus the rate of change of magnetic flux through the loop (Faraday's law, Section 1.4.2). A plain `∫` over a straight interval (Section 0.7.1) needs no closed path. Traveling wave `F(θ,t) = Fm·cos(θ − ωt)` means: at fixed `θ` the value oscillates in time, and the whole pattern slides in `θ` at speed `ω` (Chapter 10). Dot and cross products (`A·B`, `A×B`, Section 9.1) are taken as defined there: dot gives a scalar strength, cross gives a directed perpendicular.

### 0.7.3 Matrices ahead: transpose and 2×2 eigenvalues

Chapter 2 stacks nodal equations as `Gv = i`. The transpose (rows become columns) of a passive reciprocal conductance matrix equals the matrix itself; dependent sources break that symmetry (Worked Example 2.2) — checking symmetry is a free audit on any assembled `G`.

Eigenvalues of a 2×2 state matrix `A` are the roots of `det(sI − A) = 0`, a quadratic `s^2 − (trace A)s + det A = 0`. Negative real eigenvalues are decay rates: one state gives `s = −1/τ` (Chapter 3), two states give two rates (Worked Example 3.12). No eigenvalue machinery beyond solving that quadratic is ever needed in this book.

**Common trap:** integrating e⁻ᵗ as 2[e⁻ᵗ] instead of [2e⁻ᵗ]₀^∞ with the minus sign. (See also the Common Errors Clinic, Section 0.11.)

## 0.8 First-order differential equations: one storage element

### 0.8.1 The model equation

This section is pure mathematics: the *shape* that one-storage-element equations take. No circuit is analysed here. A first-order equation has the form:

```
τ (dx/dt) + x = x_final
```

Here `x` is the current or voltage of interest. `τ` is the time constant, measured in seconds (not the temperature symbol `T` of Section 0.1.1). `x_final` is the value `x` approaches as time grows large. This single shape covers every first-order circuit in Chapter 3.

It is presented here as mathematics only: Chapter 3 sets up each circuit equation from KVL/KCL first and uses this shape as the check on the result. Quoting the template without writing the circuit equation is formula substitution, not analysis. Every quantity in Sections 0.8–0.9 is a mathematical shape with placeholder symbols; the corresponding circuit computations, with KVL/KCL setup written first, are Worked Examples 1.22 and 3.1–3.23.

### 0.8.2 The standard solution shape

With initial value `x(0) = x0`, the solution is:

```
x(t) = x_final + (x0 - x_final) e^(-t/τ)
```

Read it as three facts. The term `x_final` is where the quantity is heading. The bracket is the starting gap from that destination. The exponential shrinks the gap smoothly to zero. After one time constant, the gap is `e^-1 = 0.3679` of its start. So the quantity has covered `1 - 0.3679 = 0.6321`, about 63 percent, of the journey.

### 0.8.3 How Chapter 3 uses this shape (setup first)

For any first-order circuit, follow five steps — with the circuit equation written before any template is quoted. First, find the final value with the switch in its final position for a long time. Second, find the initial value from continuity of inductor current or capacitor voltage. Third, find the time constant from the resistance seen by the storage element. Fourth, write the standard shape with your three numbers. Fifth, differentiate your answer and substitute back into the circuit equation. Step five catches almost every algebra slip.

## 0.9 Second-order differential equations: two storage elements

### 0.9.1 The model equation and its two numbers

Likewise pure mathematics: the *shape* shared by every two-storage-element equation. A second-order equation has the form:

```
d²x/dt² + 2α (dx/dt) + ω0² x = forcing
```

Here `ω0` is the undamped natural angular frequency, in radians per second. `α` is the neper frequency, also in radians per second. The name "neper" honours the unit of decay used in logarithms. Both numbers are computed from the circuit constants in Chapter 3. Only their meaning is fixed here.

### 0.9.2 Three damping regimes

Compare `α` with `ω0`. If `α > ω0`, the response is overdamped. It decays without crossing the final value. If `α = ω0`, the response is critically damped. It returns fastest without overshoot. If `α < ω0`, the response is underdamped. It oscillates while decaying. The oscillation angular frequency is `ωd = √(ω0^2 - α^2)`.

## 0.10 Exponentials, logarithms and decibels

### 0.10.1 The e-folding idea

Raising `e` to a power `−t/τ` shrinks by the factor `e` whenever `t` grows by `τ`. That shrinking step is called one time constant. After five time constants the remainder is below one percent. Engineers therefore say a transient is "over" after about `5τ`. Chapter 5 uses the decibel, which is a compressed logarithm for ratios:

```
ratio in decibels = 20 log10 (amplitude ratio)
```

A factor of ten in amplitude is 20 dB. A factor of two is about 6.02 dB. Memorise those two benchmarks and most decibel readings become estimates you can do mentally.


### 0.10.2 Three unknowns by Gaussian elimination

Mesh analysis applied to three meshes needs a 3×3 solve (Chapter 1, Section 1.5.1 works the basic two-mesh pattern; Section 0.5.2 works the 3×3 elimination). The pattern extends directly. Three unknowns: stack the equations and eliminate (Section 0.5.2), rather than expanding 3×3 determinants.

### 0.10.3 Energy decays twice as fast as voltage

Capacitor voltage decays as `e^(-t/τ)`. Stored energy `(1/2)Cv^2` therefore decays as `e^(-2t/τ)`. Energy halves faster than voltage falls.

### 0.10.4 Decibels without tears

Amplitude ratios use `20 log10`. Power ratios use `10 log10`. Halving an amplitude is −6.0206 dB. Doubling a power is +3.0103 dB. Memorise 6 dB per halving/doubling of amplitude and 3 dB per doubling of power. Chapter 5 bandwidth readings use exactly these benchmarks.

### 0.10.5 Pioneer spotlight: Steinmetz and the phasor

Charles Proteus Steinmetz (1865–1923) turned AC analysis into algebra. His insight was audacious in the 1890s. Treat a sine wave as a rotating arrow. Then multiplication by `jω` replaces differentiation. Generators, motors and transmission lines all became phasor diagrams. Modern simulation software still solves his equations, only faster. Every phasor diagram in Chapters 4 to 6 is his legacy.

### 0.10.6 Complex-Number Drills

**Worked Drill 0.1 — multiply in rectangular, report in polar.**

**Problem:** Compute `(3 + 4j)(1 - j)`.

**Solution:**

1. `Expand: 3 - 3j + 4j - 4j^2 = 7 + j`.

2. Negative `j^2` becomes positive real 4. That sign flip is the whole trick.

3. Magnitude: `√(49 + 1) = 7.0711`.

```
Angle: atan(1/7) = 8.1301°
```

4. Polar answer: `7.0711∠8.1301°`.

5. Multiply magnitudes and add angles as a check: `5 × 1.4142 = 7.0711`; `53.1° - 45° = 8.1301°`.

**Engineering check:** Both routes agree. Circuits in Chapter 4 use this move hundreds of times. ✓

**Drill sequence for fluency.**
1. `(2 - j) + (5 + 3j) = 7 + 2j`. Addition stays rectangular.
2. `(6∠60°)(0.5∠-30°) = 3∠30°`. Multiplication prefers polar.
3. `1/(3 + 4j)`: rationalise to `(3 - 4j)/25 = 0.12 - 0.16j`. Magnitude 0.2, angle `-53.1°`.
4. `(8∠120°)/(4∠30°) = 2∠90° = 2j`. Division subtracts angles.
Rule: add and subtract in rectangular. Multiply and divide in polar. Convert only at the boundary. Fewer conversions mean fewer errors.

## 0.11 Common errors clinic

- **Quadrant blindness.** `tan^-1(b/a)` lies by 180° whenever `a < 0`. Catch it: check signs of `a`, `b` against the Argand sketch before trusting any angle.
- **Degrees vs radians.** `e^(jωt)`, calculus and Taylor forms are radian-native. Catch it: state angular units beside every ω; if a derivative looks 57× too small, degrees leaked in.
- **Cramer beyond 2×2.** Determinant expansion explodes and hides rounding. Catch it: three or more unknowns means Gaussian elimination, then substitution check.
- **Template before circuit.** Quoting `x(∞) + (x0 − x∞)e^(−t/τ)` without writing KVL/KCL first. Catch it: equation first, shape second — always.
- **Prefix slips.** `m` (milli) vs `M` (mega), `µ` dropped. Catch it: every substituted number carries its prefix into the arithmetic explicitly.

## 0.12 Chapter summary

- SI prefixes span from pico (10⁻¹²) to mega (10⁶). Capital `M` and lower-case `m` differ by 10⁹.
- Dimensions must match on both sides of every equation. Check before calculating.
- Complex number `a + jb` equals `M∠θ` with `M = √(a^2+b^2)` and `a = M cos θ`, `b = M sin θ`.
- Add complex numbers in rectangular form. Multiply and divide in polar form.
- A phasor freezes a sinusoid into magnitude and angle. Differentiation multiplies by `jω`.
- Two unknowns: Cramer's rule by determinants. Three or more: Gaussian elimination (Section 0.5.2). Always check by substitution.
- `∫ i dt` is charge. `∫ p dt` is energy.
- First-order response: `x(t) = x_final + (x0 - x_final) e^(-t/τ)`.

## 0.13 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P0.1** Convert `40∠-70°` to rectangular form. `[A]`
- **P0.2** Write `(3 + j4)(0.12 - j0.16)` without brackets and state the result. `[A]`
- **P0.3** A cosine has `cos θ = 0.5` and `sin θ = 0.866`. Find `θ` in degrees. `[A]`
- **P0.4** Find (a) the rms value of a 50 V peak sine wave, (b) the peak value of a 230 V rms sine wave. `[A]`
- **P0.5** Limiting case: as `ω → ∞`, what happens to `XL = ωL` and `XC = 1/(ωC)`? What does a series RC impedance tend to? `[A]`
- **P0.6** A phasor has magnitude M = 0. What is its angle θ? Why is the static angle meaningless here? `[A]`

**Section B — standard.**
### Tier B — Standard university mastery `[B]`

- **P0.7** Add `6∠-40°` and `8∠70°`. Give the sum in rectangular and polar form. `[B]`
- **P0.8** Divide `10∠60°` by `2∠-30°`. Give the result in rectangular and polar form. `[B]`
- **P0.9** Solve by Cramer's rule: `3x + 2y = 16`; `x + 4y = 14`. Find x and y. `[B]`
- **P0.10** Solve `2x + y = 7` and `x + 3y = 11` by Cramer's rule. `[B]`
- **P0.11** A quantity has dimensions `[M L^2 T^-3 I^-2]`. Name the electrical quantity and give its unit symbol. `[B]`
- **P0.12** Estimate the resistance of 25 m of copper wire of 1.5 mm² cross-section (`ρ = 1.72×10^-8 Ω·m`). State whether the result is milliohms or ohms. `[B]`
- **P0.13** Convert `(5 + j12)` to polar form, then divide by `(3∠40°)`. Give magnitude and angle. `[B]`
- **P0.14** Current `i(t) = 8e^(−50t) A` flows in L = 0.2 H. Find vL at t = 0. `[B]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P0.15** Solve by determinant: `2x − y = 5`; `x + 3y = 10`. Find x and y. `[B]`

**Section C — extension.**
- **P0.16** A quantity decays as `x(t) = x0·e^(−t/τ)` with `τ = 20 ms`. What fraction of the initial value remains after one time constant, and what fraction remains after 60 ms? `[C]`
- **P0.17** The equation `s^2 + 2αs + ω0^2 = 0` has `α = 250 s^-1`, `ω0 = 316.23 rad/s`. Find the damped frequency `ωd = √(ω0^2 − α^2)` and state the damping regime. `[C]`
- **P0.18** Derive magnitude and angle formulae for a series RL impedance `Z = R + jωL` from rectangular form. `[C]`
- **P0.19** Find the roots of `s^2 + 200s + 10000 = 0` and state the damping regime. `[C]`

- **P0.20** For `A = [[0, 1], [−2, −3]]`: write the transpose, `det(A)`, and the eigenvalues from `det(sI − A) = 0`. `[C]`
- **P0.21** A load factor `x` is 0.2 for half the day and 0.8 for the other half. Compute `⟨x⟩`, `⟨x⟩^2` and `⟨x^2⟩`, and state which enters average `I^2R` copper loss. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE00-TOOLKIT](../06_BOOK_ASSETS/qrcodes/BEE00-TOOLKIT.png) **Ch0 Toolkit quiz** — `BEE00-TOOLKIT` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE00-TOOLKIT

![BEE00-COMPLEX](../06_BOOK_ASSETS/qrcodes/BEE00-COMPLEX.png) **Complex-number adder sim** — `BEE00-COMPLEX` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE00-COMPLEX


# Chapter 1 — Fundamental Laws and DC Circuits

Charge, current, voltage, resistance, Kirchhoff's laws, mesh and nodal analysis.

### Why This Matters

Real wiring is warm, drifting, and three-dimensional, yet first analysis pretends it is a tidy network of ideal resistors. The pretence works because Ohm's law localises: voltage drop per metre, current per cross-section, and resistance growth in a heating conductor can each be measured and folded into one resistance value. Kirchhoff's laws then make the network solvable with plain algebra, so fuse ratings, heater elements, and battery droop are predicted before copper is cut. The limits are explicit: heating bends real resistance, and fuses are chosen exactly where the ideal law starts to fail.

## 1.0 What a DC circuit is

A direct-current (DC) circuit carries current in one fixed direction. These elementary concepts are a prerequisite for every later chapter, from conductor materials and resistivity here to electromagnetism in Chapter 7. Steady DC means every voltage and current is constant in time. That constancy makes DC the right starting point. Two laws govern every DC circuit. Charge is conserved at each junction — that is Kirchhoff's current law.

The electric field round a lumped loop is conservative (no external changing flux threads the loop), so voltages sum to zero round it — that is Kirchhoff's voltage law (Section 1.4.2). Energy conservation is the consequence when both hold together, not either law alone. This chapter builds both laws from physical definitions. It then uses them to solve real circuits and DC networks by hand.

### 1.0.1 The lumped-circuit idea (why KCL and KVL are allowed)

Circuit laws look like bookkeeping rules, but they rest on a physical idealisation worth stating once. A lumped circuit is one whose every connection is short compared with the wavelength `λ` of the signals it carries (`ℓ << λ`): at 50 Hz, `λ = c/f ≈ 6000 km`, so bench wiring is lumped by an enormous margin, and even at 1 MHz (`λ = 300 m`) a laboratory circuit qualifies. Two consequences follow.

Charge cannot accumulate at a node (the `∂q/∂t` displacement term is negligible inside the wiring), so currents entering a node must sum to zero — that is KCL. And the changing flux through any measurement loop is negligible (the `∂Φ/∂t` induction term belongs inside the labelled inductors, not in empty space), so voltage drops around a loop sum to zero — that is KVL. When a circuit stops being lumped (long transmission lines, antennas, high-speed board traces), these gifts expire and fields must be solved directly; everything in this book lives safely inside the lumped idealisation.

## 1.1 Charge, current, voltage, power and energy

### 1.1.1 Electric charge and current

Charge is the basic electrical quantity. It is measured in coulombs, symbol C. Current is the rate at which charge passes a point. Current is measured in amperes, symbol A. One ampere means one coulomb per second.

```
i = dq/dt
q = ∫ i dt
```

In steady DC, `q = i × t` because `i` is constant. Five amperes flowing for two minutes move `5 × 120 = 600 C` of charge.

Current direction needs a convention. This book uses passive sign convention. Current enters the positive voltage terminal of a load. With that convention, absorbed power is `p = v × i`. Generated power is negative absorbed power. One convention, used everywhere, prevents sign chaos.

### 1.1.2 Voltage and potential difference

Voltage is energy per unit charge. It is measured in volts, symbol V. One volt means one joule per coulomb. A voltage drop is energy given up by charges. A voltage rise is energy supplied to charges. Batteries and generators provide rises. Resistors and motors produce drops across themselves.

### 1.1.3 Power and energy

Power is the rate of energy transfer. It is measured in watts, symbol W. Energy is accumulated power. It is measured in joules, symbol J. In steady DC, `w = p × t`. Electricity billing uses the kilowatt-hour. One kilowatt-hour equals `1000 W × 3600 s = 3.6 × 10^6 J`.

### 1.1.4 The circuit elements and their `v-i` pictures

Every circuit in this book is built from six ideal elements. Picture each element by its `v-i` graph: voltage `v` vertical, current `i` horizontal, current arrow entering the `+` terminal (passive sign convention).

```
Ideal resistor          Ideal voltage source    Ideal current source
v ^       / slope=R     v ^                     v ^        | i=Is
  |      /                |--------- v=Vs         |        |
  |     /                 |                       |        |
  |    /                  |                       |        |
  +----> i                +----> i                +--------+--> i
```

- **Resistor:** `v = iR`, a straight line through the origin. It absorbs power.
- **Ideal voltage source:** `v = Vs` no matter what current flows. The graph is a horizontal line at height `v = Vs` (parallel to the horizontal `i`-axis, just like a short circuit `v = 0`). It can absorb a negative power (deliver) when current leaves its `+` terminal.
- **Ideal current source:** `i = Is` no matter what voltage appears across it. The graph is a vertical line at `i = Is` (parallel to the vertical `v`-axis, just like an open circuit `i = 0`).
- **Open circuit:** `i = 0` at any `v` (infinite resistance; the vertical axis itself).
- **Short circuit:** `v = 0` at any `i` (zero resistance; the horizontal axis itself).
- **Dependent source:** like an independent source, but its value is set by another voltage or current in the circuit, e.g. `v = mu x v_control`. Its graph is the same shape, but the line moves when the controlling quantity moves.

Read any `v-i` picture with one question: *what stays constant as the other quantity is free to change?* Constant voltage means a **horizontal** source line; constant current means a **vertical** source line. This one picture prevents most beginner sign errors, because the passive sign convention is already drawn into every graph.

**Worked Example 1.1 — resistor power.**

**Problem:** A 12 V source drives a 4 Ω resistor. Find the resistor current and the power it absorbs.

```
[12 V source] + terminal top rail---[4 Ω]---+ back to (−)
current i leaves source +, enters resistor + end (passive sign),
clockwise
```

Plan: Ohm's law gives the one loop current; power follows from `P = V·I`.


**Solution:**

1. By Ohm's law `v = iR` (Section 1.1.4 picture, slope `R = 4 Ω`): current is `12/4 = 3 A`.

2. Power absorbed by the resistor is `V × I = 12 × 3 = 36 W`.

3. *Check by the second form:* `V^2/R = 144/4 = 36 W`.

**Engineering check:** Both forms agree. ✓

**Common trap:** using P = V²/R with the wrong V (source voltage instead of resistor voltage when in series). (See also the Common Errors Clinic, Section 1.6.)

![Figure 1.1: Voltage divider and current divider (passive sign convention)](../06_BOOK_ASSETS/figures/fig22_voltage_current_dividers.png)


**Worked Example 1.2 — energy over one minute.**

**Problem:** A 10 Ω resistor carries a steady 2 A for 60 s. Find the energy consumed in one minute.

```
resistor 10 Ω carrying steady i = 2 A (direction into + terminal)
no source drawn: the element and its current are the whole problem
```

Plan: power first (`I^2R`), energy is power × time.


**Solution:**

1. Power is `I^2R = 4 × 10 = 40 W`.

2. Energy is `40 × 60 = 2400 J`.

3. In kilowatt-hours this is `2400 / 3.6×10^6 = 0.000667 kWh`.

**Engineering check:** The joule figure is the useful one for circuit work. ✓

**Common trap:** reporting energy in joules when the question (or bill) needs kWh — factor 3.6×10⁶. (See also the Common Errors Clinic, Section 1.6.)

![Figure 1.2: Kirchhoff's current and voltage laws](../06_BOOK_ASSETS/figures/fig23_kcl_kvl_laws.png)


## 1.2 Resistance and Ohm's law

### 1.2.1 Ohm's law

For a metallic conductor at fixed temperature, voltage across it is proportional to current through it.

```
v = i R
```

`R` is resistance in ohms (Ω). The law says the `v–i` graph is a straight line through the origin. Its slope is `R`. A steep slope means large resistance. A shallow slope means small resistance.

Conductance is the reciprocal of resistance.

```
G = 1/R        unit: siemens (S)
```

Conductance measures how easily current flows. Resistance measures how strongly flow is opposed. Use whichever makes the equations shorter.

### 1.2.2 Resistance from material and shape

Resistance grows with length. Resistance falls with cross-sectional area. Resistance depends on the material through resistivity `ρ` (rho).

```
R = ρ l / A
```

A long thin wire resists strongly. A short thick bar resists weakly. Copper has `ρ ≈ 1.72 × 10^-8 Ω·m` at room temperature.

**Worked Example 1.3 — wire resistance.**

**Problem:** A copper wire is 50 m long with area 2.5 mm². Find the resistance of the wire.

```
copper wire, length 50 m, cross-section 2.5 mm²
modelled as one resistor R = ρ·l/A (no circuit drawn — material problem)
```

Plan: resistivity formula directly; mind mm² → m² conversion.


**Solution:**

1. `R = (1.72×10^-8 × 50) / (2.5×10^-6) = 0.344 Ω`.

2. 0.344 Ω is plausible.

**Engineering check:** 50 m of thick copper should be well under one ohm. ✓

### 1.2.3 Temperature dependence

Resistance rises with temperature for metals. The linear model is:

```
R2 = R1 [1 + α (T2 - T1)]
```

Here `α` is the temperature coefficient of resistance. For copper, `α ≈ 0.00393 per °C` near room temperature. For aluminium, `α ≈ 0.00403 per °C`. Carbon is a non-metallic resistive conductor with semiconductor-like behaviour: its resistance falls as temperature rises, the opposite sign to copper. True insulators (glass, mica, porcelain) sit orders of magnitude higher in resistance, so carbon belongs with resistive heating elements and NTC thermistors, not with them.

**Common trap:** leaving area in mm² while ρ is per metre — the 10⁻⁶ conversion is the whole problem. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.4 — hot copper winding.**

**Problem:** A copper coil measures 10 Ω at 20 °C. Find its resistance at 75 °C.

```
copper coil, R = 10 Ω measured at 20 °C
modelled as one resistor whose value drifts with temperature
```

Plan: temperature law `R2 = R1[1+α(T2−T1)]` with copper α.


**Solution:**

1. Use `R2 = R1[1 + α(T2 − T1)]` with α = 0.00393 per °C for copper:

```
R2 = 10 [1 + 0.00393 × (75 - 20)] = 10 × 1.22 = 12.16 Ω
```

2. Heating raised resistance by about 22 percent.

**Engineering check:** Motor designers allow for exactly this rise. ✓

### 1.2.4 When Ohm's law bends

Ohm's law is a material property near fixed temperature and modest fields. Filament lamps, thermistors and semiconductor junctions depart visibly. Their `v–i` curves bend. Appendix A handles junctions. Section 1.2.3 handles heated conductors through temperature coefficients. Linear network theorems (Chapter 2) assume straight `v–i` lines. Recognising nonlinearity before applying linearity is professional judgement. Plot first. Theorise second.

Two resistances must never be confused on a bent curve. **Static (chord) resistance** is `v/i` at the operating point: the slope of the straight chord from the origin to the point. **Dynamic (incremental) resistance** is `dv/di` at that same point: the slope of the tangent there.

Linear circuit theory is nothing more than zooming into a sufficiently small neighbourhood of an operating point `Q` and replacing the curve by its tangent. The chord answers "what resistance would draw this current at this voltage?"; the tangent answers "how will voltage respond to a small extra current?". Both are legitimate — for different questions.

**Common trap:** using α at the wrong reference temperature (20 °C here, not 0 °C). (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.5 — a nonlinear load meets a source: the load line.**

**Problem:** A 10 V source with 100 Ω series resistance feeds a nonlinear load whose terminal law is `v = 50i + 200i^2` (v in volts, i in amperes). Find the operating current without a linear-equivalent shortcut.

```
10 V source (+)---[100 Ω]---+--- nonlinear load ---+--- back to (−)
load law v = 50i + 200i²; operating point = intersection with source
line v = 10 − 100i
```

Plan: plot source line and load curve; solve their intersection (quadratic).


**Solution:**

1. Source line (the load line): source KVL gives `v = 10 − 100i` — a straight line on the `v–i` plane.
2. Load curve `v = 50i + 200i^2` bends upward. The operating point is their intersection: `10 − 100i = 50i + 200i^2`, i.e. `200i^2 + 150i − 10 = 0`.
3. Positive root: `i = (−150 + √(150^2 + 8000))/400 = 61.6 mA`. Load voltage: `v = 10 − 100(0.0616) = 3.84 V`.
4. Graphical audit: at 50 mA the source line sits at 5.00 V against the load curve's 3.00 V; at 70 mA the order has reversed (3.00 V against 4.48 V), so the crossing lies between, as found.

**Engineering check:** No single resistance describes this load (chord resistance at the crossing `3.84/0.0616 = 62.3 Ω`; slope resistance `dv/di = 50 + 400i = 74.6 Ω` there) — Chapter 2's linear theorems are forbidden until a small-signal linearisation about the crossing point is declared. ✓

**Common trap:** accepting the negative quadratic root as a physical current in a passive load. (See also the Common Errors Clinic, Section 1.6.)

## 1.3 Series and parallel combinations



### 1.3.1 Series resistors

Series elements share one current. Their voltages add. So resistances add too:

```
R_eq = R1 + R2 + R3 + ...
```

### 1.3.2 Parallel resistors

Parallel elements share one voltage. Their currents add. Conductances add:

```
G_eq = G1 + G2 + G3 + ...
1/R_eq = 1/R1 + 1/R2 + ...
```

For two resistors only, `R_eq = R1 R2 / (R1 + R2)`. That shortcut is called product-over-sum. The equivalent is always smaller than the smallest branch. That fact is a fast sanity check.

### 1.3.3 Voltage division

Series resistors divide voltage in proportion to resistance. The voltage across `R2` in a series pair fed by `V` is:

```
V2 = V × R2 / (R1 + R2)
```

**Worked Example 1.6 — voltage division.**

**Problem:** Resistors 2 kΩ and 4 kΩ in series across 24 V. Find the voltage across the 4 kΩ resistor.

```
24 V source (+)---+--[2 kΩ]--+--[4 kΩ]--+--- back to (−)
current enters 2 kΩ first; find voltage across the 4 kΩ (second)
resistor
```

Plan: total resistance, loop current, then drop across 4 kΩ.


**Solution:**

1. `Current is 24 / 6000 = 0.004 A = 4 mA`.

2. Voltage across the 4 kΩ resistor is `24 × 4000/6000 = 16 V`.

3. The other resistor takes the remaining 8 V.

**Engineering check:** 16 + 8 = 24 V, the full supply. ✓

### 1.3.4 Current division

Parallel resistors divide current in inverse proportion. The current through `R1` fed by total current `I` is:

```
I1 = I × R2 / (R1 + R2)
```

The smaller resistor takes the larger share. That surprises beginners, so remember it as a slogan: current favours the easy path.

**Common trap:** applying the divider to total resistance instead of the 4 kΩ branch alone. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.7 — current division.**

**Problem:** Resistors 6 Ω and 3 Ω in parallel carry a total of 3 A. Find the current through the 6 Ω resistor.

```
3 A source feeds node T; from T to ground: [6 Ω] and [3 Ω] in parallel
currents leave T through each branch; KCL: branch currents sum to 3 A
```

Plan: current division — the 3 Ω branch takes the larger share.


**Solution:**

1. Current through the 6 Ω resistor: `3 × 3/(6+3) = 1 A`.

2. Current through the 3 Ω resistor: `3 × 6/(6+3) = 2 A`.

3. Voltage across both is `1 × 6 = 6 V` and `2 × 3 = 6 V`.

4. Both checks pass.

**Engineering check:** 1 + 2 = 3 A. ✓

**Common trap:** splitting current proportionally to resistance instead of conductance (inverse). (See also the Common Errors Clinic, Section 1.6.)

## 1.4 Kirchhoff's laws

### 1.4.1 Current law: charge cannot pile up

Kirchhoff's current law (KCL) states charge conservation at a node. The algebraic sum of currents at a node is zero, with currents entering taken as positive and currents leaving as negative. Equivalently, current in equals current out. A node is any point where two or more elements meet; an essential node joins three or more branches and carries a KCL equation. A two-element junction (a plain series connection) is a node but needs no equation — a trivial node. KCL holds at every instant, even during transients.

### 1.4.2 Voltage law: the field round a lumped loop is conservative

Kirchhoff's voltage law (KVL) states that the algebraic sum of voltages round a lumped loop is zero. The reason is a field statement, not energy conservation: round any closed path, `∮E·dl = −dΦ/dt` (Faraday's law), where `Φ` is the magnetic flux threading the loop. In a lumped circuit the loop threads no external time-varying flux at circuit scale (Section 1.0.1: loop size `ℓ ≪ λ`, and no core or magnet sweeping flux through the wiring loop), so `∮E·dl ≈ 0`: the electric field outside the elements is conservative (`∇×E = 0` there) and voltage drops are path-independent.

KVL then holds exactly for the lumped loop — but only because the enclosed-flux term vanishes; a loop threaded by a changing external flux (a pickup coil round a core) violates plain KVL by exactly `dΦ/dt`. Power balance is a separate consequence: summing `v_k i_k` over branches gives zero only when KCL and KVL hold together (Tellegen's theorem, Section 2.8). KVL alone conserves nothing. Traverse a closed loop in one direction. Add rises and subtract drops (or the reverse, consistently). The algebraic sum around the loop is zero. Equivalently, total rise equals total drop. KVL also holds at every instant. Chapter 3 relies on that fact when voltages change with time.

**Student question:** if an inductor's flux is changing, how can KVL still sum to zero round a loop containing it? **Answer:** the changing flux is confined inside the inductor's own core and winding — a small, local region that the lumped element replaces by its two terminals. Along the external wires, which enclose no changing flux, `E` is conservative and drops are path-independent. The inductor's terminal voltage `v_L = L·di/dt` is exactly the lumped bookkeeping entry that accounts for the confined flux change, so KVL round the external loop (source, wires, inductor terminals) balances. KVL fails only when changing flux threads the *external* wiring loop itself — for example a measuring loop wrapped round a transformer core. That is a measurement-loop error, not a circuit-law failure.

**Worked Example 1.8 — KVL with two sources.**

**Problem:** A single loop connects a 12 V source and a 6 V source aiding each other in series with a 4 Ω resistor and a 2 Ω resistor. Find the loop current, the voltage drop across each resistor, and verify KVL around the loop.

```
single loop clockwise: rises 12 V + 6 V (aiding), drops across [4 Ω]
then [2 Ω]
loop current i clockwise, same everywhere
```

Plan: total rise ÷ total resistance; drops by Ohm's law.


**Solution:**

1. Total driving voltage: `12 + 6 = 18 V` (the sources aid, so the rises add).

2. Total resistance: `4 + 2 = 6 Ω`.

3. Loop current: `I = 18/6 = 3 A`, the same everywhere in the single loop.

4. Resistor drops: `4 Ω × 3 A = 12 V` and `2 Ω × 3 A = 6 V`.

**Engineering check:** rises `12 + 6 = 18 V` equal drops `12 + 6 = 18 V`. ✓

**Common trap:** summing rises and drops with mixed signs — draw the loop arrow first. (See also the Common Errors Clinic, Section 1.6.)

## 1.5 Mesh and nodal analysis

### 1.5.1 Mesh analysis in four steps

Mesh analysis assigns one circulating current to each window (mesh). A window exists only for a planar circuit graph — one drawable on paper without any branch crossing another. When a graph cannot be drawn crossing-free (the classic case is a bridge strapped across a bridge; complete-graph strapping in utility wiring is the practical example), mesh currents are undefined as drawn: use nodal analysis, or fundamental-loop (tie-set) analysis on the abstract graph.

Never add a node at a crossing to force planarity: a junction dot joins conductors electrically and builds a different circuit whose crossing wires are shorted together. Supermesh bookkeeping handles shared current sources, not crossings. Step one: draw the circuit and mark every mesh clockwise. Step two: write KVL around each mesh. A resistor shared by two meshes carries the difference of mesh currents. Step three: solve the simultaneous equations (Chapter 0, Section 0.5). Step four: branch currents are mesh currents or their differences.

**Worked Example 1.9 — two-mesh circuit.**

**Problem:** Two meshes side by side. Left branch: 12 V source in series with 3 Ω. Middle branch (shared): 2 Ω. Right branch: 6 Ω in series with a 4 V source oriented against clockwise mesh-2 travel. Find `i1`, `i2`, and the shared-resistor current.

```
two meshes sharing middle [2 Ω] branch
left mesh: 12 V source (+) up, [3 Ω] in left arm; shared branch vertical
right mesh: [6 Ω] + 4 V source opposing clockwise travel; mesh currents
i1, i2 clockwise
```

Plan: two KVL loops sharing the middle branch current (i1 − i2).


**Solution:**

1. Mesh equations (clockwise currents `i1`, `i2`):

```
3 i1 + 2 (i1 - i2) = 12
2 (i2 - i1) + 6 i2 = -4
```

2. Simplified:
```
5 i1 - 2 i2 = 12
-2 i1 + 8 i2 = -4
```

3. Solution: `i1 = 2.4444 A`, `i2 = 0.1111 A`.

4. Current in the shared 2 Ω resistor, downward, is `i1 - i2 = 2.3333 A`.

**Engineering check:** Mesh 1: `5(2.4444) - 2(0.1111) = 12.222 - 0.222 = 12.00` and mesh 2: `-2(2.4444) + 8(0.1111) = -4.889 + 0.889 = -4.00` ✓.

![Figure 1.3: Two-mesh circuit](../06_BOOK_ASSETS/figures/fig03_two_mesh_circuit.png)

### 1.5.2 Nodal analysis in four steps

Nodal analysis assigns one voltage to each essential node. Step one: choose a reference node (ground, 0 V). Step two: write KCL at each remaining node. Currents leaving through resistors are `(V_node - V_other)/R`. Step three: solve the simultaneous equations. Step four: branch currents follow from Ohm's law on each branch.

**Common trap:** double-counting the shared branch: its current is (i1 − i2), not i1 + i2, for same-direction meshes. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.10 — single-node circuit.**

**Problem:** One node `V` connects to ground through 6 Ω, to a 20 V source through 4 Ω, and to a 10 V source through 2 Ω. Find `V` and the 6 Ω current.

```
node V (top rail) to ground rail below
V-to-ground [6 Ω]; V—to 20 V source (+) through [4 Ω]; V—to 10 V source
(+) through [2 Ω]
```

Plan: one unknown node voltage — KCL at V with currents leaving.


**Solution:**

1. KCL at the node (currents leaving = 0):

```
(V - 20)/4 + V/6 + (V - 10)/2 = 0
```

2. Multiply by 12: `3(V - 20) + 2V + 6(V - 10) = 0`, so `11V = 120`.

3. Node voltage is `V = 10.9 V`.

4. Current in the 6 Ω resistor is `10.9/6 = 1.8182 A` downward.

**Engineering check:** Currents leaving: `(10.9-20)/4 = -2.2727 A` (meaning 2.2727 A enters), `10.9/6 = 1.8182 A` leaves, `(10.9-10)/2 = 0.4545 A` leaves. Sum: `-2.2727 + 1.8182 + 0.4545 = 0` ✓.

**Common trap:** forgetting that the 20 V source branch also carries its own current in the KCL sum. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.11 — nodal analysis with a current source.**

**Problem:** Node A receives 9 V through 3 Ω and a 3 A current source (directed into A); a 6 Ω load connects A to ground. Find `VA`, the load current, and the current in the 9 V branch.

```
node A to ground [6 Ω load]; A fed by 9 V (+) through [3 Ω]; 3 A source
arrow INTO A
KCL at A: currents leaving sum to 3 A entering
```

Plan: KCL at A; a negative branch result means reverse flow, not error.


**Solution:**

1. Currents leaving node A: through the load `VA/6`; back through the 3 Ω branch `(VA − 9)/3`. Currents entering A: the 3 A source.

2. KCL at A: `(VA − 9)/3 + VA/6 = 3`.

3. Multiply by 6: `2VA − 18 + VA = 18`, so `3VA = 36` and `VA = 12 V`.

4. Load current: `12/6 = 2 A` downward. Source-branch current: `(12 − 9)/3 = 1 A` flowing backward into the 9 V source — the current source drives 1 A back through it.

5. KCL audit: leaving A: load 2 A plus back-flow 1 A equals the 3 A entering. ✓

**Engineering check:** A negative branch current is information, not an error: the current source is strong enough to reverse-feed the voltage source. ✓

**Common trap:** treating a negative branch current as an arithmetic error instead of reversed flow. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.12 — two essential nodes, solved by elimination.**

**Problem:** A 20 V source feeds node A through 2 Ω. Resistor 12 Ω connects A to ground, 4 Ω connects A to B, and 6 Ω connects B to ground. Find `VA`, `VB` and every branch current.

```
      2 Ω        4 Ω
20V -WWW-+-------+---+
         | A     | B |
        12Ω     6Ω
         |       |
  gnd ---+-------+--->
 source + enters A from left; currents below leave A, B toward ground
```

**Plan:** Two essential nodes (A, B) plus ground reference — write one KCL equation per non-reference node, then eliminate.

**Solution:**

1. KCL at A (sum of currents leaving = 0): `(VA - 20)/2 + VA/12 + (VA - VB)/4 = 0`. Multiply by 12: `10·VA - 3·VB = 120`.
2. KCL at B: `(VB - VA)/4 + VB/6 = 0`. Multiply by 12: `-3·VA + 5·VB = 0`, so `VA = (5/3)·VB`.
3. Substitute: `10·(5/3)·VB - 3·VB = 120`, i.e. `(41/3)·VB = 120`, so `VB = 360/41 = 8.78 V` and `VA = (5/3)·VB = 600/41 = 14.6 V`.
4. Branch currents (leaving toward ground): A→B: `(14.634 - 8.780)/4 = 1.46 A`; B→ground: `8.780/6 = 1.46 A`; A→ground: `14.634/12 = 1.22 A`; source branch into A: `(20 - 14.634)/2 = 2.68 A`.

**Engineering check:** KCL at A: `2.68 = 1.22 + 1.46` ✓. KCL at B: `1.46` in from A, `1.46` out to ground ✓. Power: source delivers `20 × 2.68 = 53.7 W`; the four resistors absorb `2×2.68^2 + 12×1.22^2 + 4×1.46^2 + 6×1.46^2 = 14.4 + 17.9 + 8.56 + 12.8 = 53.7 W` ✓ balanced.

**Common trap:** the 20 V does not appear across the 12 Ω resistor. Only `VA = 14.6 V` does — the 2 Ω feed resistor takes the remaining `5.37 V`.

**Worked Example 1.13 — mesh analysis with a current source.**

**Problem:** Two meshes share a 3 Ω branch. Mesh 1 contains a 10 V source and its own 2 Ω resistor. Mesh 2 contains its own 4 Ω resistor and a 1 A current source in its outer branch (directed so mesh 2's clockwise current equals the source current). Find both mesh currents and the voltage across the shared 3 Ω resistor.

```
two meshes share [3 Ω]; mesh1 clockwise: 10 V source + own [2 Ω]
mesh2 clockwise: own [4 Ω], outer branch is 1 A source fixing i2 = 1 A
```

Plan: current source dictates mesh 2; mesh 1 feels shared-branch opposition.


**Solution:**

1. The current source fixes mesh 2 current directly: `i2 = 1 A` clockwise.

2. KVL around mesh 1 (clockwise): rises 10 V; drops `2·i1` in its own resistor and `3·(i1 − i2)` in the shared branch (the two mesh currents oppose there).

3. `2·i1 + 3·(i1 − 1) = 10` gives `5·i1 = 13`, so `i1 = 2.6 A`.

4. Shared-branch current: `i1 − i2 = 1.6 A`, so the shared voltage is `3 × 1.6 = 4.8 V`.

**Engineering check:** Mesh 2 needs no KVL equation — the source dictates its current, and mesh 1 simply feels the 1 A opposition in the shared resistor. ✓


### 1.5.3 Series-parallel combinations

Real boards mix both patterns. Reduce innermost groups first. Untouched branches keep their values.

**Common trap:** using the current source as a voltage rise in mesh 1 — it fixes mesh 2 only. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.14 — mixed reduction (compact drill).**

**Problem:** A 10 Ω resistor on a 100 V supply feeds a parallel pair of 20 Ω resistors. Find total resistance, supply current and voltage across the pair.

```
100 V supply (+)---[10 Ω]---+ node T; T to (−) rail: two [20 Ω] in
parallel
expect ≈ half the supply voltage at T (10 Ω vs 10 Ω equivalent)
```

Plan: reduce parallel pair first, then total current and pair voltage.


**Answer:** `20 ∥ 20 = 10 Ω`; total `20 Ω`; supply current `5 A`; pair voltage `50 V` (each branch 2.5 A, drops sum to 100 V).

**Engineering check:** Reduction first, currents second.
### 1.5.4 Temperature coefficient of resistance

An aluminium conductor measures 0.403 Ω at 20 °C (`α = 0.00403/°C`). At 120 °C (rise of 100 °C): `R2 = 0.403 × (1 + 0.00403 × 100) = 0.5654 Ω`. Resistance rose 40 percent. Joint heating spirals: hotter joints resist more, dissipate more, heat further. Copper (`α = 0.00393`) behaves similarly. Thermal margins belong in every installation design.

### 1.5.5 Pioneer spotlight: Georg Simon Ohm

Georg Simon Ohm (1789–1854) published his law in 1827. Colleagues initially mocked the abstract treatment. Within decades the inverse-square style experiments became engineering bedrock. His name now units resistance worldwide. The law itself is empirical for metals at fixed temperature. Chapter 1, Section 1.2.3 showed where it bends: heating changes resistance. Respect the domain of every law in this book.

### 1.5.6 Three power forms, one answer

For `V = 48 V`, `I = 4 A`, `R = 12 Ω`: `P = VI = 192 W`. `P = I^2R = 16 × 12 = 192 W`. `P = V^2/R = 2304/12 = 192 W`. Three routes, one value. Any correct form gives the same value. Verification uses a second form.


### 1.5.7 Concept check

**Q1.** Why do resistances add in series? **Answer:** One current, voltages add (KVL).
**Q2.** Why do conductances add in parallel? **Answer:** One voltage, currents add (KCL).
**Q3.** A hotter copper coil: resistance up or down? **Answer:** Up. Metals have positive temperature coefficients.
**Q4.** Street-light energy metering unit? **Answer:** Kilowatt-hour (kWh).



### 1.5.8 Wires as equipotential nodes

Wires of negligible resistance join points at equal potential. Collapse each wire-connected group to one node before analysis. Chapter 1 nodal analysis already assumes this. A perfect short circuit is the limiting case: zero wire resistance, so the current is set entirely by the source EMF and the remaining loop resistance (unbounded for an ideal voltage source shorted directly). Real shorts have wire resistance. Worked Example 1.3 quantified wire resistance. Short-circuit currents are therefore finite and calculable. Protection sizing in Chapter 12 depends on that finiteness.

### 1.5.9 Two-loop Kirchhoff analysis

**Common trap:** reducing the parallel pair after computing total current (order matters). (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.15 — mesh currents (compact drill).**

**Problem:** Two meshes share 2 Ω. Mesh 1: 4 Ω own + 2 Ω shared, 24 V. Mesh 2: 6 Ω own + 2 Ω shared, 12 V aiding same circulation. Find I1, I2.

```
two meshes share [2 Ω]; mesh1: own [4 Ω] + 24 V; mesh2: own [6 Ω] + 12 V
aiding
both mesh currents clockwise; shared branch carries (i1 − i2)
```

Plan: two KVL equations, solve the 2×2 system.


**Answer:** `6I1 − 2I2 = 24`, `−2I1 + 8I2 = 12` → `I1 = 4.9091 A`, `I2 = 2.7273 A`; shared current `2.1818 A`. Opposing 12 V source: `I2 = −0.5455 A` (sign = true direction reversed).

**Engineering check:** Chapter 2 systematises this with matrices.
### 1.5.10 Source internal resistance `[Advanced Extension]`

Real sources sag under load: `V_terminal = E - I·r`. A 12 V battery of internal resistance 0.1 Ω feeding 11.9 A shows terminal voltage `12 - 1.19 = 10.81 V`. Short-circuit current is `E/r = 120 A`, which is why terminals are fused. Maximum power transfer (Chapter 2) occurs when load equals internal resistance. Efficiency at that point is only 50 percent. Power systems therefore operate far from matched condition by design. The transformer equivalent circuit (Chapter 8) is this same source model, refined.

### 1.5.11 Cells, EMF and terminal behaviour

A cell's EMF is its open-circuit voltage; its internal resistance converts part of that EMF into internal heat under load. Terminal voltage therefore sags linearly with current: `V = E − Ir`. Two measurements at different loads determine both E and r from simultaneous equations, which is the principle behind battery-condition tests. Short-circuit current `E/r` can reach hundreds of amperes even from small cells, which is why battery terminals are insulated and fused — a dropped spanner across a truck battery becomes a welding arc. Series cells add EMFs and internal resistances together; parallel identical cells keep the EMF and divide the internal resistance by the number of cells.

Unequal cells in parallel settle at the conductance-weighted mean EMF, `Eeq = (E1/r1 + E2/r2)/(1/r1 + 1/r2)` with `req = r1∥r2`, and circulate current between themselves even unloaded. Mixed groups trade voltage against capacity and current capability. State of charge moves both E and r, so a single-load test can mislead. Professional battery testers apply a standardised load near half the rated cranking amps and read voltage under that known stress. Chapter 9 generators obey the same terminal equation with armature resistance in the r role. The source model learned here returns throughout the book wearing different component costumes.

**Common trap:** sign of the shared-resistance terms in mesh equations (always −R_shared off-diagonal). (See also the Common Errors Clinic, Section 1.6.)

## 1.6 Common errors clinic

- **KCL sign chaos.** Pick entering positive once; never flip mid-node.
- **Voltage division with current source feeding.** Division formulas assume the stated topology. Re-derive when topology changes.
- **Forgetting heating.** Resistor values drift during measurements. Record temperature or keep currents modest.
- **Scalar KVL in AC-preview.** DC chapter only. AC loops are Chapter 4 phasor sums.


## 1.7 Chapter summary

- `v = iR`, `G = 1/R`, `R = ρl/A`, and `R2 = R1[1 + α(T2 - T1)]`.
- Series resistances add. Parallel conductances add.
- Voltage divides with resistance. Current divides against resistance.
- KCL: currents at a node sum to zero. KVL: voltages around a loop sum to zero.
- Mesh currents solve loops. Node voltages solve junctions.

## 1.8 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P1.1** A 48 V source feeds a 12 Ω resistor. Find the current and the power absorbed. `[A]`
- **P1.2** Find the resistance of 100 m of copper wire of 1 mm² cross-section. (Copper resistivity 1.72×10⁻⁸ Ω·m.) `[A]`
- **P1.3** A coil is 5 Ω at 20 °C with temperature coefficient 0.004 per °C. Find its resistance at 80 °C. `[A]`
- **P1.4** Limiting case: a 12 V source with 1 Ω series resistance feeds a variable load R. As `R → 0`, what do supply current and load voltage tend to? `[A]`
- **P1.5** Current enters the positive terminal of a resistor (passive sign convention). What is the sign of absorbed power, and why? `[A]`

**Section B — standard.**
- **P1.6** A 10 V source is applied across a 5 kΩ potentiometer track. The wiper is set 40% of the way from the grounded end, and a 10 kΩ load connects wiper to ground (loaded divider). Find the wiper voltage. `[B]`
### Tier B — Standard university mastery `[B]`

- **P1.7** A 12 A source feeds three resistors in parallel: 4 Ω, 6 Ω and 12 Ω. Find each branch current and verify KCL. `[B]`
- **P1.8** A 24 V source feeds 3 Ω and 6 Ω in series; the junction between them is tapped. Find the tap voltage above the bottom rail. `[B]`
- **P1.9** A single loop contains a 12 V source aiding, a 4 V source opposing, and 4 Ω and 6 Ω resistors in series. Find the loop current and the voltage across the 6 Ω resistor. `[B]`
- **P1.10** Two nodes A and B: a 20 V source feeds A through 5 Ω; 10 Ω connects A to B; 5 Ω connects B to ground; a 10 V source feeds B through 10 Ω. Find VA and VB. `[B]`
- **P1.11** A 48 V DC source feeds a 20 Ω load through 0.8 Ω of cable resistance. Find the load current, the load voltage, and the power wasted in the cable. `[B]`
- **P1.12** Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and an independent 5 V source opposing clockwise mesh-2 travel (a drop in the clockwise traversal), clockwise i2. Find i1 and i2. `[B]`

**Section C — extension.**
- **P1.13** Ladder design: a 24 V source feeds a 2 Ω series arm, a 6 Ω shunt arm to ground, a second 2 Ω series arm, and a 6 Ω load to ground. Find the load voltage, load current and load power, the source current, and the delivery efficiency. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P1.14** Derive the current-divider rule `I1 = Is·R2/(R1 + R2)` for two parallel resistors from KCL and Ohm's law. `[C]`
- **P1.15** A heater element rated 1000 W at 230 V (hot resistance) is connected to a 200 V supply. Find its hot resistance and the power drawn, stating the constant-resistance assumption. `[C]`
- **P1.16** Design a nichrome heater element (ρ = 1.1×10⁻⁶ Ω·m) of 2 m length for 8 Ω hot resistance. Find the required wire diameter. `[C]`
- **P1.17** Tellegen check (numeric): a 15 V source drives a 5 Ω load. Compute each branch's absorbed power with passive sign convention and show they sum to zero. `[C]`

- **P1.18** A 12 V source with 47 Ω series resistance feeds a nonlinear load `v = 30i + 500i^2` (v volts, i amperes). Find the operating current and load voltage from the load-line intersection. `[C]`
- **P1.19** Design a copper feeder: 15 m one-way, 8 A, 230 V, voltage drop at most 1 percent. Choose from 1.5, 2.5, 4 mm² (ρ = 1.72×10⁻⁸ Ω·m); state loop resistance, drop percent and heating for the choice. (Design practice: lighting feeders are usually held to about 3% drop and power feeders to about 5%; this problem imposes the tighter 1%.) `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE01-DCCIRCUIT](../06_BOOK_ASSETS/qrcodes/BEE01-DCCIRCUIT.png) **Ch1 quiz** — `BEE01-DCCIRCUIT` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE01-DCCIRCUIT

![BEE01-MESH](../06_BOOK_ASSETS/qrcodes/BEE01-MESH.png) **Two-mesh solver sim** — `BEE01-MESH` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE01-MESH


# Chapter 2 — DC Network Theorems and Systematic Analysis

Superposition (independent sources), Thevenin and Norton equivalents. — maximum power, source transformation, delta-star, reciprocity. `[Advanced Extension]` — dependent-source systems and graph concepts.

### Why This Matters

Utilities and circuit designers rarely control both sides of an interface: the grid feeds the load, the amplifier drives the speaker, the sensor feeds the converter. Theorem-based analysis respects that boundary by collapsing everything upstream into two terminal numbers, an open-circuit voltage and a resistance. Load behaviour, maximum power transfer, and even fault currents then follow from a two-element circuit anyone can solve on paper. Superposition adds the matching discipline for several sources at once. This modular thinking is how real systems are specified, bought, and debugged at their interfaces.

## 2.0 Why theorems exist

Mesh or nodal analysis (Chapter 1) always works. Theorems exist to shorten repeated work. A good theorem replaces a whole network by two numbers. Then changing one load resistor needs no fresh analysis. Every check in this chapter was verified with computer algebra.

## 2.1 Superposition and systematic analysis

### 2.1.1 Statement and rules

In a linear circuit, the response to several sources equals the sum of responses to each source acting alone. Three rules make the method safe. Rule one: deactivate every independent source except one. A voltage source becomes a short circuit. A current source becomes an open circuit. Rule two: dependent sources are never deactivated. They belong to the circuit, not to the excitation. Rule three: powers do not superpose. Superpose voltages and currents only. Compute power after summing, never before.

Superposition needs linearity. Resistors, inductors and capacitors are linear elements here. Diodes and saturated cores are not. Appendix A handles device nonlinearity separately.

**Structural proof (superposition).** Write every nodal equation of the circuit as one matrix equation `A·x = b`, where `x` collects the node voltages. Two facts do all the work. (1) The matrix `A` is built only from passive elements and dependent sources — resistors, and the coefficients that dependent sources contribute — because KCL at a node always has the form "(conductances)·(voltages)" for every branch that is not an independent source. (2) The right-hand side `b` is built only from the independent sources: each independent voltage source contributes its `V/R` terms, each independent current source its current. The sources enter `b` additively, so with several independent sources `b = b1 + b2 +...`, one contribution per source. The solution is `x = A^-1·b = A^-1·(b1 + b2 +...) = A^-1b1 + A^-1b2 +...`. Each term `A^-1bk` is exactly the solution with only source `k` active and the others deactivated (a shorted voltage source contributes nothing to `b`; an opened current source likewise). That is the whole proof, and it explains the method's rules in plain words: *independent sources take turns acting alone because they are the only things in `b`; dependent sources stay in every sub-circuit forever because they live inside `A`, never in `b`.* Note the subtlety the matrix makes obvious: an independent voltage source `v = Vs` is not itself a linear element (its graph is a horizontal line that does not pass through the origin) — superposition works anyway, because the source only shifts the right-hand side of a linear system.

### 2.1.2 Worked circuit used three times

Sections 2.1 to 2.4 reuse one circuit. Node `A` connects to a 12 V source through 2 Ω. Node `A` connects to a 6 V source through 1 Ω. Node `A` connects through a 4 Ω load to ground. All voltages are node-A-to-ground voltages.

Direct nodal analysis first. KCL at `A`: `(VA - 12)/2 + VA/4 + (VA - 6)/1 = 0`. Multiply by 4: `2VA - 24 + VA + 4VA - 24 = 0`. So `7 VA = 48` and `VA = 6.8571 V`. Load current is `VA/4 = 1.7143 A` downward.

**Worked Example 2.1 — superposition.**

**Problem:** Node A joins a 12 V source through 2 Ω and a 6 V source through 1 Ω, with a 4 Ω load from A to ground. Find VA by superposition.

```
node A to ground [4 Ω load]; A fed by 12 V (+) via [2 Ω] and by 6 V (+)
via [1 Ω]
superposition: (a) 12 V alone (6 V shorted), (b) 6 V alone (12 V
shorted)
```

Plan: solve each single-source sub-circuit, add node voltages.


**Solution:**

1. Equivalent load: `4 ∥ 1 = 0.8 Ω`.

```
Contribution: VA1 = 12 × 0.8/(2 + 0.8) = 3.4286 V
```

2. 6 V source alone (12 V source shorted): the 4 Ω load parallels the 2 Ω shorting path.

3. Equivalent load: `4 ∥ 2 = 1.3333 Ω`, that is `4/3 Ω` in fractions.

```
Contribution: VA2 = 6 × (4/3)/(1 + 4/3) = 3.4286 V
```

```
Sum: VA = 3.4286 + 3.4286 = 6.8571 V
```

**Engineering check:** This matches the direct nodal result exactly. ✓

![Figure 2.1: Chapter 2 running circuit (node A joins three branches)](../06_BOOK_ASSETS/figures/fig30_ch2_running_circuit.png)


### 2.1.3 Matrix formulation: nodal equations as Gv = i

Nodal analysis writes one KCL equation per node. Stacked, they form a linear system `Gv = i`: `G` is the conductance matrix (self-conductances on the diagonal, negative mutual conductances off it, for resistive networks), `v` the node-voltage vector, and `i` the vector of independent current-source injections. Gaussian elimination (Chapter 0, Section 0.5.2) solves the system by row operations that scale to large networks; Cramer's rule (Chapter 0, Section 0.5.1) is retained there for 2×2 systems only and is not used on matrices of this size.

Modified Nodal Analysis extends it with source currents as extra unknowns where a voltage source meets a node directly. The theorem content is identical: the matrix form is nodal analysis with the bookkeeping made explicit, and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).

**Common trap:** superposing powers of the sub-circuits — only voltages/currents superpose. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.2 — a conductance matrix built entry by entry, with a dependent source.**

**Problem:** Nodes A, B, C (ground is reference). A 12 V source reaches A through 2 Ω; A–B 3 Ω; B–C 4 Ω; B–ground 6 Ω; C–ground 5 Ω; A–ground 4 Ω. A dependent current source injects `0.05·VA` (amperes per volt) from ground into B. Write `Gv = i` and solve by Gaussian elimination.

```
nodes A, B, C above ground rail; C is reference-defined node network:
12 V (+)—[2 Ω]—A; A—B [3 Ω]; B—C [4 Ω]; B—gnd [6 Ω]; C—gnd [5 Ω]; A—gnd
[4 Ω]
dependent source: injects 0.05·VA from ground into node B
```

Plan: build G row by row — self-conductances on diagonal, −mutual off it.


**Solution:**

1. KCL at A (currents leaving positive): `(VA−12)/2 + VA/4 + (VA−VB)/3 = 0`, i.e. `1.0833VA − 0.3333VB = 6`.
2. KCL at B with the dependent injection entering: `(VB−VA)/3 + VB/6 + (VB−VC)/4 − 0.05VA = 0`, i.e. `−0.3833VA + 0.7500VB − 0.2500VC = 0`.
3. KCL at C: `−0.2500VB + 0.4500VC = 0`.
4. Stacked:

```
[ 1.0833  −0.3333   0     ] [VA]   [6]
[−0.3833   0.7500  −0.2500] [VB] = [0]
[ 0       −0.2500   0.4500] [VC]   [0]
```

Note `G12 = −0.3333 ≠ G21 = −0.3833`: the dependent source sits in row B only, so G loses the symmetry that passive reciprocal networks enjoy (G equals its transpose). Symmetry is a property to check, never an assumption.
5. Eliminate: from row 3, `VC = (0.25/0.45)VB = 0.5556VB`. Row 2 becomes `−0.3833VA + 0.6111VB = 0`, so `VB = 0.6273VA`. Row 1: `(1.0833 − 0.3333×0.6273)VA = 0.8742VA = 6`.
6. `VA = 6.86 V`, `VB = 4.31 V`, `VC = 2.39 V`.

**Engineering check:** Row audit: `1.0833(6.8631) − 0.3333(4.3050) = 6.000` ✓; `−0.3833(6.8631) + 0.7500(4.3050) − 0.2500(2.3917) = 0.000` ✓; `−0.2500(4.3050) + 0.4500(2.3917) = 0.000` ✓.


### 2.1.4 Supernode and supermesh analysis

**Common trap:** letting the dependent source break matrix symmetry without noticing the asymmetric entry. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.3 — supernode analysis.**

**Problem:** Node A connects to a 12 V source through 2 Ω and to ground through 8 Ω. Node B connects to ground through 6 Ω. A 4 V source connects directly between A and B (positive terminal at A). Find `VA` and `VB`.

```
node A fed by 12 V via [2 Ω], A-to-ground [8 Ω]; node B-to-ground [6 Ω]
4 V source connects A (+) to B directly — A and B form one supernode
```

Plan: supernode KCL around A+B together; the 4 V fixes VA − VB = 4.


**Solution:**

1. The voltage source ties the nodes: `VA − VB = 4` (supernode constraint). One KCL equation serves both nodes together, since the source current is internal to the pair.

2. Currents leaving the A∪B supernode: through 2 Ω toward the 12 V source `(VA − 12)/2`, through 8 Ω `VA/8`, through 6 Ω `VB/6`. Sum: zero (no independent source injects into the supernode).

3. Substitute `VB = VA − 4`: `(VA − 12)/2 + VA/8 + (VA − 4)/6 = 0`.

4. Multiply by 24: `12(VA − 12) + 3VA + 4(VA − 4) = 0`, so `19VA = 160` and `VA = 8.4211 V`; then `VB = 4.4211 V`.

**Engineering check:** Node currents: `(8.4211 − 12)/2 = −1.7895 A` (actually entering A from the 12 V branch), `8.4211/8 = 1.0526 A` leaving via 8 Ω, `4.4211/6 = 0.7368 A` leaving via 6 Ω; leaving total `1.7895 A` equals entering. ✓

**Common trap:** writing two KCL equations for a supernode instead of one combined equation plus VA−VB = 4. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.4 — supermesh analysis.**

**Problem:** Two meshes share a middle branch containing a 2 A current source directed downward. Mesh 1 (left) contains a 12 V source in its left arm, positive terminal at the top (a rise for clockwise mesh-1 travel), and a 2 Ω resistor in its top arm. Mesh 2 (right) contains a 4 Ω load in its right arm. Both mesh currents are clockwise. Find both mesh currents and the voltage across the current source.

```
two meshes share middle branch with 2 A source pointing DOWN
mesh1 clockwise left: 12 V rise; mesh2 right: supermesh around the
shared current source
```

Plan: supermesh KVL around the outside of the two meshes.


**Solution:**

1. Middle-branch current downward equals `i1 − i2` (mesh 1 descends it, mesh 2 ascends it). The source fixes it: `i1 − i2 = 2`.

2. The source voltage `Vm` (top positive) is unknown, so write one supermesh KVL combining both meshes (the source voltage cancels): going clockwise around the outer boundary, drops are `2·i1` (mesh-1 top) and `4·i2` (mesh-2 right arm), rise is 12 V: `2·i1 + 4·i2 = 12`.

3. From step 1, `i1 = i2 + 2`. Substitute: `2(i2 + 2) + 4·i2 = 12`, so `6·i2 = 8` and `i2 = 1.3333 A`; then `i1 = 3.3333 A`.

4. Source voltage from mesh 2 alone: `Vm = 4·i2 = 5.3333 V` (top positive).

**Engineering check:** Outer-boundary audit: drops `2 × 3.3333 + 4 × 1.3333 = 6.6667 + 5.3333 = 12 V` balance the source. ✓

**Common trap:** treating the shared current source as two independent mesh currents. (See also the Common Errors Clinic, Section 2.10.)

![Figure 2.2: Thevenin equivalent circuit (Vth in series with Rth)](../06_BOOK_ASSETS/figures/fig29_thevenin_equivalent.png)


## 2.2 Thevenin equivalent

### 2.2.1 Statement

Any linear two-terminal network behaves, at its terminals, exactly like:

```
one voltage source Vth in series with one resistance Rth
```

`Vth` is the open-circuit voltage at the terminals. `Rth` is the resistance seen from the terminals with independent sources dead. Dependent sources stay alive when `Rth` is measured. Here `I_sc` is the short-circuit current at the terminals. The general method is the external test source: deactivate the independent sources, leave any dependent sources active, apply a test voltage `vtest` at the terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The ratio `Rth = V_oc/I_sc` works only when `Isc ≠ 0`.

**Structural proof (Thevenin, by superposition and a test source).** Apply superposition at the port. (a) With the port open and the internal independent sources active, the terminal voltage is `V = Voc`. (b) Deactivate every independent source (voltage sources shorted, current sources opened) and draw an external test current `itest` out of the positive terminal: dependent sources stay active. By the passive sign convention, current leaving the positive terminal means the entering current is `−itest`, so the port voltage is `V = −Rth·itest`, where `Rth` is whatever resistance the deactivated interior presents — the external test-source method of Section 2.2.2. (c) Superpose (a) and (b): with the sources live and a load drawing current `I` from the port, `V = Voc − Rth·I`. That affine law is therefore derived, not assumed: `Vth = Voc` and `Rth` from step (b) reproduce every terminal pair the interior can produce, which is exactly the claim of Thevenin's theorem. Norton's form is the same line read as `I = Isc − V/Rth` with `Isc = Voc/Rth`. Substitution (Section 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.

### 2.2.2 Recipe

Step one: remove the load branch. Step two: find open-circuit voltage by nodal or mesh analysis. Step three: find `Rth` by deactivation, or by the external test-source method (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when dependent sources block deactivation. (`V_oc/I_sc` works only when `Isc ≠ 0`.) Step four: reconnect the load to `Vth` in series with `Rth` and solve one loop.

**Worked Example 2.5 — Thevenin equivalent of the Section 2.1 circuit.**

**Problem:** Remove the 4 Ω load. Find the Thevenin equivalent (Vth and Rth) at the load terminals.

```
running circuit of 2.1 with [4 Ω load] REMOVED: terminals A–ground open
Vth = open-circuit VA; Rth by deactivating independents (no dependent
sources here)
```

Plan: Voc first, then resistance seen from the open terminals.


**Solution:**

1. Open-circuit KCL: `(VA - 12)/2 + (VA - 6)/1 = 0`.

2. Multiply by 2: `VA - 12 + 2VA - 12 = 0`, so `3 VA = 24`.

```
Vth = 8 V
```

3. Resistance: kill both sources. From the terminals,

4. 2 Ω and 1 Ω appear in parallel.

```
Rth = 2 ∥ 1 = 0.6667 Ω
```

```
Load current: I = Vth/(Rth + 4) = 8/4.6667 = 1.7143 A
```

5. This matches Sections 2.1 direct analysis.

**Engineering check:** One division replaced a fresh nodal solution. ✓

**Common trap:** computing Rth with the load still attached. (See also the Common Errors Clinic, Section 2.10.)

## 2.3 Norton equivalent

### 2.3.1 Statement

The same network also behaves like:

```
one current source IN, in parallel with one resistance RN
```

`RN = Rth` always. `IN = Vth/Rth`, directed from the positive terminal out of the network. Thevenin and Norton forms are interchangeable. Choose the form matching the load connection. Series loads favour Thevenin. Parallel loads favour Norton.

**Worked Example 2.6 — Norton equivalent.**

**Problem:** From Worked Example 2.5, find the Norton equivalent of the same network.

```
same terminals as 2.5: Norton = current source IN from A to ground ∥ RN
= Rth
IN = Vth/Rth (short-circuit current)
```

Plan: convert the Thevenin pair just found.


**Solution:**

1. From Worked Example 2.5: `IN = 8/0.6667 = 12 A`, `RN = 0.6667 Ω`.

2. Current divider into the 4 Ω load:

```
I = 12 × 0.6667/(0.6667 + 4) = 1.7143 A
```

3. Third method, same answer.

**Engineering check:** Three independent routes agreeing is strong verification. ✓

**Common trap:** reversing Norton arrow direction (IN flows from A to ground through the parallel RN). (See also the Common Errors Clinic, Section 2.10.)

## 2.4 Source transformation

A voltage source `V` in series with `R` equals a current source `V/R` in parallel with `R`. The two forms are identical at their terminals. Transformation lets you move sources across a circuit to simplify it. Direction matters. The current source arrow points toward the positive terminal of the original voltage source.

**Worked Example 2.7 — transformation.**

**Problem:** 12 V in series with 2 Ω. Find the equivalent current source.

```
source transformation: [12 V source (+) in series 2 Ω] ≡ [current source
6 A into top node ∥ 2 Ω]
terminal behaviour identical; internal power differs
```

Plan: IN = V/R, parallel resistor unchanged.


**Solution:**

1. 12 V in series with 2 Ω becomes: current source `12/2 = 6 A` in parallel with 2 Ω.

2. Attach any load to both forms.

3. Terminal voltage and load current are identical.

**Engineering check:** Only the internal drawing differs. ✓

**Common trap:** equating internal dissipation of source-transformed equivalents (terminal-only equivalence). (See also the Common Errors Clinic, Section 2.10.)

## 2.5 Maximum power transfer

### 2.5.1 Condition and formula

With Thevenin source `Vth`, series `Rth`, load `RL`, load power is `P = Vth^2 RL / (Rth + RL)^2`. This is maximum when `RL = Rth`. Maximum load power is:

```
P_max = Vth² / (4 Rth)
```

**Worked Example 2.8 — maximum power.**

**Problem:** For the running circuit: `Vth = 8 V`, `Rth = 0.6667 Ω`. Find the load resistance for maximum power transfer and the maximum power.

```
Thevenin source Vth = 8 V, Rth = 0.667 Ω driving variable load RL to
ground
PL(RL) peaks where RL = Rth (efficiency then 50%)
```

Plan: match condition directly; power from the divider.


**Solution:**

1. Optimal load: `RL = 0.6667 Ω`.

```
Maximum power: P_max = 64 / (4 × 0.6667) = 24 W
```

2. *Warning:* efficiency at maximum power transfer is only 50 percent.

3. Half the generated power heats the source resistance.

4. Power systems therefore never operate at maximum transfer.

5. They operate for efficiency and regulation instead.

6. Maximum-power matching matters in small-signal electronics.

**Engineering check:** §2.10.3 contrasts match with efficient operation. ✓

**Common trap:** choosing RL = Rth for maximum *efficiency* — that condition gives 50% efficiency (max power). (See also the Common Errors Clinic, Section 2.10.)

## 2.6 Dependent sources `[Advanced Extension]`

A dependent (controlled) source value is set by another voltage or current. Examples are `k·Vx` voltage sources and `g·Vx` current sources. Dependent sources stay active during superposition and Thevenin deactivation. KCL or KVL writes itself once the controlling variable is expressed in node voltages. No new law is needed.

### 2.6.1 Thevenin with a dependent source `[Advanced Extension]`

Dependent sources block plain deactivation. The ratio `Rth = Voc/Isc` is valid only when `Isc ≠ 0`: with no independent source present both `Voc` and `Isc` are zero, and a balanced port can give `Voc = Isc = 0` even with live sources, so the ratio can be `0/0` — indeterminate, not a resistance.

The general method is the external test source: deactivate every independent source (voltage sources shorted, current sources opened), leave the dependent sources active, apply a test voltage `vtest` at the load terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The two worked examples immediately below apply this directly: first with an independent source present (cross-checked against direct nodal analysis), then with none at all, where `Voc/Isc` is `0/0` and only the test source survives.

**Worked Example 2.9 — dependent-source Thevenin.**

**Problem:** Node `A` receives 12 V through 3 Ω. A dependent current source draws `0.2 VA` from `A` to ground. Load is 6 Ω from `A` to ground. Find Vth and Rth at node A with the dependent source present.

```
node A fed by 12 V via [3 Ω]; dependent source draws 0.2·VA from A to
ground
load terminals A–ground; 6 Ω load shown dashed for the final step
```

Plan: open-circuit VA for Vth; test source (12 V killed) for Rth.


**Solution:**

1. Open circuit (load removed): `(V-12)/3 + 0.2V = 0` gives `Vth = 7.50 V`.

2. Short circuit: `VA = 0`, dependent source is zero, short current is `12/3 = 4 A`.

```
Rth = 7.5/4 = 1.875 Ω
```

3. Load current: `7.5/(1.875 + 6) = 0.9524 A`. Node voltage: `0.9524 × 6 = 5.7143 V`.

**Engineering check:** *Direct check:* KCL `(5.7143-12)/3 + 5.7143/6 + 0.2(5.7143) = -2.0952 + 0.9524 + 1.1429 = 0.0001` (rounding) ✓

**Common trap:** killing the dependent source when finding Rth — only independents are deactivated. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.10 — Thevenin resistance with no independent source at all.**

**Problem:** A port consists of a 10 Ω resistor from node A to ground, in parallel with a dependent current source directed from ground into A, value `0.2·VA`. There is no independent source anywhere. Find `Vth` and `Rth` at the port.

```
        A o----+
        |      |
       10Ω   ↑ 0.2·VA (into A)
        |      |
  gnd --+------+--
```

**Plan:** With no independent source, `Voc = 0` and `Isc = 0`, so `Voc/Isc` is `0/0` — useless. Apply a test voltage and measure the current it draws.

**Solution:**

1. `Vth = Voc = 0` (no independent source can lift the port; the zero state is a solution, and linearity makes it the only one).
2. Test source: apply `vtest` at A, kill nothing (there is nothing independent to kill), leave dependent source alive. KCL at A: currents leaving A sum to the injected `itest`: `vtest/10 = itest + 0.2·vtest`.
3. So `itest = vtest·(0.1 - 0.2) = -0.1·vtest`, and `Rth = vtest/itest = -10 Ω`.
4. *Cross-check by direct BVP:* connect a load `RL` drawing `VA/RL`. KCL: `VA/RL + VA/10 = 0.2·VA` → `VA(0.2 - 0.1 - 1/RL) = 0` → nonzero `VA` exists only if `RL = 10 Ω` exactly — the port behaves as a `0 V` source in series with `-10 Ω`, which presents exactly that singular load. ✓

**Engineering check:** the negative sign is physical, not a mistake: the dependent source pushes current *into* any external test source, so the port delivers power like an amplifier output in its active region (or an oscillator tank at threshold). A negative `Rth` means the linear model is an active device — handle load stability with care.

**Common trap:** deactivating the dependent source "to find Rth" gives `+10 Ω` — the resistance of a different, passive circuit that does not exist here.

## 2.7 Delta-star transformation

Three-terminal resistor groups appear as delta (Δ) or star (Y). Balanced groups convert by simple factors. Delta to star: divide each delta resistor by 3. Star to delta: multiply each star resistor by 3.

**Worked Example 2.11 — conversion both ways.**

**Problem:** A delta with three 30 Ω resistors. Find the equivalent balanced star.

```
delta: three [30 Ω] branches A–B, B–C, C–A (triangle)
→ star: three arms from centre N to A, B, C
```

Plan: balanced Δ→Y divides each branch by 3.


**Solution:**

1. Delta to star: `R_star = 30/3 = 10 Ω` per arm.

2. Conversely, a star of three 10 Ω resistors equals a delta of three 30 Ω resistors.

3. Terminal resistances agree in both directions by construction.

4. Unbalanced groups need the general formulas.

5. With delta branch impedances `ZAB`, `ZBC`, `ZCA` (branches AB, BC, CA), the equivalent star branches are `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(ZAB+ZBC+ZCA)`, `ZC = ZCA·ZBC/(ZAB+ZBC+ZCA)` — products sharing the corner, over the perimeter sum. Balanced check: all branches `Z` give `Z/3` per star arm, recovering step 2. (The balanced case is the one motor starting in Chapter 10 needs; the general form belongs in every unbalanced analysis and in Appendix C.)

**Engineering check:** Balanced limit `Z/3` per arm ✓ against step 2 (10 Ω star ↔ 30 Ω delta); the unbalanced corner-product form is verified by terminal resistances agreeing in both conversion directions. ✓

**Common trap:** dividing star→delta by 3 (it multiplies); direction of conversion matters. (See also the Common Errors Clinic, Section 2.10.)

## 2.8 Reciprocity, substitution and Tellegen: statements

**Substitution theorem.** Any branch can be replaced by a source of equal voltage (or current) without changing other branches.
It justifies replacing a load by its Thevenin source.

**Reciprocity theorem.** In a two-port with only resistors (and inductors/capacitors),
transfer impedance is equal in both directions: `z12 = z21`. Response at port 2 to excitation at port 1 mirrors the reverse experiment.

**Worked Example 2.12 — reciprocity check.**

**Problem:** T-network: series arm 2 Ω at port 1, shunt 3 Ω, series arm 5 Ω at port 2. Find the short-circuit current in each direction and verify reciprocity.

```
T-network: port1 (+)—[2 Ω]—node M—[5 Ω]—port2 (+); M-to-bottom-rail [3
Ω]
reciprocity test: drive one port with 12 V, short the other, compare Isc
both ways
```

Plan: solve each directional short-circuit test; currents must match.


**Solution:**

1. Forward drive: 12 V at port 1 with port 2 short-circuited. From the shunt node, the 3 Ω shunt stands in parallel with the 5 Ω arm into the short: `3×5/(3+5) = 1.875 Ω`.

2. Total current from the source: `12/(2 + 1.875) = 3.0968 A`.

3. Shunt-node voltage: `3.0968 × 1.875 = 5.8065 V`.

4. Short-circuit current through the 5 Ω arm: `Isc,f = 5.8065/5 = 1.1613 A`.

5. Reverse drive: 12 V at port 2 with port 1 short-circuited. The shunt-side parallel is now `3×2/(3+2) = 1.2 Ω`.

6. Total current: `12/(5 + 1.2) = 1.9355 A`.

7. Shunt-node voltage: `1.9355 × 1.2 = 2.3226 V`.

8. Short-circuit current: `Isc,r = 2.3226/2 = 1.1613 A`.

9. Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer admittance `Isc/12 = 0.0968 S` is identical in the two directions, exactly as reciprocity requires. Naming matters: this short-circuit experiment measures the transfer admittance `y21`, so the equality proved here is `y12 = y21`. The open-circuit statement `z12 = z21` is the same reciprocity in the inverted parameter set, equivalent only when both sets exist — i.e. when the Y matrix is invertible (non-zero determinant) so that `Z = Y^-1` can be formed at all.

**Engineering check:** The shared 3 Ω arm is the only coupling path between the ports, which is why the two directions must agree. ✓


**Tellegen's theorem (the topological form).** Take any graph. Take *any* set of branch voltages `{v_k}` that satisfies KVL on that graph, and *any* set of branch currents `{i_k}` that satisfies KCL on the *same* graph. Then `Σ v_k·i_k = 0` — identically, whatever elements sit in the branches, and even if the voltages come from one circuit at time `t1` and the currents from a completely different circuit at time `t2`. Only the two laws, never the element laws, are used. **Corollary (power conservation):** set `t1 = t2` on the real circuit, so every `v_k·i_k` is a genuine branch absorbed power, and the theorem becomes ordinary instantaneous power balance: total absorbed power is zero at every instant. Three-line audit that catches sign errors faster than any other check: (1) list every branch absorbed power with passive signs; (2) sum them; (3) if the sum is not zero, a sign is wrong somewhere — find it before doing anything else. Section 2.9.1 audits the Section 2.1 circuit this way numerically.

**Common trap:** comparing short-circuit currents from different test voltages without normalising. (See also the Common Errors Clinic, Section 2.10.)

## 2.9 Choosing a method `[Advanced Extension]`

| Situation | Fastest safe method |
|---|---|
| One load variable, repeated trials | Thevenin equivalent |
| Many parallel branches at one node | Nodal analysis |
| Planar ladder / few windows | Mesh analysis |
| Several independent sources only | Superposition |
| Dependent sources present | Nodal or mesh, then test-source `Rth = vtest/itest` if Thevenin needed |
| Balanced three-terminal group | Delta-star conversion |

Graph viewpoint (extension, named only): branches and nodes form a graph, and every KVL/KCL equation of this chapter is a row of a tie-set (fundamental-loop) or cut-set matrix built from that graph. Simulator software assembles and factorises exactly those matrices; the hand methods above are their small transparent cases. Matrix construction from graphs belongs to advanced network theory and is not worked here.


### 2.9.1 Tellegen balance numerically

Section 2.1 circuit power audit (values from Worked Example 2.1): 12 V source delivers `12 × 2.5714 = 30.9 W`. Absorbed: 2 Ω resistor 13.2 W, 4 Ω load 11.8 W, 1 Ω resistor 0.7347 W, 6 V source absorbs 5.1429 W (node voltage `VA = 6.8571 V` exceeds the 6 V emf, reversing the branch current into its positive terminal). Total absorbed: `13.2 + 11.8 + 0.7347 + 5.1429 = 30.9 W` (rounding). Generation equals absorption. Tellegen's theorem is bookkeeping with teeth. Use it to catch sign errors before they become design errors.

### 2.9.2 Maximum-power curve shape

For `Vth = 20 V`, `Rth = 8 Ω`: `RL = 4 Ω` gives `P = 400×4/12^2 = 11.1111 W`. `RL = 8 Ω` gives `12.5 W` (peak). `RL = 16 Ω` gives `11.1111 W`. The curve is symmetric on a log-resistance axis. Half-maximum loads sit well away from match. Efficiency at match is 50 percent. Away from match, efficiency rises toward 100 percent for large loads while delivered power falls. Choose operating points by purpose: signal matching or power efficiency.

### 2.9.3 Pioneer spotlight: Kirchhoff

Gustav Kirchhoff (1824–1887) stated the junction and loop laws in 1845 as a student. He was twenty-one. KCL is charge conservation at a node. KVL is not energy conservation: it is the conservative-field statement `∮E·dl ≈ 0` round a lumped loop (Section 1.4.2), and power balance follows only when both laws hold together. Every simulator, including the companion sims in this book, solves his equations millions of times per second. The rules have needed no correction since.

### 2.9.4 Concept check

**Q1.** Norton resistance versus Thevenin resistance? **Answer:** Always equal.
**Q2.** Source transformation changes terminal behaviour? **Answer:** No. Identical externally.
**Q3.** Reciprocity requires which elements? **Answer:** Linear bilateral elements (R, L, C); dependent sources break it.
**Q4.** Fastest method for repeated load trials? **Answer:** Thevenin equivalent.

### 2.9.5 Problem-solving strategy

1. Count nodes and meshes before calculating anything.
2. Choose the theorem the question wording hints at.
3. Simplify series-parallel parts first; they shrink every later step.
4. Keep fractions symbolic until the final substitution.
5. Verify with KCL at one node and power balance at the end.
Power balance is the classic trap and the student's best audit. Total generated power must equal total absorbed power, to rounding. If it does not, an arithmetic slip exists. Find it before moving on.

### 2.9.6 Two-port networks `[Advanced Extension]`

A two-port (quadripole) describes any network by its port voltages and currents without opening the box: `V1, I1` at the input pair, `V2, I2` at the output pair (both currents defined *entering* the top terminal of their port). Four parameter sets characterise it; choose by which pair of variables is easiest to impose in the lab:

| Set | Equations | Measure by | Does not exist when |
|---|---|---|---|
| Z (impedance) | `V1 = Z11·I1 + Z12·I2`, `V2 = Z21·I1 + Z22·I2` | open-circuit tests (`I2 = 0`, then `I1 = 0`) | the two port currents cannot be chosen independently (single series element: always `I1 = −I2`) |
| Y (admittance) | `I1 = Y11·V1 + Y12·V2`, `I2 = Y21·V1 + Y22·V2` | short-circuit tests | the two port voltages cannot be chosen independently (single shunt element forces `V1 = V2`) |
| h (hybrid) | `V1 = h11·I1 + h12·V2`, `I2 = h21·I1 + h22·V2` | input shorted, output open | one test is impractical (impedance too high/low) |
| ABCD (chain) | `V1 = A·V2 − B·I2`, `I1 = C·V2 − D·I2` | cascading sections | rarely; preferred for cascaded stages |

The existence column is the insight beginners miss: a single series resistor `R` between the ports has **no Z matrix** (you cannot impose `I1` and `I2` independently, since KCL forces `I2 = −I1`), but it has Y (`Y11 = Y22 = 1/R`, `Y12 = Y21 = −1/R`) and ABCD. A single shunt resistor has the mirror problem: **no Y matrix**, but Z and ABCD exist. Always ask which tests the network physically allows before choosing parameters. Reciprocity (linear bilateral elements) appears as `Z12 = Z21` and `Y12 = Y21` simultaneously whenever both sets exist.

**Worked Example 2.13 — Z and Y of a T-network, terminated.**

**Problem:** T-network: 2 Ω series arm at port 1, 3 Ω shunt arm, 5 Ω series arm at port 2. (a) Find Z parameters. (b) Invert to Y and verify reciprocity in both sets. (c) Terminate port 2 in 6 Ω, drive port 1 with 24 V. Find loaded input impedance, input current, output voltage and gain.

```
 port1 o--+--2Ω--+---+--5Ω--+--o port2
          |      |   |       |
         [+]    3Ω  [V]     6Ω load (part c)
          |      |   |       |
 port1 o--+------+---+-------+--o port2
```

**Plan:** Open-circuit tests give Z directly from the topology; invert the 2×2 for Y; terminate with the standard input-impedance formula, then verify by direct circuit currents.

**Solution:**

1. Output open (`I2 = 0`): all of `I1` flows in the 2 Ω and 3 Ω arms, so `V1 = (2 + 3)·I1` → `Z11 = 5 Ω`. The shunt voltage is `V2 = 3·I1` → `Z21 = 3 Ω`.
2. Input open (`I1 = 0`): symmetrically `Z22 = 3 + 5 = 8 Ω`, `Z12 = 3 Ω`. Reciprocity: `Z12 = Z21 = 3 Ω` ✓.
3. `det(Z) = 5×8 − 3×3 = 31`. `Y = Z^-1 = (1/31)·[[8, −3], [−3, 5]]`: `Y11 = 0.258 S`, `Y12 = Y21 = −0.0968 S`, `Y22 = 0.161 S`. Reciprocity in Y: `Y12 = Y21` ✓ (the same physical symmetry, inverted).
4. Terminated (`RL = 6 Ω`): `Zin = Z11 − Z12^2/(Z22 + RL) = 5 − 9/14 = 4.36 Ω`. Input current `I1 = 24/4.357 = 5.51 A`.
5. Shunt-node voltage: `24 − 2×5.508 = 12.98 V`. Output loop current (5 Ω + 6 Ω): `12.98/11 = 1.18 A`, so `V2 = 1.180×6 = 7.08 V`. Loaded gain `V2/V1 = 7.08/24 = 0.295`, versus the open-circuit gain `Z21/Z11 = 3/5 = 0.6`: the load drags the gain down by more than half.

**Engineering check:** power in: `24 × 5.508 = 132.2 W`. Absorbed: `2×5.508^2 + 3×(12.98/3)^2 + 5×1.180^2 + 6×1.180^2 = 60.7 + 56.2 + 6.97 + 8.36 = 132.2 W` ✓.

**Common trap:** quoting `Z21/Z11 = 0.6` as "the gain" without naming the termination. A two-port gain is meaningless until the load is stated.

**Common trap:** quoting Z21/Z11 = 0.6 as the loaded gain — gain is meaningless without the termination. (See also the Common Errors Clinic, Section 2.10.)

## 2.10 Common errors clinic

- **Deactivating dependent sources.** They stay. Always.
- **Superposing power.** Currents and voltages superpose; squares do not.
- **Thevenin resistance by deactivation with dependent sources.** Use the external test source (`Rth = vtest/itest`); `V_oc/I_sc` works only when `Isc ≠ 0`.
- **Maximum power everywhere.** Power systems optimise efficiency and regulation instead.
- **Delta-star on unbalanced groups with ÷3.** Balanced shortcut only. Unbalanced needs full formulas.


## 2.11 Chapter summary

- Superposition sums responses to independent sources acting alone. Power never superposes.
- Thevenin: `Vth` open-circuit volts in series with `Rth`. Norton: `IN = Vth/Rth` in parallel.
- Source transformation swaps series-voltage and parallel-current forms freely.
- Maximum power: `RL = Rth`, `P_max = Vth^2/(4Rth)`, efficiency only 50 percent.
- Dependent sources stay alive in every theorem. Use the external test source (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when deactivation fails; `Rth = V_oc/I_sc` works only when `Isc ≠ 0`.
- Balanced delta to star divides by 3. Star to delta multiplies by 3.

## 2.12 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P2.1** A 20 V source feeds a 10 Ω load through 5 Ω. Find load current and load voltage. `[A]`
- **P2.2** Find the current when 10 V feeds 4 Ω and 6 Ω in series. `[A]`
- **P2.3** Transform an 18 V source in series with 3 Ω into Norton form. State `IN` and the parallel resistance. `[A]`
- **P2.4** Limiting case: a port's Rth → 0. What does the port behave like, and what happens to the current into a short circuit? `[A]`
- **P2.5** In superposition sub-circuits, why do dependent sources stay active in every sub-circuit while independent sources are deactivated one at a time? `[A]`

**Section B — standard.**
- **P2.6** A 24 V source feeds a node through 6 Ω. The node has a removable 3 Ω resistor to ground. Find the Thevenin equivalent seen by that resistor. `[B]`
### Tier B — Standard university mastery `[B]`

- **P2.7** Find the Thevenin equivalent at terminals A–B: a 18 V source feeds A through 6 Ω; a 4 Ω resistor connects A to B; a dependent current source `0.25·VA` (VA = terminal voltage) flows from A to B. Find Vth and Rth. `[B]`
- **P2.8** A 30 V source feeds a node through 3 Ω; the node has 6 Ω to ground. Find the node voltage. `[B]`
- **P2.9** Using single-source analysis, find the node voltage where 9 V feeds through 2 Ω a node with 4 Ω to ground. `[B]`
- **P2.10** A balanced star has three 10 Ω resistors. Find the equivalent balanced delta. `[B]`
- **P2.11** Three-source superposition: node A receives 12 V through 2 Ω and 6 V through 1 Ω; a 3 A source directed into A; load 4 Ω from A to ground. Find VA by nodal equation (superposition sum). `[B]`
- **P2.12** Node A joins a 20 V source through 4 Ω and a 10 V source through 2 Ω, with a 5 Ω load from A to ground. Find VA by superposition. `[B]`
- **P2.13** Reciprocity numeric: T-network with 1 Ω (port-1 arm), 4 Ω shunt, 9 Ω (port-2 arm). With 8 V driving port 1 (port 2 open), find the open-circuit voltage at port 2; repeat reversed (8 V at port 2) and compare transfer impedances. (Reciprocity equates transfer impedances, not voltage gains: the two voltage ratios differ because the port arms differ.) `[B]`

**Section C — extension.**
- **P2.14** A network has `Vth = 12 V` and `Rth = 8 Ω`. Find the maximum load power and the optimal load. `[C]`
- **P2.15** Node `A` receives 15 V through 5 Ω, has 10 Ω to ground, and a dependent current source drawing `VA/8` amperes to ground. Find `VA`. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P2.16** Nodes A and B: A connects to ground through 5 Ω; B through 5 Ω; a 10 V source connects directly between A (positive) and B; a 12 V source feeds A through 3 Ω. Find VA and VB (supernode). `[C]`
- **P2.17** A one-port has a 10 Ω resistor in parallel with a dependent current source `0.2·V` directed upward (V = port voltage), opposing a test source. No independent sources. Find Rth by the test-source method and comment on Voc/Isc. `[C]`
- **P2.18** Derive the maximum-power condition RL = Rth for a DC Thevenin source by differentiating `PL = Vth^2·RL/(Rth + RL)^2` with respect to RL. `[C]`
- **P2.19** Design: a source has Vth = 20 V, Rth = 2 Ω. Choose RL for at least 90% delivery efficiency; find RL and the delivered power at that choice. `[C]`
- **P2.20** Two meshes share 3 Ω. Mesh 1: 10 V source (rise aiding clockwise travel), own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and a dependent voltage source `2·i1` opposing clockwise mesh-2 travel, clockwise i2. Find i1 and i2. `[C]`

- **P2.21** Terminals at node A: 10 V reaches A through 4 Ω; a dependent current source draws `0.2·VA` from A to ground. Find Vth and Rth (test-source method), and the current in a 5 Ω load. `[C]`
- **P2.22** T two-port (series 1 Ω, shunt 2 Ω, series 2 Ω) terminated in 4 Ω, driven at port 1 by 12 V. Find loaded input impedance, voltage gain V2/V1, V2 and I1. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE02-THEOREM](../06_BOOK_ASSETS/qrcodes/BEE02-THEOREM.png) **Ch2 quiz** — `BEE02-THEOREM` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE02-THEOREM

![BEE02-THEVENIN](../06_BOOK_ASSETS/qrcodes/BEE02-THEVENIN.png) **Thevenin explorer sim** — `BEE02-THEVENIN` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE02-THEVENIN


# Chapter 3 — Energy Storage and Transient Response

RC and RL step/natural response, initial conditions. — series/parallel RLC regimes. `[Advanced Extension]` — complete-response bookkeeping and critical-damping design.

### Why This Matters

Steady-state formulas describe circuits that have forgotten how they got there, but hardware lives in the transition. Breakers, relay contacts, and power transistors survive or fail in the first milliseconds after switching, when inductor current and capacitor voltage, which cannot change instantly, force voltage spikes, inrush currents, and energy dissipation that steady-state theory never predicts. First-order transient templates turn those milliseconds into computable exponentials with one time constant each. Designing clamps, snubbers, and discharge paths is designing for this interval, and Chapter 3 builds the tools before later chapters need them.

## 3.0 Storage elements remember

An inductor stores energy in its magnetic field: `w_L = (1/2) L i_L^2`. A capacitor stores energy in its electric field: `w_C = (1/2) C v_C^2`.
**Physical picture first.** A capacitor stores energy in an electric field (`(1/2)·C·v^2`). Pushing extra charge onto its plates raises the voltage, just as pumping water into a rigid tank raises the water level — and a tank's level cannot jump in zero time, because water must actually flow through the pipe. The capacitor voltage is that water level: finite currents change it only gradually. An inductor stores energy in a magnetic field (`(1/2)·L·i^2`). Its current is like the speed of a heavy flywheel: torque (voltage) changes the speed steadily, but no finite torque instantly spins a flywheel from rest to full speed. Where the analogies stop: a tank's level is one number, but a capacitor's charge can also be removed by an impulse current (Section 3.5.7) — the water analogy then needs an impossibly large pipe flow in zero time, which is exactly the degenerate case the `q`/`λ` conservation laws handle. Keep the tank and flywheel for every ordinary circuit; switch to charge/flux bookkeeping only when the topology offers no resistive path to control the change.

Stored energy cannot jump in zero time with finite power. Therefore inductor current and capacitor voltage are continuous in every non-degenerate circuit — one containing a resistive path that controls the rate of change. The deeper laws behind the exception are charge and flux-linkage conservation: round a loop containing only capacitors and voltage sources, charge is trapped on the isolated plate sets (`q(0+) = q(0−)`); round a cut-set containing only inductors and current sources, flux linkage is trapped (`λ(0+) = λ(0−)`).

In those degenerate topologies an impulse redistributes charge or flux in zero time and `vC` or `iL` jumps — Worked Example 3.15 is exactly that case, and Section 3.4.4 flags it before any matrix form is trusted. Every ordinary transient in this chapter follows from continuity; every singular one follows from `q`/`λ` conservation instead.

Two constitutive laws govern the elements:

```
inductor:    v_L = L di_L/dt
capacitor:   i_C = C dv_C/dt
```

Kirchhoff's laws (Chapter 1) plus these two laws give one differential equation per independent storage element. Chapter 0, Sections 0.8 and 0.9, taught how to solve those equations. This chapter applies the recipes to circuits.
**Zero-input / zero-state view, and how it regroups.** Every complete response splits as `x(t) = ZIR + ZSR`: the zero-input response (initial stored energy alone, independent sources dead) plus the zero-state response (source drive acting from rest). For a first-order circuit settling to `x_final` they are, explicitly: `ZIR = x(0+)·e^(−t/τ)` and `ZSR = x_final·(1 − e^(−t/τ))`. Their sum regroups into the forced-plus-natural form used all chapter: `x(t) = x_final + (x(0+) − x_final)·e^(−t/τ)` — the exponential's amplitude is `(x(0+) − x_final)`, not `x(0+)` alone, which is the single most common slip in this chapter. Superposition (Chapter 2) licenses the split; second-order circuits below are read the same way, with the regrouping done by matching initial conditions on each part.

## 3.1 RC circuits: charging and discharging

### 3.1.1 Charging from rest

A source `Vs` charges capacitor `C` through resistor `R`. KVL gives `RC dv_C/dt + v_C = Vs`. Written as `dv_C/dt = (Vs − v_C)/(RC)`, separation of variables `dv_C/(Vs − v_C) = dt/(RC)` — this chapter's own integration — gives the Chapter 0 standard shape `x_final + (x(0+) − x_final)e^(−t/τ)`, specialised below. Time constant is `τ = RC`. With `v_C(0) = 0`:

```
v_C(t) = Vs (1 - e^(-t/τ))
i_C(t) = (Vs/R) e^(-t/τ)
```

At `t = 0` the capacitor acts like a short circuit. Current is maximal: `Vs/R`. At large `t` the capacitor acts like an open circuit. Current falls to zero. Voltage rises to `Vs`.

**Worked Example 3.1 — RC charging.**

**Problem:** `Vs = 10 V`, `R = 2 kΩ`, `C = 100 µF`, initially uncharged. Find the time constant and the capacitor voltage response vC(t).

```
Vs = 10 V (+)---[R = 2 kΩ]---+ node top; C = 100 µF from top node to
ground
switch closes at t = 0; i_C enters + plate (passive sign)
```

Plan: τ = RC; vC rises 0 → Vs exponentially.


**Solution:**

1. Time constant: `τ = 2000 × 100×10^-6 = 0.2 s`.

2. Initial charging current: `10/2000 = 0.005 A = 5 mA`.

3. Voltage after one time constant: `10(1 - e^-1) = 6.3212 V`.

**Engineering check:** After five time constants (1 s) the capacitor is essentially full. ✓

![Figure 3.1: RC charging transient](../06_BOOK_ASSETS/figures/fig04_rc_charging.png)


### 3.1.2 Natural discharge

With the source disconnected, the capacitor empties through `R`:

```
v_C(t) = V0 e^(-t/τ)
τ = RC
```

**Common trap:** jump conditions: vC(0+) = vC(0−) = 0 here; do not restart the clock with a fresh τ mid-flight. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.2 — RC discharge.**

**Problem:** `C = 47 µF`, `R = 1 kΩ`, initial voltage 12 V. Find the time constant and the discharge voltage vC(t).

```
capacitor C = 47 µF initially at 12 V discharges through R = 1 kΩ to
ground
no source; vC(0) = 12 V decays with τ = RC
```

Plan: source-free decay `vC(0+)·e^(−t/τ)`.


**Solution:**

1. `τ = 1000 × 47×10^-6 = 0.047 s`.

2. After one time constant: `v_C = 12 e^-1 = 4.4146 V`.

**Engineering check:** Each additional `τ` multiplies the remainder by `e^-1 ≈ 0.3679`. ✓

**Common trap:** sign of discharge current vs passive sign (i leaving + plate is negative absorbed). (See also the Common Errors Clinic, Section 3.6.)

![Figure 3.2: RL current rise](../06_BOOK_ASSETS/figures/fig05_rl_rise.png)


## 3.2 RL circuits

### 3.2.1 Current rise from rest

A source `Vs` drives inductor `L` through resistor `R`. KVL gives `L di_L/dt + R i_L = Vs`. Written as `di_L/dt = (Vs − R·i_L)/L`, separation of variables `di_L/(Vs − R·i_L) = dt/L` integrates (left side `−(1/R)·ln(Vs − R·i_L)`) to `i_L(t) = (Vs/R)(1 − e^(−Rt/L))` with `i_L(0) = 0` — the dual of the RC integration in Section 3.1.1. Time constant is `τ = L/R`. With `i_L(0) = 0`:

```
i_L(t) = (Vs/R) (1 - e^(-t/τ))
```

Dual behaviour to the RC case appears. At `t = 0` the inductor acts like an open circuit. At large `t` it acts like a short circuit (its winding resistance aside).

**Worked Example 3.3 — RL charging.**

**Problem:** `Vs = 20 V`, `R = 5 Ω`, `L = 0.5 H`, initially de-energised. Find the time constant and the charging current iL(t).

```
Vs = 20 V (+)---[R = 5 Ω]---[L = 0.5 H]---+ back to (−)
switch closes at t = 0; iL clockwise, initially zero
```

Plan: τ = L/R; current rises 0 → Vs/R.


**Solution:**

1. Time constant: `τ = 0.5/5 = 0.1 s`.

2. Final current: `20/5 = 4 A`.

3. Current after one time constant: `4(1 - e^-1) = 2.5285 A`.

4. Initial rate of rise: `di/dt at 0 = Vs/L = 40 A/s`.

**Engineering check:** Computer algebra verified that this `i_L(t)` satisfies the circuit equation exactly (residual zero). ✓

![Figure 3.3: Series RLC ringdown](../06_BOOK_ASSETS/figures/fig06_series_rlc_ringdown.png)


### 3.2.2 Combining inductors and capacitors

Inductors combine like resistors when they share current (series) or voltage (parallel): series inductors aiding give `Leq = L1 + L2 + 2M` when coupled (`L1 + L2` if uncoupled), opposing `Leq = L1 + L2 − 2M` (mutual term M, Chapter 7). Parallel inductors give `1/Leq = 1/L1 + 1/L2` (uncoupled).

Capacitors combine in the dual way: parallel shares voltage, so `Ceq = C1 + C2`; series shares charge, so `1/Ceq = 1/C1 + 1/C2`. The pairing is worth memorising as a table: inductors in series add like resistors in series; capacitors in series combine reciprocally like resistors in parallel — because the shared variable, not the element, decides.

**Common trap:** using τ = L/R with R including the source's internal resistance. (See also the Common Errors Clinic, Section 3.6.)

## 3.3 Non-zero initial energy and complete response

Real switching rarely starts from rest. Continuity fixes the starting value. The standard shape (Chapter 0, Section 0.8) then needs only the final value.

```
x(t) = x_final + (x(0+) - x_final) e^(-t/τ)
```

Continuity says `v_C(0+) = v_C(0-)` and `i_L(0+) = i_L(0-)`. Find `x(0-)` from the pre-switch steady circuit. Find `x_final` from the post-switch steady circuit. Find `τ` from the resistance seen by the storage element after switching.

**Worked Example 3.4 — charging from a part-charged state.**

**Problem:** Source 15 V charges `C = 10 µF` through `R = 1 kΩ`, initial capacitor voltage 5 V. Find the time constant and the capacitor voltage response vC(t).

```
15 V source (+)---[1 kΩ]---+ top node; C = 10 µF to ground, vC(0−) = 5 V
complete response: forced 15 V plus decaying (5 − 15) term
```

Plan: template with x(0+) = 5 V, x(∞) = 15 V.


**Solution:**

1. Time constant: `τ = 1000 × 10×10^-6 = 0.01 s`.

```
Response: v_C(t) = 15 + (5 - 15) e^(-t/0.01) = 15 - 10 e^(-100t) V
```

2. At one time constant: `v_C = 15 - 10 e^-1 = 11.3 V`.

**Engineering check:** *Check limits:* at `t = 0` the formula gives 5 V ✓. As `t` grows it tends to 15 V ✓

### 3.3.1 Time constant from the terminals `[Advanced Extension]`

The resistance in `τ = RC` or `τ = L/R` is the Thevenin resistance seen by the storage element (Chapter 2). Kill independent sources, then measure resistance from the element's terminals. Dependent sources stay alive, so use a test source if deactivation is unclear.

**Common trap:** x(0+) is 5 V, not zero — the template needs the actual initial state. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.5 — resistance seen by a capacitor.**

**Problem:** From a capacitor's terminals, 2 kΩ and 3 kΩ both lead to killed sources. Find the resistance seen by the capacitor and the time constant with `C = 10 µF`.

```
capacitor removed; resistance seen from its two terminals:
[2 kΩ] to killed source 1 and [3 kΩ] to killed source 2 (topology per
full text)
```

Plan: kill independents, combine the two resistors as wired.


**Solution:**

1. Seen resistance: `2000 ∥ 3000 = 1200 Ω`.

```
With C = 10 µF: τ = 1200 × 10×10^-6 = 0.012 s
```

**Engineering check:** The parallel combination, not the larger resistor, sets the speed. ✓

**Common trap:** Rseen must be seen from the capacitor terminals with sources killed, not the main-loop R. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.6 — a dependent source changes the time constant.**

**Problem:** Node A holds capacitor `C = 10 µF` to ground. A 2 kΩ resistor feeds A from a source (killed for the time-constant test). A dependent current source draws `0.25×10^-3·VA` amperes from A to ground. Find `τ` seen by the capacitor.

```
node A: C = 10 µF to ground; [2 kΩ] from A toward killed source
dependent source draws 0.25×10⁻³·VA from A to ground (alive during test)
```

Plan: test source at A gives Rseen; τ = Rseen·C.


**Solution:**

1. Test source at A's terminals (independent source killed, dependent source alive — the Section 3.3.1 rule): apply `Vtest`, read drawn current `Itest = Vtest/2000 + 0.25×10^-3·Vtest`.
2. `Itest/Vtest = 0.50×10^-3 + 0.25×10^-3 = 0.75×10^-3 S`, so `Rseen = 1/(0.75×10^-3) = 1333.3 Ω` — the dependent source acts as an extra 0.25 mS leaving conductance in parallel.
3. `τ = Rseen·C = 1333.3 × 10×10^-6 = 13.33 ms`, against the 20 ms the 2 kΩ resistor alone would suggest.

**Engineering check:** Dependent sources enter `Rseen` through the test-source conductance, never by deactivation — deactivating them here would overstate `τ` by 50 percent. ✓

**Common trap:** forgetting the dependent source changes Rseen (here from 2 kΩ to 1.33 kΩ). (See also the Common Errors Clinic, Section 3.6.)

## 3.4 Series and parallel RLC: source-free response

### 3.4.1 Series RLC

A series loop of `R`, `L`, `C` with initial energy obeys:

```
L d²q/dt² + R dq/dt + q/C = 0
(q = capacitor charge, i = dq/dt)
α = R/(2L)
ω0 = 1/√(LC)
ωd = √(ω0² - α²)  when α < ω0
```

Regimes follow Chapter 0, Section 0.9. Underdamped current has the form `i(t) = e^(-αt) (A1 cos ωd t + A2 sin ωd t)`. Two initial values fix `A1` and `A2`. Continuity gives `v_C(0+)` directly. KVL at `t = 0+` gives `di/dt(0+)`.

**Worked Example 3.7 — underdamped series ring-down.**

**Problem:** Loop: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, ω0, ωd and the ring-down current i(t).

```
series loop: [R = 20 Ω]—[L = 0.1 H]—[C = 100 µF]— back to start
initial vC = 10 V, i(0) = 0; ring-down current i clockwise
```

Plan: α vs ω0 decides underdamped; match i(0), vC(0).


**Solution:**

1. Damping and natural frequency first; the two initial conditions then fix the ring-down coefficients:

```
α = 20/(2×0.1) = 100 s^-1
```

```
ω0 = 1/√(0.1 × 100×10^-6) = 316 rad/s
```

```
ωd = √(316² - 100²) = 300 rad/s. Underdamped
```

```
KVL at t = 0+: L di/dt + R i + v_C = 0 gives di/dt(0+) = -10/0.1 = -100
A/s
```

```
With i(0) = 0, write i(t) = A e^(-100t) sin(300t)
```

2. Slope at zero: `A × 300 = -100`, so `A = -0.3333 A`.

```
At t = 5 ms: i = -0.3333 × e^-0.5 × sin(1.5) = -0.2017 A
```

3. The negative sign means current flows opposite to the passive reference direction in the KVL above (into the capacitor's positive plate) — physically, the capacitor is discharging.

**Engineering check:** Energy sloshes between `L` and `C` while `R` removes it. ✓

**Derivation (characteristic equation).** For the source-free series RLC loop, KVL gives `L·di/dt + R·i + (1/C)∫i dt = 0`; differentiating once: `i'' + (R/L)·i' + (1/LC)·i = 0`. Writing `2α = R/L` and `ω0^2 = 1/(LC)` gives the standard form `s^2 + 2αs + ω0^2 = 0` for trial solutions `e^(st)`. The roots `s = −α ± √(α^2 − ω0^2)` select the regime: real distinct roots (α > ω0) overdamped, repeated root (α = ω0) critically damped, complex pair (α < ω0) underdamped. Two worked source-free cases and one forced case follow with the source-free RLC component set `L = 0.1 H`, `C = 100 µF`.

**Common trap:** sign of dvC/dt(0+) from KCL — the discharging current enters the KVL with a minus. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.8 — overdamped ring-down worked.**

**Problem:** Series RLC: `R = 2000 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, the characteristic roots, and i(t).

```
series loop [R = 2000 Ω]—[L = 0.1 H]—[C = 100 µF], vC(0) = 10 V, i(0) =
0
α ≫ ω0: expect overdamped creep, two real roots
```

Plan: characteristic roots first, then coefficients from initials.


**Solution:**

1. `α = R/(2L) = 2000/0.2 = 10000 s^-1`; `ω0^2 = 1/(LC) = 100000 rad^2/s^2`. Since α > ω0, overdamped.

2. Roots of `s^2 + 20000s + 100000 = 0`: `s1 = −5.0013 s^-1`, `s2 = −20000 s^-1` (both real, negative).

3. Form `i(t) = A1·e^(s1·t) + A2·e^(s2·t)`. Initial current zero: `A1 + A2 = 0`.

4. KVL at t = 0+: `L·di/dt(0+) = −vC(0) = −10`, so `di/dt(0+) = −100 A/s`. Slope condition: `A1·s1 + A2·s2 = −100` with `A2 = −A1`: `A1·(−5.0013 + 20000) = −100` gives `A1 = −0.005 A`, `A2 = +0.005 A`.

5. `i(t) = 0.005·(e^(−20000t) − e^(−5.0013t)) A`: a fast 50 µs spike term dies instantly, leaving the slow `−5.0013 s^-1` tail (time constant ≈ 0.2 s).

**Engineering check:** Slow-root dominance: at t = 10 ms the fast exponential is `e^(−200) ≈ 0`, and |i| ≈ `0.005·e^(−0.05) = 0.0048 A`. ✓

**Common trap:** order of roots: s1 is the slow root (−5), s2 the fast (−19995) — coefficients follow initials. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.9 — critically damped ring-down worked.**

**Problem:** Series RLC: `R = 63.2 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, ω0, and i(t).

```
series loop [R = 63.2 Ω]—[L = 0.1 H]—[C = 100 µF], vC(0) = 10 V, i(0) =
0
R chosen so α = ω0: critical damping boundary
```

Plan: repeated root; response form (A + B·t)·e^(−αt).


**Solution:**

1. `α = 63.2/0.2 = 316 s^-1`; `ω0 = 1/√(0.1 × 100×10^-6) = 316 rad/s`. Equal, so critically damped with repeated root `s = −316 s^-1`.

2. Form `i(t) = (A1 + A2·t)·e^(−316t)`. Initial current zero gives `A1 = 0`.

3. Slope at zero: `di/dt(0+) = −vC(0)/L = −10/0.1 = −100 A/s = A2`, so `i(t) = −100·t·e^(−316t) A`.

4. Peak magnitude at `t = 1/α = 3.1623 ms`: `|i| = 100 × 0.00316 × e^(−1) = 0.1163 A`, negative sign meaning current flows opposite to the passive reference direction — physically, discharge.

**Engineering check:** Critical damping reaches zero fastest without overshoot — the `t·e^(−αt)` shape rises once (in magnitude) and decays, never crossing zero. ✓

**Common trap:** critical damping is α = ω0 exactly; rounding R breaks the repeated-root form. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.10 — forced step response (2nd order).**

**Problem:** Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF` (α = 100 s⁻¹, ωd = 300 rad/s), zero initial conditions. A 10 V DC step is applied at t = 0. Find `vC(t)` and its value at 5 ms.

```
series loop [R = 20 Ω]—[L = 0.1 H]—[C = 100 µF]; 10 V step closes at t =
0
zero initials; forced final vC = 10 V, underdamped (α = 100, ωd = 300)
```

Plan: forced + natural; match vC(0+), dvC/dt(0+) from KVL.


**Solution:**

1. Particular solution (steady state): capacitor acts open, so `vC(∞) = 10 V`.

2. Homogeneous form: `vC(t) = 10 + e^(−100t)·(C1·cos(300t) + C2·sin(300t))`. Zero initial voltage: `C1 = −10`.

3. Initial current zero means `dvC/dt(0+) = 0` (since `i = C·dvC/dt`). Differentiating: `−100·C1 + 300·C2 = 0`, so `C2 = 100·C1/300 = −3.3333`.

4. `vC(t) = 10 − e^(−100t)·(10·cos(300t) + 3.3333·sin(300t)) V`.

5. At t = 5 ms: `e^(−0.5) = 0.6065`; bracket (exact C2 = 10/3) `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.325 = 4.0324`; `vC = 10 − 0.60653 × 4.03 = 7.5543 V`.

**Engineering check:** The capacitor voltage overshoots 10 V later in the cycle (underdamped step response), then settles — the sine coefficient C2 is what lets `vC` start flat, as zero initial current requires. ✓

### 3.4.2 Parallel RLC

The parallel group receives full parity with the series loop. KCL at the top node (all currents leaving: capacitor, resistor, inductor) gives the integro-differential equation

```
C·dv/dt + v/R + (1/L)·∫v dt = 0        (iL(0) absorbed into the integral
constant)
```

Differentiate once to remove the integral: `C·v'' + v'/R + v/L = 0`, i.e.

```
v'' + (1/(RC))·v' + (1/(LC))·v = 0   →   α = 1/(2RC),  ω0 = 1/√(LC)
```

— the same `ω0`, but `α` now *shrinks* as `R` grows. Critical damping (`α = ω0`) gives `R_crit = (1/2)·√(L/C)` (Section 3.4.3). Why the flip? In the series loop the resistor damps by *opposing* the circulating current, so more resistance means more opposition and faster decay. In the parallel group the resistor damps by *draining* the node: a small `R` is a wide-open drain (heavy damping, quick death), while a large `R` barely leaks current, so the LC tank rings almost freely (light damping). Same energy, opposite plumbing.

**Common trap:** forced response at t=0+ must still satisfy vC(0+)=0 and i(0+)=0 — coefficients absorb both. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.11 — source-free parallel RLC, end to end.**

**Problem:** `L = 0.1 H`, `C = 100 µF`, `R = 250 Ω` in parallel, `vC(0) = 10 V`, `iL(0-) = 0`. Find `v(t)` and `iL(t)` for `t ≥ 0`, and verify by substitution.

```
        +-----------+-----------+
        |    R      |    C      v(t) across all three
  o-----+--250Ω----+--100µF----+-----o
        |         |           |
        +-- L=0.1H +   iL down through L branch
        |         |
  o-----+---------+-----------+
  iL(0-) = 0; dv/dt(0+) from KCL: C·dv/dt = −v/R − iL
```

**Plan:** Underdamped or not? Compute `α` and `ω0` first; then `v(0+)` from continuity and `dv/dt(0+)` from one KCL evaluation.

**Solution:**

1. `α = 1/(2RC) = 1/(2×250×10^-4) = 20 s^-1`; `ω0 = 1/√(0.1×10^-4) = 316 rad/s`; `ωd = √(ω0^2 − α^2) = √(100000 − 400) = 315.6 rad/s`. Since `α < ω0`, underdamped.
2. `v(0+) = 10 V` (continuity). KCL at `0+`: `C·dv/dt(0+) + 10/250 + 0 = 0` → `dv/dt(0+) = −0.04/10^-4 = −400 V/s`.
3. Form `v(t) = e^(−20t)·[10·cos(ωd·t) + B·sin(ωd·t)]`. Differentiate and set `t = 0`: `−200 + B·ωd = −400` → `B = −200/315.6 = −0.634`. So `v(t) = e^(−20t)·[10·cos(315.6t) − 0.634·sin(315.6t)] V`.
4. Inductor current from KCL, `iL = −C·dv/dt − v/R`: the cosine terms cancel exactly (that cancellation *is* `iL(0-) = 0`), leaving `iL(t) = 0.317·e^(−20t)·sin(315.6t) A`.

**Engineering check:** substitute into KCL: `C·v' + v/250 + iL ≡ 0` at `t = 0, 5 ms, 20 ms` (residuals below `10^-16` in exact arithmetic) ✓; limits `v(0+) = 10 V`, `iL(0+) = 0`, both decay to zero ✓.

**Common trap:** using the series formula `α = R/(2L)` here. Parallel damping rewards *small* `R` with heavy damping — the opposite of the series loop.

### 3.4.3 Critical damping values

Series critical resistance: `R_crit = 2√(L/C)`. Parallel critical resistance: `R_crit = (1/2)√(L/C)`. These set the boundary between ringing and creeping. Measurement instruments are designed near critical damping. Surge suppressors exploit the overdamped side.

### 3.4.4 State-space form

Storage elements are states: with `x1 = vC` and `x2 = iL` for the series RLC loop, KVL and the capacitor law give `dx1/dt = x2/C` and `dx2/dt = −(R/L)·x2 − x1/L`, i.e. `ẋ = Ax` with `A = [[0, 1/C], [−1/L, −R/L]]` (source-free as written; with a source `u = Vs(t)` in the same loop, `ẋ = Ax + Bu` with `B = [[0], [1/L]]` — one input column per independent source, one row per state, by the same KVL/capacitor-law bookkeeping; capacitor-only loops and inductor cut-sets can force impulsive states, degenerate cases flagged here so the matrix form is never trusted blindly on multi-loop topologies).

The eigenvalues of A — roots of `det(sI − A) = 0` — are the characteristic roots of Section 3.4: `det(sI − A) = s^2 + (R/L)s + 1/(LC) = s^2 + 2αs + ω0^2`. For these values (R = 2000 Ω): `s^2 + 20000s + 100000 = 0`, roots `−5.0013` and `−20000 s^-1`, matching the overdamped worked example exactly. State-space is therefore not a second theory: it is the same characteristic equation wearing matrix clothes, and the form that generalises to multi-state systems.

**Worked Example 3.12 — two-state RC ladder.** Two capacitors `C1 = C2 = 10 µF` in a ladder: source `Vs` —1 kΩ— node 1 (`C1` to ground) —1 kΩ— node 2 (`C2` to ground), states `x1 = vC1`, `x2 = vC2`. KCL at the two nodes (`1/(RC) = 100 s^-1` for both resistors):

```
dx1/dt = −200x1 + 100x2 + 100Vs
dx2/dt =  100x1 − 100x2
```

so `dx/dt = Ax + Bu` with `A = [[−200, 100], [100, −100]]`, `B = [[100], [0]]`. Eigenvalues of A: `det(sI − A) = s^2 + 300s + 10000 = 0` gives `s = −38.20, −261.80 s^-1` — two real time constants, `τ1 = 26.18 ms` (slow, both capacitors moving together) and `τ2 = 3.82 ms` (fast, charge exchanging between them). No single `RC` product describes this circuit; the eigenvalues of A are the generalisation of `−1/τ` to multi-state systems. Eigenvalues alone are not yet the answer — the student still needs the waveform.

Continue: eigenvectors from `(A − sI)·φ = 0` give `φ2/φ1 = (200 + s)/100`, so the slow mode (`s1 = −38.2`) has `φ1 = [1, 1.618]` (both capacitors moving together — the **common mode**, charging through both resistors) and the fast mode (`s2 = −261.8`) has `φ2 = [1, −0.618]` (opposite signs — the **differential mode**, charge equalising between `C1` and `C2`). For a 10 V step from rest, `x(∞) = [10, 10]`; write `x(t) = x(∞) + c1·φ1·e^(s1·t) + c2·φ2·e^(s2·t)` and impose `x(0) = [0, 0]`: `c1 + c2 = −10` and `1.618·c1 − 0.618·c2 = −10`, giving `c1 = −7.24`, `c2 = −2.76`. The complete step responses are

```
vC1(t) = 10 − 7.24·e^(−38.2t) − 2.76·e^(−261.8t)   V
vC2(t) = 10 − 11.71·e^(−38.2t) + 1.71·e^(−261.8t)  V
```

**Engineering check:** `t = 0`: `vC1 = 10 − 7.24 − 2.76 = 0` ✓, `vC2 = 10 − 11.71 + 1.71 = 0` ✓. `t → ∞`: both tend to 10 V ✓. Derivatives at `0+`: `dvC1/dt = 38.2×7.24 + 261.8×2.76 = 1000 V/s = (Vs − 0)/(R·C1)` ✓; `dvC2/dt = 0` (node 2 still sees equal voltages) ✓. Physically: node 1 charges fast at first through its own resistor, then both creep together on the slow common mode while the fast differential mode dies in about 4 ms.

**Common trap:** eigenvalues alone are not the answer — modal coefficients from the initial state complete the waveform. (See also the Common Errors Clinic, Section 3.6.)

## 3.5 Step response bookkeeping `[Advanced Extension]`

For a forced second-order circuit, write:

```
x(t) = x_forced(t) + x_natural(t)
```

`x_forced` is the post-switch steady response (constant for DC step). `x_natural` is the source-free solution of Section 3.4. Match both initial values at `t = 0+`. Continuity supplies `v_C(0+)` and `i_L(0+)`. KVL/KCL at `0+` supplies one derivative. Substitution into the circuit equation is the final check, as in Section 3.2.


### 3.5.1 RL discharge and voltage sign

**Worked Example 3.13 — inductor discharge (compact drill).**

**Problem:** `L = 0.5 H`, `R = 10 Ω`, initial current 3 A, source removed at t = 0. Find τ and i(t).

```
inductor L = 0.5 H carrying 3 A, source removed at t = 0, discharges
through [R = 10 Ω]
i(t) decays from 3 A with τ = L/R; sign per passive direction
```

Plan: source-free RL decay from the initial current.


**Answer:** `τ = 0.05 s`; `i(t) = 3e^(−t/0.05) A` (1.1036 A at one τ); `vL(0+) = −iR = −30 V` passive sign (inductor supplying).

**Engineering check:** State the reference direction before the sign.
### 3.5.2 Resistor-independent discharge energy

**Common trap:** current direction after source removal reverses vs the charging direction. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.14 — resistor-independent energy.**

**Problem:** `C = 100 µF` at 100 V discharges through any resistor. Find the stored energy and state where it goes on discharge.

```
capacitor C = 100 µF at 100 V discharges through any resistor to ground
stored energy ½Cv² is independent of the discharge resistance value
```

Plan: energy bookkeeping only — resistor sets rate, not total.


**Solution:**

1. Stored energy: `(1/2)(100×10^-6)(100^2) = 0.50 J`.

2. All of it ends as heat in the resistor, whatever `R` is.

3. Smaller `R` merely delivers the same joules faster (higher peak power).

**Engineering check:** Energy conservation audits transient solutions: integrate or compare endpoints. ✓

### 3.5.3 Pioneer spotlight: Heaviside and operational thinking

Oliver Heaviside (1850–1925) recast circuit theory into operational form. Differentiation became multiplication, integration became division. Steinmetz phasors (Chapter 0) are the sinusoidal branch of that programme. Modern Laplace-domain analysis in later courses is its full flowering. BEE scope needs only the time-domain recipes here. Knowing the lineage helps: Chapter 0 algebra and Chapter 3 exponentials are one idea twice.

### 3.5.4 Laplace viewpoint, made self-contained `[Advanced Extension]`

The Laplace transform turns differential equations into algebra. For a one-sided signal starting at `t = 0`:

```
F(s) = ∫₀^∞ f(t)·e^(−s·t) dt
```

**Derive the derivative rule once (integration by parts, three lines).** Let `u = e^(−s·t)`, `dv = f'(t)dt`, so `du = −s·e^(−s·t)dt`, `v = f(t)`:

```
L{f'} = [f(t)·e^(−s·t)]₀^∞ + s·∫₀^∞ f(t)e^(−s·t)dt = −f(0−) + s·F(s)
```

(assuming `f` does not blow up faster than the exponential decays — true for every circuit signal in this book). So `L{df/dt} = s·F(s) − f(0−)`. That single minus sign is the entire source of "opposite polarities": apply it to each storage law.

- **Inductor** (`v = L·di/dt`, passive sign): `VL(s) = L·(s·IL(s) − iL(0−)) = sL·IL(s) − L·iL(0−)`. The initial current appears as a *rise* opposing the passive drop — a series source of value `L·iL(0−)` aiding a rise in the current direction.
- **Capacitor** (`i = C·dv/dt`, passive sign): `IC(s) = C·(s·VC(s) − vC(0−)) = sC·VC(s) − C·vC(0−)`, rearranged `VC(s) = IC(s)/(sC) + vC(0−)/s`. The initial voltage appears as a *rise* in the current direction — a series source `vC(0−)/s` with `+` at the end where current enters.

Resistors keep `Z = R`. With those three branch rules any circuit becomes algebra.

**Worked re-solution (Example 3.4 in the `s`-domain).** `15 V` step source (`15/s`), `R = 1 kΩ`, `C = 10 µF`, `vC(0−) = 5 V`. KCL at the capacitor node, currents leaving: `(VC − 15/s)/R + sC·VC − C·vC(0−) = 0`. Substitute: `VC·(10^-3 + 10^-5s) = 0.015/s + 5×10^-5`, so `VC(s) = (15/s + 0.05)/(1 + 0.01s) = (1500 + 5s)/(s(s + 100))`. Partial fractions: `VC(s) = 15/s − 10/(s + 100)`. Inverse transform: `vC(t) = 15 − 10·e^(−100t) V` — identical to the time-domain answer `(15 − 10·e^(−t/0.01)) V`, as it must be. The `s`-domain did not find new physics; it found the same physics by algebra instead of by guessing the template. That is precisely when Laplace earns its keep: many-state circuits and resolvent algebra where no single template exists.

### 3.5.5 Concept check

**Q1.** Why is capacitor current maximal at charging start? **Answer:** Voltage across R is maximal (capacitor at zero volts).
**Q2.** What sets discharge speed in RC? **Answer:** `τ = RC` with R seen by the capacitor.
**Q3.** Overdamped, critical, underdamped in order of `α` vs `ω0`? **Answer:** `α>ω0`, `α=ω0`, `α<ω0`.
**Q4.** Final value after infinite time with DC source? **Answer:** Steady-state circuit value (capacitor open, inductor short).

### 3.5.6 Measuring transients in the laboratory

Appendix B L5 charges a capacitor through a resistor and records voltage against time. Two extraction methods agree within bench error. The 63.2 percent crossing reads τ directly from the graph. On the discharge fall, the semilog method plots ln(v) versus t with straight-line slope `−1/τ` (`−2.1277 s^-1` on the L5 bench network; for the charging rise, ln(Vs − v) is the straight quantity). Students should compute both and report the spread as part of uncertainty. Oscilloscope triggering must be stable at the step instant; otherwise successive sweeps smear the curve. Single-shot capture or a triggered sweep synchronized to the switch is mandatory for honest records.

Probe loading matters: a ×1 probe presents roughly 1 MΩ with large capacitance that can distort fast transients. Use ×10 probes for anything quicker than milliseconds. Source resistance adds to the circuit R. Function generators present 50 Ω output impedance; series experiments must include it in τ calculations when R is small. Thevenin thinking (Chapter 2) applies to test equipment too. Switch bounce re-triggers charging steps on mechanical switches. Electronic stepping (function generator square wave) avoids the artefact entirely and is the professional choice. Record switch model and probe setting in the report. Reproducibility demands it.

### 3.5.7 Capacitor charge sharing `[Advanced Extension]`

**Common trap:** energy depends on Cf and v² only — changing R changes rate, not total joules. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.15 — the missing energy.**

**Problem:** Capacitor C1 = 10 µF charged to 100 V connects abruptly to identical uncharged C2 = 10 µF. Find the final common voltage and the energy lost in sharing.

```
before: C1 = 10 µF at 100 V alone; C2 = 10 µF uncharged alone
after switch: plates joined — isolated plate pair conserves total charge
```

Plan: q conserved → common voltage; energies before/after differ.


**Solution:**

1. `Initial energy: ½C1V^2 = 0.5 × 10×10^-6 × 10000 = 0.05 J`.

2. Charge conservation (`q(0+) = q(0−)`, Section 3.0) forces a common final voltage: the trapped plate charge `C1 × 100 = 1000 µC` spreads over `C1 + C2 = 20 µF`, giving `1000 µC/20 µF = 50 V` on each. Capacitor voltage jumps here — allowed, because the impulse current redistributes the charge in zero time; the dual inductor statement is flux-linkage conservation `λ(0+) = λ(0−)` round an inductor-only cut-set.

3. Final stored energy: `2 × ½ × 10×10^-6 × 50^2 = 0.025 J`.

4. Fully half the initial energy vanished — radiated or heated in the connecting resistance during the brief transient, however small that resistance is.

5. This is the two-capacitor paradox, resolved by admitting the impulse current and its losses. Ideal zero-resistance connection is the singular limit of the model.

6. Battery charging parallels the lesson: direct capacitor charging wastes half the source energy in the limit. Inductive (resonant) charging recovers it, which modern switched-mode chargers exploit.

**Engineering check:** Always audit charge and energy separately. Charge conserves; energy audits reveal hidden losses. ✓

### 3.5.8 Discharge landmarks unified

One exponential, read at fixed fractions of the time constant, replaces a family of separate drills. Voltage and current fall as `e^(-t/τ)`; stored energy falls as the square, `e^(-2t/τ)`, so energy landmarks run twice as fast as the quantities that carry them. Growth processes mirror decay: `1 − e^(-t/τ)` reaches half value at the same instant decay reaches its half.

| Landmark | 1τ | 2τ | 3τ | 5τ |
|---|---|---|---|---|
| Voltage or current remaining (percent) | 36.79 | 13.53 | 4.98 | 0.67 |
| Stored energy remaining (percent) | 13.53 | 1.83 | 0.25 | 0.0045 |
| Illustrative capacitor voltage from 100 V (τ = 0.47 s; App. B L5 bench supply is 10 V) | 36.8 V | 13.5 V | 4.9787 V | 0.6738 V |
| Illustrative inductor current from 10 A (τ = 0.05 s; illustrative values, not an App. B bench) | 3.6788 A | 1.3534 A | 0.4979 A | 0.0674 A |

**Common trap:** conserving energy instead of charge in the two-capacitor connection (charge is conserved; energy is not). (See also the Common Errors Clinic, Section 3.6.)

## 3.6 Common errors clinic

- **Jumping `v_C` or `i_L`.** Continuity forbids it (finite instruments assumed).
- **Wrong post-switch resistance.** Redraw after switching; then find `R_seen`.
- **Forgetting the final value.** Source-free shape misapplied to driven circuits.
- **Sign of inductor voltage on discharge.** Passive sign gives negative. Say so explicitly.
- **Time constant in wrong units.** Seconds only after µF→F and kΩ→Ω conversions.


## 3.7 Chapter summary

- `v_C` and `i_L` are continuous except in degenerate loops/cut-sets, where charge `q` and flux linkage `λ` conserve instead (Section 3.0, Example 3.11).
- RC: `τ = RC`. RL: `τ = L/R`. Resistance is the Thevenin resistance at the element.
- Complete response: `x(t) = x_final + (x(0+) - x_final) e^(-t/τ)`.
- Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`. Parallel RLC: `α = 1/(2RC)`.
- `α > ω0` overdamped, `α = ω0` critical, `α < ω0` underdamped with `ωd = √(ω0^2-α^2)`.

## 3.8 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P3.1** RL discharge: `L = 50 mH`, `R = 5 Ω`, initial current 4 A. Find the current at t = 20 ms. `[A]`
- **P3.2** RC charging: `τ = 5 ms`, `vC(0) = 0`, final voltage 12 V. Find vC at t = 5 ms. `[A]`
- **P3.3** What fraction of total change completes after two time constants? `[A]`
- **P3.4** State the two limiting values of a discharging capacitor voltage: at t = 0+ (continuity) and as t → ∞. `[A]`
- **P3.5** An inductor L = 2 H carries 3 A. How much energy is stored, and where does it go in source-free decay through R? `[A]`

**Section B — standard.**
- **P3.6** A 5 V source charges `C = 10 µF` through `R = 1 kΩ` from zero. Find `v_C` at 20 ms. `[B]`
### Tier B — Standard university mastery `[B]`

- **P3.7** An inductor `L = 100 mH` discharges through `R = 10 Ω` from 0.8 A. Find current at 5 ms. `[B]`
- **P3.8** A 12 V source charges through 2 kΩ a 50 µF capacitor initially at 4 V. Find `v_C` after one time constant. `[B]`
- **P3.9** A 24 V source drives `L = 0.3 H` in series with 6 Ω from rest. Find current after one time constant. `[B]`
- **P3.10** Overdamped roots: `R = 500 Ω`, `L = 0.1 H`, `C = 100 µF`. Find the characteristic roots. `[B]`
- **P3.11** Forced RC step: 5 V step into `R = 1 kΩ`, `C = 10 µF`, zero initial voltage. Find vC at t = 10 ms. `[B]`
- **P3.12** State-space check: for `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`, write det(sI − A) = 0 for the series RLC and give its roots. `[B]`

**Section C — extension.**
- **P3.13** Series RLC has `R = 40 Ω`, `L = 0.1 H`, `C = 100 µF`. Find `α`, `ω0`, `ωd` and the regime. `[C]`
- **P3.14** Parallel RLC has `R = 250 Ω`, `L = 0.1 H`, `C = 10 µF`. Find `α`, `ω0`, `ωd` and the regime. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P3.15** A 47 µF capacitor charged to 24 V discharges through a 10 kΩ resistor. Find the time constant, the initial discharge current, and the capacitor voltage after 0.5 s. `[C]`
- **P3.16** In Worked Example 3.7, replace initial capacitor voltage by 15 V. Find the sine coefficient `A` in the underdamped current. `[C]`
- **P3.17** Switched RL on DC: 24 V step applied to `R = 8 Ω`, `L = 0.4 H`, initial current 1 A (same direction as final). Write the complete current response and give τ and Iss. `[C]`
- **P3.18** Derive the RL discharge current from KVL (`L di/dt + Ri = 0`) including how τ = L/R appears. `[C]`
- **P3.19** Design: choose R for critical damping of a series loop with `L = 0.2 H`, `C = 25 µF`. `[C]`

- **P3.20** Capacitor `C = 10 µF` at node A to ground. The arm feeding A contains 2 kΩ in series with a dependent voltage source that raises the source end by `0.3·VA` (opposing the arm drop). Find Rseen by test source and τ. `[C]`
- **P3.21** Inductor `L1 = 0.1 H` carries 2 A; uncharged `L2 = 0.05 H` is connected in parallel by an ideal switch (no resistance). With flux-linkage conservation, find the common current after, and the energy lost. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE03-TRANSIENT](../06_BOOK_ASSETS/qrcodes/BEE03-TRANSIENT.png) **Ch3 quiz** — `BEE03-TRANSIENT` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE03-TRANSIENT

![BEE03-RC](../06_BOOK_ASSETS/qrcodes/BEE03-RC.png) **RC/RL transient sim** — `BEE03-RC` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE03-RC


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

![Figure 4.1: Phasor diagrams for series RL and RC circuits](../06_BOOK_ASSETS/figures/fig07_phasor_series_RL_RC.png)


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

Reactive power sloshes between source and storage elements twice per cycle without net delivery. Lines and transformers carry that sloshing current and heat for it (I²R) without product. Local correction (Chapter 5) parks the slosh at the load, shortening its journey. Utility var support from synchronous condensers (Section 11.3.8) injects controllable slosh at bus level.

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
- **P4.18** Derive the series RLC impedance angle formula θ = tan⁻¹[(ωL − 1/(ωC))/R] and state its value at resonance. `[C]`
- **P4.19** Design: choose C so a series loop with `R = 25 Ω`, `L = 0.15 H` is at unity power factor at 50 Hz. `[C]`

- **P4.20** Source (rms components) 100 V at 50 Hz plus 40 V at 100 Hz drives series `R = 8 Ω`, `L = 0.1 H`. Find average power at each frequency and the total. `[C]`
- **P4.21** Series `R = 20 Ω`, `L = 0.2 H` is switched at `t = 0` onto `v(t) = 230√2·cos(314.16t − 90°)` V (cosine-reference RMS phasor `230∠−90°` V, zero voltage at switching). Zero initial current. Find the peak asymmetric current and its instant. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE04-PHASOR](../06_BOOK_ASSETS/qrcodes/BEE04-PHASOR.png) **Phasor adder sim** — `BEE04-PHASOR` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE04-PHASOR

![BEE04-ACQUIZ](../06_BOOK_ASSETS/qrcodes/BEE04-ACQUIZ.png) **Ch4 quiz** — `BEE04-ACQUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE04-ACQUIZ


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

![Figure 5.1: Series resonance response](../06_BOOK_ASSETS/figures/fig08_series_resonance.png)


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

![Figure 5.2: Power triangle](../06_BOOK_ASSETS/figures/fig14_power_triangle.png)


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

Plan: vars to cancel = P·(tanφ1 − tanφ2); C from Qc = ωCV².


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

**Common trap:** sizing C from Qc = ωCV² with V the load voltage (parallel), not the source short-circuit value. (See also the Common Errors Clinic, Section 5.6.)

![Figure 5.3: Frequency response](../06_BOOK_ASSETS/figures/fig19_frequency_response.png)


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

A transfer function compresses a whole frequency sweep into one ratio of phasors: `H(jω) = Vout(jω)/Vin(jω)`. Its magnitude in decibels is `20·log10|H(jω)|` (20 because phasor ratios are voltage-like; power ratios use 10·log₁₀, and 200·log₁₀|Z|/|Zref| etc. follow the same rule), and its phase is `∠H(jω)`. A Bode plot draws both against log frequency.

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

**Common trap:** asymptotes meeting at 0 dB instead of −20log₁₀(Q0) dB. (See also the Common Errors Clinic, Section 5.6.)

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

![Figure 5.4: Bode magnitude and phase for RC low-pass and series RLC band-pass](../06_BOOK_ASSETS/figures/fig31_bode_curves.png)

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

Plan: exact roots ω1,2 = ∓α + √(α²+ω0²), not arithmetic shortcut.


**Answer:** Exact roots `ω1,2 = ∓50 + √(50^2 + 628.3185^2)`: `f1 = 92.4 Hz`, `f2 = 108 Hz` (arithmetic shortcut errs by 0.32 Hz); `Q0 = 6.2832`.

**Engineering check:** Current at f1/f2 is 0.7071 of resonant peak (App. B L7 sweeps these edges).
### 5.5.13 Tank current minimum in numbers

**Common trap:** arithmetic-mean half-power frequencies instead of exact roots ∓α + √(α²+ω0²). (See also the Common Errors Clinic, Section 5.6.)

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

### Digital Companion — QR Codes

![BEE05-RESONANCE](../06_BOOK_ASSETS/qrcodes/BEE05-RESONANCE.png) **Resonance sweep sim** — `BEE05-RESONANCE` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE05-RESONANCE

![BEE05-PFCORRECT](../06_BOOK_ASSETS/qrcodes/BEE05-PFCORRECT.png) **Power-factor correction sim** — `BEE05-PFCORRECT` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE05-PFCORRECT

![BEE05-POWERQUIZ](../06_BOOK_ASSETS/qrcodes/BEE05-POWERQUIZ.png) **Ch5 quiz** — `BEE05-POWERQUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE05-POWERQUIZ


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

![Figure 6.1: Three-phase waveforms](../06_BOOK_ASSETS/figures/fig09_three_phase_waves.png)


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

![Figure 6.2: Two-wattmeter connection](../06_BOOK_ASSETS/figures/fig15_two_wattmeter.png)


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

Plan: pu_new = 0.08 × (100/50) — only the ruler changed. A 50 kVA transformer has 8 percent impedance on its own base. On a 100 kVA base (same voltage base, carried through the turns ratio) its per-unit impedance is `0.08 × (100/50) = 0.16 pu`. Nothing physical changed; only the ruler did.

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

### Digital Companion — QR Codes

![BEE06-THREEPHASE](../06_BOOK_ASSETS/qrcodes/BEE06-THREEPHASE.png) **Three-phase waves sim** — `BEE06-THREEPHASE` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE06-THREEPHASE

![BEE06-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE06-QUIZ.png) **Ch6 quiz** — `BEE06-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE06-QUIZ


# Chapter 7 — Magnetic Circuits and Coupled Inductance

Mmf, reluctance, leakage/fringing, core losses, series magnetic circuits. — B-H curve, air-gap dominance, inductance from geometry. `[Advanced Extension]` — coupled coils, coefficient of coupling, dot convention.

### Why This Matters

Maxwell's equations inside a transformer core are three-dimensional and nonlinear, yet engineers design machines every day with a one-dimensional cartoon: flux follows magnetomotive force through reluctances, exactly like current through resistances.

The cartoon works because high-permeability laminated steel confines flux to predictable paths, until an air gap, which takes over most of the MMF once its length passes roughly `le/μr` (and is nearly negligible below that), or the knee of the B-H curve, where permeability collapses and inductance stops being a constant. This chapter builds the reluctance model, then marks its breaking points precisely: gaps, saturation, and hysteresis loss.

## 7.0 The magnetic circuit analogy

Electric circuits push charge through resistance. Magnetic circuits are the networks of electromagnetism, built on the prerequisite Kirchhoff laws of the opening chapters. Magnetic circuits push flux through reluctance. Coils supply magnetomotive force (mmf) `F = Ni`. Cores give flux an easy path. Air gaps give flux a hard path. The analogy is powerful and limited. Flux does not "flow" and get consumed like current. Energy storage and saturation have no simple resistive twin. Use the analogy for steady flux division. Leave it behind for saturation and dynamics.

## 7.1 Flux, flux density and field intensity

Four quantities describe every magnetic problem.

| Quantity | Symbol | Unit | Meaning |
|---|---|---|---|
| flux | Φ | weber (Wb) | total field lines |
| flux density | B = Φ/A | tesla (T) | flux per unit area |
| mmf | F = Ni | ampere-turns (A-t) | driving effort |
| field intensity | H = F/l | A/m | mmf per unit length |

Material law links `B` and `H`:

```
B = μ H
μ = μ0 μr
μ0 = 4π × 10^-7 H/m
```

`μr` is relative permeability. Iron alloys reach `μr` of thousands when unsaturated. Air has `μr = 1` always. That contrast explains gap dominance in Section 7.3.

## 7.2 Reluctance and magnetic Ohm's law

For a uniform path of length `l` and area `A`:

```
ℛ = l/(μ A)
F = Φ ℛ
permeance ℘ = 1/ℛ
```

Series paths add reluctances. Parallel paths add permeances. Exactly like resistances and conductances. Leakage flux takes unintended parallel paths. Fringing spreads flux at gaps and enlarges effective area. Both effects are corrections, estimated after the ideal calculation. Chapter 8 transformers minimise leakage by coupling windings on one core.

**Worked Example 7.1 — reluctance first steps.**

**Problem:** Core: `l = 0.4 m`, `μr = 1000`, `A = 1.0×10^-3 m^2`, `N = 200`, `i = 2 A`. Find the reluctance, the mmf, H and B.

```
toroid core loop: N=200 turns, i=2A -> mmf Ni around iron path l=0.4m
flux Φ = Ni/ℛ circulates in core (A = 10⁻³ m², μr = 1000)
```

Plan: magnetic Ohm's law Φ = Ni/ℛ, then B = Φ/A, H = Ni/l.


**Solution:**

1. `F = 400 A-t`.

2. `ℛ = 0.4/(4π×10^-7 × 1000 × 10^-3) ≈ 3.18×10^5 A-t/Wb`.

3. `Without a gap, Φ = 400/(3.18×10^5) ≈ 1.26×10^-3 Wb`.

4. Field intensity: `H = Ni/l = 400/0.4 = 1000 A/m`.

**Engineering check:** `B = μH ≈ 1.26 T` (also `Φ/A`). ✓

![Figure 7.1: B-H curve and air gap](../06_BOOK_ASSETS/figures/fig10_bh_curve_and_gap.png)


### 7.2.1 Reluctance grounded in field laws

Ampere's law `∮H·dl = Ni` (total enclosed current) applied around a closed core path of mean length `l` gives `H·l = Ni`, so `H = Ni/l`. Flux linkage stays in closed loops because Gauss's law for magnetism `∮B·dA = 0` forbids magnetic charge: flux leaving one face of a volume enters another, which is why a core guides flux around a closed path like a current in a wire loop.

With `B = μH` uniform over cross-section `A`, total flux `Φ = B·A = μ·A·Ni/l`, and reluctance `ℛ = Ni/Φ = l/(μA)` is Ampere's law rearranged — an exact consequence for the uniform-path idealisation, not an analogy borrowed from Ohm's law. The analogy `F = Φℛ` ↔ `V = IR` then holds structurally, with leakage and fringing as the corrections (Section 7.7 deep dives).

**Common trap:** linear-model B = 3.02 T exceeds saturation — the model, not the arithmetic, is wrong. (See also the Common Errors Clinic, Section 7.7.)

## 7.3 The air-gap lesson

Cut a 1 mm gap into the Worked Example 7.1 core. Flux must cross air. Gap reluctance: `ℛ_gap = 0.001/(4π×10^-7 × 10^-3) ≈ 7.96×10^5 A-t/Wb`. Total reluctance: `3.18×10^5 + 7.96×10^5 ≈ 1.11×10^6 A-t/Wb`. New flux: `Φ = 400/(1.11×10^6) ≈ 3.59×10^-4 Wb`. New density: `B = 0.3590 T`. Gap share of reluctance: `7.96×10^5/1.11×10^6 ≈ 71.4%`. One millimetre of air outweighs 400 mm of iron. Field intensity in the gap: `B/μ0 ≈ 2.86×10^5 A/m`. In the iron: `B/(μ0 μr) ≈ 286 A/m`. Same `B`, thousandfold different `H`.

**Why `B` is continuous but `H` jumps (Maxwell boundary conditions).** Shrink a pillbox (`∮B·dA = 0`, no magnetic charge) flat onto the iron–air interface: the side-wall area vanishes, leaving `B_n,iron = B_n,air` — the normal flux density is continuous, always. Shrink an Amperian loop (`∮H·dl =` enclosed current, zero for a loop hugging the interface) the same way and the tangential `H` is continuous only without surface current — but the *magnitudes* here differ wildly because the same `B` needs `H = B/(μ0·μr)` in iron and `H = B/μ0` in air: `H_gap = μr·H_iron`. That factor of ~1000 is the whole air-gap lesson in one line: the gap does not steal flux, it steals *mmf* — 71% of it above — because crossing air at the same `B` costs a thousand times the field intensity.
Design moral: whoever controls the gap controls the flux.

**Worked Example 7.2 — gap mmf share.**

**Problem:** Core carries `B = 0.359 T` with iron path 0.4 m at `μr = 1000` and a 1 mm air gap. Find the mmf share of the gap and of the iron.

```
iron path 0.4 m (μr=1000) in series with 1 mm air gap
same Φ, same B; mmf splits by reluctance share (71% in gap)
```

Plan: mmf share = reluctance share at common flux.


**Solution:**

1. Gap mmf: `B × l_gap/μ0 = 0.359 × 0.001/(4π×10^-7) = 286 A-t`.

2. Iron mmf: `0.359 × 0.4/(4π×10^-7 × 1000) = 114 A-t`.

3. Sum: `400 A-t`, the applied mmf.

**Engineering check:** Gap takes 71 percent with 0.25 percent of the path length. ✓

**Common trap:** mmf share equals reluctance share only at common flux (series path). (See also the Common Errors Clinic, Section 7.7.)

## 7.4 The B-H curve and saturation

`B` rises steeply with `H` at first. Then domains align and incremental permeability collapses. The curve bends into a knee, then flattens. Beyond about 1.5 to 2 T in lamination steel, extra mmf buys almost no flux. That flattening is saturation. Transformers overfluxed into saturation draw huge magnetising current.

Chapter 8 quantifies the consequence. Hysteresis is the lag of `B` behind `H` around a cycle. Its loop area is energy lost per cycle per unit volume. Eddy currents add conduction loss in the core body. Laminating the core into insulated sheets thins eddy paths. Both loss mechanisms return in transformer efficiency.

**Worked Example 7.3 — B-H load-line operating point.**

**Problem:** Core: mean iron path `le = 0.4 m`, air gap `lg = 0.5 mm`, cross-section `A = 4×10^-4 m^2`, coil `N = 200` carrying `i = 5 A`. The B-H curve is bilinear: relative permeability 1000 up to B = 1.0 T, then incremental μr = 50 beyond the knee. Find the operating flux density and flux.

```
gapped core: iron (bilinear B-H, μr=1000 to 1.0T) + 0.5mm gap in series
load line from Ampère: Ni = H(B)·le + B·lg/μ0 meets the B-H knee
```

Plan: intersect circuit mmf line with material B-H curve.


**Solution:**

1. Applied mmf: `F = N·i = 200 × 5 = 1000 A-t`. Load line: `F = H_iron·le + H_gap·lg` with `H_gap = B/μ0`.

2. At the knee (B = 1.0 T): iron `H = 1.0/(μ0×1000) = 795.77 A/m`, mmf share `795.77 × 0.4 = 318.31 A-t`; gap `H = 1.0/μ0 ≈ 7.96×10^5 A/m`, share `7.96×10^5 × 0.0005 ≈ 398 A-t`. Knee mmf total: `≈716 A-t < 1000` — operating point is past the knee (saturated segment).

3. Above the knee each extra tesla costs `(le/(μ0·50) + lg/μ0) = (6370 + 397.89) = 6760 A-t/T`. Excess mmf: `1000 − 716.20 = 283.80 A-t`, so `ΔB = 283.80/6760 = 0.04196 T`.

4. Operating point: `B = 1.042 T`; flux `Φ = B·A = 1.042 × 4×10^-4 = 4.168×10^-4 Wb (0.4168 mWb)`.

**Engineering check:** Linear extrapolation would have predicted B = 1.396 T; saturation absorbs the excess mmf at about 9.4× the incremental cost, leaving B just past the knee. ✓

## 7.5 Inductance from geometry

Flux linkage of an `N`-turn coil is `λ = NΦ`. Inductance is linkage per ampere: `L = λ/i = N^2/ℛ`. Substituting reluctance gives the design formula:

```
L = N² μ A / l
```

**Worked Example 7.4 — solenoid inductance and stored energy.**

**Problem:** Coil: `N = 500`, `l = 0.25 m`, `A = 2.0×10^-3 m^2`, `μr = 800`. Find the inductance of the coil and the stored energy at `i = 1.5 A` and `i = 2 A`.

```
solenoid: N=500 turns wound on core l=0.25m, A=2×10⁻³m², μr=800
L = N²/ℛ from flux linkage λ = NΦ at current i
```

Plan: reluctance first, then L = N²/ℛ and w = ½Li².


**Solution:**

1. `L = 500^2 × (4π×10^-7 × 800) × (2.0×10^-3) / 0.25 = 2.0106 H`.

2. At `i = 1.5 A`, stored energy is `(1/2) L i^2 = 2.2619 J`.

3. At `i = 2 A` stored energy is `4.0212 J`.

4. Energy scales with current squared.

5. Double current, quadruple energy.

6. Linear-model values: at 1.5 A, `B = μ0μrNi/l = 3.02 T` — past the Section 7.4 knee (1.5–2 T), so a real core saturates and stores less; the numbers above hold for the stated linear `μr = 800` model only.

**Engineering check:** Saturation breaks the formula first: `μr` falls as `B` climbs. ✓

**Common trap:** L from N²/ℛ needs ℛ at the operating permeability (linear here). (See also the Common Errors Clinic, Section 7.7.)

## 7.6 Coupled coils `[Advanced Extension]`

Two coils on one core share flux. Current in coil 1 induces voltage in coil 2. Mutual inductance `M` measures the coupling:

```
M = k √(L1 L2)        0 ≤ k ≤ 1
```

`k` is the coefficient of coupling. `k = 1` means perfect coupling (ideal transformer, Chapter 8). `k = 0` means no shared flux. Dots mark terminals where voltages rise together. Currents both entering dotted terminals aid flux. One entering, one leaving: fluxes oppose. Series-aiding inductance: `L1 + L2 + 2M`. Series-opposing inductance: `L1 + L2 - 2M`.

**Worked Example 7.5 — aiding and opposing.**

**Problem:** `L1 = 0.1 H`, `L2 = 0.4 H`, `k = 0.8`. Find the mutual inductance and the aiding and opposing totals.

```
two coils L1=0.1H, L2=0.4H, k=0.8: dots marked
M = k√(L1L2); series aiding L = L1+L2+2M, opposing L = L1+L2−2M
```

Plan: flux aiding adds mutual term, opposing subtracts it.


**Solution:**

1. `M = 0.8 × √(0.1 × 0.4) = 0.8 × 0.2 = 0.16 H`.

2. Aiding total: `0.1 + 0.4 + 2(0.16) = 0.82 H`.

3. Opposing total: `0.1 + 0.4 - 2(0.16) = 0.18 H`.

4. Dot errors flip the sign of `2M`.

5. That flip is the most common coupled-coil mistake.

**Engineering check:** Always state dot reference before writing equations. ✓

### 7.6.1 Coupled-inductor terminal equations

For two coils sharing flux, state the references first: each `vi` is positive at the dotted terminal of coil i. With both currents entering dotted terminals (aiding), the terminal voltages are

`v1 = L1·di1/dt + M·di2/dt`,   `v2 = M·di1/dt + L2·di2/dt`

Reversing one current reference (voltage reference unchanged) flips the mutual term in the other coil's equation and the self term in its own: with `i2` entering the undotted terminal, `v1 = L1·di1/dt − M·di2/dt` and `v2 = M·di1/dt − L2·di2/dt`. In sinusoidal steady state `d/dt → jω`, giving the mesh-ready impedance form used by every transformer model in Chapter 8.

**Common trap:** aiding vs opposing sign of 2M — dotted terminals in series aiding add. (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.6 — two-mesh AC coupled coils.**

**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with `i1` entering the dot of L1 and `i2` defined entering the dot of L2 (down through the load), find both mesh currents and the load voltage magnitude.

**Plan:** Both currents enter dotted terminals, so both mutual terms are `+jωM`; write the two mesh equations and solve the 2×2.

Schematic (reference directions drawn once, used everywhere below). Both dots sit at the *top* terminals. `i1` enters the dot of L1. `i2` is defined *entering the dot of L2*, flowing down from the dotted terminal through the 10 Ω load to the bottom rail — note this is the passive direction for the load, so load voltage `Vout` is `+` at the top of the load resistor.

Coils are galvanically separate; only mutual flux `M` links the loops. Because both currents enter dotted terminals, the mutual term is `+jωM` in *both* mesh equations (Section 7.6.1 rule):

```
  (+)                              (+)
   |  dot                          |  dot
   +--[5 ohm]--L1--+               +--L2--+
   |               |   <--- M ---> |      |
  [100V src]       |               |   [10 ohm load]
   |               |               |      |  Vout + at top
   +---------------+               +------+--+
   (-)                              (-)  i2 enters dot-L2 (top), exits
   at bottom rail
  i1: source -> 5 ohm -> INTO dot-L1 (top) -> down through L1 -> back to
  source (-)
```

**Solution:**

1. Reactances at 50 Hz: `jωL1 = j31.4159 Ω`, `jωM = j6.2832 Ω`, `jωL2 = j15.7 Ω`.

2. Mesh equations (self + mutual terms, dots aiding): `(5 + j31.4159)·i1 + j6.2832·i2 = 100`; `j6.2832·i1 + (10 + j15.7)·i2 = 0`.

3. Solving the pair: `i1 = 0.6705 − j3.2363 = 3.3051∠−78.29° A`; `i2 = −0.7773 + j0.7997 = 1.1152∠134° A` (secondary mesh direction; delivered load current magnitude 1.1152 A).

4. Load voltage magnitude: `|Vout| = 1.1152 × 10 = 11.2 V`. Primary current lags the supply by 78.29° — most of the 3.3051 A is magnetising current through L1, not load current.

**Engineering check:** Secondary KVL audit: `j6.2832×i1 + (10 + j15.7)×i2 = (20.3 + j4.2131) + (−20.3 − j4.2131) = 0`. ✓

### 7.6.2 Magnetic co-energy, force and torque

Chapter 3 priced stored magnetic energy as `(1/2)Li^2` for a linear inductor. The generalisation that powers every rotating machine in Chapters 9 to 11 is co-energy: `W'm(i, θ) = ∫λ di` at fixed rotor position θ, the area under the flux-linkage curve. For a linear inductor the integral evaluates to the familiar `(1/2)Li^2` — but the value of the definition is its derivative. Electromechanical torque is `T = ∂W'm/∂θ` at constant current.

If inductance varies with rotor position, `W'm = (1/2)L(θ)i^2` gives `T = (1/2)i^2·dL/dθ`: torque appears wherever saliency makes inductance position-dependent, pulling the rotor toward minimum reluctance (maximum inductance at fixed current). Switched reluctance machines are this equation with segmented excitation; synchronous reluctance operation is the same derivative in sinusoidal dress. Energy and co-energy are Legendre duals: `W(λ, θ) + W'm(i, θ) = Σλk·ik` over the coils. Both functions give the same total torque, but the held-constant variable flips the sign. The energy balance makes the sign inevitable: electrical input in a displacement `dθ` is `i·dλ`, stored-field change is `dW_fld`, and mechanical output is `T·dθ`, with `i·dλ = dW_fld + T·dθ`. At constant current the source supplies both the field increase and the mechanical work, so `T = +∂W'm/∂θ|i`. At constant flux linkage the induced emf is `e = dλ/dt = 0`, so the source exchanges zero energy (`e·i = 0`): the mechanical work comes solely from draining the field, `T·dθ = −dW_fld`, giving `T = −∂W/∂θ|λ`. The source absorbs nothing at fixed `λ`; the field pays. Neither function owns a machine family — the bookkeeper simply picks whichever variable the circuit actually holds.

For two coils the co-energy generalises to `W'm(i1, i2, θ) = (1/2)L1(θ)i1^2 + (1/2)L2(θ)i2^2 + M(θ)i1i2`, giving `T = (1/2)i1^2·dL1/dθ + (1/2)i2^2·dL2/dθ + i1i2·dM/dθ`. The cross term `i1i2·dM/dθ` is the working torque of every doubly-excited machine: in a DC machine torque from the mutual term is `T = i1·i2·(dM/dθ)`, so for the torque to stay unidirectional the commutator must reverse `i2` exactly when **`dM/dθ` changes sign** — at the **extrema (peaks and troughs) of `M(θ)`** (maximum flux linkage, coil in the magnetic neutral zone, induced emf `e = i1·ω·dM/dθ = 0`), **not** where `M(θ) = 0`, where `|dM/dθ|` is *maximum*. Reversing `i2` at `M(θ) = 0` instead would make `i2·(dM/dθ)` average to zero — no net torque at all. With reversal at the extrema, `i2·(dM/dθ)` keeps one sign and averages to `T = kΦ·Ia` (Chapter 9, Section 9.1, where the full `M(θ)` waveform diagram is drawn) — conductor force and co-energy are the same torque read at two levels. The self terms are the alignment (reluctance) torque of Chapter 11's salient machines. Dots in coupled-coil diagrams (Section 7.6.1) mark terminals whose voltages rise together for increasing flux; every sign on `M` above follows that marking, never memory.


**Energy vs co-energy on the `λ-i` curve (linear vs saturating).** For a coil at fixed position, `λ(i)` rises through the origin; saturating iron bends it over. Two areas share the rectangle `λ·i`:

```
 λ ^
   |        /‾‾‾‾  <- saturation knee
   |       / |
   |      /  | W'm = ∫λ di  (area UNDER curve, co-energy)
   |     /   |
   |    /    | λ·i
   |   / . . | . . . <- operating point (λ,i)
   |  / W    |         W = ∫i dλ (area LEFT of curve, stored energy)
   | /       |         W + W'm = λ·i  (the rectangle splits exactly)
   +---------•---------> i
   0         i
```

For a *linear* inductor the curve is a straight line and both triangles equal `(1/2)Li^2` — which is why Chapters 1–6 never had to distinguish them. For saturating iron they differ, and the held-constant variable decides which derivative gives force: `F = ∂W'm/∂x|i` (current held) or `F = −∂W/∂x|λ` (flux linkage held) — identical results, opposite bookkeeping signs (the balance `i·dλ = dW + F·dx` of the paragraph above).

**Air-gap pull force from co-energy (Maxwell stress).** Electromagnet: `N` turns, pole area `A`, gap `g`, iron reluctance neglected. `L(g) = N^2μ0A/g`, so at fixed current `W'm = ½·L·i^2 = ½·i^2N^2μ0A/g` and

```
F = ∂W'm/∂g |_i  (toward larger L, closing gap)
  →  |F| = ½·i²N²μ0A/g² = B²A/(2μ0),  B = μ0·N·i/g
```

**Lifting-magnet check:** `N = 200`, `A = 10 cm^2 = 10^-3 m^2`, `g = 2 mm`, `i = 2 A`: `B = μ0·200·2/0.002 = 0.251 T ≈ 0.25 T`; pull `F = B^2A/(2μ0) = 25.1 N` (≈ weight of 2.56 kg). Halving the gap at fixed current quadruples the pull (`F ∝ 1/g^2`) — until iron saturation caps `B` near 2 T. **Common trap:** `F = B^2A/(2μ0)` uses gap `B` in tesla and `A` in m²; mixing mm² inflates the answer by 10⁶.

**Coupling bound `k ≤ 1` (promoted from the stored-energy argument).** Stored energy `W = ½L1i1^2 + ½L2i2^2 ± Mi1i2` must be non-negative for *every* current pair (a passive field stores no negative energy). Minimising over `i2` at fixed `i1` gives `W_min = ½L1i1^2(1 − M^2/(L1L2)) ≥ 0`, hence `M^2 ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`, with equality only for perfect flux linkage. No passive coupled pair can beat this bound — it is energy positivity, not a design rule.

**Worked Example 7.7 — solenoid pull force from co-energy.**

**Problem:** A plunger solenoid has position-dependent inductance `L(x) = 0.05 + 2x H` (x in metres, 0 ≤ x ≤ 0.05). The coil current is held at 3 A. Find the pull force and the co-energy stored at x = 20 mm.

```
plunger -> coil L(x) = 0.05 + 2x H, current held i = 3 A
F = ∂W'm/∂x|i = ½·i²·dL/dx (constant in this linear-gradient model)
```


**Solution:**

1. Co-energy at fixed current: `W'm = (1/2)·L(x)·i^2`.

2. Force: `F = ∂W'm/∂x|i = (1/2)·i^2·dL/dx = 0.5 × 9 × 2 = 9.0 N`, independent of x in this linear model — the pull is set by current and inductance gradient, not by remaining travel.

3. At x = 0.02 m: `W'm = 0.5 × (0.05 + 0.04) × 9 = 0.405 J`.

**Engineering check:** Force scales with `i^2`: doubling current to 6 A quadruples pull to 36 N — the same square law as the moving-iron instrument (Chapter 12). ✓



### 7.6.3 Parallel magnetic paths worked

**Common trap:** F = ½i²dL/dx at held current — sign toward increasing L (closing). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.8 — flux division.**

**Problem:** mmf 200 A-t drives two parallel core paths: `ℛ1 = 100000`, `ℛ2 = 300000 A-t/Wb`. Find the flux in each parallel path.

```
mmf source 200 A-t across two parallel reluctance paths ℛ1 ∥ ℛ2
flux divides inversely with reluctance (current divider dual)
```

Plan: conductance division — Φ1 takes the larger share.


**Solution:**

1. Common mmf (parallel permeances): total permeance `1/ℛ1 + 1/ℛ2`.

2. Fluxes: `Φ1 = 200/100000 = 0.002 Wb` (2 mWb).

3. `Φ2 = 200/300000 = 0.0006667 Wb` (0.6667 mWb).

4. Lower reluctance takes triple flux.

**Engineering check:** Magnetic circuit laws mirror electric parallels exactly, with flux for current. ✓


### 7.6.4 Eddy and hysteresis loss scaling

Eddy-current loss scales as `f^2 B_m^2 t^2/ρ`, where `t` is lamination thickness. Doubling frequency quadruples eddy loss at fixed flux density. Halving lamination thickness quarters it. That is why cores are laminated and why 400 Hz aircraft transformers are delicate. Hysteresis loss scales roughly with frequency and `B_m^1.6` (Steinmetz form). Both losses heat cores even at no load. Chapter 8 OC tests measure their sum.

### 7.6.5 Pioneer spotlight: Faraday

Michael Faraday (1791–1867) found electromagnetic induction in 1831. Moving a magnet through a coil produced fleeting current. He quantified direction (Lenz formalised the sign) and built the first generators. Every transformer, alternator and induction motor in this book is his experiment industrialised. His field concept replaced action-at-a-distance wires with space-filling fields.

### 7.6.6 Permeance viewpoint `[Advanced Extension]`

Permeance `℘ = 1/ℛ` parallels-add like conductance. The P7.3 parallel pair (`ℛ1 = 200000`, `ℛ2 = 300000 A-t/Wb`): permeances `5.0000 µWb/A-t` (1/200000 = 5.0000×10⁻⁶ Wb/A-t) and `3.3333×10^-6 Wb/A-t` (1/300000) sum to `8.3333×10^-6 Wb/A-t`, inverting to the 120000 A-t/Wb equivalent. Picking whichever representation (ℛ for series, permeance for parallel) minimises algebra parallels Chapter 4 impedance/admittance discipline exactly.






### 7.6.7 Leakage paths as parallel reluctances

Unintended air paths between core limbs add parallel reluctances stealing flux from working sections (Section 7.2; see Section 7.6.10 on leakage inductance). Interleaving windings and tight joints raise working-path permeance share. Measured inductance below prediction usually indicts leakage or gap miscounts before material data.

Leakage flux links only its own winding, behaving as series inductance in transformer models (Chapter 8 short-circuit tests measure it). Interleaving primary and secondary windings slices leakage paths thin, raising coupling k toward unity. E-core geometry, bobbin dimensions and winding placement are leakage engineering. Signal transformers want tight coupling; ballasts and neon supplies exploit deliberate leakage as current limiting. Welding transformers design leakage as the drooping characteristic itself. Every coupled-coil application chooses k on purpose. The coefficient stops being a measured nuisance and becomes a design variable.



### 7.6.8 Concept check

**Q1.** Gap reluctance formula? **Answer:** `l_gap/(μ0 A)`.
**Q2.** Inductance proportional to N how? **Answer:** `N^2`.
**Q3.** Eddy loss frequency scaling? **Answer:** `f^2`.
**Q4.** Perfect coupling means `k` equals? **Answer:** 1.

### 7.6.9 Gapped-core inductance worked

**Common trap:** parallel reluctances: equivalent is the parallel formula on ℛ (conductances add). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.9 — air gap dominates (compact drill).**

**Problem:** `N = 200`, core area `5×10^-4 m^2`, 1 mm gap. Estimate L and B at 1 A (iron neglected).

```
gapped core, iron neglected: ℛ ≈ lg/(μ0A) dominates
L = N²/ℛ_gap; B = μ0·N·i/lg at 1 A
```

Plan: gap-only reluctance estimate (lower bound on ℛ, upper on L).


**Answer:** `ℛgap = 1.5915×10^6 A-t/Wb`; `L = N^2/ℛ = 0.0251 H`; `Φ = 1.2566×10^-4 Wb`; `B = 0.2513 T` (below saturation — linear estimate holds).

**Engineering check:** Gaps linearise cores and park the stored energy (flyback).
### 7.6.10 Stored energy in coupled coils

Stored energy: `W = ½L1i1^2 + ½L2i2^2 ± Mi1i2`. Sign follows flux aiding or opposing. `W` must be non-negative for every current pair (a passive field cannot store negative energy). With the opposing sign, minimising over `i2` at fixed `i1` gives `i2 = ∓M·i1/L2` and a minimum `Wmin = ½L1i1^2(1 − M^2/(L1L2))`. Non-negativity (`Wmin ≥ 0`) forces `M^2 ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`.

Equality (`k = 1`) is perfect coupling with zero leakage energy; every real core sits below it. At k = 1 all flux links both coils; no leakage energy exists separately. With k < 1, leakage flux stores energy uncoupled from the other coil. Leakage behaves as series inductance in transformer equivalent circuits. Short-circuit tests (Chapter 8) measure leakage directly. Open-circuit tests measure magnetising (coupled) behaviour. Two bench tests thus separate what one equation mixes. Elegant.


### 7.6.11 Hysteresis loop reading

Loop area (B vs H axes) equals hysteresis energy loss per cycle per unit volume. Steep initial slope means high permeability: easy magnetisation. Remanence `Br` is flux left at H = 0. Coercivity `Hc` is reverse field to demagnetise. Soft magnets (transformers, motors): high μ, low Hc, narrow loops.

Permanent magnets occupy the opposite corner: high Br and Hc, square loops. Ferrites trade saturation flux for high-frequency low loss. Material choice is loop-shape choice. Chapter 8 measures only the sum `Pc` (hysteresis plus eddy) from the open-circuit test; separating the two mechanisms needs tests at varying frequency and flux, beyond a single loop reading.


### 7.6.12 Magnetic shielding and core technologies

High-μ enclosures shunt stray flux around sensitive circuits. Shielding effectiveness improves with permeability and thickness. Saturated shields fail silently: flux spills once μ collapses. Mu-metal shields (μr ≈ 10⁵) protect magnetometers and audio stages. Laminated cores interrupt eddy paths (Section 7.6.4 scaling). Powder cores distribute microscopic gaps: stable inductance, soft saturation. Each core technology answers a different line of the loss table. The design questions are why laminated, why gapped, why ferrite at RF. Answers: eddy suppression, linearity, frequency range — respectively.


### 7.6.13 Force between conductors

Two parallel conductors 0.1 m apart carrying 100 A each in the same direction attract with: `F/L = μ0·I1·I2/(2πd) = (4π×10^-7 × 10^4)/(2π × 0.1) = 0.0200 N/m`. At short-circuit currents of 10 kA the same spacing feels 200 N/m. Busbar bracing is sized for that transient, not steady load. Motor torque is conductor force integrated around the rotor. Chapter 9 converts it into `T = kΦ·Ia` proportionality. Same physics, three costumes: busbar force, relay attraction, shaft torque. Recognising the family resemblance accelerates every machines chapter.

### 7.6.14 Inductance measurement methods

AC bridge methods measure L and its series resistance at a stated frequency. LCR meters excite the component at instrument-chosen levels; saturation state differs from power-level operation, so values transfer cautiously. Voltmeter-ammeter method (source, series resistor, meter pair) measures |Z| and power, separating R from X via trigonometry.

Resonance method (Chapter 5) measures L precisely from a known capacitor and the resonant frequency: sensitivity follows Q. DC incremental inductance (slope of flux-linkage curve) governs transient behaviour in saturating iron. Small-signal inductance near an operating point can differ wildly from large-signal averages. Always state test frequency, voltage and bias with any quoted inductance. Appendix B component-testing stations (L15) rehearse meter-based characterisation.


### 7.6.15 Permanent magnet load lines

Magnet MMF source behaviour differs: operating point slides along the demagnetisation curve determined by permeance coefficient (load line slope set by external circuit reluctance). Maximum energy product `(BH)max` grades magnet materials on datasheets. Ferrite, NdFeB and SmCo families trade strength, temperature range and cost.

Motors with surface magnets (Chapter 11 PMSM) live on this load line: air gap reluctance (Section 7.3) sets the working point. Magnet temperature coefficients demand thermal checks; NdFeB weakens irreversibly beyond grade limits. Keeping magnets away from demagnetising ampere-turns is a design rule across machines chapters. BEE scope: load-line picture and (BH)max vocabulary.

### 7.6.16 Energy stored in the air gap `[Advanced Extension]`

**Common trap:** neglecting iron reluctance overestimates L — state it as a bound. (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.10 — gap energy two ways (compact drill).**

**Problem:** Gapped core of Example 7.6 (`B = 0.2513 T`, gap volume `5×10^-7 m^3`). Gap stored energy two ways.

```
gap volume A·lg = 5×10⁻⁷ m³ at B = 0.2513 T (Ex 7.9 core)
energy two ways: B²/(2μ0)·volume and ½·Φ·mmf_gap
```

Plan: energy density × volume must equal ½Φ·F_gap.


**Answer:** `B^2/(2μ0) = 25132 J/m^3` → `0.0126 J`; circuit route `½LI^2 = 0.0126 J` ✓.

**Engineering check:** Energy-storage inductors are gap-volume designs.
### 7.6.17 Gap fringing

Flux bulges outward at gap edges (fringing), so effective gap area exceeds pole area by a perimeter-dependent allowance. Reluctance falls slightly below the flush formula (Section 7.2). For small gaps relative to pole dimensions the correction is a few percent. Wide-gap, narrow-pole geometries fringe heavily and model poorly with simple formulas — finite-element analysis territory.

BEE scope: name fringing as the correction direction (lower reluctance, higher L than flush estimate). Measurement beats modelling at wide gaps — which is why gap dominance is confirmed against measured magnetising current (Chapter 8 open-circuit test) rather than trusted from geometry alone.



### 7.6.18 Saturation ceiling check

**Common trap:** energy in gap volume uses B²/(2μ0) — not ½Φ·mmfₜₒₜₐₗ (iron share excluded). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.11 — when linear L lies (compact drill).**

**Problem:** Series path `Φ = 0.001 Wb`, `A = 5×10^-4 m^2`, `N = 200`, 1 mm gap. Find B and judge saturation.

```
series iron+gap path at Φ = 1 mWb: B = Φ/A
judge against knee (~1.2–1.5 T): linear μr or saturated?
```

Plan: compute B first; saturation verdict decides which μr story applies.


**Answer:** `B = 2 T` — at the electrical-steel knee (1.8–2.0 T); linear `L = 0.0251 H` overstates incremental inductance. Remedies: larger area, wider gap share, less NI.

**Engineering check:** Always close magnetic designs with the B-versus-knee comparison.

**Common trap:** linear μr verdict must be checked against B, not assumed from μr alone. (See also the Common Errors Clinic, Section 7.7.)

## 7.7 Common errors clinic

- **Using `μr` in saturation.** Permeability collapses past the knee.
- **Forgetting the gap.** 71 percent lesson, Section 7.3.
- **Dot errors in coupled coils.** Sign of `2M` flips. State dots first.
- **Confusing `B` and `H` units.** Tesla vs A/m. Check dimensions (Chapter 0).
- **Leakage ignored in transformers.** Real coupling `k<1` always.


## 7.8 Chapter summary

- `F = Ni`, `Φ = F/ℛ`, `ℛ = l/(μA)`, `B = Φ/A`, `H = Ni/l`, `B = μH`.
- A small air gap dominates reluctance: gap share exceeded 71 percent in Example 7.2.
- `L = N^2μA/l`. Stored energy `(1/2)Li^2`.
- `M = k√(L1L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.
- Saturation flattens the B-H curve near 1.5-2 T. Hysteresis and eddy currents are core losses.

## 7.9 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P7.1** A coil has `N = 300`, `i = 2 A`, mean length 0.3 m, `μr = 1200`. Find `H` and linear-model `B`. Why would a real core differ? `[A]`
- **P7.2** Find reluctance for `l = 0.5 m`, `μr = 500`, `A = 4×10^-3 m^2`. `[A]`
- **P7.3** Parallel magnetic paths: reluctances `ℛ1 = 200000` and `ℛ2 = 300000 A-t/Wb` in parallel across an mmf of 600 A-t. Find the equivalent reluctance and total flux. `[A]`
- **P7.4** Coupled coils `L1 = 0.1 H`, `L2 = 0.05 H`, `M = 0.02 H` in series. Find the equivalent inductance for aiding and for opposing connection. `[A]`
- **P7.5** Find the mmf dropped across a 1 mm air gap at flux density 0.8 T. `[A]`

**Section B — standard.**
- **P7.6** Apply 600 A-t to the core of P7.2. Find flux and flux density. `[B]`
### Tier B — Standard university mastery `[B]`

- **P7.7** Find inductance for `N = 400`, `μr = 600`, `A = 10^-3 m^2`, `l = 0.2 m`. `[B]`
- **P7.8** Coils have `L1 = 0.2 H`, `L2 = 0.45 H`, `k = 0.9`. Find mutual inductance. `[B]`
- **P7.9** Flux is 2 mWb through 2×10⁻³ m². Find flux density. `[B]`
- **P7.10** A coil has `N = 100`, `i = 1 A`, `l = 0.3 m`, `μr = 800`, `A = 2×10^-3 m^2`. Find flux. `[B]`
- **P7.11** Iron path: `l = 0.3 m`, `μr = 800`, `A = 3×10^-4 m^2`. Find the path reluctance. `[B]`
- **P7.12** Permeances `℘1 = 1/100000` and `℘2 = 1/250000 Wb/A-t` in parallel. Find the equivalent reluctance. `[B]`
- **P7.13** Gapped core: iron `le = 0.4 m`, `μr = 1000`; gap `lg = 0.5 mm`; `A = 4×10^-4 m^2`; `N = 250`. Find L. `[B]`

**Section C — extension.**
- **P7.14** For P7.8 coils in series opposition, find total inductance. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P7.15** An air gap carries `B = 1 T`. Find `H` in the gap and explain the design consequence. `[C]`
- **P7.16** `M = 0.12 H`, `L1 = 0.09 H`, `L2 = 0.25 H`. Find `k`. `[C]`
- **P7.17** A 500-turn coil on a core of reluctance 200000 A-t/Wb carries 1.5 A. Find the flux, the inductance, and the stored energy. `[C]`
- **P7.18** Derive the series-aiding equivalent inductance `Leq = L1 + L2 + 2M` from the coupled terminal equations. `[C]`
- **P7.19** Design: on the gapped core of the inductance problem (`ℛi + ℛg = 1790000 A-t/Wb`), choose N for L = 10 mH. `[C]`

- **P7.20** Coils `L1 = 0.1 H`, `L2 = 0.4 H`. A measurement claims `M = 0.25 H`. Prove it impossible by evaluating stored energy at the minimising current pair. `[C]`
- **P7.21** Repeat the two-mesh coupled-coil example of Section 7.6.1 with the secondary coil reversed (dots opposing), same mesh references. Find mesh currents and load voltage, and comment on magnitude versus the aiding case. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE07-BHCURVE](../06_BOOK_ASSETS/qrcodes/BEE07-BHCURVE.png) **B-H saturation sim** — `BEE07-BHCURVE` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE07-BHCURVE

![BEE07-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE07-QUIZ.png) **Ch7 quiz** — `BEE07-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE07-QUIZ


# Chapter 8 — Single-Phase and Three-Phase Transformers

Principle, EMF equation, OC/SC tests, equivalent circuit, regulation, efficiency. — losses, autotransformer, three-phase connections.

### Why This Matters

The transformer settled the AC-versus-DC grid debate with physics: alternating current can be stepped up for efficient transmission, then stepped back down for safe use, while direct current cannot be transformed at all. That one stationary, brushless device made today's grid topology possible. Two bench tests, open-circuit and short-circuit, characterise any unit completely enough to predict voltage regulation, efficiency at any load, and prospective fault current. This chapter derives the equivalent circuit from those tests, then applies it to regulation, efficiency curves, parallel operation, and autotransformer savings.

## 8.0 A stationary AC voltage changer

A transformer has two windings on one iron core. Engineers utilize the fundamental concepts of the equivalent circuit to identify which transformer model fits each application before computing regulation or efficiency. No part moves. Alternating flux in the core links both windings. Voltage in each winding follows Faraday's law. Power crosses by magnetic coupling, with no electrical connection. Frequency never changes. Voltage magnitude changes by turns ratio. That one trick enables long-distance transmission at high voltage and safe utilisation at low voltage. This chapter builds the ideal machine first, then adds losses step by step.

## 8.1 Principle and EMF equation

Apply sinusoidal voltage to the primary (`N1` turns). Flux `Φ(t) = Φ_m sin(ωt)` circulates in the core. Induced primary emf is `e1 = -N1 dΦ/dt`. Its rms value is the emf equation:

```
E = 4.44 f Φ_m N        volts, hertz, weber, turns
```

The same flux links the secondary (`N2` turns). Secondary emf obeys the same form with `N2`. Voltage ratio therefore equals turns ratio:

```
E1/E2 = N1/N2 = a (transformation ratio)
```

Cores are built from thin insulated laminations. Laminations cut eddy-current paths (Chapter 7). Core-type construction wraps windings around the core limbs. Shell-type construction surrounds windings by core. Both serve the same magnetic circuit.

**Worked Example 8.1 — EMF equation and ratio.**

**Problem:** Supply 50 Hz, peak flux 0.01 Wb, `N1 = 500`. Find E1 and, for N2 = 100, E2 and the turns ratio.

```
primary N1=500 turns linking peak flux Φm=0.01 Wb at 50 Hz
E1 = 4.44·f·N1·Φm (Faraday averaged over cycle); E2 by turns ratio
```

Plan: EMF equation from flux peak; secondary scales by N2/N1.


**Solution:**

1. `E1 = 4.44 × 50 × 0.01 × 500 = 1110 V`.

2. `With N2 = 100, E2 = 4.44 × 50 × 0.01 × 100 = 222 V`.

**Engineering check:** Ratio `a = 5`. Step-down by five, frequency unchanged. ✓

![Figure 8.1: Transformer schematic (ideal EMF ratio E1/E2 = N1/N2)](../06_BOOK_ASSETS/figures/fig11_transformer_schematic.png)


### Core Derivation — transformer EMF equation

One line of Faraday's law plus one RMS conversion. Label each named step; the derivation is short enough to show every move.

1. The core flux is sinusoidal: `Φ(t) = Φm·sin(ωt)`, with Φm the peak flux in webers and `ω = 2πf`.

2. Faraday's law for N turns: `e = −N·dΦ/dt = −N·Φm·ω·cos(ωt)`. The peak induced emf is therefore `em = N·Φm·ω = 2πf·N·Φm` volts.

3. A sine's RMS value is its peak divided by √2: `E = em/√2 = (2π/√2)·f·Φm·N`.

4. The constant evaluates to `2π/√2 = 4.4429 ≈ 4.44`.

5. Hence `E = 4.44·f·Φm·N` volts, with f in hertz, Φm in webers and N the turn count of the winding concerned. The secondary obeys the same equation with its own N2, which is why `E1/E2 = N1/N2`.

Derive the 4.44 from 2π/√2 in the answer; never quote it as a memorised constant.

**Common trap:** 4.44 factor already contains √2·(2/π)·... — do not multiply by √2 again. (See also the Common Errors Clinic, Section 8.8.)

## 8.2 Ideal transformer behaviour

An ideal transformer has no losses and infinite core permeability. Magnetising current vanishes. Ampere-turns balance: `N1 I1 = N2 I2`. Input VA equals output VA. Reflected load impedance scales with `a^2`:

```
Z_seen_at_primary = a² × Z_load_secondary
```

**Worked Example 8.2 — ideal currents.**

**Problem:** A 2300/230 V ideal unit (a = 10) delivers 10 A at 230 V. Find the primary current.

```
ideal 2300/230 V unit (a=10) delivering 10 A at 230 V
ampere-turns balance: N1I1 = N2I2 -> I1 = I2/a
```

Plan: ideal transformer conserves VA (and ampere-turns).


**Solution:**

1. Primary current is `230 × 10/2300 = 1 A`.

2. Power in equals power out: 2300 VA both sides.

3. Real units draw magnetising current and dissipate losses.

**Engineering check:** Sections 8.3 to 8.5 measure both effects. ✓

**Common trap:** ideal current ratio inverts the voltage ratio (I1 = I2/a). (See also the Common Errors Clinic, Section 8.8.)

## 8.3 No-load behaviour and core loss

With secondary open, primary draws only no-load current `I0`. `I0` has two components. Magnetising component `Im` lags flux voltage by 90 degrees. Core-loss component `Iw = Pc/V` is in phase with voltage. `Ic` (core-loss, sometimes written `Iw`) plus `Im` gives `I0` by phasor sum:

```
I0² = Im² + Iw²
Pc = V × Iw
```

Core loss `Pc` is hysteresis plus eddy loss at rated flux.

**Why the magnetising current is peaked (saturation harmonics).** The supply voltage fixes the flux: by Faraday's law (`v1 ≈ N1·dΦ/dt`, winding drop small at no load), sinusoidal voltage forces sinusoidal flux `Φ(t)`. But `i_m` is not proportional to `Φ` — it is read off the saturating `B-H` curve. Near the flux peaks the curve flattens, so a disproportionate current spike is needed to push `B` through the knee:

```
 Φ(t) sinusoidal            i_m(t) peaked (3rd-harmonic rich)
    _-Φm-                 _          _
   /     \                 _            _
  /       \               / \        /   \
  \       /             \   /      \   /
   ‾-Φm-                 ‾ ‾        ‾ ‾
```

The peaked wave contains odd harmonics, dominated by the 3rd. Two consequences: (1) the phasor-circuit branch `Xm` represents **only the fundamental component** of `i_m` — harmonic distortion is invisible to the linear model and appears only in measurements (sound, neutral currents in three-phase banks). (2) A delta winding traps the third-harmonic mmf in its mesh (Section 8.7), which is one reason delta connections keep flux (and voltage) clean.

At rated flux the distortion is a few percent; push flux 10% over rating and `i_m` distortion explodes — the same knee the inrush derivation below slams into. It is present whenever the transformer is energised. Copper loss at no load is negligible because the primary draws only the small no-load current `I0`: open-circuit input power is therefore taken as core loss alone.

## 8.4 Equivalent circuit

The standard per-phase equivalent circuit has four elements:

```
R_c  (core-loss resistance, parallel)     X_m  (magnetising reactance,
parallel)
R_eq (winding resistance, series)         X_eq (leakage reactance,
series)
```

**Derivation (coupled coils to T-equivalent).** Refer the secondary to the primary (`a = N1/N2`, `L2' = a^2L2`, `I2' = I2/a` flowing out of the positive secondary terminal, primed voltage `V2' = a·V2`). Chapter 7's coupled-coil equations become `V1 = R1I1 + jωL1I1 − jω(aM)I2'` and `V2' = jω(aM)I1 − jωL2'I2' − R2'I2'`. Name the magnetising inductance `Lm = aM` and the leakages `Ll1 = L1 − aM`, `Ll2' = L2' − aM`. With magnetising current `Im = I1 − I2'` the equations regroup exactly:
`V1 = (R1 + jωLl1)I1 + jωLm(I1 − I2')` `V2' = jωLm(I1 − I2') − (R2' + jωLl2')I2'` Read as a circuit: series arms `R1 + jωLl1` and `R2' + jωLl2'` with shunt branch `jωLm` between them carrying `Im` — the T-equivalent, derived rather than narrated.

(Moving the shunt branch to the primary terminals, neglecting the small drop across the primary series arm `R1 + jωLl1` that the move bypasses, gives the cantilever approximate circuit of most hand calculations.) Refer all values to one side by `a^2` scaling. Series elements `R_eq, X_eq` cause regulation and copper loss. Shunt elements `R_c, X_m` cause no-load current and core loss. Open-circuit and short-circuit tests measure the pairs separately. That separation is why two tests suffice for a four-element model.

**Worked Example 8.3 — open-circuit test (LV side).**

**Problem:** 5 kVA, 2300/230 V unit. OC test on LV at rated voltage: `V0 = 230 V`, `I0 = 1.0 A`, `P0 = 80 W` (core loss). Find Rc and Xm referred to the LV side from the open-circuit test.

```
OC test on LV side: 230 V applied LV, HV open
wattmeter reads core loss; I0 phasor splits into Iw (in phase) + Im
(lagging)
```

Plan: Rc from P0, Xm from the quadrature current component.


**Solution:**

1. `R_c (LV) = V0^2/P0 = 230^2/80 = 661.25 Ω`.

2. Referred to HV: `661.25 × 100 = 66125 Ω`.

3. Core-loss component: `Iw = 80/230 = 0.3478 A`.

4. Magnetising component: `Im = √(1^2 - 0.3478^2) = 0.9376 A`.

```
X_m (LV) = 230/0.9376 = 245 Ω; referred HV: 24500 Ω
```

**Engineering check:** No-load phase angle: `cos^-1(80/(230×1)) = 69.6°`. ✓

**Common trap:** OC test on LV with HV open (never OC from HV at rated volts on a step-up misuse). (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.4 — short-circuit test (HV side).**

**Problem:** 5 kVA, 2300/230 V unit of Worked Example 8.3. Short the LV side. Raise HV voltage until rated HV current flows. Readings at rated current: `V_sc = 115 V`, `P_sc = 120 W`. Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.

```
SC test: LV shorted, HV raised only to 115 V for rated current
wattmeter reads full-load copper loss; Zeq from V/I at this reduced
voltage
```

Plan: at rated current, Psc/I² = Req; Xeq by quadrature subtraction.


**Solution:**

1. Rated current: `5000/2300 = 2.1739 A`.

2. Readings: `V_sc = 115 V`, `P_sc = 120 W`.

3. Equivalent impedance: `Z_eq = 115/2.1739 = 52.90 Ω`.

4. Equivalent resistance: `R_eq = P_sc/I_sc^2 = 120/2.1739^2 = 25.392 Ω`.

5. Leakage reactance: `X_eq = √(52.9^2 - 25.392^2) = 46.4 Ω`.

6. Per-unit on rating (rated current and rated voltage both enter): `Z% = I_rated·Z_eq/V_rated × 100 = V_sc/V_rated × 100 = 115/2300 × 100 = 5.00%`; `R% = P_sc/S_rated × 100 = 120/5000 × 100 = 2.40%`; `X% = √(Z%^2 − R%^2) = √(25 − 5.76) = 4.3863%`.

**Engineering check:** `P_sc` at rated current is full-load copper loss: 120 W. ✓



**Exact T vs cantilever approximation (checked on the 5 kVA running unit).** Moving the shunt branch (`Rc ∥ Xm`) to the supply terminals (cantilever model) drops the voltage drop across `R1 + jX1` acting on the magnetising current — a second-order error. On the Section 8.3/8.4 unit at full load, 0.8 pf lagging: exact T-circuit supply current `|I| = 2.160 A`; cantilever model gives `2.165 A` — a difference of **0.22%**, far below nameplate tolerance. Use the cantilever for hand work; use the exact T when magnetising current is a large fraction of load current (small units, overload). *Remark on ratios:* the T-equivalent derived from coupled coils uses the physical turns ratio `a = N1/N2`, which guarantees both leakage inductances positive. An arbitrary mathematical referral ratio (e.g. matching rated voltages of dissimilar units) can split total leakage so one side goes negative — algebraically equivalent at the terminals, non-physical inside. Negative leakage in a model is a referral choice, not a discovery.

**Common trap:** SC voltage is a few percent of rated — applying rated volts on short circuit destroys the unit. (See also the Common Errors Clinic, Section 8.8.)

## 8.5 Voltage regulation

Regulation compares no-load and full-load secondary voltage at fixed primary voltage:

```
% regulation = (V2_no-load - V2_full-load)/V2_full-load × 100
```

Approximate formula at load power factor `cos φ`:

```
%Reg ≈ R% cos φ ± X% sin φ      (+ lagging, − leading)
```

**Worked Example 8.5 — regulation at 0.8 pf.**

**Problem:** Unit of Examples 8.3–8.4 at full load, pf 0.8 lagging. Find R%, X% and the full-load regulation %Reg at pf 0.8 lagging.

```
percent impedances R%=2.4, X%=4.39 (from Ex 8.4) at pf 0.8 lagging
regulation ≈ R%cosφ + X%sinφ (linearised), then exact phasor check (Ex
8.10)
```

Plan: linearised formula first; know its error domain.


**Solution:**

1. `%Reg ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (lagging: plus sign).

2. Secondary voltage falls about 4.55 percent from no-load to full load.

**Engineering check:** Leading loads can give negative regulation (voltage rise). ✓

### Core Derivation — approximate voltage regulation %Reg ≈ R%cosφ ± X%sinφ

Regulation is the no-load-to-full-load voltage rise. The approximate formula drops only second-order terms, and the derivation shows exactly which terms and why the sign flips for leading loads.

1. Refer everything to one side. Let V2₀ be the no-load secondary voltage (fixed by the applied primary voltage) and let the load draw I2 at power factor cosφ.

2. On load, the internal drops subtract phasorially: `V2 = V2_0 − I2·(R2 + jX2)` for lagging current, so the magnitude falls by approximately the in-phase component of the drops.

3. Resolving the drop along the voltage axis: `V2_0 − V2 ≈ I2·R2·cosφ + I2·X2·sinφ` for lagging power factor. For leading power factor the reactive term changes sign: `I2·R2·cosφ − I2·X2·sinφ`.

4. Divide by the full-load secondary voltage `V2` and multiply by 100, defining `R% = I_rated·R2/V2,rated × 100` and `X% = I_rated·X2/V2,rated × 100` on the rated (full-load) base of Section 8.5: `%Reg ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. The rated base is the full-load voltage by definition — it is not the no-load voltage `V2_0`, which is higher by roughly the regulation itself. Replacing `V2_0` by `V2` in the denominator of step 3 changes the result only at second order (the same order already discarded), so the full-load base costs nothing and matches the definition used throughout this chapter.

The ± sign carries the physics. The approximation neglects the quadrature drop's second-order effect on magnitude. Exact form, whenever percent impedance is large: with full-load secondary phasor `V2` as reference and load current `I2 = I_rated(cosφ − j·sinφ)` lagging (`cosφ + j·sinφ` leading), the no-load voltage is `V20 = V2 + I2(R2 + jX2)` and `%Reg_exact = (|V20|/|V2| − 1) × 100`. Worked Example 8.10 carries the exact-versus-approximate comparison at 10 percent impedance, where the approximation error reaches half a percentage point on leading loads.

**Common trap:** linearised regulation at high X% drifts from exact phasor regulation. (See also the Common Errors Clinic, Section 8.8.)

## 8.6 Efficiency and maximum efficiency

Efficiency is output over input:

```
η = P_out / (P_out + P_core + P_cu)
P_cu(x) = x² × P_cu_full-load
```

`x` is load fraction. Core loss is constant at rated voltage. Copper loss varies with current squared. Differentiate before asserting: with `x` the load fraction, output `x·S·pf` (writing `S` for rated throughput), `η(x) = x·S·pf/(x·S·pf + Pcore + x^2·Pcu,FL)`. The quotient derivative collapses to numerator proportional to `Pcore − x^2·Pcu,FL`, vanishing exactly when `x^2·Pcu,FL = Pcore`. Maximum efficiency occurs when copper loss equals core loss:

```
x² P_cu,FL = P_core
x = √(P_core / P_cu,FL)
```

**Worked Example 8.6 — efficiency figures.**

**Problem:** Unit of Examples 8.3–8.5. Losses: core 80 W, full-load copper 120 W. Find the full-load efficiency at pf 0.8.

```
core loss 80 W (constant) + copper loss 120 W at full load
output 5000×0.8 = 4000 W; η = Pout/(Pout + losses)
```

Plan: efficiency from loss split at the stated load.


**Solution:**

1. Full load at pf 0.8: output 4000 W.

```
η = 4000/(4000 + 80 + 120) = 95.2%
```

2. Maximum-efficiency load fraction: `x = √(80/120) = 0.8165`.

3. At that load (pf 0.8): output `0.8165 × 4000 = 3270 W`.

```
Losses: 80 + 0.8165² × 120 = 160 W
```

```
η_max = 3270/(3270 + 160) = 95.3%
```

4. Distribution transformers are designed for peak near half load.

**Engineering check:** They stay energised all day but load heavily only briefly. ✓

**Common trap:** copper loss scales as x², core loss constant — max-efficiency load is √(Pc/Pcu,FL). (See also the Common Errors Clinic, Section 8.8.)

![Figure 8.2: Transformer T-equivalent and cantilever equivalent circuits](../06_BOOK_ASSETS/figures/fig32_transformer_equivalents.png)


## 8.7 Autotransformer and three-phase units

An autotransformer shares one winding between input and output. Only the differing turns transform power magnetically. Winding VA rating is `S × (1 - V_lower/V_higher)`. Copper saving is large for ratios near unity. Isolation is lost: primary and secondary share a conductor. Short-circuit currents rise. Protection must respect that.

**Worked Example 8.7 — autotransformer saving.**

**Problem:** A 2500 VA, 2300/2000 V autotransformer winding. Find the VA handled magnetically (the transformed VA).

```
autotransformer 2500 VA, 2300/2000 V: common winding section
transformed VA = VL·(VH−VL)/VH fraction of throughput VA
```

Plan: only the voltage-difference VA is magnetically handled.


**Solution:**

1. A 2500 VA, 2300/2000 V autotransformer winding handles: `2500 × (1 - 2000/2300) = 326 VA` magnetically.

2. The remaining power transfers conductively.

**Engineering check:** Same throughput, far less winding copper. ✓

Three single-phase units, or one three-phase core with three wound limbs (one HV/LV winding pair per limb), form three-phase transformers.
*star-star, star-delta, delta-delta* choice sets phase shift and neutral access.
Chapter 6 relations apply per phase. Rating is `√3 V_L I_L` exactly as for loads.

**Common trap:** autotransformer VA handled magnetically is only the transformed fraction. (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.8 — three-phase Y–Δ transformer currents.**

**Problem:** A three-phase transformer has a delta HV winding (400 V line) and a star LV winding (230 V line). The LV star delivers 20 A line current. Find the per-phase turns ratio, the HV phase current, and the HV line current; verify power balance.

```
delta HV (400 V line) -> star LV (230 V line), LV line current 20 A
per-phase ratio from phase voltages; delta phase current = line/√3
```

Plan: convert to per-phase first — ratios live on phases, currents on lines.


**Solution:**

1. Per-phase voltages: HV delta phase voltage equals line voltage, `400 V`. LV star phase voltage `230/√3 = 133 V`.

2. Per-phase turns ratio: `a = 400/133 = 3.0123`.

3. LV star: phase current equals line current, `20 A`. Referred HV phase current: `20/3.0123 = 6.6395 A`.

4. HV delta: line current is √3 times phase current: `√3 × 6.6395 = 11.5 A`.

5. Power audit: HV side `√3 × 400 × 11.5 = 7967.4 W`; LV side `√3 × 230 × 20 = 7967.4 W`. Equal, as an ideal transformer demands.

**Engineering check:** The √3 from the delta line/phase relation and the √3 inside the star ratio conspire to make the line ratio exactly `400:230` while phase quantities differ — always convert to per-phase before applying turns ratios. ✓



### 8.7.1 All-day efficiency

Distribution transformers stay energised 24 hours. Core loss runs all day. Copper loss follows load — as `x(t)^2`, not as the square of the average load. Example unit (Examples 8.3–8.6): core 80 W always; copper 120 W at full load (`x = 1`); full-load output 4000 W at pf 0.8. Take a stated 24-hour schedule: 8 h at `x = 0.8`, 8 h at `x = 0.4`, 8 h at no load. Mean load fraction: `x̄ = (0.8 + 0.4 + 0)/3 = 0.40`. Mean squared load fraction: `⟨x^2⟩ = (0.64 + 0.16 + 0)/3 = 0.2667`. The two differ — by Jensen's inequality `⟨x^2⟩ ≥ ⟨x⟩^2` always, with equality only for a perfectly flat load.

Energy audit over 24 h: output `0.40 × 4000 W × 24 h = 38.4 kWh`; core `80 × 24 = 1.92 kWh`; copper `120 × ⟨x^2⟩ × 24 = 0.768 kWh` (equivalently `120 × (0.64×8 + 0.16×8) Wh`). All-day efficiency: `38.4/(38.4 + 1.92 + 0.768) = 93.46%`. (Short-cutting copper loss as `120 × x̄^2 = 19.2 W` would understate it here by a third — and by a factor of two on a 12 h-at-80-percent/12 h-off schedule: `⟨x^2⟩ = 0.32` against `x̄^2 = 0.16`, average copper 38.4 W against 19.2 W at the same mean load.) Designers therefore bias peak efficiency toward light load for distribution duty. Power transformers peak near full load instead. Duty decides design — integrated as `∫x(t)^2dt`, never as `(∫x dt)^2`.

### 8.7.2 Pioneer spotlight: Gibbs and Stanley

John Dixon Gibbs — not his Yale namesake Josiah Willard Gibbs, the thermodynamics physicist — with Lucien Gaulard built the first practical transformer distribution system, shown at Turin in 1884. William Stanley, working for Westinghouse, turned that demonstration into efficient manufacturable units and the first commercial AC distribution networks. Together they made Chapter 8 testable technology within a decade. OC and SC tests in Appendix B are that programme reduced to bench practice.

### 8.7.3 Percent impedance as voltage

Percent impedance restated as voltage: the short-circuit test voltage (40 V on 400 V base) IS the percent impedance readout (Section 8.7.7). Regulation estimates (Section 8.7.8; Example 8.8: 9.1962 percent lagging) and fault division (Section 8.7.13) both consume this single number. Utilities specify %Z in procurement because it prices protection, regulation and stability in one datum. BEE scope: fluent conversion between the three statements (ohms, volts at test, percent).

Percent impedance is simultaneously a regulation figure and a fault-current divider: prospective short-circuit current ≈ rated current ÷ (%Z/100). An 8-percent-impedance unit passes about 12.5 times rated current into a bolted LV fault. Utility transformers specify low %Z for regulation; industrial units may specify higher %Z to limit fault duty on switchgear. Impedance is therefore an economic safety valve printed on the nameplate. Inrush (Section 8.7.5) and through-fault mechanical forces (Section 7.6.13) complete the short-circuit story. Regulation and fault division pair naturally in single questions. Answer both from %Z without re-deriving.







### 8.7.4 Parallel operation conditions `[Advanced Extension]`

Transformers in parallel must share load stably. Requirements: same voltage ratio, same polarity marks, similar percent impedance, same phase group (three-phase). Ratio mismatch circulates current even at no load. Impedance mismatch unbalances sharing. Polarity errors short the secondaries. Appendix B polarity experiment (L17) exists for this reason.


### 8.7.5 Magnetising inrush awareness `[Advanced Extension]`

Energising a transformer can saturate the core transiently. Magnetising inrush peaks many times rated current for cycles. Protection must ride through inrush without tripping on genuine faults. Harmonic restraint in relays distinguishes the two. BEE scope needs awareness, not relay settings.

**Flux-doubling derivation (why inrush happens).** Switch the primary onto `v(t) = V_m·sin(ωt)` at `t = 0`. Faraday: `N1·dΦ/dt = V_m·sin(ωt)`. Integrate:

```
Φ(t) = Φ_rem + (V_m/(N1·ω))·(1 − cos ωt) = Φ_rem + Φ_m·(1 − cos ωt)
```

At `ωt = π` (half a cycle later): `Φ = Φ_rem + 2Φ_m` — up to **twice rated peak flux**, deep past the saturation knee. Inductance collapses there, so magnetising current spikes to **6–10× rated current**, decaying over cycles as losses damp the offset (`Φ_rem` is remanent flux left from previous energisation; worst case it aids the doubling).

Contrast switching at voltage peak (`v = V_m·cos(ωt)`): `Φ(t) = Φ_rem + Φ_m·sin(ωt)` — peak flux `Φ_rem + Φ_m`, no doubling. **Common trap:** inrush is a flux-offset problem, not a load problem — it occurs at no load too, and its first peak arrives half a cycle after energisation, before any relay can mistake it for a fault discriminatorily without harmonic restraint.


### 8.7.6 Concept check

**Q1.** Core loss depends mainly on? **Answer:** Voltage (flux), present whenever energised.
**Q2.** Copper loss depends on? **Answer:** Current squared.
**Q3.** Regulation sign for leading load? **Answer:** Can be negative (rise).
**Q4.** Ideal transformer magnetising current? **Answer:** Zero (infinite permeability idealisation).

### 8.7.7 OC and SC tests with numbers

**Worked Example 8.9 — separations from nameplate tests (compact drill).**

**Problem:** 4000 VA, 400/400 V. OC at 400 V: `I0 = 1.50 A`, `P0 = 120 W`. SC at 10 A: `Vsc = 40 V`, `Psc = 200 W`. Find R% and X%.

```
4000 VA 400/400 V unit: OC (400 V, 1.5 A, 120 W) + SC (10 A, 40 V, 200
W)
same vector splits as Ex 8.3/8.4 -> R%, X%
```

Plan: two tests, two splits: shunt branch from OC, series from SC.


**Answer:** `Rc = 1330 Ω`; vector split `Iw = 0.3 A`, `Im = 1.4697 A` → `Xm = 272.17 Ω` (crude V/I0 understates 2%). SC: `Zeq = 4 Ω`, `Req = 2 Ω`, `Xeq = 3.4641 Ω` → `%Z = 10`, `R% = 5`, `X% = 8.6603`.

**Engineering check:** Quote the vector-subtraction Xm, not V/I0.
### 8.7.8 Regulation from percent values

Approximate regulation at load fraction x, pf cos φ: `regulation ≈ x·(R%·cosφ ± X%·sinφ) %` with lagging positive.

**Common trap:** mixing OC (shunt) and SC (series) splits — Req from SC watts, Rc from OC watts. (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.10 — regulation from percent values.**

**Problem:** Full load, pf 0.8 lagging, R% = 5, X% = 8.6603. Find the full-load voltage regulation at pf 0.8 lagging.

```
R%=5, X%=8.66 at pf 0.8 lagging, full load
linearised %Reg vs exact phasor regulation compared (Ex 8.5 check)
```

Plan: linearise, then verify exactly — watch the gap at high %Z.


**Solution:**

1. Full load, pf 0.8 lagging, R% = 5, X% = 8.6603: `regulation ≈ 5×0.8 + 8.6603×0.6 = 4 + 5.1962 = 9.1962%`.

2. Terminal voltage falls about 9.2 percent from no-load to full-load at that pf.

3. Leading pf 0.8: `4 − 5.1962 = −1.1962%` (voltage rises).

4. Exact phasor methods refine these approximations slightly.

5. Regulation worsens with load angle because reactance drop adds in quadrature components.

6. Low-impedance transformers regulate better but pass harsher fault currents.

7. Exact phasor check (this unit: R% = 5, X% = 8.6603, i.e. 10 percent impedance). Lagging: `Δ = (0.05 + j0.086603)(0.8 − j0.6) = 0.091962 + j0.039282 pu`, `|V20| = 1.09 pu`, exact regulation 9.2668 percent against 9.1962 percent approximate. Leading: `Δ = (0.05 + j0.086603)(0.8 + j0.6) = −0.011962 + j0.099282 pu`, `|V20| = 0.993 pu`, exact regulation −0.6986 percent against −1.1962 percent approximate — the linear formula overstates the voltage rise by half a percentage point at 10 percent impedance. At the 5 percent impedance of Examples 8.3–8.5 the error stays under about 0.12 percentage points and the approximation is safe.

**Engineering check:** That trade-off is a design choice printed on every nameplate as %Z. ✓

![Figure 8.3: Transformer phasor diagram at lagging power factor](../06_BOOK_ASSETS/figures/fig33_transformer_phasor.png)


### 8.7.9 Efficiency curve points

Losses: core 120 W constant; copper 200 W at full load (Worked Examples 8.20-8.8 basis, rescaled here for one consistent unit). Let x = fraction of full load, pf = 0.8, full-load output = 4000 VA × 0.8 = 3200 W.
- x = 0.25: copper `0.0625×200 = 12.5 W`; output 800 W; η = `800/932.5 = 85.79%`.
- x = 0.50: copper 50 W; output 1600 W; η = `1600/1770 = 90.3955%`.
- Maximum-efficiency load: `xmax = √(120/200) = 0.7746` (77.46 percent of full load).
At xmax losses are equal (120 W each side near enough): output `0.7746×3200 = 2478.7 W`; η = `2478.7/(2478.7+240) = 91.17%`. Distribution transformers peak near 50 percent load (all-day duty, Section 8.7.1). Generator step-up units peak near full load. Duty profile, not elegance, sets the design point.


### 8.7.10 Three-phase connections and vector groups

Three-phase units connect windings star, delta, or zigzag per side. Group numbers encode phase displacement between HV and LV line voltages. Parallel operation demands identical groups (Section 8.7.4). Star-star needs five-limb cores for an iron zero-sequence flux path; three-limbed units close zero-sequence flux only through air, tank and oil (high reluctance, stray heating — see the Chapter 7 core-loss discussion). Delta windings trap triplen harmonics in the mesh. Earthing transformers deliberately create neutral points for protection.
**Vector groups and the clock convention.** The group number is the clock-face position of the LV line-voltage phasor when the HV line-voltage phasor is drawn at 12 o'clock; each hour is 30°. `11` therefore means LV leads HV by `12 − 11 = 1 hour = +30°`; `1` means lag by 30°. Where does the 30° come from? Line voltage is a *difference* of phase voltages:

```
star HV:   V_RY = V_R − V_Y = √3·Vph∠+30° (Section 6.1: line leads phase
by 30°)
delta LV:  LV line voltage = LV phase voltage directly (no √3∠30°
rotation)
→ Δ–Y (Dyn) shifts line voltages by −30° class; Y–Δ (Yd) shifts by +30°
class.
Yy0 / Yy12: both sides star — no line/phase conversion difference, 0°
shift (Yy0).
```

`Dyn11` = HV delta, LV star WITH neutral brought out, LV leading HV by 30° (11 o'clock). `Yy0` = both star, neutral-to-neutral (0°). `Yd1` = HV star, LV delta, lagging 30° (1 o'clock). **Why groups must match in parallel:** connect two units whose LV phasors differ by 30° and the mismatch voltage is `2·V·sin(15°) ≈ 0.52·V` driving a circulating current through only leakage impedances (a few percent) — a dead short by transformer standards, tripping or burning the bank before any load flows. Identical group *number* (same displacement, including 0 vs 12) is mandatory.


### 8.7.11 Cooling classes and insulation life

Insulation life halves roughly every 8-10°C of extra hotspot temperature. ONAN (oil natural, air natural) suits distribution ratings. ONAF adds fans. OFAF forces oil circulation for large power units. Rating plates state kVA at a declared temperature rise over ambient. Overloading beyond plate kVA spends insulation life, not just efficiency. Buchholz relays gas-protect oil units against internal faults. Silica-gel breathers keep moisture out of conservator air. BEE awareness suffices: cooling codes, life-temperature law, protection names.

Nameplate kVA assumes declared ambient and cooling class. Cyclic overloads within thermal time constants are permissible where standards allow; sustained overload spends insulation life by the halving law (8–10°C per halving). Emergency ratings exist for restoration duty with defined life expenditure. Transformers loafing below rating age gracefully. Cool is kind to insulation. Monitoring (winding temperature indicators, dissolved gas) converts ratings from paper to supervised practice. BEE scope: nameplate literacy plus the life-temperature law.


### 8.7.12 Tap changers

Transformers slightly misset ratio leave bus voltages high or low across load cycles. Off-circuit tap changers adjust ratio in ±2.5 percent steps with the unit de-energised. On-load tap changers (OLTC) switch taps under load via diverter switches and reactors, regulating voltage continuously. OLTC maintenance is specialised: contact wear, oil carbonisation and diverter timing all need care.

Distribution-level voltage complaints often trace to a stuck tap position rather than a fault. Regulation curves (Section 8.7.8) quantify why taps compensate inherent load droop. BEE scope: purpose, step size order, maintenance caution. Electromechanical design belongs elsewhere. Smart regulators increasingly automate OLTC under SCADA supervision.



### 8.7.13 Single-phase rating currents

**Worked Example 8.11 — fifty kilovolt-amperes, one phase (compact drill).**

**Problem:** 50 kVA, 400/230 V single-phase, 6% impedance. Full-load currents and prospective short-circuit current.

```
50 kVA 400/230 V single-phase, 6% impedance
full-load currents both sides; fault current = FL/|Zpu|
```

Plan: %Z converts directly to fault-current multiple.


**Answer:** `I1 = 125 A`, `I2 = 217 A`; prospective SC `217/0.06 = 3620 A`. Ratio check `217/125 = 400/230` ✓.

**Engineering check:** State phase count before quoting any rating current.

**Common trap:** fault current = rated current / pu impedance (5% → 20×). (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.12 — eight percent impedance unit (compact drill).**

**Problem:** 100 kVA, 144 A LV full-load at 400 V, 8% transformer impedance plus 2% source impedance (common base). Prospective fault current and bracing relief.

```
100 kVA unit: 8% transformer + 2% source impedance (common base)
prospective fault = rated/|Ztotal|; bracing relief vs 8% alone
```

Plan: impedances add on a common base before inverting.


**Answer:** Total 10% → `1440 A` (1800 A transformer alone). Force `∝ I^2`: relief `1 − (1440/1800)^2 = 36.0%`.

**Engineering check:** Quote the impedance basis with every fault figure.

**Common trap:** percent impedances add only on a common VA base. (See also the Common Errors Clinic, Section 8.8.)

## 8.8 Common errors clinic

- **OC test at rated current.** Wrong. OC is rated voltage; SC is rated current.
- **Referring impedances without `a^2`.** HV referral multiplies ohms by `a^2`.
- **Efficiency with VA instead of W.** Output must be watts (VA × pf).
- **Maximum efficiency at full load always.** Only when losses happen to match there.
- **Autotransformer isolation assumed.** Shared winding means no isolation.


## 8.9 Chapter summary

- `E = 4.44 f Φ_m N`. Ratio `E1/E2 = N1/N2`.
- OC test gives `R_c, X_m` (HV referral ×a²). SC test gives `R_eq, X_eq`.
- Regulation ≈ `R% cos φ ± X% sin φ`.
- `η = P_out/(P_out + P_core + x^2P_cu,FL)`. Maximum when `x^2P_cu,FL = P_core`.

## 8.10 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P8.1** Find induced emf for `f = 60 Hz`, `Φ_m = 8 mWb`, `N = 300`. `[A]`
- **P8.2** Find turns ratio for 11000/110 V. `[A]`
- **P8.3** Full-load copper loss is 120 W. Find copper loss at half load. `[A]`
- **P8.4** Why is the magnetising branch determined by an open-circuit test rather than a short-circuit test? `[A]`
- **P8.5** A transformer has core loss 800 W and full-load copper loss 3200 W. At what load fraction is efficiency maximum? Find ηmax at unity pf when full-load output is 50 kW. `[A]`

**Section B — standard.**
- **P8.6** A step-down unit (ratio 100) draws 2 A at 11000 V. Find secondary current. `[B]`
### Tier B — Standard university mastery `[B]`

- **P8.7** An OC test reads 230 V and 115 W. Find core-loss resistance. `[B]`
- **P8.8** An SC test on a 5 kVA, 2300 V unit dissipates 150 W at rated current. Find `R_eq` referred to HV. `[B]`
- **P8.9** Output is 4500 W (5 kVA at pf 0.9). Core loss 90 W, full-load copper loss 110 W. Find full-load efficiency. `[B]`
- **P8.10** Primary has 1000 turns at 2300 V. Secondary has 100 turns. Find secondary voltage (ideal). `[B]`
- **P8.11** Two 230 V secondary transformers, `%Z = 5%`, are paralleled with a 0.5% voltage-ratio mismatch. Estimate the circulating current as a percentage of rated. `[B]`
- **P8.12** Open-circuit test: 230 V applied to LV, no-load current 1 A at 0.2 pf. Find Rc and Xm. `[B]`
- **P8.13** Short-circuit test: rated 5 A needs only 20 V applied (400 V rated); input 80 W. Find Zeq, Req, Xeq and %Z. `[B]`

**Section C — extension.**
- **P8.14** For P8.9 losses, find load fraction for maximum efficiency. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P8.15** For P8.9 at pf 0.9, find maximum efficiency. `[C]`
- **P8.16** A transformer has `R% = 2.40%` and `X% = 4.3863%`. Find the approximate full-load voltage regulation at 0.8 lagging and at 0.8 leading power factor. `[C]`
- **P8.17** Find autotransformer winding VA for a 5000 VA, 230/200 V unit. `[C]`
- **P8.18** Derive that regulation is maximum (largest voltage drop) when `tanφ = X%/R%` (lagging pf), and explain why a low-`R%` transformer shows maximum voltage drop at lagging pf but negative regulation (voltage rise) at leading pf. `[C]`
- **P8.19** Design: choose primary turns for a 2300/230 V, 50 Hz transformer with Φmax = 0.004 Wb. `[C]`

- **P8.20** Transformer `R% = 4`, `X% = 11` at pf 0.8. Compute regulation lagging and leading by the linear formula and exactly by phasors; state which pf exposes the approximation. `[C]`
- **P8.21** All-day duty: core 100 W, full-load copper 300 W, full-load output 8000 W at pf 0.8. Schedule: 6 h at x = 1.0, 10 h at x = 0.5, 8 h at x = 0.1. Compute all-day efficiency by energy integration, and the naive `⟨x⟩^2` copper error. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE08-TRANSFORMER](../06_BOOK_ASSETS/qrcodes/BEE08-TRANSFORMER.png) **Transformer ratio sim** — `BEE08-TRANSFORMER` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE08-TRANSFORMER

![BEE08-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE08-QUIZ.png) **Ch8 quiz** — `BEE08-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE08-QUIZ


# Chapter 9 — Electromechanical Energy Conversion and DC Machines

DC machine as generator and motor, EMF/torque relations, back EMF, starter need. — shunt/series/compound types, speed control. `[Advanced Extension]` — armature reaction awareness, power-stage bookkeeping.

### Why This Matters

One equation pair runs both directions of electromechanical conversion: force on a mutually perpendicular conductor, F = Bil, and motional emf, e = Blv. Feed current in and the machine motors; turn the shaft and it generates, the same copper, iron, and flux doing the converse job. DC machines built industry on that reversibility and on speed control no other early machine matched, paying for it with a mechanical commutator and brushes that wear, spark, and demand maintenance. This chapter derives torque and generated emf from the two laws, then confronts commutation honestly.

## 9.0 One machine, two directions

A DC machine converts between electrical and mechanical power. This chapter will identify the parts of the DC machine and what each one does. Driven mechanically, it generates. Driven electrically, it motors. The same windings, core and commutator serve both directions. This chapter starts from conductor physics. Force and motional emf explain both directions with one pair of equations. Machine equations and efficiencies follow.

## 9.1 Force on a conductor and motional emf

A straight conductor carrying current `i`, length `l`, in field `B`, mutually perpendicular, experiences force (in general `F = B·i·l·sinθ`, θ the angle between `i` and `B`):

```
F = B i l        newtons, perpendicular to both B and i
```

A conductor moving at velocity `v` across the field, motion perpendicular to `B`, develops motional emf (in general `e = B·l·v·sinθ`, θ the angle between `v` and `B`):

```
e = B l v        volts
```

Fleming's left-hand rule gives force direction for motors. Fleming's right-hand rule gives induced emf direction for generators. Both rules are worth memorising before the quantitative laws. Here they attach to quantitative laws.

**Worked Example 9.1 — force.**

**Problem:** `B = 0.8 T`, `i = 10 A`, `l = 0.5 m`, mutually perpendicular. Find the force on the conductor.

```
conductor length l=0.5m carrying i=10A ⊥ to B=0.8T
force F = Bil perpendicular to both (Fleming left-hand rule)
```

Plan: direct substitution with mutual perpendicularity.


**Solution:**

1. `F = 0.8 × 10 × 0.5 = 4 N`.

**Engineering check:** Scaling check: force is linear in each of B, i and l, so halving the length to 0.25 m would halve the force to 2 N ✓.

**Common trap:** force direction by Fleming's rule (motor) — magnitude first, direction stated. (See also the Common Errors Clinic, Section 9.7.)

![Figure 9.1: DC machine schematic](../06_BOOK_ASSETS/figures/fig12_dc_machine_schematic.png)


**Worked Example 9.2 — motional emf.**

**Problem:** `B = 0.5 T`, `v = 20 m/s`, `l = 0.4 m`. Find the motional emf.

```
conductor moving v=20 m/s ⊥ B=0.5T, length 0.4 m
motional emf e = Blv along conductor (Fleming right-hand rule)
```

Plan: direct substitution; check power identity F·v = e·i.


**Solution:**

1. `e = 0.5 × 20 × 0.4 = 4 V`.

**Engineering check:** Power audit: mechanical power F·v = B·i·l·v equals electrical power e·i exactly, so energy conservation holds with no term missing ✓.

Power check ties the pair together. Mechanical power `F v` equals electrical power `e i`: `F v = (B i l) v` and `e i = (B l v) i`. Both are `B i l v`. Energy conservation holds exactly. Every DC machine design is this identity repeated over many conductors.

**Torque from co-energy (bridge to Chapter 7).** The `T = kΦ·Ia` law of this chapter is the conductor-level view of `T = ∂W'm/∂θ` at fixed current (Section 7.6.2): slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting mainly on the iron teeth: in a slotted rotor the conductors sit in slots largely shielded from the gap field, while tooth faces move through it under Maxwell stress, so co-energy, not `F = Bil` on buried copper, is the honest torque accounting (the two agree in total, which is why the conductor calculation survives as a bookkeeping shortcut). The two views agree numerically; the co-energy view explains why torque persists (with ripple) even when conductor force geometry is awkward, and why reluctance machines (Chapter 11) produce torque with no rotor-conductor force at all — the co-energy gradient acts on the salient iron itself.

**Rigorous derivation of `T = kΦ·Ia` from co-energy (triangular `M(θ)`).** Take one armature coil and the field (circuit 1, fixed current `i_f`); mutual inductance between field and coil varies with rotor angle `θ`. Idealise iron as infinitely permeable with concentrated poles: `M(θ)` is a *triangular* wave (linear rise/fall between neutral zones as the coil sweeps between poles) peaking at `+M0` at `θ = 0, 2π` (coil in the magnetic neutral zone, maximum linkage) and troughing at `−M0` at `θ = π` (next neutral zone, coil reversed under the opposite pole). Co-energy cross term `M(θ)·i_f·i_a` gives torque `T = i_f·i_a·(dM/dθ)` (Section 7.6.2). Read the four rows against `θ` together:

```
θ:        0        π/2        π        3π/2       2π
M(θ):    +M0  ∖     0    ∖   −M0  ∕      0    ∕  +M0     triangular wave
dM/dθ:   −2M0/π  |     −2M0/π  |    +2M0/π  |    +2M0/π
         square wave, flips at EXTREMA of M
i_a(θ):    +Ia  |        +Ia        |     −Ia        |    −Ia
         commutated at θ = 0, π, 2π
T(θ):    const sign, |T| = i_f·Ia·2M0/π  in BOTH halves  →
unidirectional torque
```

The commutator reverses `i_a` at `θ = 0, π, 2π` — the **extrema of `M(θ)`**, where `dM/dθ` changes sign and the coil emf `e = i_f·ω·dM/dθ` crosses zero (the magnetic neutral axis of Section 9.2's generator discussion). Reversing there keeps `i_a·(dM/dθ)` single-signed: average torque `⟨T⟩ = i_f·Ia·2M0/π`, which in machine constants is exactly `T = kΦ·Ia` with `kΦ ∝ i_f` (unsaturated).

**Common trap (the 90° error):** reversing `i_a` where `M(θ) = 0` (midway between poles, `|dM/dθ|` maximum) flips the product's sign every half-cycle — average torque zero. Brushes sit on the neutral axis *because* that is where `dM/dθ` changes sign, not where `M` vanishes. In a real slotted machine the teeth (Maxwell stress through the gap) carry this torque physically; `F = Bil` on the buried copper is the equivalent bookkeeping that totals to the same `kΦ·Ia`.

## 9.2 DC generator

Rotation cuts flux, inducing emf in armature conductors. A commutator rectifies alternating conductor emfs into DC at the brushes. The mechanism is geometric: as a coil rotates under a north pole its emf drives current one way round the armature, and half a pole pitch later, under the south pole, the emf reverses — yet the coil's two terminals swap brush contact at exactly that neutral crossing (segments on opposite brushes short the coil as it passes between poles).

The connections therefore flip in step with the emf, and the brush pair always sees the same polarity: AC in the rotating coil, DC at the stationary brushes. Brushes sit on the magnetic neutral axis (the interpolar line where coil emf reverses); under load, armature reaction shifts that axis, which is why large machines use interpoles and historically brush shift (Section 9.6.2) — the brushes must track the electrical neutral, not the geometric one. Generated emf for a complete armature is:

```
Eg = (P/A) × Φ × Z × N / 60
```

`P` = poles, `A` = parallel paths, `Φ` = flux per pole (Wb), `Z` = total conductors, `N` = speed in rpm. Wave winding has `A = 2`. Lap winding has `A = P`.

**Worked Example 9.3 — generated emf.**

**Problem:** 4-pole wave-wound machine: `P = 4`, `A = 2`, `Φ = 0.02 Wb`, `Z = 500`, `N = 1500 rpm`. Find the generated emf Eg.

```
4-pole wave armature: P=4 poles, A=2 parallel paths, Z=500 conductors
Φ=0.02 Wb advancing per pole pair at N=1500 rpm -> Eg
```

Plan: Eg = (P/A)·Φ·Z·N/60 from flux cut per second.


**Solution:**

1. `Eg = (4/2) × 0.02 × 500 × 1500/60 = 500 V`.

2. Doubling speed doubles emf at fixed flux.

**Engineering check:** Load current then demagnetises slightly by armature reaction (extension note). ✓

### 9.2.1 Excitation types

Field excitation classifies generators. Separately excited: independent field supply. Shunt: field parallels the armature, near-constant voltage. Series: field carries load current, voltage rises steeply with load. Compound: field combines shunt and series turns (cumulative or differential). Self-excited machines need residual magnetism to build up voltage. Cumulative compounding flattens the external characteristic for constant-voltage duty.

### Core Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)

The generated EMF is one conductor's average emf multiplied by the conductors in series per parallel path. Build it in that order.

1. In one revolution, a single armature conductor cuts every pole once, sweeping flux linkage `P·Φ` (P poles, Φ webers per pole).

2. One revolution takes `60/N` seconds at N rpm, so the average emf per conductor is flux linkage over time: `e_avg = P·Φ·N/60` volts.

3. The Z armature conductors are divided into A parallel paths, so each path contains `Z/A` conductors in series.

4. Series emfs add: `Eg = (Z/A)·(P·Φ·N/60) = (Φ·Z·N/60)·(P/A)`.

Wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — naming the application completes the selection reasoning.

### 9.2.2 Self-excitation and critical field resistance

A shunt generator needs no external exciter: residual flux in the poles generates a small emf `E0` at speed, that emf drives current through the parallel field winding, the current strengthens the flux, and the strengthened flux generates more emf — voltage bootstraps itself upward along the open-circuit characteristic (OCC) until the field-resistance line `Eg = If·Rf` meets the saturation curve. Two conditions govern whether buildup happens at all. Polarity must aid the residual flux (reverse the field connections or prime the field briefly if it does not).

And `Rf` must lie below the critical resistance `Rcrit`, the slope of the tangent to the OCC at the origin: above `Rcrit` the resistance line never catches the curve and voltage stalls near `E0`; below it, buildup proceeds to the intersection point, where saturation caps further rise. Higher speed raises the critical resistance in proportion: the OCC stretches vertically with speed at fixed field current, so its initial slope `dE/dIf` steepens and `Rcrit` (that slope) grows with speed — buildup gets easier, not harder, as speed rises, which is why a machine that fails to build up when cranked slowly succeeds at rated speed. Compounding and separate excitation (Section 9.2.1) are arrangements for controlling exactly this equilibrium.

**Worked Example 9.4 — buildup, critical resistance and critical speed from a tabulated OCC.** At 1500 rpm the measured open-circuit characteristic (piecewise linear) is:

| `If` (A) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| `Eg` (V) | 0 | 60 | 110 | 145 | 180 | 200 | 215 |

```
Eg ^
   |                 _--- OCC (saturating)
   |              _--‾
   |           _-•  <- Rf = 100 Ω line meets OCC here (If=1.33A,
   Eg=133V)
   |         _-/
   |     _--/  Rf line Eg = Rf·If (steeper = larger Rf)
   |  _-‾
   +------------------------> If
   0    1    2    3
```

**Plan:** The operating point is the intersection of the OCC with the field line `Eg = Rf·If`; buildup needs that intersection to exist above the residual point.

**Solution:**

1. With `Rf = 100 Ω`: on the 1.0–1.5 A segment, `Eg = 110 + 70·(If − 1)`. Set equal to `100·If`: `40 = 30·If`, so `If = 1.33 A` and terminal voltage `Eg = 133 V` at 1500 rpm.
2. Critical resistance = slope of the tangent from the origin to the OCC initial rise: between 0 and 0.5 A the slope is `60/0.5 = 120 Ω`, so `Rcrit ≈ 120 Ω` at 1500 rpm. Any `Rf > 120 Ω` gives a field line lying above the OCC everywhere except zero — no buildup (only residual voltage).
3. OCC voltages scale with speed (`Eg ∝ N·Φ`), so the initial slope scales likewise: buildup with `Rf = 100 Ω` needs `120·(N/1500) > 100`, i.e. `N > Ncrit = 1500 × 100/120 = 1250 rpm`.

**Engineering check:** at 1500 rpm with `Rf = 100 Ω < Rcrit`, step 1 finds a real intersection ✓; raise `Rf` past 120 Ω and the same algebra gives intersection only at the origin — the two conditions (slope and speed) are one condition seen twice. ✓

**Common trap:** `Rcrit` is the *initial-slope* resistance, not `Eg/If` at the operating point (here 100 Ω by construction). Quoting the operating-point ratio as "critical" misjudges buildup margins by the whole saturation bend.
## 9.3 DC motor

Supply voltage drives current into armature conductors. Forces on conductors produce torque. Rotation induces back emf `E_b` opposing the supply. Armature circuit equation becomes:

```
V = E_b + I_a R_a
I_a = (V - E_b)/R_a
```

Power flow has three stages. Electrical input (armature circuit): `P_in = V I_a` (for a shunt motor the overall supply input adds the field power `V·I_f`). Armature copper loss: `P_cu = I_a^2 R_a`. Electromechanical power: `P_m = E_b I_a`. Shaft power subtracts iron, friction and windage losses. Torque follows from `P_m = T ω`.
**Torque–speed laws (derived, not sketched).** With `E_b = kΦ·ω` and `V = E_b + Ia·Ra`, and `T = kΦ·Ia`:

*Shunt / separately excited* (`Φ` constant): eliminate `Ia = T/(kΦ)`:

```
ω = V/(kΦ) − (Ra/(kΦ)²)·T
```

A straight line: no-load speed `V/(kΦ)`, drooping slightly under load (`Ra` small). *Unsaturated series motor* (`Φ = c·Ia`, so `T = kc·Ia^2`): `Ia = √(T/(kc))`, and with total resistance `R_tot`:

```
ω = V/√(kc·T) − R_tot/(kc)
```

Hyperbolic: torque is huge at standstill (`T ∝ Ia^2` — why series motors start trams and hoists), but as `T → 0` the first term **diverges**: an unloaded series motor runs away toward destructive speed. Never belt-drive or unload a series motor without a load guarantee.


**Worked Example 9.5 — torque from back-emf power.**

**Problem:** Back emf 200 V, armature current 10 A, speed 1500 rpm. Find the mechanical power developed and the torque.

```
motor: Eb=200V, Ia=10A, 1500 rpm
developed power Pm = Eb·Ia; torque T = Pm/ωm
```

Plan: electromechanical power first, torque second.


**Solution:**

1. Mechanical power developed: `P_m = 200 × 10 = 2000 W`.

2. Angular speed: `ω = 1500 × 2π/60 = 157.0796 rad/s`.

```
Torque: T = 2000/157.0796 = 12.7324 N·m
```

**Engineering check:** At doubled speed the same mechanical power would halve the torque, since torque is power divided by angular speed ✓.

![Figure 9.2: DC machine equivalent circuits: separately excited, shunt and series](../06_BOOK_ASSETS/figures/fig34_dc_equivalents.png)


### 9.3.1 Why a starter is mandatory

At standstill, `E_b = 0`. Direct switching would draw `V/R_a`, easily ten times rated current. Windings overheat and supply dips. A starter inserts extra resistance at start. Steps are cut out as speed and back emf rise. Modern drives replace the starter rheostat electronically. The physics does not change.

**Common trap:** developed power Eb·Ia excludes Ra loss (input is V·Ia). (See also the Common Errors Clinic, Section 9.7.)

**Worked Example 9.6 — starting current problem.**

**Problem:** Machine data: `V = 250 V`, `R_a = 1.2 Ω`, running back emf `E_b = 244 V`. Find the running armature current and the starting current at standstill.

```
V=250V, Ra=1.2Ω: running Eb=244V vs standstill Eb=0
Ia,run = (V−Eb)/Ra; Ia,start = V/Ra (no back-emf yet)
```

Plan: back-emf is the only thing limiting running current.


**Solution:**

1. `Running with E_b = 244 V: I_a = (250 − 244)/1.2 = 5 A`.

2. At standstill without a starter: `I_a = 250/1.2 = 208 A` — over forty times running current, because back emf (the machine's own brake) is zero at `ω = 0`.

3. A fortyfold excess explains the starter requirement: Section 9.3's stepped starter inserts resistance that the back emf progressively replaces as speed rises.

**Engineering check:** Armature copper loss running: `5^2 × 1.2 = 30 W` — a 6 V drop on 250 V (2.4 percent of terminal volts), a plausible winding drop that leaves back-emf margin intact. At standstill the full 250 V would appear across that same 1.2 Ω (step 2), which is why the starter of Section 9.3 exists. ✓

### Core Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)

Torque is generated power divided by angular speed. Substituting the EMF from Section 9.2 makes the speed cancel — that cancellation is the point of the derivation.

1. The electrical power converted in the armature is `Pm = Eg·Ia`, where Ia is the total armature current.

2. Angular speed at N rpm is `ω = 2πN/60` rad/s, and electromagnetic torque is `T = Pm/ω`.

3. Substitute Eg from Section 9.2: `T = [(Φ·Z·N/60)·(P/A)·Ia] / (2πN/60)`.

4. N cancels exactly: `T = (1/2π)·Φ·Z·Ia·(P/A)` newton-metres, with Φ in webers and Ia in amperes.

5. At fixed flux (separately excited or shunt machine below saturation), torque is directly proportional to armature current — the linear control law behind every DC drive.

Show the cancellation explicitly: substituting numbers first hides the ΦZN/60 structure that proves the law.

**Common trap:** standstill current V/Ra is the starter-sizing current, not running current. (See also the Common Errors Clinic, Section 9.7.)

**Worked Example 9.7 — coupled electromechanical dynamic model.**

**Problem:** Shunt motor: `V = 230 V`, `Ra = 0.2 Ω`, `La = 0.002 H`, constant `kΦ = 1.4069 N·m/A` (Section 9.6.11), inertia `J = 0.5 kg·m^2`, friction coefficient `B = 0.02 N·m·s/rad`, constant load torque `TL = 50 N·m`. The coupled model is `va = La·dia/dt + Ra·ia + kΦ·ω` and `J·dω/dt + B·ω = kΦ·ia − TL`. Find the steady speed and armature current, and both time constants.

```
shunt motor state equations: La·dia/dt = V − Eb − IaRa; J·dω/dt = T − Bω
− TL
Eb = kΦω, T = kΦIa; eigenvalues vs decoupled τe = La/Ra, τm = J/B
```

Plan: write both ODEs first; compare coupled roots with L/R and J/B.


**Solution:**

1. Steady state (derivatives zero): `230 = 0.2·Ia + 1.4069·ω` and `1.4069·Ia = 50 + 0.02·ω`.

2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.14216·(50 + 0.02·ω) + 1.4069·ω = 7.1078 + 1.4097·ω`.

3. `ω = (230 − 7.1078)/1.41 = 158 rad/s` (1509.8 rpm). Then `Ia = (50 + 0.02 × 158)/1.4069 = 37.8 A`.

4. Electrical time constant: `τe = La/Ra = 0.002/0.2 = 0.01 s`. Mechanical time constant: `τm = J/(B + kΦ^2/Ra) = 0.5/(0.02 + 1.4069^2/0.2) = 0.5/9.917 = 0.0504 s`. The electrical transient is five times faster than the mechanical one (`τe = 0.01 s` against `τm = 0.0504 s`), so the decoupled `τm` formula gives the right order of magnitude — the Engineering check shows it is only rough.

**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. The true coupled eigenvalues of `(La·s + Ra)(J·s + B) + (kΦ)^2 = 0` are `s = −27.2 /s` and `s = −72.8 /s` (both real): the slow root (−27.25 /s) lies within about 37% of the decoupled mechanical rate `1/τm = 19.84 /s` and the fast root (−72.79 /s) within about 27% of the electrical rate `1/τe = 100 /s`: the separation is real (roots a factor 2.7 apart) but approximate. ✓

**Common trap:** eigenvalues of the coupled pair are not simply −1/τe and −1/τm when kΦ couples them. (See also the Common Errors Clinic, Section 9.7.)

## 9.4 Efficiency stages

Generator efficiency: output electrical over input mechanical. Motor efficiency: output shaft over input electrical. Loss separation matters more than the headline percentage. Copper losses vary with load squared. Iron and mechanical losses are near-constant at fixed speed and flux.

**Worked Example 9.8 — motor efficiency.**

**Problem:** Electrical input 2500 W, armature copper loss 150 W, iron plus mechanical loss 100 W. Find the motor efficiency.

```
input 2500 W; losses 150 W copper + 100 W iron/mechanical
shaft = input − losses; η = shaft/input
```

Plan: efficiency is output over input after every loss stage.


**Solution:**

1. Armature copper loss 150 W. Iron plus mechanical loss 100 W.

2. Shaft power: `2500 - 150 - 100 = 2250 W`.

**Engineering check:** Efficiency: `2250/2500 = 90%`. ✓

**Common trap:** efficiency denominator is input (output + all losses), never output alone. (See also the Common Errors Clinic, Section 9.7.)

## 9.5 Speed control

Motor speed obeys `N ∝ E_b/Φ`, and `E_b ≈ V` when resistance drop is small. Three classical methods follow. Armature-resistance control wastes power in a rheostat. Below-rated speeds only. Field-flux control weakens flux for above-rated speeds. Range is limited by commutation. Armature-voltage control is efficient and wide-range. Modern drives use it.

**Worked Example 9.9 — field weakening.**

**Problem:** Flux reduced by 20 percent at fixed armature voltage, starting from a 1000 rpm operating point. Find the new speed at the reduced flux.

```
flux cut 20% at fixed V, from 1000 rpm point
ω ≈ (V − IaRa)/(kΦ): Φ down -> speed up inversely (IaRa small)
```

Plan: field weakening trades torque for speed at fixed voltage.


**Solution:**

1. Speed factor becomes `1/0.80 = 1.25`.

2. A 1000 rpm operating point moves to about 1250 rpm, resistance drop neglected.

**Engineering check:** Torque capability falls with flux at fixed current. ✓

**Common trap:** kΦ units V·s/rad = N·m/A — torque check catches unit slips. (See also the Common Errors Clinic, Section 9.7.)

![Figure 9.3: DC machine torque-speed characteristics compared](../06_BOOK_ASSETS/figures/fig35_dc_torque_speed.png)


## 9.6 Armature reaction awareness `[Advanced Extension]`

Armature current creates its own mmf. It distorts main flux under the poles. Net flux falls slightly and shifts. Sparking risk rises at the commutator. Compensating windings and interpoles counteract distortion in large machines. BEE scope needs recognition, not design equations. Appendix-style depth here would exceed first-year syllabus needs.



### 9.6.1 Pioneer spotlight: Gramme and Siemens

Zénobe Gramme's ring armature (early 1870s) made DC generation practical. Werner von Siemens demonstrated the dynamo-electric principle at scale. Reversibility (same machine motors or generates) was shown experimentally within years. Chapter 9 equations are their machines, algebraised.

### 9.6.2 Commutation and commutator care

Coils shorted by brushes must reverse current without sparking. Armature reaction distorts flux at the commutator zone. Interpoles add compensating mmf in larger machines. Excessive sparking signals overload, worn brushes or weak fields. BEE scope: recognise causes and remedies qualitatively.

Healthy commutator: smooth, evenly coloured bars, no threading or burning. Threading (grooves) follows abrasive brush dust; burning follows overload or brushgear misalignment. Skimming/undercutting restores geometry in overhaul practice beyond BEE scope. Brush spring pressure sets contact drop stability — a 2 V brush allowance in droop arithmetic assumes healthy gear.



### 9.6.3 Concept check

**Q1.** Generator emf proportional to? **Answer:** Flux × speed (with machine constant).
**Q2.** Motor torque from? **Answer:** `E_b I_a / ω`.
**Q3.** Shunt motor speed on load? **Answer:** Slight fall (armature drop).
**Q4.** Cumulative compound? **Answer:** Series field aids shunt; flat characteristic.

### 9.6.4 Series motor character

Unsaturated series motor: `Φ ∝ Ia`, so `T ∝ Ia^2`. Starting torque is enormous for its frame size — traction and hoists love it. Speed inversely tracks load: unload a series motor and it races dangerously. Never belt-drive a series motor where belt breakage means runaway.

Saturation softens the square law toward linear at high Ia. Universal motors (Chapter 11) are laminated series motors for AC duty. DC traction heritage: tram, trolleybus, early metro stock. Modern metro stock favours induction drives; series knowledge remains core material. Speed control by field diverter or armature resistance parallels shunt methods with reversed effect sizes.


### 9.6.5 Compounding external characteristics

Shunt: droop (Section 9.6.11 ladder). Series: rising characteristic, unstable for constant-voltage duty. Cumulative compound: series turns aid shunt — flat or rising terminal curve. Differential compound: series turns oppose — steep droop, suits welding sources. Level compounding trims exactly flat at rated load. Over-compounding raises voltage with load to feed long lines. Welding generators deliberately droop: current limits itself as arc shortens. Each compounding choice is an external-characteristic specification. Read the curve shape, name the compounding.


### 9.6.6 Braking methods

Dynamic braking: disconnect armature from supply, connect braking resistor. Back EMF drives current through resistor; torque reverses; kinetic energy becomes heat. Regenerative braking: raise Eb above supply (overspeed or field boost); power flows back. Plugging: reverse supply polarity while rotating. Violent, effective, rarely used. Modern drives blend regenerative and resistive braking electronically. Aircraft and elevators depend on controlled braking categories. BEE scope: energy path bookkeeping for each method. Stopping energy is never destroyed; it is relocated as heat or returned electricity.


### 9.6.7 Efficiency test methods

Direct loading wastes power in the load bank. Swinburne test (no-load) extrapolates losses to any load: fast, approximate, ignores stray-load variation. Hopkinson test (back-to-back pair) circulates power: economical, needs two identical machines. Brake test measures shaft output directly: definitive, wasteful, small machines only. Retardation test separates friction/windage from iron loss. Each method trades accuracy against energy cost. Appendix B uses direct methods at bench scale. Large-machine acceptance testing still debates these classical methods in standards committees.

### 9.6.8 Starter steps and protection

Starter steps bound current between a safe peak and a torque-sufficient floor. Timing relays or back-EMF contactors advance steps automatically. No-volt release drops the starter on supply failure, preventing surprise restart. Overload relays trip on sustained excess current. Field-discharge resistors guard inductive energy (Chapter 3) when field circuits open under control. Overspeed protection watches shunt motors against field failure (Section 9.7 clinic). Appendix B repeats this at bench scale in Experiment L10 precautions and the machine-experiments care points: verify field circuit integrity before energising any running shunt machine. Protection is control philosophy expressed in hardware.

### 9.6.9 Series motor speed-load shape

**Worked Example 9.10 — why series speed collapses under load (compact drill).**

**Problem:** Unsaturated series motor: A: Ia = 20 A, Φ ∝ 1, Eb = 200 V. B: Ia = 40 A, Φ ∝ 2, Eb = 190 V. Speed and torque ratios.

```
series motor two points: A(Ia=20, Φ∝1, Eb=200V) B(Ia=40, Φ∝2, Eb=190V)
speed ∝ Eb/Φ; torque ∝ Φ·Ia ratios
```

Plan: flux doubling hits speed twice (Eb up less than Φ).


**Answer:** `N ∝ Eb/Φ`: ratio `95/200 = 0.475` (doubling current roughly halves speed); `T ∝ Φ·Ia` ratio `4` unsaturated. Saturation softens both; never run series motors unloaded.

**Engineering check:** State `T ∝ Ia^2` and `N ∝ Eb/Φ` before numbers.
### 9.6.10 Armature reaction

Load current mmf distorts the main flux pole-to-pole (cross-magnetising) and weakens it net at heavy load (demagnetising component in saturated designs). Consequences stack: flux distortion shifts the neutral axis (brush shift historically compensated), sparking worsens at the commutator (Section 9.6.2), generated EMF falls slightly beyond resistance droop. Interpoles restore local commutating flux in larger machines. Compensating windings cancel armature mmf outright in premium designs. Generator terminal droop (Section 9.6.13 balance) deepens under reaction; compounding (Section 9.6.5) compensates. A complete answer lists four items: distortion, weakening, sparking, remedies.

### 9.6.11 Shunt torque-speed ladder unified

The droop method of Worked Example 9.7 and the torque identity `T = Eb·Ia/ω` together price every load point of a shunt motor. One worked audit first, then the ladder it belongs to — the per-point drills collapse into a single comparative table because flux is constant and only `Eb` sags.

**Common trap:** developed power = shaft power only before rotational losses. (See also the Common Errors Clinic, Section 9.7.)

**Worked Example 9.11 — forty-five amperes, droop and torque together.**

**Problem:** Shunt motor of Worked Example 9.7 (230 V, Ra = 0.2 Ω, flux constant) at `Ia = 45 A`, 1500 rpm class (`ω = 157.0796 rad/s`). Find Eb, the speed ratio and the developed torque at 45 A.

```
shunt motor (Ex 9.7 data) at Ia=45A, ω=157.08 rad/s
Eb = kΦω; torque = kΦIa; speed ratio at same Eb
```

Plan: constant flux — Eb tracks speed, T tracks current.


**Solution:**

1. Back EMF: `Eb = 230 − 45 × 0.2 = 221 V`; speed ratio to ideal no-load: `221/230 = 0.9609`.

2. Developed power: `221 × 45 = 9945 W`. This operating point sits in the 1500 rpm class (`ω = 157.0796 rad/s` at 45 A), so developed torque is `T = 9945/157.0796 = 63.3118 N·m`.

3. Torque constant: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A`, constant at every row (speed sags as `ω ∝ Eb`, so `T = Eb·Ia/ω` keeps `kΦ` fixed; dividing by one fixed speed would invent a falling `kΦ`).

**Engineering check:** Shaft torque subtracts friction and windage (a few percent at this frame size), so a 63 N·m-class load at 1500 rpm sits comfortably inside this operating point; breakaway checks use the starting groups instead. ✓

| Ia (A) | Eb (V) | ω (rad/s) | Speed ratio | Pdev (W) | T (N·m) | kΦ (N·m/A) |
|---|---|---|---|---|---|---|
| 25 | 225 | 160 | 0.9783 | 5625 | 35.2 | 1.4069 |
| 30 | 224 | 159 | 0.9739 | 6720 | 42.2079 | 1.4069 |
| 45 | 221 | 157.0796 | 0.9609 | 9945 | 63.3118 | 1.4069 |
| 60 | 218 | 155 | 0.9478 | 13080 | 84.4158 | 1.4069 |

Reading the ladder: torque is exactly proportional to current (`T = kΦ·Ia`; ratios 1.20 and 1.50 across the table) because `ω ∝ Eb` sags with the same fall that cuts `Eb`. Copper loss climbs against it — `Ia^2Ra` = 125 W at 25 A to 720 W at 60 A — so efficiency peaks mid-ladder and thermal limits bound overloads.

Method: declare flux constant, back EMF from `V − IaRa`, sagging speed from `ω ∝ Eb`, then power and torque. Armature reaction (flux weakening at heavy load) bends the top rows slightly off this line (Section 9.6.12).


### 9.6.12 Saturation softens series torque

**Common trap:** constant flux: Eb proportional to speed exactly; torque proportional to Ia. (See also the Common Errors Clinic, Section 9.7.)

**Worked Example 9.12 — flux stops doubling (compact drill).**

**Problem:** Series motor: Φ = 1 at 20 A, Φ = 1.60 at 40 A (saturated). Torque ratio.

```
series motor saturation: Φ=1 at 20A, Φ=1.60 at 40A
torque ∝ Φ·Ia (not Ia² once saturated)
```

Plan: saturated flux breaks the Ia² law — ratio from Φ·Ia directly.


**Answer:** `T2/T1 = (1.60 × 40)/(1 × 20) = 3.20` (square law promised 4; saturation trims it).

**Engineering check:** State the saturation assumption explicitly in every such answer.
### 9.6.13 Armature circuit voltage balance

Every operating point obeys `V = Eb + IaRa + brush drops`. Example chain at 45 A: `230 = 221 + 9` (brush drop folded into the Eb definition here; generator-side accounting keeps brushes explicit). Measuring Eb directly is impossible on a running machine; back-calculation from V, Ia, Ra and brush data is the working method.

Locked-rotor (ω = 0, Eb = 0) and running (Eb ≈ V) points are the same equation at its two extremes (the motor family of Chapter 10 shares the structure). Voltage-balance questions collapse to one-line substitutions; the trap is the Eb sign convention between motor and generator.


The same voltage balance reads `V = Eb + IaRa` motoring and `Eg = V + IaRa` generating (brush drops aside). Sign discipline separates the modes. Reversibility lets one machine be tested in either direction — Hopkinson back-to-back testing (Section 9.6.7 efficiency methods) exploits exactly this symmetry. Mode swaps mid-question are common. Rewrite the balance with mode-appropriate sign before substituting numbers.

## 9.7 Common errors clinic

- **Starterless switching.** Standstill current is ruinous (Example 9.5).
- **Confusing `E_b` sign.** Back EMF opposes supply in motoring.
- **Torque from shaft speed with electrical power.** Use developed power `Eb·Ia` divided by the actual angular speed `ω`.
- **Field open-circuit on running shunt motor.** Overspeed danger. Appendix B warns again.
- **Efficiency stage mixing.** Separate copper, iron, mechanical losses.





## 9.8 Chapter summary

- `F = Bil`, `e = Blv`, and `Fv = ei` (conversion identity).
- Generator: `Eg = (P/A) Φ Z N/60`.
- Motor: `V = E_b + I_a R_a`, `P_m = E_b I_a = Tω`.
- Starting needs a starter because `E_b = 0` at standstill.
- Speed follows `N ∝ E_b/Φ`: rheostat, field, or armature-voltage control.

## 9.9 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P9.1** Find force on a conductor: `B = 1.2 T`, `i = 25 A`, `l = 0.3 m`, all perpendicular. `[A]`
- **P9.2** Find motional emf: `B = 0.9 T`, `v = 15 m/s`, `l = 0.25 m`. `[A]`
- **P9.3** Armature current is 5 A through 12 Ω. Find armature copper loss. `[A]`
- **P9.4** A shunt motor at 230 V, `Ra = 0.5 Ω`, constant flux, runs at 1500 rpm drawing 10 A. At what speed does it run drawing 40 A? `[A]`
- **P9.5** Field weakening: if flux falls to 0.8 of rated at the same armature voltage drop pattern, by what factor does speed at fixed Eb rise? `[A]`

**Section B — standard.**
- **P9.6** A generator has `P/A = 1`, `Φ = 0.015 Wb`, `Z = 600`, `N = 1000 rpm`. Find generated emf. `[B]`
### Tier B — Standard university mastery `[B]`

- **P9.7** Motor: `E_b = 180 V`, `I_a = 12 A`, speed 1200 rpm. Find torque. `[B]`
- **P9.8** Shaft output 3600 W with losses 250 W and 150 W. Find efficiency. `[B]`
- **P9.9** DC shunt motor running: `V = 230 V`, `Ra = 0.4 Ω`, armature current `Ia = 20 A` at 1200 rpm. Find `Eb`, the flux constant `kΦ`, and the developed torque. `[B]`
- **P9.10** For the motor of P9.9, find the electromechanical (developed) power. `[B]`
- **P9.11** Find force: `B = 0.6 T`, `i = 40 A`, `l = 0.75 m`. `[B]`
- **P9.12** Field rheostat: a shunt motor has total field resistance 460 Ω at 230 V. Find the extra rheostat resistance needed to halve the field current (flux approximately halves). `[B]`
- **P9.13** Shunt motor: `V = 230 V`, `Ra = 0.5 Ω`, `Ia = 40 A` at 1500 rpm. Find Eb and kΦ. `[B]`
- **P9.14** Series motor: `V = 230 V`, `Ra + Rse = 0.8 Ω`, `Ia = 30 A`. Find Eb. `[B]`

**Section C — extension.**
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P9.15** Flux falls by 25 percent at fixed armature voltage. Find speed factor. `[C]`
- **P9.16** Power developed is 950 W at 1000 rpm. Find torque. If the same developed power is delivered at 900 rpm instead, find the new torque and comment on the control implication. `[C]`
- **P9.17** Speed is 1000 rpm. Flux falls 10 percent. Find new speed (resistance drop neglected). `[C]`
- **P9.18** A single armature coil has triangular mutual inductance `M(θ)` with the field: `+M0` at `θ = 0, 2π`, `−M0` at `θ = π` (θ electrical). Field current `i_f` is fixed. (a) Sketch/tabulate `M(θ)`, `dM/dθ`, the commutated `i_a(θ)` and `T(θ) = i_f·i_a·dM/dθ` over `0 ≤ θ ≤ 2π`, marking where the commutator must reverse `i_a` and why. (b) Hence derive `T = kΦ·Ia` and evaluate for `kΦ = 1.3369 N·m/A`, `Ia = 40 A`. `[C]`
- **P9.19** Design field control: shunt motor field at 230 V has Rf1 = 230 Ω (field current 1.0 A). Choose total field resistance for 1.10× no-load speed, assuming unsaturated flux proportional to field current, so speed (inversely proportional to flux) is inversely proportional to If. `[C]`

- **P9.20** Coupled shunt motor: `V = 200 V`, `Ra = 0.5 Ω`, `La = 0.01 H`, `kΦ = 0.8`, `J = 0.2`, `B = 0.05`, `TL = 20 N·m` (constant). Find steady ω and Ia, and both coupled eigenvalues. `[C]`
- **P9.21** Design: shunt motor 230 V, field resistance 230 Ω gives `kΦ = 1.2` at If = 1 A. Choose added rheostat for 1.25× no-load speed (flux ∝ If), and state the torque penalty at Ia = 30 A. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE09-DCMOTOR](../06_BOOK_ASSETS/qrcodes/BEE09-DCMOTOR.png) **DC motor torque sim** — `BEE09-DCMOTOR` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE09-DCMOTOR

![BEE09-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE09-QUIZ.png) **Ch9 quiz** — `BEE09-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE09-QUIZ


# Chapter 10 — Three-Phase and Single-Phase Induction Motors

Rotating field, slip, torque power flow, cage/wound rotors. — star-delta starting, single-phase starting problem.

### Why This Matters

Tesla's brushless squirrel-cage induction motor conquered industry by deleting its own weakest part: there is no electrical connection to the rotor, so nothing sparks, wears, or needs servicing. Rotation is induced across the air gap by slip, the small speed lag that makes torque possible, bought at the price of high starting inrush and a speed fixed by supply frequency and pole count. Star-delta starters and modern drives manage the inrush; the rugged cage does the rest. This chapter builds slip, rotating field, and torque from first principles.

## 10.0 A motor with no electrical connection to the rotor

Stator windings create a magnetic field that rotates. Engineers utilize the concepts of slip and starting to identify each rotating machine's application from its nameplate alone. Currents induced in the rotor chase that field. Rotor and field never quite move together. That small lag is slip, and slip makes torque possible. No brushes feed the rotor in a squirrel-cage motor. Durability and low cost follow from that single fact. This chapter explains field speed, slip, power flow and starting. Single-phase induction behaviour closes the chapter.

## 10.1 The rotating magnetic field

Three stator windings sit 120 degrees apart. Balanced currents in them sum to a field of constant magnitude rotating at synchronous speed:

```
n_s = 120 f / P
rpm, with P = number of poles
```

**Worked Example 10.1 — synchronous speeds.**

**Problem:** 50 Hz supply. Find the synchronous speed for 4, 6 and 8 poles.

```
50 Hz supply: ns = 120f/P for P = 4, 6, 8 poles
synchronous speed from pole count alone
```

Plan: ns = 120·50/P rpm for each pole count.


**Solution:**

1. 4 poles: `n_s = 120 × 50/4 = 1500 rpm`. Angular speed `157.0796 rad/s`.

2. 6 poles: `n_s = 1000 rpm`.

3. 8 poles: `n_s = 120 × 50/8 = 750 rpm`.

4. More poles mean slower field.

**Engineering check:** Pole count is chosen at manufacture and never changes. ✓

**Derivation (traveling MMF wave).** Three stator windings displaced 120° electrically carry balanced currents `im·cos(ωt − k·120°)`. Each winding's fundamental MMF is a standing wave `Fk(θ,t) = Fm·cos(θ − k·120°)·cos(ωt − k·120°)` (θ = electrical angle around the air gap, Fm the peak MMF of one phase). Sum the three with product-to-sum identities: the backward waves cancel and the forward waves add, leaving `F(θ,t) = (3/2)·Fm·cos(θ − ωt)` — a wave of constant amplitude `1.5·Fm` traveling at synchronous speed ω. That 3/2 factor and the single traveling wave are the whole reason the per-phase Steinmetz circuit (Section 10.3) can represent a three-phase machine as one single-phase equivalent.

**Common trap:** ns = 120f/P with f in Hz, N in rpm — mixing rad/s here costs 2π. (See also the Common Errors Clinic, Section 10.8.)

![Figure 10.1: Induction motor rotor and field](../06_BOOK_ASSETS/figures/fig13_induction_rotor.png)


## 10.2 Induction and slip

Rotor conductors cut the rotating field. Emf is induced; rotor currents flow. Rotor frequency is slip frequency:

```
s = (n_s - n_r)/n_s
f_r = s × f
```

Rotor speed `n_r` is below `n_s` in motoring operation under load (a prime-moved induction generator runs above `n_s`, with negative slip). At `n_r = n_s`, relative motion vanishes. Induction vanishes. Torque vanishes. A loaded induction motor must slip to work.

**Derivation (why the rotor MMF rotates at synchronous speed).** Rotor currents flow at slip frequency `sf`, so the rotor's own MMF wave travels relative to the rotor iron at slip speed `s·ωs`. Add the rotor's mechanical speed: `ωr + s·ωs = (1 − s)ωs + s·ωs = ωs`. In the stator frame the rotor MMF therefore rotates at exactly synchronous speed — locked to the stator traveling wave (Section 10.1), which is why it can exchange power through the air gap continuously instead of averaging to zero. Referring the rotor branch to stator frequency (`R2′/s`, Section 10.3) is this speed addition written as a circuit.

**Worked Example 10.2 — slip and rotor frequency.**

**Problem:** Full-load nameplate point on a 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.

```
4-pole 50Hz: ns=1500, nr=1440 rpm
slip s = (ns−nr)/ns; rotor frequency = s·f
```

Plan: slip is relative speed over synchronous speed.


**Solution:**

1. Slip: `s = (1500 - 1440)/1500 = 0.04` (4 percent).

2. Rotor frequency: `0.04 × 50 = 2 Hz`.

**Engineering check:** Rotor currents pulsate slowly at 2 Hz under load. ✓

**Common trap:** slip uses synchronous speed in the denominator, not rotor speed. (See also the Common Errors Clinic, Section 10.8.)

## 10.3 Power flow and torque

**Derivation (why the rotor branch is `R2'/s`).** At rotor frequency `sf` the rotor loop obeys `E2 = I2(R2 + jsX2)` with rotational emf `E2 = s·E20` proportional to slip, because the field sweeps past the rotor conductors at relative speed `s·ωs` (`E ∝ relative speed × flux`). Divide the whole equation by `s`: `E20 = I2(R2/s + jX2)`. One slip-frequency ampere produces the same rotating MMF as one stator-frequency ampere, so refer by `a^2` (Chapter 8 referral): the stator sees `E20'` behind `R2'/s + jX2'`. Resistance divides by `s` because emf and reactance both scale with `s` while rotor resistance does not. Split `R2'/s = R2' + R2'(1−s)/s`: the first term, dissipating `3|I2'|^2R2' = s·Pg`, is rotor copper loss; the second, delivering `3|I2'|^2R2'(1−s)/s = (1−s)·Pg`, is the mechanical power. Air-gap power `Pg = 3|I2'|^2R2'/s` thus divides in the exact ratio `s: (1−s)` under the fence below — derived, not asserted.

Power crosses the air gap magnetically. Call it gap power `P_g`. Its split is fixed by slip:

```
rotor copper loss   P_cu,r = s × P_g
mechanical power    P_m = (1 - s) × P_g
torque              T = P_g / ω_s
```

Torque uses synchronous angular speed, not rotor speed. That division is exact and worth memorising.

**Worked Example 10.3 — gap-power split.**

**Problem:** `P_g = 10 kW`, `n_s = 1500 rpm`, slip 4 percent. Find the rotor copper loss, the developed power and the torque.

```
Pg = 10 kW at s = 0.04, ns = 1500 rpm
split Pg by s : (1−s); torque = Pg/ωs
```

Plan: gap-power split ratio, torque via synchronous speed.


**Solution:**

1. `ω_s = 157.0796 rad/s`.

2. `Torque: T = 10000/157.0796 = 63.662 N·m`.

3. Mechanical power: `0.96 × 10000 = 9600 W`.

4. Rotor copper loss: `0.04 × 10000 = 400 W`.

**Engineering check:** `T × ω_r` with `ω_r = 0.96 × 157.0796 = 150.7964` gives `63.662 × 150.7964 = 9600 W` ✓


**Slip ladder at fixed gap power (one table replaces the per-slip drills).** At fixed `Pg = 10 kW`, `ns = 1500 rpm` (`ωs = 157.08 rad/s`): rotor copper loss `s·Pg`, mechanical power `(1−s)·Pg`, torque `T = Pg/ωs = 63.7 N·m` — constant, because torque divides gap power by *synchronous* speed at every slip:

| slip `s` | `P_cu,r = s·Pg` (W) | `P_m = (1−s)Pg` (W) | rotor efficiency `1−s` | `T = Pg/ωs` (N·m) |
|---|---|---|---|---|
| 0.02 | 200 | 9800 | 0.98 | 63.7 |
| 0.04 | 400 | 9600 | 0.96 | 63.7 |
| 0.08 | 800 | 9200 | 0.92 | 63.7 |
| 0.20 | 2000 | 8000 | 0.80 | 63.7 |
| 1.00 | 10000 | 0 | 0.00 | 63.7 |

At standstill every watt of gap power heats the rotor (`P_m = 0`) yet torque is full — starting-duty heating in one row. Past breakdown (`s > sm`) the same table at fixed `Pg` is hypothetical (the machine cannot deliver that `Pg` there); the ladder's job is the running region and the `s = 1` heating extreme.

**Derivation (Steinmetz circuit, torque, breakdown slip).** Per phase, stator resistance `R1` and leakage `jX1` feed a parallel magnetising branch (`Rc` for core loss, `jXm`), then the rotor branch `jX2' + R2'/s` (Figure 10.2). Thevenin-reducing everything left of the rotor branch (voltage **Vth**, impedance `Rth + jXth`) gives air-gap power `Pg = 3·|I2'|^2·R2'/s` and torque

`T(s) = (3/ωs)·|Vth|^2·(R2'/s) / [(Rth + R2'/s)^2 + (Xth + X2')^2]`.

Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth^2 + (Xth + X2')^2)`, and substituting back gives exact breakdown torque

`T_max = 3·|Vth|^2 / (2·ωs·[Rth + √(Rth^2 + (Xth + X2')^2)])`.

Two facts follow immediately. (1) **`T_max` is independent of `R2'`** — rotor resistance appears in `T(s)` only through the combination that the differentiation eliminates; changing `R2'` (deep bars, wound-rotor rheostat) moves *where* the peak sits, never its height. (2) Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses `sm` to `R2'/X2'` — a limit, not the general result.

The older rotor-only derivation of the same limit is folded into this one paragraph; there is a single torque derivation in this chapter. Figure 10.3 plots T(s) with starting torque (s = 1), breakdown (s = sm), the rated running region, and synchronous speed (s = 0, T = 0).

**Common trap:** torque = Pg/ωs (synchronous), never Pg/ωr. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.4 — no-load and blocked-rotor parameter extraction.**

**Problem:** Three-phase motor, 400 V star, 50 Hz. No-load test at 400 V: line current 6 A, total power 900 W. Blocked-rotor test: 120 V line, 30 A line, 2400 W total; stator resistance R1 = 0.4 Ω/phase known. Find Rc, Xm, R2', and the split of total leakage reactance (assume X1 = X2').

```
no-load (400V: 6A, 900W) + blocked-rotor (120V: 30A, 2400W) tests
Rc/Xm from no-load phasor split; R2'/Xeq from blocked-rotor per phase
```

Plan: subtract stator copper first; split leakage evenly.


**Solution:**

1. Per-phase no-load voltage: `Vph = 400/√3 = 231 V`. The 900 W no-load input is not all core loss: stator copper takes `3 × 6^2 × 0.4 = 43.2 W`, leaving `856.8 W` of core loss plus friction and windage lumped together, so the extracted `Rc = Vph^2/(856.8/3) = 187 Ω` is an apparent (core + rotational) resistance, declared as such. Separating the two needs the standard two-voltage no-load test (core loss ∝ V², friction roughly constant) — one test alone cannot.

2. Magnetising current from the apparent `Rc`: core component `Ic = 231/187 = 1.2367 A`; magnetising component `Imag = √(6^2 − 1.2367^2) = 5.8712 A`; `Xm = 231/5.8712 = 39.3 Ω` (slightly overstated because friction inflates the `Ic` share, understating `Imag` — the declared approximation of step 1).

3. Blocked rotor (s = 1): per-phase power `800 W` at 30 A gives `Req = 800/30^2 = 0.8889 Ω = R1 + R2'`, so `R2' = 0.8889 − 0.4 = 0.4889 Ω`.

4. Blocked-rotor per-phase voltage `120/√3 = 69.282 V`; `Zeq = 69.282/30 = 2.3094 Ω`; `Xeq = √(2.3094^2 − 0.8889^2) = 2.1315 Ω = X1 + X2'`, split evenly: `X1 = X2' = 1.0657 Ω`.

**Engineering check:** With `sm = R2'/√(Rth^2 + (Xth + X2')^2)` from the Section 10.3 derivation, these extracted values place breakdown in the usual 15–25% slip band — a plausibility audit on the test arithmetic. ✓

**Common trap:** blocked-rotor watts include stator copper — subtract I²R1 before R2′. (See also the Common Errors Clinic, Section 10.8.)

## 10.4 Cage and wound rotors

A squirrel-cage rotor carries shorted bars in slots. End rings connect the bars at both ends. The cage is rugged, cheap and nearly maintenance-free. Starting can be varied only from the stator side; no external rotor resistance is possible. A wound rotor brings three slip rings to the terminals. External resistance can then improve starting torque. Cage motors dominate general industry. Wound rotors persist where controlled starting matters.

## 10.5 Starting

At standstill slip is unity. Rotor impedance is low and current demand is high. Direct-on-line (DOL) starting draws five to seven times full-load current. Star-delta starting reconnects windings: star during acceleration, delta for running. Starting line current falls to one third of DOL. Starting torque also falls to one third. Autotransformer starting trades cost for smoother taps. Electronic soft starters and drives supersede both in new plants.

**Worked Example 10.5 — star-delta starting.**

**Problem:** Full-load current 20 A. DOL inrush taken as six times: 120 A. Find the star starting line current and the starting torque.

```
20 A full-load (delta run): DOL inrush 6× = 120 A
star start: line current ÷3, torque ÷3 vs DOL
```

Plan: star/delta starting scales current and torque by 1/3.


**Solution:**

1. Star starting line current: `120/3 = 40 A`.

2. Starting torque ratio to DOL torque: `1/3 = 0.3333`.

3. Supply sees one third current and one third torque.

**Engineering check:** Loads needing high breakaway torque must start in delta or by drive. ✓

**Common trap:** star-start torque is 1/3 DOL torque (current division hits flux too). (See also the Common Errors Clinic, Section 10.8.)

![Figure 10.2: Induction motor per-phase Steinmetz equivalent circuit](../06_BOOK_ASSETS/figures/fig36_induction_steinmetz.png)


## 10.6 Single-phase induction motors

A single stator winding makes a pulsating field, not a rotating one. Pulsation equals two counter-rotating fields. At standstill their torques cancel exactly. Net starting torque is zero. Capacitor-start and split-phase designs unbalance the fields at starting. A second winding displaced in space and phase creates genuine rotation. A centrifugal switch removes the starting winding near full speed. Shaded-pole motors accept weak starting for tiny loads. Fans, pumps and refrigerators rely on these machines daily. Once rotating, the dominant forward field sustains operation. Quantitatively this is the double-revolving-field decomposition: a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions.

The rotor therefore sees slip `s` against the forward field and slip `2−s` against the backward field, and the single-phase equivalent circuit is the series sum of the two directional rotor branches (`Z = Zf + Zb`, each directional branch a halved magnetising reactance `jXm/2` in parallel with its halved slip-scaled rotor branch — `R2'/(2s) + jX2'/2` forward, `R2'/(2(2−s)) + jX2'/2` backward, the halves matching the F/2 split). At standstill `s = 2−s = 1`: the torques cancel exactly and net starting torque is zero, as stated above. Running near `s ≈ 0`, the backward branch sits near blocked-rotor impedance and contributes loss without useful torque — the intrinsic efficiency penalty of single-phase operation, removed only by the auxiliary-winding tricks named above.

**Double-revolving-field equivalent circuit.** A pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions. Referred to the stator, each half-field sees the rotor at its own slip (`s` forward, `2−s` backward), giving two series branches between the stator impedance and the return; the magnetising reactance `Xm` splits in half because each rotating field carries half the pulsating mmf:

```
        R1 + jX1          Zf (forward, slip s)   Zb (slip 2-s)
  o---^^^^---+---+-----------------+-----------------+
             |  jXm/2 ∥ (R2'/(2s) + jX2'/2)   jXm/2 ∥ (R2'/(2(2-s)) +
             jX2'/2)
  o----------+---+-----------------+-----------------+
  Stator current I1 flows through R1+jX1 into (Zf + Zb) in series.
  Pgf = |I1|²·Re(Zf)   Pgb = |I1|²·Re(Zb)   Tnet = (Pgf − Pgb)/ωs
```

**Worked Example 10.6 — single-phase motor at running slip and at standstill.** `V = 230 V`, `R1 = 4 Ω`, `X1 = 6 Ω`, `Xm = 60 Ω` (halves of 30 Ω), `X2' = 6 Ω` (halves of 3 Ω), `R2' = 4 Ω` (halves of 2 Ω), 4-pole 50 Hz (`ωs = 157.08 rad/s`). Find `Zf`, `Zb`, `I1`, `Pgf`, `Pgb`, `Tnet` at `s = 0.05`, and the net torque at `s = 1`.

```
R1+jX1 in series with Zf = jXm/2 ∥ (R2'/(2s)+jX2'/2) and Zb = jXm/2 ∥
(R2'/(2(2−s))+jX2'/2)
Tnet = (Pgf − Pgb)/ωs; at s = 1 branches identical -> Tnet = 0
```


**Plan:** Each half-field branch is `jXm/2` in parallel with its slip-scaled rotor branch; the two branches and stator impedance are in series. At standstill symmetry must give zero net torque — use it as the check.

**Solution (s = 0.05):**

1. Forward: `R2'/(2s) = 2/0.05 = 40 Ω`; `Zf = j30 ∥ (40 + j3) = 13.4 + j19.0 Ω`.
2. Backward: `R2'/(2(2−s)) = 2/1.95 = 1.03 Ω`; `Zb = j30 ∥ (1.03 + j3) = 0.85 + j2.75 Ω`.
3. `Zin = 4 + j6 + Zf + Zb`; `I1 = 230/Zin = 6.93 A` (magnitude).
4. `Pgf = |I1|^2·Re(Zf) = 0.64 kW`; `Pgb = |I1|^2·Re(Zb) = 41 W`. Net torque `Tnet = (Pgf − Pgb)/ωs = 3.84 N·m`.

**Standstill check (s = 1):** forward and backward branches are identical (`R2'/2 = 2 Ω` each), so `Pgf = Pgb` exactly and `Tnet = 0` — a single-winding single-phase motor cannot start itself, however large the current. **Common trap:** quoting `Pgf` as shaft power. Shaft (developed) power is `Pgf − Pgb` minus rotational losses; the backward field always subtracts, which is why single-phase motors run hotter and weaker than their three-phase cousins at the same frame size.

## 10.7 Speed control awareness `[Advanced Extension]`

Classical cage-motor speed options are pole changing and voltage variation. Both are coarse or lossy. Variable-frequency drives vary supply frequency electronically. Synchronous speed follows frequency directly. Modern plant practice is drive-first. BEE scope needs the frequency principle and starting awareness.



### 10.7.1 Torque-slip shape and breakdown

For a cage rotor with resistance `R2 = 0.5 Ω` and standstill reactance `X2 = 3 Ω` (illustrative model), torque follows `T ∝ s·R2 / (R2^2 + (s·X2)^2)`. Normalising to slip 0.04: slip 0.10 gives 1.9441 times the torque. Slip 0.50 gives 1.3220 times. Slip 1.00 (standstill) gives 0.7146 times. Torque peaks between rated slip and standstill.

With deep-bar or double-cage rotors the curve can sag between standstill and breakdown (the pull-up minimum, or crawl saddle): a load demanding more torque there stalls mid-acceleration, so starter selection must clear the saddle (Section 10.7.11). That peak (breakdown torque) caps overload capability. Full equivalent-circuit theory belongs to machines courses. BEE takeaway: small slip changes cause large torque changes near rating. Speed is stiff.


### 10.7.2 Starting methods compared

| Method | Line current | Torque | Complexity |
|---|---|---|---|
| DOL | Highest (5-7× FL) | Full | Simplest |
| Star-delta | 1/3 DOL | 1/3 DOL | Switchgear only |
| Autotransformer | Intermediate taps | Scaled by tap² | Costly, smooth |
| Soft starter / VFD | Controlled ramp | Controlled | Electronics |

Choose by supply stiffness and load breakaway need. Fans tolerate star-delta. Loaded conveyors may not.

DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Section 10.7.10). Star-delta caps line inrush at one-third (Example 10.7) with one-third torque. Soft starters ramp voltage: current and torque both follow voltage trajectory. VFDs start at low frequency under full flux: rated torque at near-rated current. Supply dip studies multiply starting kVA by source impedance — the utility cares about kVA, the motor about torque. Both views decide starter choice.

Run-up time follows inertia times speed change divided by average accelerating torque: `t ≈ J·Δω/Tacc`. Flywheel-heavy loads (presses, shears, crushers) stretch star-delta acceleration beyond timer settings — current-relay changeover (Section 10.7.6) protects against premature delta transfer. Locked-rotor heating during prolonged acceleration is the failure mode timers miss. BEE scope: the J·Δω/Tacc estimate with units discipline (kg·m² · rad/s / (N·m) = s).



### 10.7.3 Pioneer spotlight: Dolivo-Dobrovolsky

Mikhail Dolivo-Dobrovolsky built practical three-phase cage motors in the late 1880s. His Lauffen-to-Frankfurt transmission (1891) proved polyphase power at distance. Cage rotor simplicity descends directly from that programme. Chapter 6 waves plus Chapter 10 rotors equal modern industry.

### 10.7.4 Concept check

**Q1.** Rotor frequency at s=0.04, f=50? **Answer:** 2 Hz.
**Q2.** Breakdown torque meaning? **Answer:** Peak torque before stall-side collapse.
**Q3.** Cage rotor external resistance possible? **Answer:** No (wound rotor only).
**Q4.** Star start ratios? **Answer:** Current 1/3, torque 1/3 of DOL.

### 10.7.5 Air-gap power split

**Worked Example 10.7 — where gap power goes (compact drill).**

**Problem:** 6-pole 50 Hz, slip 0.03, `Pg = 7.5 kW`; stator loss 1000 W, friction/windage 275 W. Rotor Cu, developed/shaft power, η, torque.

```
6-pole, s=0.03, Pg=7.5kW; stator loss 1kW, rot. loss 275W
rotor Cu = sPg; shaft = (1−s)Pg − rot.loss; η from input
```

Plan: follow power stage by stage from input to shaft.


**Answer:** Rotor Cu `225 W`; `Pm = 7275 W`; `T = Pg/ωs = 71.6197 N·m`; shaft `7000 W` from `8500 W` in → `η = 82.35%`.

**Engineering check:** Price each chain deduction from the data; never net in advance.
### 10.7.6 Star-delta starting quantified

**Common trap:** shaft power subtracts rotational loss after the (1−s)Pg split — order stages correctly. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.8 — starter arithmetic (compact drill).**

**Problem:** FL line current 24 A (delta), DOL ≈ 6× = 144 A on 400 V. DOL vs star line currents, kVA, torque.

```
24 A delta FL, DOL ≈ 6× = 144 A at 400 V
compare DOL vs star: line current, kVA, torque ratios
```

Plan: star start divides both current and torque by three.


**Answer:** Star line `48 A` (2× FL); kVA: DOL `99.77`, star `33.26`; starting torque `1/3` of DOL. Changeover ≈70% speed.

**Engineering check:** State 1/3 ratios with both current and torque.

![Figure 10.3: Induction motor torque-speed curve with breakdown and rated region](../06_BOOK_ASSETS/figures/fig37_induction_torque_speed.png)

### 10.7.7 Slip-ring rotor control

Slip rings bring rotor resistance variation to external rheostats. Added rotor resistance: starting torque rises, speed droops more with load. Torque peak (breakdown) occurs at higher slip. Maximum torque magnitude unchanged. Efficiency falls because slip loss `s·Pg` grows. Slip-ring motors once dominated cranes and mills needing high breakaway torque. Cage motors with deep bars or double cages now cover most such duties cheaper. Cascade drives recover slip energy electrically (Kramer/Scherbius schemes). All are variations on managing the `s·Pg` heat term. That single term explains a century of motor design choices.


### 10.7.8 Single-phase starting methods

Induction single-phase types differ in starting hardware, not running principle. Capacitor-start: highest starting torque per ampere; compressor duty. Split-phase: cheapest; fans, pumps with light breakaway. Capacitor-run: smooth, quiet; ceiling fans, blowers. Shaded-pole: simplest, weakest; tiny fans and toys. Repulsion-start induction-run hybrids survive in niche hoists. Universal motors (Chapter 11) win where speed control and compactness dominate. Selection tables answer directly: application → type → reason. Wrong selection symptoms: humming without start (failed capacitor), slow reverse spin (wiring).


### 10.7.9 Motor protection functions

Thermal overload relays emulate motor heating through bimetal strips. Phase-loss protection trips on single-phasing: remaining phases overheat fast. Undervoltage releases drop contactors on supply failure (no-volt protection). Earth-fault protection guards cable damage paths. Locked-rotor protection covers stalled shaft conditions. Motor datasheets state locked-rotor kVA per hp for starter sizing. Appendix B L11 covers slip and starting-current measurement, with rotation-sequence verification in its care points. Protection settings start from full-load current scaled by the starter factors of Section 10.5 and the fuse/MCB sizing of Chapter 12.


### 10.7.10 Skin effect and deep-bar rotors

Skin effect concentrates standstill rotor current at bar tops where resistance is high. High starting resistance gives high starting torque. At running slip, rotor frequency collapses to a few hertz, current distributes through the whole bar, resistance falls, efficiency rises. Deep-bar design exploits geometry alone. Double-cage design adds a deliberate high-resistance outer cage over a low-resistance inner cage, sharpening the same effect.

Both give cage motors wound-rotor starting character without slip rings. Cost: slightly higher running losses and more complex castings. Power quality (lower starting current) is the usual justification. Why does rotor resistance appear high at starting? Frequency, therefore skin effect. That one sentence is the complete answer.




### 10.7.11 Breakaway and pull-up torque

Starting-to-rated torque ratios on datasheets answer breakaway questions before purchase. Deep-bar transient torque curves (Section 10.7.10 skin effect) raise starting torque without external resistance. Pull-up torque minima between standstill and breakdown can strand loads mid-acceleration; starter selection must clear the saddle (crawl region, Section 10.7.1). Load torque-speed curves (fan quadratic versus constant) decide acceleration adequacy against motor curves graphically. BEE scope: sketch both curves, mark intersections, state stability.

### 10.7.12 Forty-hertz drive point

**Common trap:** DOL inrush ≈ 6× FL is a nameplate rule of thumb, not a measurement. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.9 — V/f scaling below base (compact drill).**

**Problem:** 4-pole drive at 40 Hz, slip 0.04. Synchronous/shaft speed, rotor frequency, flux/torque; low-frequency boost and above-base behaviour.

```
4-pole drive at 40 Hz, s = 0.04, V/f held (below base)
ns from f; flux ∝ V/f constant; boost IR1 at low f
```

Plan: synchronous speed tracks frequency; flux tracks V/f.


**Answer:** `Ns = 1200 rpm`, shaft `1152 rpm`, rotor `1.60 Hz`; flux held by V/f (fan power ×0.512). Stator IR drop does not scale with f — boost `≈ I·R1` under heavy load at low f (fixed boost over-fluxes at small current). Above base: flux `∝ 1/f`, breakdown torque `∝ (V/f)^2` (constant-power region).

**Engineering check:** V/f is a below-base-speed law only.

**Common trap:** above base speed flux falls as 1/f at capped voltage (weakening), below base V/f holds flux. (See also the Common Errors Clinic, Section 10.8.)

## 10.8 Common errors clinic

- **Slip at no load near zero makes torque vanish.** Correct physics, not a fault.
- **Using rotor speed for gap torque division.** Torque uses synchronous speed (Section 10.3).
- **Star-delta on delta-rated-only motors.** Windings must tolerate delta running.
- **Expecting single-phase self-start.** Neutral by design.
- **Confusing synchronous with rotor speed in `120f/P`.** That formula gives field speed.





## 10.9 Chapter summary

- `n_s = 120f/P`. Rotor runs slower: `s = (n_s-n_r)/n_s`.
- `P_cu,r = s P_g`, `P_m = (1-s) P_g`, `T = P_g/ω_s`.
- Star start: line current and torque each one third of DOL.
- Single-phase motors need an auxiliary starting arrangement. Net standstill torque is otherwise zero.

## 10.10 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P10.1** Find synchronous speed for a 2-pole, 50 Hz motor. `[A]`
- **P10.2** `n_s = 1000 rpm`, `n_r = 960 rpm`. Find slip. `[A]`
- **P10.3** Find synchronous speed for 8 poles at 50 Hz. `[A]`
- **P10.4** A 4-pole 50 Hz induction motor runs at 1450 rpm. Find slip and rotor frequency. `[A]`
- **P10.5** A 50 Hz motor has synchronous speed 1000 rpm. How many poles? `[A]`

**Section B — standard.**
- **P10.6** Slip is 0.05 on a 50 Hz system. Find rotor frequency. `[B]`
### Tier B — Standard university mastery `[B]`

- **P10.7** Gap power is 15 kW at `n_s = 1000 rpm`. Find torque. `[B]`
- **P10.8** Gap power 15 kW, slip 0.04. Find mechanical power developed. `[B]`
- **P10.9** Gap power 15 kW, slip 0.04. Find rotor copper loss. `[B]`
- **P10.10** Slip is 0.03 with `n_s = 1500 rpm`. Find rotor speed. `[B]`
- **P10.11** `n_s = 1500 rpm`, `n_r = 1455 rpm`. Find slip. `[B]`
- **P10.12** Find breakdown slip for `R2' = 0.5 Ω`, `Rth = 0.3 Ω`, `Xth + X2' = 2.236 Ω`. `[B]`
- **P10.13** Torque at s = 0.03 for `Vth = 200 V`, `Rth = 0.5 Ω`, `Xth = 1.2 Ω`, `R2' = 0.4 Ω`, `X2' = 1.0 Ω`, ωs = 157.0796 rad/s. `[B]`
- **P10.14** Blocked-rotor test referred to primary: 100 V per phase applied gives 40 A per phase at 32° lag. Find the series impedance components per phase. `[B]`

**Section C — extension.**
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque and starting line current both fall to one-third of their DOL values. `[C]`
- **P10.16** Gap power is 5 kW at `n_s = 1500 rpm`. Find torque. `[C]`
- **P10.17** Gap power 10000 W, stator losses 1000 W, mechanical/friction losses 400 W, slip 0.04. Find shaft power and overall efficiency. `[C]`
- **P10.18** Derive `sm = R2'/√(Rth^2 + (Xth + X2')^2)` by differentiating the Thevenin torque expression with respect to s. `[C]`
- **P10.19** Design rotor resistance for breakdown (maximum torque) at standstill: `Rth = 0.5 Ω`, `Xth + X2' = 2.2 Ω`. Find R2'. `[C]`

- **P10.20** 400 V/50 Hz motor, stator resistance 0.8 Ω/phase, drawing 20 A/phase at 25 Hz full torque. Find the V/f voltage per phase and the IR boost needed; then flux and breakdown-torque pu at 75 Hz (voltage capped). `[C]`
- **P10.21** Blocked-rotor test (per phase): `V_br = 100 V`, `I_br = 50 A`, `P_br = 2.00 kW` per phase at standstill. Stator resistance `R1 = 0.4 Ω`, magnetising reactance `Xm = 30 Ω`; assume `X1 = X2'` (half each of total leakage). Supply 400 V star, 50 Hz, 4-pole. Find `R2'`, `X1`, `X2'`, the exact Thevenin equivalent (`Vth`, `Rth`, `Xth`) at the rotor branch, exact breakdown slip `s_m = R2'/√(Rth^2 + (Xth + X2')^2)` and exact breakdown torque `T_max = 3|Vth|^2/(2ω_s[Rth + √(Rth^2 + (Xth + X2')^2)])`. `[C]`
**Reading the speed–torque curve at a glance.** Three landmarks organise every induction-motor graph: the starting point at standstill, where torque is high but current is much higher; the pull-out peak, the largest torque the machine can develop before stalling; and the shallow running region near synchronous speed, where the curve flattens and small load changes cause small speed changes. Sketching these three points first prevents most errors in load-matching questions.


Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE10-SLIP](../06_BOOK_ASSETS/qrcodes/BEE10-SLIP.png) **Induction slip sim** — `BEE10-SLIP` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE10-SLIP

![BEE10-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE10-QUIZ.png) **Ch10 quiz** — `BEE10-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE10-QUIZ


# Chapter 11 — Synchronous Machines and Special Motors

Synchronous generator/motor principle and speed-frequency relation. — special motors survey (universal, stepper, reluctance, brushless).

### Why This Matters

Lock a rotor magnetically to the rotating field and speed stops being a choice: synchronous speed is set by grid frequency and pole count alone. That rigidity makes alternators the frequency clocks of the power grid, every machine agreeing on the same electrical speed, and lets synchronous motors supply or absorb reactive power on command. Special machines trade the lock away: steppers, reluctance motors, and brushless permanent-magnet drives chase precise digital motion instead of grid duty. This chapter covers the locked machines first, then the escapees.

## 11.0 Locked to the supply frequency

A synchronous machine rotor locks magnetically to the rotating field. Rotor speed equals field speed exactly, at every load. Speed is set by supply frequency and pole count, never by load. That rigidity makes synchronous machines the grid's reference clocks. Alternators generate at locked speed. Synchronous motors correct power factor while running locked. Special motors in Section 11.3 trade that rigidity for control or simplicity.

## 11.1 Synchronous relation

Frequency, poles and speed obey one identity:

```
f = P N / 120
alternatively N = 120 f / P
```

`f` in hertz, `N` in rpm, `P` pole count. Grid machines therefore run at discrete speeds: 3000, 1500, 1000, 750 rpm and below at 50 Hz.

**Worked Example 11.1 — alternator frequency.**

**Problem:** 6-pole alternator at 1000 rpm. Find the generated frequency.

```
6-pole alternator at 1000 rpm shaft
f = P·N/120
```

Plan: frequency from poles × speed.


**Solution:**

1. `f = 6 × 1000/120 = 50 Hz`.

2. Speed and poles jointly fix generated frequency.

**Engineering check:** Governor speed control is therefore frequency control. ✓

**Common trap:** f = PN/120 needs N in rpm (120 = 2×60 conversion). (See also the Common Errors Clinic, Section 11.4.)

## 11.2 Alternator and synchronous motor

### 11.2.1 Alternator essentials

Most alternators rotate the field and keep armature stationary. DC field current comes through slip rings or a brushless exciter. Armature emf follows the Chapter 8 EMF equation per phase, extended here by the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd` (`kw = 1` recovers the Chapter 8 form). Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used.

Realistic factors: a coil short-pitched to 5/6 of pole pitch has `kp = sin(75°) = 0.9659`; a winding with 2 slots per pole per phase (`m = 3`, `q = 2`) has `kd = sin(π/6)/[2·sin(π/12)] = 0.9659`; together `kw = 0.9330` — the ceiling Chapter 8's `kw = 1` form overstates by about 7 percent. Fundamental emf scales with `kw`; space harmonics scale differently, which is why short-pitching is used deliberately despite the volt loss. Terminal voltage sags under lagging load by armature reaction. Automatic voltage regulators adjust field current to hold voltage. Prime movers (steam, water, diesel) set speed and hence frequency.

### 11.2.2 Synchronous motor essentials

A synchronous motor pulls into step after starting. Torque depends on load angle between rotor and field. Overexcitation: the motor draws leading current — in passive (absorbed) sign convention it absorbs negative reactive power (`Q < 0`), equivalently it supplies lagging reactive power to the bus (overcompensated operation, synchronous-condenser duty).

Underexcitation: the motor draws lagging current and absorbs positive (inductive) reactive power like an inductive load. V-curves plot armature current against field current at fixed load. Minimum current occurs near unity power factor. Starting needs pony motor, damper cage, or drive assistance. Hunting is small oscillation about steady load angle after disturbances. Damper windings damp hunting and help starting.

**Worked Example 11.2 — shaft torque at locked speed.**

**Problem:** Synchronous motor delivers 5 kW shaft at 1500 rpm. Find the shaft torque.

```
synchronous motor shaft 5 kW at locked 1500 rpm
ωm = 157.08 rad/s; T = P/ωm (no slip ambiguity)
```

Plan: locked speed means shaft power converts directly.


**Solution:**

1. Locked speed angular velocity: `157.0796 rad/s`.

```
Torque: T = 5000/157.0796 = 31.831 N·m
```

**Engineering check:** Speed does not fall under load. Load angle absorbs the change instead. ✓

### 11.2.3 Power-angle relation (derivation)

**Where `Xs` comes from (physical derivation, not a postulate).** Balanced stator currents produce a rotating armature-reaction mmf `F_a` that spins in lockstep with the rotor field `F_f` — locked to it, so their relative angle is the load angle's complement, constant in steady state. At lagging pf, `F_a` opposes `F_f` (demagnetising): net air-gap flux and terminal voltage fall unless field current rises. At leading pf, `F_a` aids `F_f` (magnetising): terminal voltage is boosted. Below saturation flux changes add linearly, so armature reaction is exactly equivalent to an extra inductive drop `−j·Ia·X_ar` in the stator voltage equation, with `X_ar` the armature-reaction reactance. Stator leakage flux (which links only the stator, driven by `Ia` alone, present even at standstill tests) contributes its own `j·Ia·X_l`. Same current, same 90° lag — the two drops merge into one:

```
Xs = X_l + X_ar        Ef = V + j·Xs·Ia   (round-rotor skeleton)
```

`Xs` is therefore not a physical winding reactance you can probe with an ohmmeter: it is leakage (real, local) plus armature reaction (real, but mediated by the rotating field) wearing one phasor. Saturation bends both parts — Section 11.2.4's OCC/SCC method measures the saturated operating value.

Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention: **Ef** leads **V** by load angle δ, so `Ef = Ef∠δ`, `V = V∠0°`. Armature current (out of the machine): `Ia = (Ef − V)/(jXs)`. Complex power (three-phase, Section 5.1 convention `S = 3V·Ia*`):

`S = 3V·j(Ef∠−δ − V)/Xs = (3VEf/Xs)·sinδ + j(3V/Xs)·(Ef·cosδ − V)`

Reading real and imaginary parts:

`P3φ = (3·V·Ef/Xs)·sinδ`,    `Q3φ = (3V/Xs)·(Ef·cosδ − V)`.

Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V^2/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above. *Why two reactances:* resolve `Ia` along the rotor axes — direct axis `Id` (aligned with the pole face, small air gap, flux passes easily, large `Xd`) and quadrature axis `Iq` (aligned with the interpolar space, large gap, smaller `Xq`). Their different drops produce the `sin2δ` term. *Chapter 7 link:* that term is exactly reluctance torque `(1/2)·i^2·dL/dθ` — the iron salient pole aligns itself with the stator flux to minimise reluctance energy, even with the field winding dead (`Ef = 0`). Synchronous reluctance motors (Section 11.3) run on this term alone.

Three consequences structure the rest of the chapter. (1) Pull-out: P peaks at δ = 90° where `sinδ = 1`; beyond it `dP/dδ < 0` and synchronism is lost. (2) Stiffness `dP/dδ = Pmax·cosδ` sets hunting frequency and stability margin. (3) Reactive control: at fixed mechanical load (fixed P), raising Ef (field current) reduces δ and raises Q delivered while P stays put by premise — along the V-curves (Figure 11.4), armature current first falls to the unity-pf minimum then rises leading as excitation grows. Numeric audit on Example 11.9 (leading-pf duty): `Ef = 184.88 V`, `δ = 31.28°`, Xs = 8 Ω gives `P = (3×230×184.88/8)·sin(31.28°) = 8280 W`, matching `3·V·Re(Ia*) = 3 × 230 × 12` directly (leading current: `Re(Ia*)` still 12 A per phase).

### 11.2.4 Measuring Xs: open-circuit and short-circuit tests

`Xs` is measured, not guessed. Open-circuit test: drive the unloaded alternator at rated speed, vary field current, record terminal voltage — the open-circuit characteristic (OCC). Short-circuit test: short the terminals, vary field current, record armature current — rated current is reached at a field current `If,sc`. At that same field current the OCC gives the internal emf `Ef` that the short-circuit current overcomes, so for a star-connected stator `Xs = Voc,ph/Isc,ph = Voc,L/(√3·Isc,L)` per phase (armature resistance Ra, measured separately by a DC millivolt drop test at standstill, is usually a few percent of Xs and is neglected in the power-angle formulas with the neglect stated). Non-linearity of the OCC (saturation) makes synchronous-reactance values test-dependent; the unsaturated value from the initial slope and the saturated value at rated voltage bracket practice, and nameplate `Xs` states which.

This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes. Two values must never be conflated. The unsaturated (air-gap-line) reactance `Xs,unsat` comes from the initial OCC slope extended to the test field current — it prices the air-gap mmf per ampere and governs transients. The saturated value `Xs,sat` reads the OCC itself at rated voltage for the same field current — it governs rated-voltage load flow. Illustrative machine: the air-gap line gives internal emf 300 V at the field current where the OCC reads 230 V and short-circuit current is 20 A; then `Xs,unsat = 300/20 = 15 Ω` against `Xs,sat = 230/20 = 11.5 Ω`. Nameplate `Xs` states which value it carries; silently mixing them mis-prices both regulation and fault duty by the saturation gap.

### Swing equation, hunting frequency and pull-out stability

**Physical picture.** The rotor is a flywheel magnetically geared to the stator field. Disturb the balance (load step, fault) and `δ` oscillates — *hunting* — around its new equilibrium, like a pendulum around vertical.

**Derivation.** Newton's law for the rotor (torque form, electrical angle `δ`, mechanical angle `δ_m = (2/P)·δ` for `P` poles):

```
J_e·(d²δ/dt²) + D·(dδ/dt) = T_m − T_e(δ)
        (J_e = J_m·(P/2)² referred inertia; D = damping)
```

Linearise about equilibrium `δ0` with `P_e(δ) ≈ P_e(δ0) + (dP/dδ)|₀·Δδ` and multiplying through by speed to work in power: with synchronising stiffness `P_s = dP/dδ = P_max·cosδ0` (W per electrical radian),

```
J·(d²Δδ_m/dt²) + D·(dΔδ_m/dt) + K_s·Δδ_m = 0,   K_s = P_s/(P/2)  (per
mechanical radian)
```

Undamped natural frequency (set `D = 0`): `ω_n = √[(P/2)·P_s / (J·ω_sm)]`. *Dimensional check:* `[(P/2)·P_s]` is W/radₑ; dividing by `J·ω_sm` (kg·m² × rad/s) gives `[W/(kg·m^2·rad/s)] = [s^-2]` ✓ — a squared frequency, as required. Damping `D` is supplied physically by damper (amortisseur) cage bars in the pole faces: any relative motion induces cage currents whose torque opposes the motion (induction braking, Chapter 10 physics in miniature) — the same bars that let the machine self-start asynchronously.

**Worked hunting-frequency check.** 6-pole, 50 Hz machine (`ω_sm = 104.7 rad/s` mechanical, 1000 rpm), `J = 200 kg·m^2`, `P_max = 3.0 MW` at operating `δ0 = 30°`: `P_s = 3.0×10^6·cos30° = 2.60×10^6 W/rad_e`; `ω_n = √[3×2.60×10^6/(200×104.7)] = 19.3 rad/s`, i.e. hunting at `f_n ≈ 3.07 Hz` if undamped. **Stability flip:** beyond `δ = 90°`, `cosδ < 0` so `P_s < 0` — the "stiffness" becomes anti-restoring and `Δδ` grows exponentially: pull-out. That sign change is the whole steady-state stability criterion of this chapter in one line.

**Common trap:** locked speed: ωm is shaft speed; electrical ωs = (P/2)ωm — torque uses ωm. (See also the Common Errors Clinic, Section 11.4.)

## 11.3 Special motors survey

### 11.3.1 Universal motor

A series DC motor with commutator runs on AC or DC. High speed and compact size suit drills, mixers and vacuum cleaners. Brush wear limits life. Laminated cores (thin insulated sheets, not solid iron) keep eddy loss sane on AC.

### 11.3.2 Stepper motor

A stepper moves one precise angle per pulse.
**Master step-angle law (count states, not phases):**

```
θ_s = 360° / (N_states × N_r)
```

`N_r` = rotor tooth count. `N_states` = number of full-step excitation states per electrical cycle:

- **VR stepper, `m` phases:** `N_states = m` (one phase energised at a time) → `θ_s = 360°/(m·N_r)`.
- **Hybrid, bipolar drive:** each phase is energised in both polarities in turn → `N_states = 2m`.
- **Hybrid, unipolar drive:** centre-tapped half-windings sequence through `N_states = 2m` half-winding states for an `m`-phase motor — BUT the ubiquitous 2-phase bipolar hybrid is also sold as a "4-phase unipolar" motor (four half-windings!). Both name the same machine: `N_states = 4`, `N_r = 50` → `360°/(4×50) = 1.8°`. A 5-phase bipolar hybrid: `N_states = 10` → `360°/(10×50) = 0.72°`.

**Datasheet trap:** "2-phase" (bipolar naming) and "4-phase" (unipolar naming) 1.8° motors are the *same* 200-step/rev machine. Count excitation states and rotor teeth; never trust the phase-count label alone. Microstepping (current-shaped sub-steps between full states) divides `θ_s` further but adds no states of its own.

**Worked Example 11.3 — step angle.**

**Problem:** Hybrid stepper: 24 rotor teeth, 3 phases, bipolar drive. Find the full-step angle and the steps per revolution.

```
hybrid stepper: Nr=24 rotor teeth, 3 phases, bipolar (N_states=6)
θs = 360/(N_states·Nr); steps/rev = N_states·Nr
```

Plan: count excitation states, not phase labels.


**Solution:**

1. Hybrid (bipolar) step angle: `360/(2 × 3 × 24) = 2.5°`.

2. Steps per revolution: `360/2.5 = 144` (2 × 3 × 24 step events per revolution).

3. Open-loop pulse counting gives position without encoder feedback.

**Engineering check:** Missed steps go undetected without feedback. That is the trade-off. ✓

![Figure 11.1: Synchronous machine round-rotor per-phase equivalent circuit](../06_BOOK_ASSETS/figures/fig38_sync_equivalent.png)



### 11.3.3 Reluctance and brushless motors

A reluctance motor aligns its rotor to minimum reluctance each cycle. No rotor currents or magnets are needed. Synchro-reluctance designs run locked to supply frequency. Brushless DC and permanent-magnet synchronous motors commutate electronically. They dominate modern drives, fans and electric vehicles. Control electronics replace commutator and brushes entirely.



### 11.3.4 Generated emf worked

**Common trap:** VR stepper states = phases m (one at a time), hybrid bipolar states = 2m. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.4 — generated emf behind synchronous impedance.**

**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.9° A` (pf 0.8 lagging), synchronous reactance `Xs = 5 Ω`. Find the generated emf phasor Ef.

```
generator: V=230∠0°, Ia=10∠−36.87°A (0.8 lag), Xs=5Ω
Ef = V + jXs·Ia (generator convention, Ia out of machine)
```

Plan: add the synchronous-reactance drop phasor to terminal V.


**Solution:**

1. Synchronous impedance `Z_s = j5 Ω` (illustrative).

2. Generated emf: `Ef = V + I_a Z_s`.

```
I_a Z_s = 10∠-36.9° × 5∠90° = 50∠53.1° = 30 + j40 V
```

```
Ef = 260 + j40 = 263∠8.7462° V
```

3. Internal emf exceeds terminal voltage under lagging load.

**Engineering check:** Field must supply that excess. Regulation calculations start here. ✓

### 11.3.5 Pioneer spotlight: Ferraris and Tesla together

Ferraris in Turin and Tesla in America independently published rotating fields in 1888. Priority disputes aside, industry adopted polyphase synchronously worldwide. Alternators still generate nearly all grid electricity by their principle. Chapter 11 is that principle with governors attached.

### 11.3.6 Hunting and damping

Load steps disturb load angle. Rotor oscillates (hunts) about the new steady angle. Damper cage windings induce braking currents during oscillation. They also provide starting torque asynchronous-style. Without dampers, hunting can pull the machine out of step. Grid codes specify damping and synchronising capability accordingly.

Synchronous steady state admits zero slip by definition; transient hunting oscillates δ around equilibrium, averaging zero. Any "slip" quoted for a synchronous machine signals either starting/asynchronous running on damper windings or an error. Induction counterparts slip continuously (Chapter 10). The contrast is worth stating explicitly. Pull-out margins (Example 11.9 sine ceiling) replace slip as the stability language here. Naming the correct stability variable for the machine family is the point.



### 11.3.7 Concept check

**Q1.** Alternator frequency set by? **Answer:** Poles × speed / 120.
**Q2.** Overexcited synchronous motor pf? **Answer:** Leading.
**Q3.** Stepper steps/rev from step angle? **Answer:** `360/step angle`.
**Q4.** Damper winding purposes? **Answer:** Damping hunting + starting help.


### 11.3.8 V-curves with numbers

**Common trap:** generator convention Ef = V + jXsIa with Ia leaving the machine — motor sign flips it. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.5 — fixed 5 kW shaft load, varying excitation (compact drill).**

**Problem:** 230 V single-phase equivalent, 5000 W input. Armature current at unity, 0.8 lagging, 0.8 leading pf.

```
230 V, 5000 W input at pf 1 / 0.8 lag / 0.8 lead (single-phase equiv.)
Ia = P/(V·pf); angle from pf; compare excitation implication
```

Plan: same watts, different currents — V-curves in embryo.


**Answer:** Unity `21.7 A` (minimum); 0.8 lagging `27.2 A`, Q = +3750 var absorbed; 0.8 leading `27.2 A`, Qabs = −3750 var (supplies lagging var to bus).

**Engineering check:** Current vs field current traces the V (Section 11.3.8).

![Figure 11.2: Synchronous machine phasors: over-excited and under-excited](../06_BOOK_ASSETS/figures/fig39_sync_phasors.png)

### 11.3.9 Load angle and power transfer `[Advanced Extension]`

Power transferred across synchronous reactance (simplified): `P ∝ (V·Ef/Xs)·sin δ`. δ is the load angle between generated emf `Ef` and terminal voltage `V`. Generator convention (used in this chapter): `Ef` leads `V` by `+δ`, and output power follows `P ∝ sinδ`. Motor convention: `Ef` lags `V` by `δ` (generator-convention angle `−δ`; rotor lagging the rotating field), so the same sine law reads negative output — power absorbed.

Always state the mode before quoting a δ sign. Maximum at δ = 90°. Stability margin shrinks beyond it. Increasing mechanical input advances δ until synchronising torque balances. Pull-out torque is the δ = 90° ceiling. Rotor swings (hunting, Section 11.3.6) are oscillations in δ. Damper windings and governors damp those swings. Infinite-bus assumptions (fixed V, f) underlie BEE-level analysis. Real grids are stiff but not infinite; stability studies refine the picture.


### 11.3.10 Universal motor on AC

Series-wound commutator motor with laminated core runs on AC or DC. Current reversal accompanies flux reversal each half-cycle; torque direction persists. Core lamination matters: solid iron would eddy-heat uselessly on AC. Brush sparking worsens on AC; compensating windings help larger units. Speed control by voltage triac chopping (drills) or tapped field. Household appliances standardised on it for a century. Power density is high; brushes wear and noise is the tax. Chapter 9 series-motor laws transfer intact, with AC caveats.


### 11.3.11 Servo systems

Servo = motor plus position sensor plus controller closing a follow-up loop. Command angle arrives; encoder reports actual angle; drive corrects error. AC servos use induction or permanent-magnet synchronous motors with VFDs. DC servos survive in education kits and legacy equipment. Steps lose count silently; servos never guess.

Bandwidth (loop speed) limits how violently the shaft tracks commands. Robot joints, antenna positioners, throttle actuators: all servos. BEE scope: block diagram literacy — command, comparator, drive, motor, feedback. An open-loop stepper makes the same point on any bench: commanded steps are assumed, never verified, which is its honesty limit.


### 11.3.12 Brushless DC drives

Brushless DC: stator windings energised electronically in sequence. Hall sensors (or back-EMF sensing) report rotor magnet position. Six-step commutation energises two phases at a time. Torque ripple appears as commutation switches between phase pairs. Field-oriented control sinusoidally drives all three phases for smooth torque. Drone motors, e-bike hubs, computer fans: BLDC everywhere. Sensorless startup infers position from back EMF once spinning. Controller silicon replaces brushes; firmware replaces commutator geometry. BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit.

**Common trap:** same watts at lower pf means larger current and larger vars — excitation follows Q. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.6 — BLDC back-emf, current and torque from power balance.**

**Problem:** A 24 V BLDC motor (trapezoidal, six-step) has back-emf constant `ke = 0.080 V/(rad/s)` (line-to-line flat-top equivalent) and winding resistance 0.8 Ω in the conducting path. At `ωm = 250 rad/s` with 24 V applied, find the back-emf, line current, electromagnetic torque and torque constant.

```
BLDC 24V six-step: ke=0.080 V·s/rad, R=0.8Ω path, ωm=250 rad/s
E = ke·ωm; I = (V−E)/R; T from power balance P = E·I → T = P/ωm
```

Plan: back-emf first; torque by energy conservation (ke = kt).


**Solution:**

1. Back-emf: `E = ke·ωm = 0.080 × 250 = 20.0 V`. Voltage headroom over winding resistance: `24 − 20 = 4.0 V`.
2. Current: `I = 4.0/0.8 = 5.0 A` (two phases conducting under six-step drive).
3. Converted power `E·I = 100 W` must equal mechanical power `T·ωm`: `T = 100/250 = 0.400 N·m`.
4. Torque constant from the same balance: `kt = T/I = 0.080 N·m/A` — numerically equal to `ke` in SI units (volts per rad/s ↔ newton-metres per ampere), a units identity, not a coincidence. Sinusoidal PMSM drives write the same balance per phase with the `3/2` factor of Section 10.1's MMF sum absorbed into their own constant definitions; the trapezoidal six-step form here absorbs it into the line-to-line `ke`.

**Engineering check:** Stall (`ωm → 0`): `E → 0` and current is resistance-limited — the same standstill lesson as Example 9.5, now without brushes. Sensorless drives use `E` itself as the position signal once spinning. ✓


### 11.3.13 Reluctance torque

Reluctance torque arises from rotor anisotropy: flux prefers low-reluctance axis. Salient rotor aligns its low-reluctance axis with stator field. No rotor currents needed; cage dampers still fitted for starting/damping. Switched reluctance drives pulse stator phases as rotor teeth align. High-speed reliability (no magnets, no rotor conductors) suits aerospace starters/generators. Torque ripple and acoustic noise historically limited adoption. Power electronics maturity revives the family. BEE scope: recognise anisotropy as a torque source distinct from Lorentz force on currents.


### 11.3.14 Motor selection matrix

| Need | Usual choice | Why |
|---|---|---|
| Fixed-speed bulk power | Squirrel-cage induction | Rugged, cheap, brushless |
| Variable speed, industrial | Induction + VFD | Mature control ecosystem |
| Positioning | Stepper or servo | Step honesty vs closed-loop accuracy |
| High speed, compact | Universal or BLDC | Power density |
| Traction legacy | Series DC / induction | Torque character vs maintenance |
| Precision synchronous | Synchronous motor | Exact speed, pf control |

Start from duty (speed class, control class, environment), finish at machine. Nameplate data validates the choice afterwards. Justified selection earns more than memorised lists.


DC shunt: near-constant, field weakening upward (Chapter 9). Induction: slip-dependent, VFD-flexible (Chapter 10). Synchronous: locked to grid; exciter adjusts pf only (this chapter). Universal: series droop, voltage-controlled easily. Stepper: discrete steps; speed is pulse frequency. Servo: whatever the loop commands, within torque/speed envelope. Each family anchors speed to a different physical reference. Confusing references (expecting slip in synchronous machines) is the classic error. State the reference first in every speed-control answer.

Universal motors win handheld tools and appliances where AC supply and speed control matter more than brush life. Steppers win open-loop positioning at modest speeds and torques. Servos win accuracy-critical axes at higher cost. BLDC/PMSM win efficiency-and-life-critical drives (fans, EVs, drones). Reluctance types win extreme-speed reliability niches. Table-reading questions invert the matrix above: given symptoms, name the machine family. Humming induction single-phase (failed capacitor), sparking universal (worn brushes), silent stepper losing counts (overload mid-move): symptom diagnosis is a graduate skill this chapter seeds.



### 11.3.15 Generation mix and inertia

Grid electricity still comes overwhelmingly from synchronous alternators. Hydro, thermal, nuclear and geothermal prime movers all drive them. Wind turbines feed through converters (doubly-fed or full) decoupling shaft speed. Solar PV inverts DC directly; no rotating machine at the panel. Batteries invert likewise. Synchronous inertia from rotating machines historically stabilised frequency. Inverter-dominated grids now synthesise inertia electronically (grid-forming controls). BEE graduates will meet both worlds. Chapter 11 covers the rotating half. Grid codes increasingly specify fault ride-through for converters on par with alternators.

### 11.3.16 Synchronising conditions

Synchronising a generator to a live bus demands: same voltage magnitude, same frequency (with slight slip for phase sweeping), same phase sequence, and phase coincidence at contact closure. Lamp methods (dark-lamp and bright-lamp) visualise phase windows on the bench. Modern synchroscopes automate the approach; automatic synchronisers close breakers at the computed instant.

Mismatched voltage causes circulating reactive surges. Wrong sequence parallels two rotating fields opposed — mechanical destruction. Large grids synchronise continuously through power-system stabilisers and governors sharing droop (Section 11.3.16). BEE practical scope is the four conditions and the lamp method logic. Appendix B does not parallel alternators; the theory questions stand alone.



### 11.3.17 Power versus load angle `[Advanced Extension]`

**Worked Example 11.7 — the sine law in watts.**

**Problem:** Single-phase equivalent of Example 11.4: terminal `V = 230 V`, generated emf `Ef = 263 V`, synchronous reactance `Xs = 5 Ω` (resistance neglected for the power-angle skeleton). Find the power at the given load angle and the pull-out power.

```
single-phase skeleton: V=230V, Ef=263.06V, Xs=5Ω (Ra neglected)
P = V·Ef/Xs · sinδ at operating angle
```

Plan: sine law with the given δ from the operating point.


**Solution:**

1. `Power transferred: P = (V·Ef/Xs)·sinδ = (230 × 263/5)·sinδ = 12100.7094·sinδ W`. At the given load angle δ = 8.7462° (Worked Example 11.4): `P = 12100.7094 × sin(8.7462°) = 1840.0 W` (check: `V·I·pf = 230 × 10 × 0.8 = 1840 W`).

2. δ = 20°: `P = 4140 W`.

3. δ = 30°: `P = 6050 W`.

4. δ = 45°: `P = 8560 W`.

5. δ = 90°: `P = 12100.7094 W` (pull-out ceiling).

6. Normal machines operate at modest δ (20–30°) leaving 2–3× torque margin to pull-out (1.6–2.9× over the wider 20–40° band).

7. Mechanical input surplus advances δ; synchronising torque (the sine slope) restores balance. Hunting (Section 11.3.6) is oscillation about whatever δ equilibrium the load demands.

8. Resistance and saturation refine the skeleton in machines courses, and the sine shape with its 90° ceiling survives those refinements. Saliency (two-reactance model) is different: the reluctance term shifts the pull-out peak below 90°, toward 45° as it grows (Section 11.2.3).

**Engineering check:** P at a given δ and the pull-out value are two substitutions of the sine law. ✓



One table replaces the former ladder drills. With `Pmax = 12100.7094 W`:

| δ | sinδ = P/Pmax | P (W) | dP/dδ = Pmax·cosδ (W/rad) |
|---|---|---|---|
| 20° | 0.3420 | 4138.7 | 11400 |
| 30° | 0.5000 | 6050.4 | 10500 |
| 45° | 0.7071 | 8556.5 | 8556.5 |
| 60° | 0.8660 | 10500 | 6050.4 |
| 75° | 0.9659 | 11700 | 3131.9 |
| 90° | 1.0000 | 12100 | 0 |

Stiffness `dP/dδ` falls to zero at pull-out: the machine is stiffest near δ = 0 and marginal near 90°, which is why operating points sit at modest δ with the margin factor of Worked Example 11.8.

### 11.3.18 Exciters and automatic voltage regulators

Static exciters rectify AC auxiliary power into field DC with fast thyristor control. Brushless exciters mount the rectifier on the shaft, eliminating slip rings at the cost of rotating electronics. Automatic voltage regulators close the loop on terminal voltage, holding schedule against load reactive swings.

Power-system stabilisers inject damping signals into the exciter to suppress hunting oscillations (Section 11.3.6). Field forcing capability (ceiling voltage multiples) determines fault-support depth during grid disturbances. BEE scope: name the blocks (source, rectifier, AVR) and their jobs. Exciter response speed is why synchronous condensers react faster than switched capacitor banks to voltage sags.

### 11.3.19 Pull-out margin worked

**Common trap:** P(θ) uses per-phase V, Ef, Xs consistently (×3 at the end for three-phase). (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.8 — margin at thirty degrees (compact drill).**

**Problem:** Pull-out `12100.7094 W` at δ = 90°; operating point δ = 30° at `6050 W`. Margin factor.

```
pull-out 12100 W at δ=90°; operating 6050.4 W at δ=30°
margin factor = Pmax/Poperating
```

Plan: margin is a ratio — how much headroom to pull-out.


**Answer:** `12100.7094/6050 = 2` — doubling load from this point reaches pull-out exactly; excitation boost raises pull-out with Ef.

**Engineering check:** Steady margin 2× is the healthy selection zone.
### 11.3.20 Black-start awareness

Grid restoration energises blocks from hydro or designated black-start units whose exciters and governors establish voltage/frequency islands. Synchronous condensers and hydro units anchor restoration islands because they synthesise voltage stiffly (Section 11.3.18 exciter note). Inverter-based resources increasingly qualify with grid-forming controls. BEE scope: vocabulary only (island, black start, cranking path).

### 11.3.21 Generated emf behind larger reactance `[Advanced Extension]`

**Common trap:** pull-out margin is Pmax/P at the operating point, not δ alone. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.9 — eight ohms of synchronous reactance (compact drill).**

**Problem:** `V = 230∠0° V`, `I = 15∠+36.9° A` (0.8 leading), `Xs = 8 Ω`. Ef and δ; contrast lagging.

```
V=230∠0°, I=15∠+36.87°A (0.8 leading), Xs=8Ω
Ef = V + jXs·Ia (generator ref) — leading current rotates drop the other
way
```

Plan: same formula, opposite sign of angle — contrast magnitude/δ.


**Answer:** `Ef = 158 + j96 = 184.88∠31.28° V` (< V, underexcited); check `P = 2760 W`/phase. Lagging inflates Ef above V instead.

**Engineering check:** Leading pf deflates Ef below terminal voltage.

![Figure 11.3: Power-angle curve P(δ) with pull-out at δ = 90°](../06_BOOK_ASSETS/figures/fig40_power_angle.png)

### 11.3.22 Leading-pf motor duty worked

**Common trap:** leading current rotates jXsIa the other way — Ef deflates below V (underexcited). (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.10 — pf 0.9 leading duty (compact drill).**

**Problem:** Three-phase motor, 9200 W, 400 V line, pf 0.9 leading. Line current and absorbed Q; unity-pf comparison.

```
3-phase motor 9200 W, 400 V, pf 0.9 leading
IL = P/(√3·VL·pf); absorbed Q = −P·tanφ (leading => negative)
```

Plan: leading pf absorbs negative vars; unity comparison scales I.


**Answer:** `I = 14.8 A`; `Qabs = −4460 var` (supplies 4.46 kvar lagging to bus). Unity pf: `13.3 A` — var support costs +11% current, +23% I²R heating.

**Engineering check:** V-curve right arm: fixed kW, excitation past unity minimum.

![Figure 11.4: Synchronous machine V-curves](../06_BOOK_ASSETS/figures/fig20_synchronous_vcurve.png)

### 11.3.23 Pull-in to synchronism

Pull-in to synchronism after damper-cage run-up requires load angle capture within the swing energy the field can absorb. Reduced-voltage starting lengthens run-up but weakens pull-in torque (damper run-up torque follows the voltage-squared family, Chapter 10 star ratios; synchronising pull-in torque falls linearly with voltage at fixed field). VFD starting eliminates the hazard class entirely by ramping frequency from standstill (Section 11.3.12 BLDC contrast for PM machines; synchronous drives follow analogous ramps). Nameplate pull-in torque figures guard application selection for compressor duties.

**Common trap:** leading pf absorbs negative Q; current magnitude uses |pf| but vars carry the sign. (See also the Common Errors Clinic, Section 11.4.)

## 11.4 Common errors clinic

- **Slip language on synchronous machines.** No slip in steady state. Load angle moves instead.
- **V-curve inversion.** Overexcited draws leading current. Check axis labels.
- **Stepper missed steps invisible.** Open-loop risk. Feedback or margin required.
- **Universal motor on AC saturation ignored.** Laminated cores mandatory.







## 11.5 Chapter summary

- `f = PN/120`. Synchronous speed depends only on frequency and poles.
- Alternator: rotating field, stationary armature, AVR holds voltage.
- Synchronous motor: locked speed, V-curves for power-factor control.
- Stepper step angle: VR `360°/(m·Nr)`; hybrid (unipolar or bipolar) `360°/(2·m·Nr)`.

## 11.6 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P11.1** Find generated frequency: 4 poles at 1500 rpm. `[A]`
- **P11.2** A round-rotor alternator has `Pmax = 36000 W`. Find the synchronising power coefficient (stiffness) at δ = 30°. `[A]`
- **P11.3** Variable-reluctance stepper: `m = 3` phases (unipolar drive), `Nr = 12` rotor teeth. Find step angle and steps per revolution. `[A]`
- **P11.4** Limiting case: as δ → 90°, what happens to the synchronising stiffness dP/dδ, and what does that mean physically? `[A]`
- **P11.5** Under-excited alternator at fixed load: does it deliver or absorb reactive power? `[A]`

**Section B — standard.**
- **P11.6** Synchronous motor shaft power 3 kW at 1000 rpm. Find torque. `[B]`
### Tier B — Standard university mastery `[B]`

- **P11.7** A three-phase generator delivers 15 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`
- **P11.8** Find frequency: 10 poles at 600 rpm. `[B]`
- **P11.9** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns, winding factor `kw = 1`. Find generated emf per phase. `[B]`
- **P11.10** Find synchronous angular speed for a 2-pole, 50 Hz machine in rad/s. `[B]`
- **P11.11** Bipolar hybrid stepper: 2 phases, Nr = 50. Find the step angle using the bipolar formula. `[B]`
- **P11.12** Per phase: `V = 230∠0° V`, `Ef = 300∠30° V`, `Xs = 2 Ω`. Find total reactive power Q3φ. `[B]`
- **P11.13** Per phase: `V = 230 V`, `Ef = 280 V`, `Xs = 2 Ω`, δ = 20°. Find total active power. `[B]`

**Section C — extension.**
- **P11.14** (a) Find synchronous speed and rotor mechanical angular speed for a 6-pole generator at 60 Hz. (b) A bipolar hybrid stepper has 24 rotor teeth and 4 phases. Find its step angle. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P11.15** Torque is 20 N·m at 1000 rpm. Find mechanical power in kW. `[C]`
- **P11.16** A bipolar hybrid stepper has 50 rotor teeth and 5 phases. Find the full-step angle. `[C]`
- **P11.17** For P11.11, find steps per revolution. `[C]`
- **P11.18** Derive `P3φ = (3·V·Ef/Xs)·sinδ` from `S = 3·V·I*` with `I = (Ef∠δ − V∠0)/jXs`, and evaluate stiffness at δ = 20° for Pmax = 96600 W. `[C]`
- **P11.19** Design: choose Xs so that Pmax ≥ 150 kW with `V = 230 V`, `Ef = 280 V` per phase. `[C]`

- **P11.20** Per-phase synchronous motor: `V = 230∠0° V`, `Xs = 8 Ω`, draws 3000 W at 0.8 pf. Find |Ef| (motor convention `V = Ef + jXs·Ia`) at 0.8 lagging and at 0.8 leading, same watts. `[C]`
- **P11.21** BLDC drive: 36 V, `ke = kt = 0.12` (SI), winding 1.2 Ω. At what speed does it deliver 0.6 N·m, and what are E, I and converted power there? `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE11-SYNC](../06_BOOK_ASSETS/qrcodes/BEE11-SYNC.png) **Ch11 quiz** — `BEE11-SYNC` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE11-SYNC


# Chapter 12 — Electrical Measurements, Installations and Safety

Measuring instruments, domestic installations, earthing. — meter connections, energy metering, protection devices.

### Why This Matters

A meter is never a silent observer: connected carelessly it loads the circuit, drops voltage, and reports the behaviour of the instrument instead of the machine. Choosing ranges, impedances, and connections is therefore measurement design, not clerical work. The same discipline scales up into installations: earthing that gives fault current a safe path, fuse and MCB coordination that clears faults before wiring cooks, and voltage-drop limits that keep far loads alive. This chapter turns circuit theory into measurements you can trust and wiring that protects people.

## 12.0 Measuring without disturbing

Every measurement instrument interacts with its circuit. A perfect ammeter would have zero resistance. A perfect voltmeter would draw zero current. Real instruments approximate those ideals by design. This chapter explains the two classic mechanisms, range extension, power and energy metering, then domestic installation practice. Chapter map: the core thread runs instruments and range extension (moving-coil/moving-iron, shunts, multipliers), power and energy metering with resistance bridges, domestic installations and protection (wiring anatomy, fuses/MCBs, earthing and touch voltage, residual-current protection), the core measurement deep dives (Ayrton shunt, accuracy class, CT burden, insulation testing, safe isolation) and modern digital instrumentation — all examinable core.

The university syllabus annex then follows contiguously at the end (illumination, power-sources survey, estimating format, tariffs): tagged `[University / BEEE Syllabus Annex]`, fully examinable where syllabi require it, and safe to skip without breaking the core thread. Bench procedures are staged in Appendix B (L12, L14–L16).

## 12.1 Moving-coil and moving-iron instruments

### 12.1.1 Permanent-magnet moving-coil (PMMC)

A coil sits in a permanent-magnet field. Current in the coil feels torque proportional to current. A control spring opposes rotation. Deflection angle is proportional to current. Scale is therefore linear. PMMC works accurately on DC. On AC the average torque is zero, so it reads zero. Temperature and stray fields affect it. It remains the laboratory DC standard movement.

**Derivation (PMMC deflection torque).** A coil of `N` turns, area `A`, carrying `i` in radial flux density `B` feels conductor force `F = B·N·i·l` per side; the torque about the spindle is `Td = N·B·A·i`. With a control spring of stiffness `ks`, equilibrium `ks·θ = Td` gives `θ = (N·B·A/ks)·i`: deflection proportional to average current, hence DC-correct and linear-scaled — the PMMC signature.

### 12.1.2 Moving-iron instruments

A soft-iron vane is drawn into a coil regardless of current direction. Torque is proportional to current squared. Deflection follows the square of rms current. The same instrument reads DC and AC correctly (rms). Scale is nonlinear, crowded at the low end. Moving-iron movements dominate switchboard AC measurement.

**Derivation (moving-iron deflection torque).** Torque from co-energy (Chapter 7, Section 7.6.2): at fixed current, `Td = ∂W'm/∂θ = (1/2)·i^2·dL/dθ`. No permanent magnet is involved, so the law follows `i^2` for either polarity — true RMS response on AC and DC alike — at the price of a square-law scale (`θ ∝ i^2` when `dL/dθ` is constant; shaped vanes vary `dL/dθ` with deflection to approach `θ ∝ i`) and the `dL/dθ` shaping that vanes provide.

### 12.1.3 Resistance burden

A voltmeter must draw little current. High movement resistance plus multiplier achieves that. An ammeter must drop little voltage. Low resistance plus shunt achieves that. Loading error follows when burden is ignored. Appendix B experiments quantify burden on real benches.

## 12.2 Range extension

### 12.2.1 Ammeter shunt

A low resistance `R_sh` in parallel diverts most current around the movement. For full-scale movement current `I_m`, range `I`, movement resistance `R_m`:

```
R_sh = I_m R_m / (I - I_m)
```

**Worked Example 12.1 — shunt design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 10 A. Find the shunt resistance for a 10 A range.

```
movement 1mA/50Ω (50 mV FSD) shunted for 10 A range
shunt Rs across movement: Rs = Im·Rm/(I−Im)
```

Plan: shunt carries almost all current; millivolt drop shared.


**Solution:**

1. `R_sh = 0.001 × 50/(10 - 0.001) = 0.0050005 Ω` (= 50/9999 Ω).

2. About five milliohms carries 9.999 A of the 10 A (shunt dissipation `9.999^2 × 0.0050005 ≈ 0.50 W` at full scale).

**Engineering check:** Shunt wattage rating must exceed `I_shunt^2 × R_sh` with margin. ✓

![Figure 12.1: PMMC versus moving-iron instrument principles](../06_BOOK_ASSETS/figures/fig24_pmmc_vs_moving_iron.png)


### 12.2.2 Voltmeter multiplier

A high resistance in series limits movement current at full voltage.

```
R_mult = V/I_m - R_m
```

**Common trap:** shunt formula uses (I − Im) in the denominator (movement takes its own share). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.2 — multiplier design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 250 V. Find the multiplier resistance for a 250 V range.

```
movement 1mA/50Ω multiplied for 250 V range in series
multiplier Rm' = V/Im − Rm
```

Plan: series resistor drops the excess voltage at FSD current.


**Solution:**

1. `R_mult = 250/0.001 - 50 = 249950 Ω = 249.95 kΩ`.

2. Total voltmeter resistance is 250 kΩ.

**Engineering check:** At 250 V it draws `250/250000 = 1 mA`, exactly full scale. ✓

**Common trap:** multiplier must subtract Rm — net series addition is V/Im − Rm. (See also the Common Errors Clinic, Section 12.10.)

![Figure 12.2: Balanced Wheatstone bridge](../06_BOOK_ASSETS/figures/fig25_wheatstone_bridge.png)


## 12.3 Wattmeter and energy meter

### 12.3.1 Dynamometer wattmeter

Two coils interact: current coil (series) and pressure coil (parallel). Average torque is proportional to `V I cos φ`. Deflection therefore reads average power directly. Connection polarity matters. Reversed pressure coil on lagging loads can drive the pointer backward. Chapter 6 two-wattmeter theory uses single-phase readings as building blocks.

**Worked Example 12.3 — single-phase wattmeter.**

**Problem:** `V = 230 V`, `I = 20 A`, pf 0.8. Find the wattmeter reading.

```
wattmeter on 230 V × 20 A load, pf 0.8
reading = V·I·cosφ (pressure coil across supply, current coil in line)
```

Plan: wattmeter reads average power, not VA.


**Solution:**

1. `Reading: P = 230 × 20 × 0.8 = 3680 W`.

**Engineering check:** Limiting cases: at pf = 1 the meter would read V·I = 4600 W, and on a purely reactive load (pf = 0) it would read zero — the 0.8 factor sits correctly between ✓.

![Figure 12.3: Protective earthing and fuse/MCB trip curves](../06_BOOK_ASSETS/figures/fig26_earthing_and_trip_curves.png)


### 12.3.2 Induction energy meter

An aluminium disc spins under two energised coils. Speed is proportional to power. Revolutions count energy through a meter constant `K` (rev/kWh):

```
Energy (kWh) = revolutions / K
```

**Common trap:** wattmeter reads VIcosφ; VA alone (2300) is not the reading. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.4 — disc revolutions.**

**Problem:** Meter constant `K = 1200 rev/kWh`. Disc makes 60 revolutions. Find the energy consumed.

```
energy meter K=1200 rev/kWh, disc 60 rev
energy = rev/K kWh
```

Plan: revolutions divided by meter constant.


**Solution:**

1. `Energy: 60/1200 = 0.05 kWh`.

2. At a steady 2 kW load, time taken is `0.05/2 h = 90 s`.

**Engineering check:** Utilities read the same constant disc count on every domestic meter. ✓

### 12.3.3 Wheatstone bridge for resistance measurement

Four arms form two dividers across a supply; a detector bridges their midpoints. Balance (zero detector current) occurs when the divider ratios match:

```
R1/R2 = R3/Rx
so Rx = R2·R3/R1
```

At balance the supply voltage and detector resistance drop out of the result, which is why null bridges measure resistance precisely with an uncalibrated detector.

**Common trap:** meter constant is rev/kWh — revolutions divided gives kWh directly. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.5 — bridge balance.**

**Problem:** Bridge arms `R1 = 100 Ω`, `R2 = 200 Ω`, `R3 = 47 Ω`, unknown `Rx` in the fourth arm. Find `Rx` at balance.

```
Wheatstone diamond: R1=100, R2=200, R3=47, Rx unknown (fourth arm)
balance (detector zero): R1/R2 = R3/Rx (ratio arms)
```

Plan: at balance the bridge ratio gives Rx directly.


**Solution:**

1. Balance condition: `100/200 = 47/Rx`.

2. `Rx = 200 × 47/100 = 94 Ω`.

**Engineering check:** Ratios, not absolute voltages, set the null — a sagging supply moves both dividers together and leaves balance untouched. ✓

**Common trap:** bridge balance ratio: R1/R2 = R3/Rx with arms as drawn (label before algebra). (See also the Common Errors Clinic, Section 12.10.)

## 12.4 Domestic installations and protection

### 12.4.1 Wiring anatomy

A domestic supply brings phase and neutral to a distribution board. A main switch, energy meter, RCCB and branch MCBs/fuses follow. Ring or radial circuits feed socket outlets and lighting points. Conductor colours identify phase, neutral and earth. Circuit sizing follows load current with safety margin. Voltage drop limits conductor length for a given size.

Customary building practice allows about 3% drop on lighting circuits and about 5% on power circuits. The Chapter 1 feeder design (Problem P1.19) deliberately imposes a tighter 1% limit with margin to spare — do not quote its 1% as the customary allowance, nor the customary limits as its design spec.

### 12.4.2 Fuses and MCBs

A fuse melts when current exceeds rating for long enough. An MCB trips magnetically on short circuit and thermally on overload. Rating must exceed normal load current. Rating must stay below conductor damage current. That two-sided rule sizes every protective device.

**Worked Example 12.6 — fuse choice.**

**Problem:** A 2000 W heater on 230 V. Find the running current drawn.

```
2000 W heater on 230 V supply
running current I = P/V (resistive, pf≈1)
```

Plan: current from power; fuse/MCB sized above it.


**Solution:**

1. A 2000 W heater on 230 V draws `2000/230 = 8.70 A`.

2. Next standard rating above load: 10 A fuse.

**Engineering check:** Operating at 87 percent of rating leaves margin without oversizing wire protection. ✓

### 12.4.3 Earthing and touch voltage

Earthing connects exposed metalwork to the general mass of earth. Two fault loops must be drawn separately, because `RE` (the installation earth electrode) sits in different places in each:

```
TN-S loop: source → line conductor (Rline) → fault → PE conductor (RPE)
           → source neutral earth (RB at the transformer).
           The TT earth path (RE) is a parallel leakage path, outside
           the main fault loop.
           Ifault = Vph/(Rsource + Rline + RPE)
           (neutral-earthing resistance included in Rsource)
           Vtouch = Ifault × RPE,inside  (PE drop, fault to earth bar)
TT loop:   source → line conductor (Rline) → fault → installation
           electrode RE → earth → source electrode RB → source.
           Ifault = Vph/(Rsource + Rline + RB + (RE ∥ Rbody))
           Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody ≫ RE)
Ibody = Vtouch/Rbody   (both systems; in TT the body stands in parallel
                        with RE, in TN-S across the PE-inside drop)
```

In TN-S the return is a metallic PE conductor of low resistance: fault current is large, protection trips magnetically in well under a cycle, and touch voltage is only the PE-portion drop for that brief interval. In TT the return is the earth itself, electrode to electrode: `RE` dominates the loop, fault current collapses, and the full `Ifault × RE` drop stands on the metalwork until something trips. Low `RE` in TT protects twice — it raises fault current toward trippable values and lowers the touch-voltage share — but against a 32 A overcurrent device even `RE = 10 Ω` leaves 19.3 A flowing indefinitely (Example 12.6), which is why TT installations pair the electrode with a 30 mA RCD (Section 12.4.4) that senses imbalance directly.

**Worked contrast:** TN-S loop equivalent 2.0 Ω (source + line + PE): `Ifault = 230/2.0 = 115 A`, tripping a 16 A Type-B MCB magnetically in under 0.1 s. TT with `RE = 10 Ω` or `100 Ω`: `Ifault = 19.3 A` or `2.48 A` (Example 12.6, body current included), neither tripping a 32 A MCB, with `Vtouch` 191–225 V persisting — lethal until the RCD clears it in milliseconds. Same numeral `2.0 Ω`, different physical content in the two systems: in TN-S it is a metallic loop; in TT it is source + line + `RB` outside the electrode pair. Never carry the symbol across systems.

**Common trap:** fuse rating above running current with margin, below conductor damage — both bounds. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.7 — touch voltage versus earth resistance.**

**Problem:** Supply 230 V (phase to earth). Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`, all outside the `RE ∥ Rbody` pair; the TN-S contrast in step 4 instead takes 2.0 Ω as the metallic TN-S loop of Section 12.4.3 — same numeral, different content). Body resistance 1000 Ω (dry skin). Find fault current, touch voltage and body current for RE = 10 Ω and for RE = 100 Ω.

```
TT fault loop: source -> line -> fault -> RE∥Rbody -> source earth RB
touch voltage = Ifault × (RE∥Rbody) — body sees only its share
```

Plan: current divider at the earth pair sets touch voltage.


**Solution:**

1. Parallel pair: at RE = 10 Ω, `RE ∥ Rbody = 10×1000/1010 = 9.901 Ω`; at RE = 100 Ω, `100×1000/1100 = 90.9 Ω`.

2. RE = 10 Ω: `Ifault = 230/(2.0 + 9.901) = 19.3 A`; `Vtouch = 19.3 × 9.901 = 191 V`; `Ibody = 191/1000 = 191.35 mA`.

3. RE = 100 Ω: `Ifault = 230/(2.0 + 90.9) = 2.4755 A`; `Vtouch = 2.4755 × 90.9 = 225.0489 V`; `Ibody = 225.05 mA`.

4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but neither 2.48 A nor 19.3 A trips a 32 A overcurrent device, so 191–225 V touch voltage persists indefinitely without an RCD. Both TT fault currents trip a 30 mA RCD in tens of milliseconds, cutting exposure time to a survivable minimum. Contrast a TN-S system (2.0 Ω as the metallic loop equivalent — source + line + PE, Section 12.4.3): `Ifault = 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop for that brief interval; only the TT cases above (19.3 A and 2.48 A, neither tripping a 32 A MCB) depend on the RCD.

**Engineering check:** Body current follows touch voltage over body resistance (191 mA vs 225 mA here): survival depends on trip speed, and low RE guarantees a trippable fault current. ✓

### 12.4.4 Residual-current protection awareness

An RCCB compares phase and neutral currents. Imbalance above threshold trips the circuit in milliseconds. It protects people where fuses cannot (small leakage currents). It complements, never replaces, earthing and overcurrent protection. Wet skin drops `Rbody` sharply, so the same fault touch voltage drives an even higher `Ibody = Vtouch/Rbody` when wet, and rapid 30 mA RCD disconnection becomes essential. Chapter problems quantify both cases.

**Common trap:** touch voltage is the body-share of fault voltage (parallel pair), not the full loop drop. (See also the Common Errors Clinic, Section 12.10.)

## 12.5 Core deep dives



### 12.5.1 Earthing resistance awareness

Fault current must return through earth path to trip protection. High earth resistance limits fault current and prolongs danger. Combined earth plus neutral systems manage return paths deliberately. Electrode geometry, soil resistivity and moisture dominate resistance. Measurement by fall-of-potential belongs to installation practice. BEE scope: know why electrode maintenance matters.



### 12.5.2 Concept check

**Q1.** PMMC responds to? **Answer:** Average (DC) current.
**Q2.** Moving-iron responds to? **Answer:** RMS (AC or DC).
**Q3.** CT ratio example 800/5 means? **Answer:** 800 A primary gives 5 A secondary.
**Q4.** Illuminance unit? **Answer:** Lux (lm/m²).


### 12.5.3 Meter extension worked

**Worked Example 12.8 — Ayrton multi-range shunt (compact drill).**

**Problem:** `Rm = 50 Ω`, `Ig = 1 mA`. Two-range Ayrton shunt 10 A / 100 A: sections and worst dissipations.

```
Ayrton ring: Rm=50Ω, Ig=1mA, ranges 10A/100A via tapped shunt sections
each range: parallel combo across movement = Ig·Rm/(range−Ig)
```

Plan: ring sections from successive parallel combinations.


**Answer:** `r1 + r2 = 0.0050005 Ω`, `r1 = 0.00050005 Ω`, `r2 = 0.0045 Ω`. Worst: r1 `5.0004 W` on 100 A range (10 W class); r2 `0.45 W` on 10 A range.

**Engineering check:** Each range sends exactly 1 part in 10⁴ (10 A) / 10⁵ (100 A) to the movement.
### 12.5.4 Safe isolation sequence

Isolation, locking, proving dead, earthing applied, permit signed: the five-step sequence precedes hands-on work on presumed-live systems. Prove-dead testers are tested before and after use against a known live source (test-before-test principle). Insulated tools and rated gloves match voltage class; household gloves do not improvise onto 11 kV switchgear.

Residual-current devices are test-button checked on schedule, not assumed. Incident investigations repeatedly find skipped proving steps, not exotic physics failures. Appendix B §B.0 safety rules are this audit culture at bench scale. Carry the habit: every energisation in this book was preceded by a verification sentence. Imitate it professionally.



### 12.5.5 Insulation resistance testing

Megohmmeters test insulation resistance at elevated voltage (500 V class instruments), reading leakage through creepage and bulk paths. Insulation resistance falls with humidity, contamination and ageing; trending matters more than single readings. Cables under thermal ageing halve life per 8–10°C (Section 8.7.11 law, same chemistry). Earth-fault loops (Worked Example 12.7) fail safely only while insulation coordination holds. BEE scope: test purpose, trend habit, life law.



### 12.5.6 CT burden budget worked

**Common trap:** Ayrton ring: each range uses its tapped section pair — do not reuse the 10 A shunt for 100 A. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.9 — burden budget (compact drill).**

**Problem:** CT secondary rated 5 A, burden class 10 VA. Permissible secondary loop impedance.

```
CT 5 A secondary, 10 VA burden class
permissible loop Z = VA/I²
```

Plan: burden VA at rated secondary current caps loop impedance.


**Answer:** `Zloop = 10/5^2 = 0.40 Ω` covering meter + both lead runs + joints; long thin leads are the usual culprit.

**Engineering check:** Never open-circuit a CT in service (Section 12.5.1 clinic).
### 12.5.7 CT secondary readings

**Worked Example 12.10 — reading a 200:1 CT (compact drill).**

**Problem:** CT 1000/5 (ratio 200), 10 VA class. Secondary current at 600 A primary; permissible loop impedance.

```
CT 1000/5 (200:1): primary 600 A -> secondary current = 600/200
loop Z limit from 10 VA at 5 A
```

Plan: ratio scales current; VA/I² scales impedance.


**Answer:** `600/200 = 3 A`; loop budget `10/25 = 0.40 Ω` (absorbs only 3.6 VA at 3 A, but permissible impedance does not rise).

**Engineering check:** Protection cores serve 10–20× multiples; metering cores serve load currents.

**Common trap:** CT secondary current scales by turns ratio (600/200 = 3 A), burden check at 5 A rating. (See also the Common Errors Clinic, Section 12.10.)

## 12.6 Modern digital instrumentation

Analog movements (Section 12.1) survive in laboratories, but measurement practice is digital, and its error physics differs. An ADC samples a waveform at `fs`; sampling below twice the highest significant frequency aliases components into false low frequencies, so anti-alias filtering or adequate `fs` is a measurement-design decision, not a detail. A digital storage oscilloscope presents `1 MΩ ∥ ~15 pF` at its input: at 50 Hz that parallel pair draws about `230 µA` at 230 V (loading a high-impedance node measurably), and at 10 MHz the 15 pF alone is a `≈1.06 kΩ` shunt — probe compensation (a ×10 probe's 9 MΩ divider trimmed against its own capacitance) exists to keep that load from rewriting the circuit under test, and the compensated probe's effective input is `10 MΩ ∥ ~10–15 pF`.

Bench true-RMS digital multimeters compute RMS from samples, so peak (crest) factor (Chapter 4) and bandwidth, not form factor, set their accuracy on distorted waves — the average-responding meter's `1.1107` assumption is designed out. Two classical torque laws complete the picture: the electrodynamometer wattmeter develops instantaneous torque `i1·i2·dM/dθ` (Chapter 7 co-energy) whose cycle mean `(dM/dθ)·⟨i1·i2⟩` the movement's inertia averages, hence reads average power directly (Section 12.3.1); the induction energy meter is a different machine — its aluminium disc is driven by eddy-current Lorentz forces (`J×B`) between two phase-shifted fluxes and braked by speed-proportional eddy-current drag, the balance settling disc speed proportional to average power. Both are now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.

**ADC sampling and Nyquist aliasing.** An ADC samples at `fs`; components above `fs/2` fold back as false low frequencies (aliasing). Rule: `fs > 2·f_max` for the highest significant component. *Worked alias:* sampling a 900 Hz sine at `fs = 1000 Hz` produces a false **100 Hz** tone (`900 = 1000 − 100`: the sampler cannot tell 900 Hz from 100 Hz advancing backward). Anti-alias filtering before the ADC, or a decisively higher `fs`, is a measurement-design decision — no amount of post-processing un-folds an alias.

**Oscilloscope probe compensation (×10 probe).** The probe tip is `R1 = 9 MΩ` in parallel with trimmer `C1`, feeding the scope input `R2 = 1 MΩ ∥ C2`. The divider is flat at all frequencies iff the two time constants match:

```
        C1                 C2
  o---||---+----------||---+--- scope input
       R1=9MΩ        R2=1MΩ
  signal            at scope: Vsig · R2/(R1+R2) at DC (÷10)
```

DC division is set by resistances (`R2/(R1+R2) = 1/10`); high-frequency division is set by capacitances (`C2/(C1+C2)`). Flat response needs both ratios equal, i.e. **`R1·C1 = R2·C2`** (then `C1 = C2/9`: about 11 pF trim for 100 pF input). Under-compensated (`C1` too small): square-wave corners round off (high frequencies under-read). Over-compensated: corners spike/overshoot. This is why every lab scope has a compensation trimmer and a 1 kHz cal output.

**Differential/isolation safety.** A bench DSO's ground clip is bonded to mains earth. Clipping it to a live node shorts that node to earth — sparks, trips, destroyed probes. Measuring mains-referenced or floating circuits needs a differential probe (rated for the common-mode voltage) or an isolation transformer, chosen before connecting anything.

**Kelvin four-wire sensing.** Measuring milliohm shunts or motor winding `Ra`, force leads carry the test current and separate sense leads (high-impedance voltmeter, ~no current, no drop) read the voltage at the element itself:

```
 force+ o----[lead R]----+----[element R]----+----[lead R]----o force-
                         |   sense taps on element only   |
 sense+ o----------------+                    +--------------o sense-
 (voltmeter draws ~0 A → no error from lead resistance)
```

Two-wire measurement folds lead resistance into the result — fatal at milliohms, invisible at kilohms. Four-wire eliminates it by construction.


## 12.7 Illumination note `[University / BEEE Syllabus Annex]`

Illuminance is luminous flux per unit area, unit lux. A point source obeys an inverse-square falloff with distance. Workshop lighting design starts from required lux and room geometry. Lamp efficacy (lumens per watt) sets installed power. Full lighting design belongs to building-services courses. BEE scope needs units, the inverse-square idea and efficacy awareness.

## 12.8 Electrical power sources survey `[University / BEEE Syllabus Annex]`

The sources-of-power survey covers primary-energy sources. Most sources end at the same place: a turbine or engine turning an alternator (Chapter 11), with only the prime mover and fuel differing. Solar photovoltaic and fuel cells are the exceptions: they generate DC directly, with power electronics interfacing them to AC grids.

- **Hydroelectric:** falling water spins turbines. Civil structure dominates cost. Output follows reservoir and river flow.
- **Thermal-steam:** coal, gas or oil raises steam for a turbine. Fuel handling and emissions dominate design.
- **Diesel and gas engines:** fast-starting reciprocating or turbine sets for peaking and standby duty.
- **Nuclear:** fission heat raises steam. High energy density, heavy regulation and waste duties.
- **Wind:** kinetic energy of moving air. Output follows weather; forecasting joins dispatch.
- **Solar photovoltaic:** light converts directly to DC electricity with no moving parts. Inverters interface to AC grids.
- **Fuel cells:** electrochemical reaction makes DC electricity and heat. Hydrogen or reformate is the usual fuel.
- **Tidal and geothermal:** tidal range or earth heat drives turbines where geography allows.
- **Cogeneration (CHP):** electricity and useful heat are produced together, lifting total efficiency.
- **Distributed generation:** generation embedded in distribution networks, from rooftop PV to small wind.

BEE scope needs recognition of each source, its prime mover, and its variability character. Dispatch priority, grid codes and market design belong to power-system courses.

## 12.9 Annex deep dives `[University / BEEE Syllabus Annex]`

Annex deep dives: illumination design, estimating and tariffs (optional, Section 12.0 map).

### 12.9.1 Inverse-square illuminance worked

**Worked Example 12.11 — inverse-square illumination.**

**Problem:** Source intensity 400 cd. Distance 4 m, normal incidence. Find the illuminance at the bench.

```
point source 400 cd at 4 m, normal incidence on bench
E = I/d² (inverse square, lux)
```

Plan: illuminance falls with square of distance.


**Solution:**

1. `E = I/d^2 = 400/16 = 25 lux`.

2. At 8 m: `400/64 = 6.25 lux` (quarter).

3. Doubling distance quarters illuminance.

4. Lamp placement and luminaire distribution therefore dominate lighting design.

**Engineering check:** Off-normal incidence multiplies by cosine of incidence angle. ✓




### 12.9.2 Pioneer spotlight: Kelvin

William Thomson, Lord Kelvin, built cable signalling and precision galvanometers. Compass and mirror galvanometer sensitivity underpinned telegraphy worldwide. Modern digital meters are his measurement philosophy miniaturised. Section 12.1.1 deflection principles descend from his instruments.


### 12.9.3 Estimating format recap

Estimate = quantities × schedule rates + contingency (20 points × Rs. 450, plus 10 percent contingency: Rs. 9900). Sanction levels split estimates by value; measurement books record executed quantities for billing. Running-cost estimates (energy-cost arithmetic) complete the life-cycle picture. The three-line format (quantity build-up, rate application, contingency statement) keeps the estimate auditable.






### 12.9.4 Illumination design essentials

Utilisation factor: fraction of lamp lumens reaching the working plane. Depreciation (maintenance) factor derates for dirt and lamp ageing. Number of lamps: `N = (E × A)/(Φ_lamp × UF × MF)`.

**Common trap:** inverse square: E at 4 m from 400 cd is 25 lux (400/16). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.12 — installed lumens from target lux (compact drill).**

**Problem:** Target 200 lux on 20 m², UF 0.6, MF 0.8. Installed lumens.

```
target 200 lux × 20 m² with UF=0.6, MF=0.8
installed lumens = E·A/(UF·MF)
```

Plan: utilisation and maintenance factors inflate lamp lumens.


**Answer:** Plane lumens `4000`; installed `4000/(0.6×0.8) = 8330 lm` (eight 1100-lm lamps = 8800 lm with margin).

**Engineering check:** Lighting design is photometry plus ergonomics, not bulb shopping.
### 12.9.5 Illumination quantities recap

Luminous flux (lumens) measures total light output. Luminous intensity (candela) measures flux per steradian in a direction. Illuminance (lux) measures flux landing per square metre. The three quantities chain: source lumens → directional candela → surface lux. Section 12.9.1 inverse-square arithmetic is the last link. Luminance (cd/m²) measures perceived brightness of a surface and governs glare assessment.

Colour rendering and correlated colour temperature extend photometry into perception quality. Task lighting standards specify lux by activity: corridors tens of lux, offices hundreds, precision inspection near a thousand. Standard questions compute E = I/d² with cosine correction and luminaire counts with utilisation factors (Examples 12.11 and 12.12). Both methods are in this chapter; label which one the question invokes.



### 12.9.6 Tariffs and load factor

Energy charges bill kWh consumed; demand charges bill maximum kVA drawn in any settlement window. Two consumers with identical kWh pay differently when one's peak is spiky. Load factor (average ÷ maximum demand) grades schedule flatness. High load factor amortises infrastructure best. Power-factor clauses (Section 4.7.10; Chapter 5) penalise lagging var carriage. Time-of-day tariffs shift discretionary load off peaks via price signals. Smart meters record interval data enabling all four mechanisms simultaneously. BEE scope: definitions and the kWh/kW separation drill of Example 12.4. Industrial energy audits begin from billing analysis before touching hardware.


### 12.9.7 Oblique-incidence illuminance

**Common trap:** installed lumens divide by UF×MF (>1× target lumens). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.13 — cosine law at four metres (compact drill).**

**Problem:** Source 400 cd, bench point at 4 m, 45° off normal. Illuminance.

```
400 cd source, point 4 m away at 45° to normal
E = I·cos45°/d² (cosine law)
```

Plan: slant distance plus cosine projection.


**Answer:** Normal `400/16 = 25 lux`; oblique `25cos45° = 17.7 lux` (photometric files encode distance + cosine per direction).

**Engineering check:** Uniformity fails first at edges where cosine and distance compound.

**Common trap:** cosine law uses the angle at the surface normal (cos45° here). (See also the Common Errors Clinic, Section 12.10.)

## 12.10 Common errors clinic

- **Burden ignorance.** Meter impedance perturbs the measured circuit.
- **CT secondary open-circuit.** Dangerous voltage. Never open in service.
- **Fuse reuse.** Blown fuses are replaced, never bridged.
- **Earth as afterthought.** Fault clearance depends on it.
- **Lux linear distance assumption.** Inverse-square always.



## 12.11 Chapter summary

- PMMC: torque ∝ i, DC only, linear scale. Moving-iron: torque ∝ i², AC/DC rms.
- Shunt: `R_sh = I_m R_m/(I - I_m)`. Multiplier: `R_mult = V/I_m - R_m`.
- Wattmeter reads `VI cos φ`. Energy meter: `kWh = revolutions/K`.
- Protection rating sits between load current and conductor damage current.
- Touch voltage rises with earth resistance. Maintain earthing; add RCCB protection.

## 12.12 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P12.1** Find the sensitivity (Ω/V) of a PMMC movement rated 50 Ω, 1 mA full-scale. `[A]`
- **P12.2** A 50 Ω, 1 mA movement is to read up to 5 A. Find the shunt resistance. `[A]`
- **P12.3** A 300/5 A CT feeds a 5 A meter. Primary current is 281.25 A. Find the secondary current. `[A]`
- **P12.4** Why does a moving-iron meter read RMS current regardless of waveform polarity, while a PMMC meter does not? `[A]`
- **P12.5** Why is a PMMC scale essentially uniform (linear) while a moving-iron scale is cramped at the low end? `[A]`

**Section B — standard.**
- **P12.6** A wattmeter sees 230 V, 10 A, pf 0.866. Find its reading. `[B]`
### Tier B — Standard university mastery `[B]`

- **P12.7** Prospective fault current at a socket is 50 A. Touch voltage must not exceed 25 V. Using `Vt ≈ If·RE`, find the maximum permissible earth resistance RE. `[B]`
- **P12.8** Find load current for 1500 W at 230 V. State a suitable fuse reasoning. `[B]`
- **P12.9** Balanced three-phase load: `V_ph = 230 V`, `I_ph = 5 A`, pf 0.9. Find total power. `[B]`
- **P12.10** Meter constant 1000 rev/kWh. A 2 kW load runs 1.5 hours. Find disc revolutions. `[B]`
- **P12.11** Wheatstone bridge (Section 12.3.3) at balance with `R1 = 100 Ω`, `R2 = 470 Ω`, `R3 = 200 Ω`. Find `Rx`. `[B]`
- **P12.12** A 50 Ω, 1 mA PMMC movement is extended to a dual-range voltmeter covering 10 V and 50 V full-scale. Find the series multiplier resistance for each range and the voltmeter sensitivity in Ω/V. `[B]`
- **P12.13** Running cost: a 1 kW heater runs for 0.3 h. Find the energy used, in kWh. `[B]`

**Section C — extension.**
- **P12.14** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω (TT loop: source + line + `RB` outside the `RE ∥ Rbody` pair, Section 12.4.3). Find fault current, touch voltage and body current, and state which protective device must clear the fault. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P12.15** A lamp emits 2000 lumens isotropically. Find the illuminance at 2 m. `[C]`
- **P12.16** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω (TT loop: source + line + `RB` outside the `RE ∥ Rbody` pair, Section 12.4.3). Find Ifault, Vtouch and Ibody, and compare with the dry-skin case. `[C]`
- **P12.17** Two-wattmeter sum check: `V_L = 400 V`, `I_L = 5 A`, pf 0.8 balanced. Find total power. `[C]`
- **P12.18** Derive PMMC deflection torque `Td = N·B·A·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10⁻⁴ m², I = 1 mA. `[C]`
- **P12.19** Design: scale the 50 Ω, 1 mA movement to a 20 A ammeter. Find the shunt. `[C]`

- **P12.20** TT system: 230 V, external loop (source + line + RB) 3 Ω, body 1000 Ω. Find Ifault, Vtouch and Ibody for RE = 20 Ω and RE = 5 Ω; does a 32 A MCB clear either? `[C]`
- **P12.21** Voltmeter loading: 20 V across equal 100 kΩ divider resistors; 1 MΩ voltmeter across the lower resistor. Find the reading, the error, and the corrected value using source resistance 50 kΩ. `[C]`
Answers to all problems are in Appendix C.

### Digital Companion — QR Codes

![BEE12-TWOWATT](../06_BOOK_ASSETS/qrcodes/BEE12-TWOWATT.png) **Two-wattmeter sim** — `BEE12-TWOWATT` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE12-TWOWATT

![BEE12-QUIZ](../06_BOOK_ASSETS/qrcodes/BEE12-QUIZ.png) **Ch12 quiz** — `BEE12-QUIZ` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE12-QUIZ


# Appendix A — Combined BEEE Bridge: Semiconductors, Analog and Digital Electronics

`[Combined BEEE Bridge]` — for combined Basic Electrical and Electronics syllabi (the electronics units of a combined BEEE syllabus). Standalone-BEE readers may skip this appendix without losing coherence.

### Why This Bridge Matters

Passive circuits and machines explain how power flows, but they cannot decide, amplify cleanly, or switch without heat and wear. Semiconductor switches and operational amplifiers supply exactly those missing functions: controlled gain, logic, and near-ideal interfaces between the power and signal worlds. Pairing the two halves turns textbook networks into working controllers, converters, and instruments, which is why combined BEEE syllabi teach them together.

## A.0 Why a bridge appendix

Combined BEEE courses teach three electrical units first, then diode and transistor units. State BEEE syllabi follow the same pattern. This appendix teaches the electronics half to the same self-contained standard. Physics first, equations second, one worked number per idea.

## A.1 Semiconductor diode `[Combined BEEE Bridge]`

### A.1.1 Junction physics in one paragraph

P-type material carries holes as majority carriers. N-type carries electrons. Joining them forms a depletion layer with a built-in barrier. Forward bias (P positive) narrows the barrier and current flows readily. Reverse bias widens the barrier and blocks current (leakage aside). Silicon forward drop at working currents is about 0.7 V. Quantitatively the junction obeys the Shockley equation `I = IS(e^(V/VT) − 1)`, with `IS` the saturation current and thermal voltage `VT = kT/q ≈ 25 mV` at room temperature (`25.85 mV` at 300 K exactly; this book uses 25 mV throughout).

Differentiating at the bias point gives the small-signal diode resistance `rd = VT/I`, and the transistor transconductance used everywhere below follows the same law: since `IC = IS·e^(VBE/VT)`, `gm = dIC/dVBE = IC/VT`, so `1/gm = VT/IC`; the emitter resistance used below is `re' = VT/IE = α/gm` with `α = IC/IE` — derived from the exponential, not quoted (`re' = 1/gm` only under `IC ≈ IE`).

**Worked Example A.1 — diode current.**

**Problem:** 12 V source, 560 Ω resistor, silicon diode in series. Find the diode current.

```
12 V source -> 560Ω -> silicon diode -> return
Q-point: load line vs diode curve (VD≈0.7V conducting)
```

Plan: assume conducting (0.7 V), solve, verify current positive.


**Solution:**

1. `I = (12 - 0.7)/560 = 0.0202 A = 20.2 mA`.

2. Ideal-diode approximation (0 V drop) would give 21.4 mA.

**Engineering check:** The 0.7 V correction matters at low voltages. ✓

**Common trap:** 0.7 V is the conducting drop at mA bias — verify ID > 0 after solving. (See also the Common Errors Clinic, Section A.5.)

![Figure A.1: Diode current-voltage characteristic](../06_BOOK_ASSETS/figures/fig16_diode_iv.png)


**Worked Example A.2 — diode small-signal resistance does real work.** A diode is biased at `I_D = 1.00 mA` (DC). A small AC source `100 mV rms` drives it through `475 Ω`. Find the small-signal (incremental) resistance and the AC voltage appearing across the diode.

```
diode biased ID=1.00mA; AC 100mV via 475Ω
small-signal: rd=VT/ID=25Ω in AC divider (DC bias separate)
```

Plan: tangent resistance at the bias point prices the AC increment.

**Plan:** DC bias sets the operating point; the AC signal is small enough that the exponential only needs its tangent — superposition of DC bias point + linear AC model.

**Solution:**

1. `r_d = V_T/I_D = 25 mV/1.00 mA = 25.0 Ω`.
2. AC divider: `v_d = 100 mV × r_d/(475 + r_d) = 100 × 25/500 = 5.00 mV rms`.

**Engineering check:** reversing roles — the same 25 Ω with a 475 Ω load would pass almost all AC voltage to the load. The diode here is a *bias-set* attenuator: change `I_D` and `r_d` (hence attenuation) changes inversely. **Common trap:** using `r_d` for DC voltage drop (`V_D ≈ 0.7 V` is the DC exponential, not `I_D·r_d = 25 mV`). Small-signal resistance prices increments only.

### A.1.2 LED and seven-segment display

Light-emitting diodes emit when forward current recombines carriers. Red LEDs drop about 2 V. Series resistance sets current. Seven-segment displays arrange eight LEDs as digit segments. Common-cathode and common-anode pinouts differ. Current-limiting resistors are mandatory per segment group.

**Worked Example A.3 — LED resistor.**

**Problem:** 5 V supply, LED drop 2.0 V, target current 20 mA. Find the series resistor value and check its dissipation rating.

```
5V --- R --- LED (2.0V drop) --- return
R drops (5 − 2.0) V at 20 mA; check P = I²R rating with margin
```

Plan: resistor absorbs the leftover voltage at target current.


**Solution:**

1. `R = (5 - 2.0)/0.02 = 150 Ω`.

**Engineering check:** Resistor dissipation: `I^2R = 0.020^2 × 150 = 0.06 W`. A quarter-watt part is ample. ✓

![Figure A.2: Bridge rectifier and full-wave output](../06_BOOK_ASSETS/figures/fig27_bridge_rectifier.png)


### A.1.3 Rectifiers

Half-wave rectification keeps one polarity half-cycle. Average output over a cycle is `V_m/π`. Full-wave keeps both half-cycles. Average is `2V_m/π`.

**Common trap:** resistor dissipation needs margin (≥2×) at target current. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.4 — rectifier averages.**

**Problem:** Secondary peak 100 V. Find the half-wave and full-wave DC average voltages.

```
secondary peak 100 V: half-wave avg = Vm/π; full-wave = 2Vm/π
(ideal diodes, no load filtering)
```

Plan: averages from the rectified sine areas.


**Solution:**

1. Half-wave: `V_dc = 100/π = 31.831 V`.

2. Full-wave: `V_dc = 200/π = 63.662 V`.

**Engineering check:** Diode drops (2 × 0.7 V full-wave) reduce real values slightly. ✓

**Common trap:** half-wave average Vm/π vs full-wave 2Vm/π — count the humps. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.5 — diode load line (graphical solution).**

**Problem:** A silicon diode in series with 1 kΩ across a 5 V source. Find the operating (Q) point graphically from the load line and the diode curve point VD = 0.70 V.

```
5 V -> 1kΩ -> diode: load line ID=(5−VD)/1k vs exponential curve
Q-point at VD=0.70V operating region
```

Plan: intersect load line with diode characteristic graphically.


**Solution:**

1. KVL constraint (the load line): `VD + I·1000 = 5`, i.e. `I = (5 − VD)/1000`.

2. Load-line intercepts: `VD = 0` gives `I = 5 mA` (y-intercept); `I = 0` gives `VD = 5 V` (x-intercept). Every operating point must lie on this line.

3. Intersect with the diode characteristic at the silicon knee `VD = 0.70 V`: `I = (5 − 0.70)/1000 = 4.3 mA`. Q-point: `(0.70 V, 4.3 mA)`.

**Engineering check:** KVL audit: `0.70 + 4.3 mA × 1 kΩ = 0.70 + 4.30 = 5.00 V`. ✓

### A.1.4 Diode clipper and clamper awareness

A biased clipper passes the input unchanged while its diode is reverse-biased and clamps the output near the reference level once the diode conducts. With reference rails at `+5 V` and `−5 V` (two diodes, one per polarity), the output follows the input for `−5 V ≤ vin ≤ +5 V` and is clipped at the rails outside that interval (ideal-diode picture; real diodes soften each knee by one diode drop).

A clamper instead shifts the whole waveform so a peak aligns with a reference, adding a DC level rather than cutting peaks. Bench check: agree the transfer corners with the rails before blaming wiring.

### A.1.5 Zener shunt regulator

A zener diode in reverse breakdown holds its terminals near `Vz` while the series resistor drops the excess input voltage. The series current splits between the zener and the load: `Is = (Vs − Vz)/Rs`, `Iz = Is − IL`.

Regulation holds while `Iz ≥ Iz,min`; the heaviest permissible load is `RL,min = Vz/IL,max` with `IL,max = Is − Iz,min`. Design audits are the two power checks: `Rs` dissipates `(Vs − Vz)·Is` continuously, and the zener dissipates `Vz·Iz` worst-case at light load. Line regulation (output against `Vs`) is idealised by the breakdown plateau; load regulation is the `Iz` headroom above.

**Common trap:** load-line intersection, not V=IR through the diode curve origin. (See also the Common Errors Clinic, Section A.5.)

## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`

### A.2.1 Structure and biasing

An NPN transistor stacks N-P-N regions. Emitter injects carriers. Base controls flow. Collector collects. Forward-active bias: emitter-base forward, collector-base reverse. Small base current `I_B` controls large collector current `I_C`. Current gain is `β = I_C/I_B` (typically 50 to 300). Total emitter current: `I_E = I_C + I_B`.

**Worked Example A.6 — current gain.**

**Problem:** `β = 100`, `I_B = 20 µA`. Find the collector current IC (and emitter current IE).

```
BJT bias: β=100, IB=20µA
IC = β·IB; IE = IC + IB = (β+1)·IB
```

Plan: gain definitions directly; IE exceeds IC by IB.


**Solution:**

1. `I_C = 100 × 20 µA = 2 mA`.

2. `I_E = 2.02 mA`.

**Engineering check:** Emitter current must exceed collector current by exactly the base current: 2.02 mA = 2 mA + 20 µA, and β = 100 is recovered as 2 mA/20 µA ✓.

![Figure A.4: BJT common-emitter circuit](../06_BOOK_ASSETS/figures/fig17_bjt_ce_circuit.png)


### A.2.2 Transistor as amplifier and as switch

As amplifier (CE configuration), small base variations modulate collector current. Voltage gain is approximately `-g_m R_C` with `g_m = I_C/V_T`, `V_T ≈ 25 mV`.

**The two small-signal models (drawn, so the formulas stop being memorised).** Both linearise the same junction at the bias point; they differ only in which current is the independent variable.

```
HYBRID-pi model (input: v_be)                T-model (input: i_e)
      i_b                                     i_e
  B o---+---+--+ C                            B o---+---v_be---+---+
        |   |  |                              |   re' = VT/IE  |
       r_pi gm*v_be  ro                       +---+---+        |
        |   v          (dependent current    ie flows through re'
  E o---+---+--+ E     gm*v_be, C to E;       E o---+---+--------+
        r_pi = beta/gm                       alpha*ie source C->E
        ro = VA/IC (Early, often neglected)
```

- **Hybrid-π:** base current develops `v_be` across `r_π = β/g_m`; collector responds with dependent source `g_m·v_be`. Voltage gain (emitter bypassed): `A_v = −g_m·R_C` — read straight off the diagram (v_be × gₘ = i_c, × R_C). Output resistance `r_o = V_A/I_C` models Early effect; neglect unless `R_C` rivals it.
- **T-model:** emitter current flows through `r_e' = V_T/I_E`; collector current is `α·i_e`. Same gain: `A_v = −α·R_C/r_e'` (and `g_m = α/r_e'` — no extra α anywhere). Input resistance at the base: `R_in(base) = (β+1)·(r_e' + R_E)` with extrinsic `R_E` unbypassed — the emitter resistance reflected to the base by the current ratio `(β+1)`. Worked Example A.13 prices exactly this reflection.

As switch, the transistor drives between cutoff (off) and saturation (on). That switching view is exactly how digital inputs are driven.

**Common trap:** IE = IC + IB = (β+1)IB — the +1 is the whole emitter-current point. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.7 — CE voltage gain.**

**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`, emitter fully bypassed. Find the transconductance gm and the voltage gain.

```
CE stage: gm=IC/VT at IC=1mA, RC=2.2kΩ, emitter bypassed
Av = −gm·RC (hybrid-pi readout)
```

Plan: transconductance times collector load, sign = inversion.


**Solution:**

1. `g_m = 0.001/0.025 = 0.04 S = 40 mS`.

2. Collector resistor `R_C = 2200 Ω`.

```
Gain: A_v = -g_m·R_C = -40×10^-3 × 2200 = -88 (equivalently -α·R_C/r_e'
with r_e' = 25 mV/I_E: g_m already carries I_C, so no α factor
multiplies g_m again — Worked Example A.11 and Worked Example A.14 price
the α correction on the r_e' form)
```

3. Minus sign means output is inverted relative to input.

**Engineering check:** At `I_C = 2 mA`, `g_m` doubles to 80 mS and gain with 1 kΩ load becomes -80. ✓

**Common trap:** Av = −gmRC (gm already carries IC; no extra α factor). (See also the Common Errors Clinic, Section A.5.)

![Figure A.3: Op-amp inverting and non-inverting configurations](../06_BOOK_ASSETS/figures/fig18_opamp_inverting.png)


## A.3 Operational amplifiers `[Combined BEEE Bridge]`

An op-amp is a high-gain differential amplifier block. With negative feedback, gain is set by external resistors. Inverting amplifier gain:

```
A_v = -R_f / R_in
```

Non-inverting gain is `1 + R_f/R_1`. Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at the inverting input). The equality is derived, not postulated: the op-amp output obeys `vo = AOL·(v+ − v−)` with `AOL` finite but huge (10⁵–10⁶).

Under negative feedback the loop drives `(v+ − v−) = vo/AOL` toward zero — e.g. `vo = 10 V` with `AOL = 10^5` leaves only 0.1 mV across the inputs, which is virtual earth to every bench accuracy that matters. Positive feedback reverses the argument and saturates instead; that contrast is the whole stability story in one line.

**Worked Example A.8 — inverting gain.**

**Problem:** `R_f = 100 kΩ`, `R_in = 10 kΩ`. Find the voltage gain.

```
op-amp inverting stage: Rin=10kΩ to virtual earth, Rf=100kΩ feedback
Av = −Rf/Rin (virtual-earth derivation, Ch. A.3)
```

Plan: input current through Rin flows entirely in Rf.


**Solution:**

1. Gain: `-100/10 = -10`.

2. Input 0.5 V gives output `-5 V`.

3. Saturation at supply rails limits real output.

**Engineering check:** Check supplies before trusting gain arithmetic. ✓

### A.3.1 Integrator and differentiator

The ideal op-amp integrator (input resistor `R`, feedback capacitor `C`) has gain `−1/(jωRC)`: its magnitude rolls off at −20 dB/decade at every frequency, crossing unity gain at `fc = 1/(2πRC)`. The practical lossy integrator shunts `C` with a feedback resistor `Rf`, giving a finite low-frequency plateau gain `−Rf/R` below the pole `fp = 1/(2πRfC)`; it integrates only above `fp`, which is where drift and saturation are tamed.

The ideal differentiator swaps `R` and `C` (gain `−jωRC`, output `vo = −RC·dvin/dt`); a small series input resistor caps its high-frequency gain at `−Rf/Rin` in practice, because otherwise gain-bandwidth, noise gain and stray input capacitance dominate long before the ideal +20 dB/decade rise survives. As frequency grows without bound the ideal integrator gain tends to zero like `1/f`; real circuits stop falling when GBW and feedthrough take over.

**Common trap:** inverting gain sign comes from virtual-earth current direction, not from the formula alone. (See also the Common Errors Clinic, Section A.5.)

## A.4 Digital electronics foundations `[Combined BEEE Bridge]`

### A.4.1 Binary numbers and codes

Digital signals take two values: 0 and 1. Binary weights are powers of two: 8, 4, 2, 1 for four bits. `1011_2 = 8 + 0 + 2 + 1 = 11_10`.

### A.4.2 Logic gates

AND outputs 1 only when all inputs are 1. OR outputs 1 when any input is 1. NOT inverts its input. NAND, NOR and XOR combine these primitives. Truth tables define each gate completely. CMOS gates draw near-zero static power. Logic families interface rules (voltages, fan-out) belong to electronics courses. BEE bridge scope stops at truth tables, number systems and gate identities.

### A.4.3 MOSFET switch and CMOS inverter `[Combined BEEE Bridge]`

The enhancement MOSFET is a voltage-controlled switch: gate insulated from the channel, so steady gate current is (ideally) zero and drain current is set by gate voltage above threshold. As a switch it drops millivolts when on and blocks the supply when off, dissipating appreciable power only during transitions. Pair a P-channel device (source to +VDD) with an N-channel device (source to ground), gates tied as one input, drains tied as output: the CMOS inverter. Input high turns the N-device on and the P-device off, pulling output low; input low reverses both.

Between transitions one device is always off, so static power is leakage-scale — the reason CMOS dominates digital integration. Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction). Quantitative device equations (the bridge's one MOSFET model): with `k = μCox(W/L)` and threshold `Vth`, triode: `ID = k[(VGS − Vth)VDS − VDS^2/2]` (`VDS < VGS − Vth`); saturation: `ID = (k/2)(VGS − Vth)^2(1 + λVDS)` (`VDS ≥ VGS − Vth`, `λ` the channel-length modulation). On-resistance in deep triode is `≈ 1/[k(VGS − Vth)]` — the "millivolts when on" of the switch picture, with its controlling variables named.

**Worked Example A.9 — enhancement MOSFET as switch and as amplifier.** `V_th = 2.00 V`, `k = 2.00 mA/V^2` (λ ≈ 0), `V_DD = 10.0 V`, `R_D = 2.00 kΩ`. (a) Switch ON: `V_GS = 10.0 V` — find `r_DS(on)` and `V_DS`. (b) Amplifier bias: `V_GS = 3.00 V` — verify the region, then find `I_D`, `V_DS`, `g_m` and gain.

```
MOSFET: Vth=2V, k=2mA/V², VDD=10V, RD=2kΩ
(a) VGS=10V switch: rDS(on)=1/[k(VGS−Vth)] triode
(b) VGS=3V: saturation ID=(k/2)(VGS−Vth)², gm, Av=−gmRD
```

Plan: (a) on-resistance; (b) assume saturation then verify inequality.

**Plan:** (a) deep triode → on-resistance formula. (b) assume saturation, compute, then *verify* the saturation inequality.

**Solution:**

(a) `r_DS(on) ≈ 1/[k(V_GS − V_th)] = 1/[2.00 mA/V^2 × 8.00 V] = 62.5 Ω`. Current `I_D ≈ V_DD/(R_D + r_DS(on)) = 10.0/2062 = 4.85 mA`; `V_DS = I_D × 62.5 = 0.303 V` — millivolts-scale drop, as a switch should (check triode: `0.303 < V_GS − V_th = 8` ✓).

(b) Saturation guess: `I_D = (k/2)(V_GS − V_th)^2 = 1.00 mA/V^2 × (1.00 V)^2 = 1.00 mA`. Then `V_DS = 10.0 − 1.00 mA × 2.00 kΩ = 8.00 V ≥ V_GS − V_th = 1.00 V` ✓ saturation confirmed. `g_m = k(V_GS − V_th)(1 + λV_DS) ≈ 2.00 mA/V`; gain `A_v = −g_m·R_D = −4.00`.

**Engineering check:** (a) dissipation while ON: `V_DS·I_D ≈ 1.47 mW` vs (b) bias dissipation `V_DS·I_D = 8.00 mW` — switches burn least when fully on or fully off. **Common trap:** computing (b) gain without verifying saturation first; if `V_DS` came out below `V_GS − V_th`, the formula `A_v = −g_m R_D` would be fiction (triode gain is far lower).



### A.4.4 Divider bias worked

**Worked Example A.10 — divider bias point (compact drill).**

**Problem:** 12 V, divider 47k/10k, `RE = 1 kΩ`, β = 100, VBE = 0.7 V. Loaded VB, IB, IC.

```
12V --- 47k ---+--- base B
               | 10k      (Thevenin: VB,th, Rth at base)
  gnd ---------+   E via RE=1k to gnd; C via RC
```

Plan: Thevenin the divider, then base loop with VBE drop.


**Answer:** `VB,th = 2.1053 V` behind `Rth = 8.2456 kΩ`; `IB = 12.9 µA`, `IC = 1.2863 mA`, `IE = 1.2992 mA`; `VB = 1.9992 V` (5% droop). Standing divider current 210.5 µA ≈ 16×IB — stiff.

**Engineering check:** Divider stiffness is the design lesson.
### A.4.5 Gain-bandwidth intuition

Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers, but an inverting stage's bandwidth scales with its noise gain `1 + |Av|`, not with `|Av|` itself: gain −10 has noise gain 11 and gain −50 has noise gain 51, so the −10 stage carries `51/11 ≈ 4.64` times the bandwidth — close to five, and the difference is exactly why noise gain, not signal gain, is the design variable.

Emitter degeneration trades gain for the same conservation (Example A.17 arithmetic). Bridge scope: state the trade in one sentence. Device courses derive it from pole locations.












### A.4.6 Differential amplifier idea

Two-input differential stage outputs proportional to `V+ − V−` with common-mode rejection of shared interference. Instrumentation amplifiers chain three op-amps for high input impedance plus single-resistor gain setting. Sensor bridges (Section A.4.19 chains) terminate here: microvolt differentials become volt-level logic-ready signals. Common-mode rejection ratio (CMRR) grades interference immunity in decibels on datasheets. Bridge scope: configuration recognition and the subtraction formula.


### A.4.7 Rail headroom bookkeeping

Every op-amp example output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices). Summer Worked Example A.16: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable. The PA.7 case demanding −12.0 V violates headroom on ±12 V rails. Rail-to-rail output stages shrink headroom to millivolts at doubled cost class. Datasheet literacy decides.


### A.4.8 Transistor ratings landscape

Collector stands off supply plus inductive kick transients; VCEO/VCE ratings in datasheets bound safe operation. Base-emitter junctions tolerate only volts; reverse protection diodes guard careless drive circuits. Thermal resistance (junction-to-case-to-ambient chain) converts dissipation into temperature rise exactly like Chapter 1 conduction arithmetic. Safe-operating-area curves bound simultaneous voltage-current excursions, especially in linear service. Bridge scope: vocabulary and the thermal-chain analogy.


### A.4.9 Comparator versus amplifier

Open-loop op-amp saturates rail-to-rail by input sign: a comparator, not an amplifier. Schmitt triggers add hysteresis so noise cannot chatter the output near threshold crossings. ADC inputs (digitisation beyond bridge scope) depend on such disciplined thresholds. Negative feedback (all Section A.3 configurations) is what converts the same silicon into linear service.


### A.4.10 Temperature sensitivity and diode drift

Diode and BJT voltages drift with temperature. Silicon pn forward voltage falls roughly 2 mV per °C rise. Leakage current doubles roughly every 10 °C. Compensation diodes and emitter degeneration fight that drift. Bridge scope flags the effect; device courses quantify it.

A 25°C rise shifts a silicon diode drop by roughly −50 mV. Bias networks with emitter degeneration absorb analogous BJT VBE drift by holding IE steadier than VBE. Diode-connected transistor temperature sensors exploit the drift law deliberately (PTAT cores in IC sensors). Bridge scope: sign, magnitude order, one compensation idea.



### A.4.11 How to use this appendix

Students from combined BEEE syllabi will recognise Sections A.2-A.4 immediately. Pure-BEE students should read for orientation only. Assessment scope still follows their own university tag. Nothing in this appendix replaces dedicated electronics courses.


### A.4.12 Concept check

**Q1.** Diode forward drop (Si)? **Answer:** About 0.7 V.
**Q2.** Ideal op-amp input current? **Answer:** Zero.
**Q3.** NOT gate output for input 1? **Answer:** 0.
**Q4.** Emitter resistor purpose? **Answer:** Bias stability (degeneration).

### A.4.13 CE amplifier gain worked `[Combined BEEE Bridge]`

**Common trap:** loaded divider: Thevenin resistance (47k∥10k) feeds the base loop. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.11 — small-signal gain.**

**Problem:** Emitter current IE = 0.5 mA. Thermal voltage 25 mV, β = 120. Find re', the voltage gain with RC = 4.7 kΩ (emitter fully bypassed), and Rin(base).

```
bypassed CE: IE=0.5mA, VT=25mV, β=120, RC=4.7kΩ
re'=VT/IE; Av=−RC/re' (α≈1); Rin(base)=(β+1)·re'
```

Plan: T-model readout — emitter resistance sets gain and Rin.


**Solution:**

1. Emitter resistance: `re' = 25/IE = 25/0.5 = 50 Ω` (with IE in mA).

2. Collector resistor RC = 4.7 kΩ, emitter fully bypassed (RE_ac = 0).

```
Voltage gain: Av = −α·RC/re' = −(120/121) × 4700/50 = −93.22 ≈ −94 (the
bare −RC/re′ form drops α; keep it only when β ≫ 1 is stated)
```

3. Negative sign: collector swings opposite the base.

4. Input resistance at base (bypassed): `Rin(base) = (β+1)·re' = 121 × 50 = 6050 Ω` (6.05 kΩ) — emitter resistance `re'` reflects to the base multiplied by `(β+1)`, not `β`, because base current is `IE/(β+1)`.

5. Bias stability (Section A.4.4) guarantees IE stays near design despite β spread.

6. Emitter bypass capacitors remove RE from AC gain while keeping DC stability.

7. That split (DC bias vs AC gain paths) is the core design trick.

**Engineering check:** Saturation clipping caps undistorted swing at the quiescent point. ✓

### A.4.14 Logic families: CMOS and TTL

CMOS: complementary MOSFETs, near-zero static current, rail-to-rail swings. TTL legacy: bipolar loads with defined thresholds; largely historical now. LVCMOS and 1.8 V/3.3 V rails dominate embedded interfacing. Noise margins shrink as supplies fall. Input thresholds sit near half-supply (CMOS) with wide forbidden zones. Never tie inputs floating: leakage plus noise equals random states. Pull-ups/pull-downs define idle states deterministically. Level shifting connects unlike families safely. Microcontroller pins announce thresholds in datasheets; read them before wiring. Bridge scope: state conventions and safe practices; device courses quantify timing.


### A.4.15 LEDs, photodiodes and optoisolators

LED forward voltage depends on semiconductor bandgap (colour). Red ≈ 1.8 V, green ≈ 2.2 V, blue/white ≈ 3.2 V class. Series resistor sets current: `R = (Vsupply − Vf)/If`. Example: 9 V supply, red LED at 10 mA: `R = (9 − 1.8)/0.010 = 720 Ω`. Photodiodes reverse-operate as light-controlled current sources. Solar cells are photodiodes harvesting power (Section 12.7 survey). Optical isolators pair LED with photodiode for galvanic signal crossing. Indicator and sensing roles dominate bridge awareness. Brightness follows current, not voltage. Never drive LEDs from stiff voltage sources directly.


### A.4.16 Combinational logic essentials

Enumerate all input combinations row by row. AND: output 1 only when all inputs 1. OR: output 1 when any input 1. XOR: output 1 when inputs differ. NAND and NOR are universal: either alone builds all others. De Morgan: `NOT(A AND B) = (NOT A) OR (NOT B)`. Minimisation (Karnaugh maps) is beyond bridge scope but named for recognition. Combinational outputs depend only on present inputs; sequential circuits remember. Flip-flops (memory elements) belong to the sequential family. Bridge scope ends at confident truth-table reading.

### A.4.17 Capacitor-input filter ripple `[Combined BEEE Bridge]`

**Common trap:** Rin(base) = (β+1)(re′ + RE) — RE reflected, not added raw. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.12 — ripple sizing (compact drill).**

**Problem:** Full-wave, load 100 mA, reservoir 470 µF (ripple at 100 Hz). Peak-to-peak ripple.

```
full-wave rectifier + reservoir: Iload=100mA, C=470µF, ripple 100Hz
ΔV ≈ I/(2fC) discharge between peaks
```

Plan: charge lost per half-cycle divided by capacitance.


**Answer:** `Vr(pp) = I/(2fC) = 2.1277 V`; DC ≈ peak − Vr/2. Halve ripple by doubling C or halving I; capacitor ripple-current rating often binds first.

**Engineering check:** Capacitor size is set by load current and allowable ripple, in that order.
### A.4.18 Transistor as a switch

The same BJT serves two masters. As amplifier it idles mid-load-line for linear swing. As switch it slams between cutoff and saturation for minimal dissipation. Saturation voltage `VCE(sat)` near 0.2–0.3 V times collector current gives on-state loss. Storage time delays turn-off from saturation; Baker clamps and Schottky transistors shorten it.

Base drive `IB = IC/forced-beta` (10 in switching design) guarantees saturation across device spread. MOSFET switches displaced BJTs in most power roles for gate-drive simplicity. Bridge scope: state the two operating philosophies and the forced-beta rule. Relays, displays and motor interfaces all switch transistors this way daily.


### A.4.19 Sensor signal chains

Resistive sensor → divider (Section A.4.4 divider arithmetic) → buffer (gain +1 follower) → scaling amplifier (Example A.6 gains) → ADC or meter. Each stage's input impedance protects the previous stage's calibration. Loading errors (Appendix B on meter loading) apply identically. Offset errors accumulate: zero the chain with a known input before recording signals. Shielding and twisted pairs guard microvolt nodes against mains pickup. Bridge students will design these chains; pure-BEE students recognise the architecture in instruments (Chapter 12).

### A.4.20 Bias stiffness check

**Common trap:** ripple ΔV ≈ I/(2fC) for full-wave (100 Hz discharge rate on 50 Hz mains). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.13 — bias stiffness check (compact drill).**

**Problem:** Divider bias of Example A.10 (`VB,th = 2.1053 V`, `Rth = 8.2456 kΩ`, `RE = 1 kΩ`), β = 50/100/200. IB, IC, VB each; judge stiffness.

```
β=100, re'=25Ω, RC=2.2kΩ, divider 47k/10k, source 10kΩ, RE=470Ω
bypassed vs not: Rin(base)=(β+1)(re'+RE) collapses when RE bypassed
```

Plan: emitter resistance reflected ×(β+1); compare stage input fractions.


**Answer:** IC = 1.186 / 1.2863 / 1.3432 mA (−7.8% / +4.4% across 4:1 β spread) while IB moves 23.72 / 12.86 / 6.72 µA (3.5-fold); VB = 1.9097 / 1.9992 / 2.0499 V.

**Engineering check:** Stiff divider absorbs β variation into the base loop — the design intent.
### A.4.21 Amplifier input resistance `[Combined BEEE Bridge]`

**Common trap:** bypassing RE collapses Rin(base) by RE/(re′) — compare both cases. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.14 — base input resistance, bypassed versus not (compact drill).**

**Problem:** β = 100, `re' = 25 Ω`, RC = 2.2 kΩ, divider 47k/10k, source 10 kΩ, RE = 470 Ω. Rin(base) and gain bypassed vs unbypassed; stage Rin and delivered fractions.

```
base <- Rin(base) = (β+1)(re' + RE)   re'=25Ω, RE=470Ω or bypassed (0Ω)
stage input = divider (47k∥10k) ∥ Rin(base); source 10k sees the
fraction
```

Plan: emitter resistance reflected ×(β+1); compare stage input fractions.


**Answer:** Bypassed: `Rin(base) = (β+1)re' = 2525 Ω`, `Av = −87.13`. Unbypassed: `49995 Ω`, `Av = −4.40`. Stage (divider ∥ base): `1.9331 kΩ` / `7.0782 kΩ`; delivered from 10 kΩ source: 16.20% / 41.45%.

**Engineering check:** Rin(base) and Av share the `(re' + RE)` term — spot it and algebra halves.
### A.4.22 Full-wave ripple factor `[Combined BEEE Bridge]`

**Common trap:** diode drops subtract from peak before averaging (two diodes in bridge). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.15 — ripple quality numbers (compact drill).**

**Problem:** Bridge (no filter) on 110 V rms, 1.4 V total diode drop. Vdc and ripple factor (conduction-angle integral).

```
bridge rectifier, no filter: 110V rms − 1.4V diode drop
Vdc=(2Vm/π)−drop correction; ripple factor from conduction-angle
integral
```

Plan: average of rectified sine with drop-corrected peak.


**Answer:** `θ0 = sin^-1(1.4/155.5635) = 0.00900 rad`; `Vdc = 97.6 V`, `Vrms = 109 V`, ripple factor `0.4903` (half-wave 1.2114; ideal-diode 0.4834 — fixed drops coarsen the ratio at lower voltage).

**Engineering check:** State the ripple-factor definition with every quoted figure.
### A.4.23 Summer and buffer worked

**Common trap:** summing amp: currents through Rin/Rf sum at virtual earth (sign negative). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.16 — two inputs, one output (compact drill).**

**Problem:** Summer: `RF = 10 kΩ`; V1 = 1 V via 10 kΩ, V2 = 2 V via 20 kΩ. Output voltage.

```
summing amp: RF=10kΩ; V1=1V via 10kΩ, V2=2V via 20kΩ to virtual earth
Vout = −RF(V1/R1 + V2/R2)
```

Plan: currents sum at the virtual-earth node into Rf.

**Answer:** `Vout = −(10/10)(1) − (10/20)(2) = −2 V` by superposition at the virtual earth; rails ±12 V class clip at ~6× these inputs.

**Engineering check:** Scaling summers weight channels by resistor ratios.

**Common trap:** virtual-earth summing holds only while the op-amp output stays within the rails. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.17 — buffer delivering load current (compact drill).**

**Problem:** Follower (`Vin = 3.30 V`) loaded with `RL = 1 kΩ`. Load current and op-amp output current.

```
voltage follower (gain +1) driving RL=1kΩ from Vin=3.30V
op-amp output current = load current (feedback holds Vout=Vin)
```

Plan: follower supplies the load current itself — buffer action.


**Answer:** `Iload = 3.30 mA` from the op-amp output (input side still supplies only leakage-class currents); output dissipation ≈0.0287 W on ±12 V rails.

**Engineering check:** The buffer's purpose, quantified: current from the output stage, not the sensor.

**Common trap:** follower output current is supplied by the op-amp, not the source. (See also the Common Errors Clinic, Section A.5.)

## A.5 Common errors clinic

- **Op-amp open-loop thinking.** Negative feedback is the operating mode.
- **Logic level mixing.** TTL, CMOS and 5 V assumptions differ. Check datasheets.
- **BJT region confusion.** Saturation vs active regions flip gain assumptions.
- **Diode idealisation beyond scope.** 0.7 V is an approximation, not a law.


## A.6 Chapter summary

- Diode drop ≈0.7 V (Si), ≈2 V (LED). Rectifier averages: half-wave `V_m/π`, full-wave `2V_m/π`.
- BJT: `I_C = β I_B`. CE gain ≈ `-g_m R_C`.
- Op-amp inverting gain: `-R_f/R_in`.
- Binary weights 8-4-2-1. Gates: AND, OR, NOT and combinations.

## A.7 Problems

**Section A — conceptual.**

### Tier A — Foundation and physical intuition `[A]`

- **PA.1** Find the unity-gain (corner) frequency of an op-amp integrator with `R = 10 kΩ`, `C = 0.1 µF`. `[A]`
- **PA.2** State the cut-in (knee) voltage of a silicon diode and an ideal diode, and the approximate forward resistance above the knee. `[A]`
- **PA.3** Limiting case: as frequency → ∞, what does an ideal op-amp integrator gain tend to, and what practical effect then dominates real integrators? `[A]`
**Section B — standard.**

- **PA.4** Supply 9 V, LED drop 2 V, target LED current 20 mA. Find series resistance. `[B]`
- **PA.5** Full-wave rectifier, secondary peak 170 V. Find ideal DC average. `[B]`
- **PA.6** `β = 50`, `I_B = 40 µA`. Find `I_C`. `[B]`
### Tier B — Standard university mastery `[B]`

- **PA.7** Inverting op-amp on ±12 V rails: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. (a) Find the ideal output. (b) Can a standard non-rail-to-rail op-amp on ±12 V rails actually deliver it? State the required headroom and the approximately saturated output. `[B]`
- **PA.8** Inverting op-amp: `R_f = 33 kΩ`, `R_in = 2.2 kΩ`. Find gain. `[B]`
- **PA.9** Common-emitter stage: `β = 100`, `Ic = 1 mA`, `RC = 4.7 kΩ`, emitter fully bypassed. Find the midband voltage gain (VT = 25 mV). `[B]`
- **PA.10** Half-wave rectifier, peak 60 V. Find ideal DC average. `[B]`
- **PA.11** Summing amplifier: `Rf = 10 kΩ`, inputs 1 V and 0.5 V through 10 kΩ each. Find the output voltage. `[B]`
- **PA.12** Zener regulator: `Vs = 12 V`, series `R = 100 Ω`, `Vz = 5.1 V`, minimum zener current 5 mA. Find the minimum load resistance for regulation. `[B]`
- **PA.13** Differentiator: `R = 10 kΩ`, `C = 0.1 µF`, input ramp 2 V/ms (constant slope). Find the output voltage. `[B]`
- **PA.14** Half-wave rectifier: peak secondary 325.2691 V (230 V rms), silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **PA.15** CE stage input resistance including bias divider: `R1 = 47 kΩ`, `R2 = 10 kΩ`, `β = 100`, `Ic = 1 mA`, `RE = 470 Ω` unbypassed (re = 25 Ω). Find Rin(stage). `[B]`
- **PA.16** Clipper levels: an ideal-diode clipper has +5 V and −5 V reference rails. Between which voltages does the output follow the input unchanged? `[B]`
**Section C — extension.**

- **PA.17** Derive the bypassed-emitter CE gain `Av = −gm·RC` from the small-signal model (state where RE goes when bypassed). `[C]`
- **PA.18** Design: choose RC for a bypassed-emitter gain of −200 with `Ic = 1 mA` (VT = 25 mV). `[C]`
- **PA.19** MOSFET region check: `V_th = 1.50 V`, `k = 1.00 mA/V^2` (λ ≈ 0), `V_DD = 12.0 V`, `R_D = 3.00 kΩ`, `V_GS = 4.00 V`. Find `I_D`, `V_DS`, state the operating region with the inequality checked, and give `g_m` and small-signal gain. `[C]`
- **PA.20** Diode small-signal check: a diode biased at `I_D = 2.00 mA` carries a `200 mV` rms AC signal through `487.5 Ω` series resistance. Find `r_d` and the AC voltage across the diode. `[C]`

Answers are in Appendix C.

### Digital Companion — QR Codes

![BEE0A-DIODE](../06_BOOK_ASSETS/qrcodes/BEE0A-DIODE.png) **Diode and op-amp bridge sim** — `BEE0A-DIODE` — https://pulkit2393.github.io/fundamentals-ee/?qr=BEE0A-DIODE


# Appendix B — Complete Laboratory Manual and Bench Procedures

DC laws, AC series circuits, transformer tests, three-phase power. — resonance, machines, energy metering. `[Combined BEEE Bridge]` — device labs.

### Why This Bridge Matters

Paper theory assumes ideal meters and perfect contacts; the bench never provides either. Instrument loading, lead resistance, burden, and range choice decide whether a reading describes the circuit or merely the instrument measuring it. Disciplined observation habits separate real hardware behaviour from artefact, and that evidence discipline is what carries laboratory results into industry practice.

## B.0 Bench safety (read before every experiment)

- Isolate the circuit before changing any connection.
- Earth all exposed metalwork. Check earth continuity first.
- Oscilloscope earth-ground clip: the DSO probe ground is bonded to mains earth. Clip it only to the circuit earth / 0 V rail — clipping it to a live node short-circuits the supply through the safety earth and risks shock.
- Meter leads: voltage leads across, current leads in series. Never reverse them.
- Keep one hand away from the live board while adjusting.
- Fuses and MCBs must match the experiment supply rating.
- Motors: secure couplings. Keep clothing and hair clear of rotating parts.
- Transformers under test: treat secondary as live whenever primary is energised.
- Discharge capacitors before touching the circuit.
- Report damage immediately. Do not bypass a tripped protection to continue.
- Electric-shock rescue: isolate the supply first. Never touch the casualty while contact remains. Call emergency help. Begin CPR only when safely isolated.

Each experiment below follows one template: Aim, Apparatus, Theory link, Procedure, Observations, Calculations, Precautions, Viva questions. Record raw readings first. Calculate afterwards. Never adjust a reading to fit theory. Report discipline: observation tables carry Predicted and Measured columns side by side where predictions are made, with % Error added in Calculations; raw-reading tables (timed samples, sweep points) record measured values first. The aim is stated in one sentence before wiring.

## B.1 Experiment L1 — Ohm's law and resistivity

**Aim.** Verify `V = IR` for a resistor and estimate wire resistivity.
**Apparatus.** DC supply, rheostat, resistor/unknown wire, micrometer, voltmeter, ammeter (moving-coil).
**Circuit.** Supply → rheostat → ammeter → unknown resistor R → back to supply; voltmeter directly across R only (never across the rheostat).

![Figure B.1: L1 schematic: rheostat, ammeter and unknown R with voltmeter across R only](../06_BOOK_ASSETS/figures/lab01_l1_ohms_law.png)

**Parts (bench values).** DC supply 0–12 V; rheostat 100 Ω/2 A; unknown wire sample on a 1 m rule, nominal ≈56 Ω (measure diameter d with the micrometer, `A = πd^2/4`, then compute ρ = RA/l); moving-coil meters 0–1 A / 0–5 V.
**Theory link.** Chapter 1, Sections 1.2.1 to 1.2.2.
**Procedure.** Connect voltmeter across the resistor, ammeter in series.
Set five supply voltages with the rheostat. Record `V` and `I` each time. Plot `V` against `I`. Slope is resistance.
**Observations.** Table: `V set (V) | I (A) | R = V/I (ohm)` (steps: 2, 4, 6, 8, 10).
**Calculations.** Average `R`. For wire samples, `ρ = RA/l`.
**Precautions.** Keep currents below resistor rating. Allow cooling between readings.
**Viva.** Why is the graph straight? What bends it at high current? (Heating changes `R`.)

## B.2 Experiment L2 — KCL and KVL verification

**Aim.** Verify Kirchhoff's current and voltage laws on a two-mesh passive board.
**Apparatus.** One DC supply, resistors, two ammeters, one voltmeter.
**Circuit.** Single 12 V supply feeds node A through 47 Ω. Node A to ground: 100 Ω. Node A to node B through 220 Ω; node B to ground: 470 Ω. All branches passive — the supply only ever sources current.

![Figure B.2: L2 schematic: KCL/KVL board node currents (89.3 mA in, 78.0 mA and 11.3 mA out)](../06_BOOK_ASSETS/figures/lab02_l2_kcl_kvl.png)

**Parts (bench values).** Supply 12 V via 47 Ω series arm (fit 0.5 W; it dissipates 0.37 W); A–ground 100 Ω (fit 1 W; dissipates 0.61 W); A–B 220 Ω and B–ground 470 Ω, 0.25 W class; ammeters 0–200 mA; voltmeter 0–15 V. Predicted node-A voltage 7.80 V; branch currents: supply arm 89.3 mA in, 100 Ω arm 78.0 mA out, A–B arm 11.3 mA out (KCL at A: 89.3 = 78.0 + 11.3).
**Theory link.** Chapter 1, Section 1.4; mesh method Section 1.5.
**Procedure.** Wire the board with marked nodes and loops.
Measure every branch current. Sum currents at each node. Walk each mesh with the voltmeter. Sum rises and drops.
**Observations.** Tables: node currents in/out; loop rises vs drops — Predicted, Measured, % Error columns for each quantity.
**Calculations.** Residuals should be near zero (meter tolerance).
**Precautions.** One supply only: never back-feed a bench supply from a second stiff source — standard 1-quadrant (source-only) supplies cannot sink the reversed current and will trip or crowbar. If a reversed branch is genuinely wanted, use a battery (which accepts charge) or a verified 2-quadrant source. Observe meter polarity, and state every current's reference direction before summing.
**Viva.** Which law follows from charge conservation? Which from the conservative electric field round a lumped loop (`∮E·dl ≈ 0` with no external flux — Section 1.4.2)? Why is power balance a consequence of KCL and KVL together, not of KVL alone?


### Bench prediction — KCL residual reporting

**Worked Example B.1 — residuals as evidence.**

**Problem:** L2 node A currents measured (redesigned milliampere board): supply arm entering 89.1 mA; 100 Ω arm leaving 77.9 mA; A–B arm leaving 11.0 mA. Find the KCL residual current at node A.

**Solution:**

1. KCL residual: `89.1 − 77.9 − 11.0 = 0.2 mA`.

2. Relative residual: `0.2/89.1 × 100 = 0.22%`.

3. Report the residual with meter class context (Section 12.5.1 error language (full-scale accuracy)): a class-1 bench meter explains residuals of this size without invoking new physics.

4. Zeroing meters before the residual run removes offset contributions (Worked Example B.8 zero-error step).

**Engineering check:** Residual trending across laboratories (same bench, same class) fingerprints instrument health. ✓
## B.3 Experiment L3 — Voltage and current division

**Aim.** Verify voltage division in series and current division in parallel.
**Apparatus.** DC supply, resistor sets, voltmeter, ammeter.
**Circuit.** (a) Series chain R1+R2 across the supply, voltmeter across R1 alone, then across R2 alone. (b) Parallel pair R1∥R2 with ammeter in each branch.

![Figure B.3: L3 schematic: voltage division (a) and current division (b)](../06_BOOK_ASSETS/figures/lab03_l3_division.png)

**Parts (bench values).** Supply 12 V; R1 = 47 Ω, R2 = 100 Ω (series run), same pair paralleled for the current-division run; meters 0–500 mA / 0–15 V.
**Theory link.** Chapter 1, Section 1.3.
**Procedure.** Series pair: measure total voltage and each resistor voltage.
Parallel pair: measure total current and each branch current.
**Observations.** Tables for both configurations — Predicted, Measured, % Error columns (loaded and unloaded divider).
**Calculations.** Compare measured ratios with `R2/(R1+R2)` and inverse-current ratios.
**Precautions.** Use the same supply current for the parallel pair total.
**Viva.** Why does the smaller parallel resistor take more current?


### Bench prediction — L3 divider verification

**Worked Example B.2 — predicted versus measured node.**

**Problem:** Divider: 12 V source, 6 kΩ over 3 kΩ (L3 family scaled from Chapter 2 patterns). Find the predicted lower-node voltage.

**Solution:**

1. Predicted lower-node voltage: `V2 = 12 × 3/(6 + 3) = 4 V`.

2. Bench reading: 3.98 V. Error: `(3.98 − 4)/4 × 100 = −0.50%`.

3. Contributors audited in order: resistor tolerance (±5 percent units explain this easily), meter class (Section 12.5.1 error language (full-scale basis)), loading (digital meter influence negligible here at 10 MΩ).

4. Report format: predicted, measured, signed error, dominant contributor named. "Agrees with theory" without numbers earns nothing.

**Engineering check:** Repeat with 1 percent tolerance resistors next session: error must shrink toward meter-class floor. Prediction tables (report prediction columns) carry both sessions. ✓

### Bench prediction — divider current audit

**Worked Example B.3 — standing current check.**

**Problem:** L3 divider of Example B.2: 12 V across `6 kΩ + 3 kΩ = 9000 Ω`. Find the standing divider current.

**Solution:**

1. Standing current: `I = 12/9000 = 1.33 mA`.

2. Measured node current balance (Example B.7 KCL method) must reproduce 1.33 mA through both arms at balance of readings.

3. Meter insertion (ammeter burden resistance) perturbs the standing current measurably in milliampere circuits — loading literacy (Example B.2) quantified once more.

4. Report standing current beside node voltages; dividers are current circuits as much as voltage circuits.

**Engineering check:** Stiff-divider checks for transistor bias (Example A.13: divider 0.2105 mA versus base 0.0129 mA class) reuse this arithmetic verbatim. ✓
## B.4 Experiment L4 — Thevenin and Norton equivalents

**Aim.** Determine `V_th`, `R_th` (and `I_N`) for a two-terminal network.
**Apparatus.** DC supplies, resistors, voltmeter, ammeter, variable decade load.
**Circuit.** Two-source network of Section 2.1.2 / Worked Example 2.5 form: 12 V source → 200 Ω → node A; 6 V source → 100 Ω → node A, with a 100 Ω bleeder resistor wired directly across the 6 V supply terminals (see Parts); load decade box node A → ground. Measure Vth (load removed) and determine Rth by the half-voltage load or V–I slope method (never dead-short the terminals).

![Figure B.4: L4 schematic: Thevenin/Norton network with 100 ohm bleeder across the 6 V supply](../06_BOOK_ASSETS/figures/lab04_l4_thevenin.png)

**Parts (bench values).** 12 V and 6 V supplies; series arms 200 Ω and 100 Ω, 1 W class (worst dissipation at the half-voltage point: 0.32 W and 0.04 W); decade box covering 10 Ω–1 kΩ in 1 Ω steps, 0.5 W class — the half-voltage load is `RL = Rth = 66.7 Ω` dissipating only `Vth^2/(4Rth) = 64/266.7 = 0.24 W` (dial 67 Ω and trim to exactly `Vth/2 = 4.00 V` on the voltmeter); ammeter 0–200 mA (bench branch currents stay at or below the 120 mA Norton value); voltmeter 0–20 V; bleeder 100 Ω/1 W across the 6 V terminals (draws 60 mA at all times, so the 6 V supply stays net-sourcing: worst back-feed demand with load removed is (8−6)/100 = 20 mA into its arm, against 60 mA bleeder draw — a 1-quadrant supply is never asked to sink current).
**Theory link.** Chapter 2, Sections 2.2 to 2.4.
**Procedure.** Remove the load. Measure open-circuit voltage (`V_th`).
Connect a variable load. Trim it until terminal voltage falls to `V_th/2`: at that half-voltage point `R_th = R_L`. Record two further (V, I) load points and cross-check by slope, `R_th = −ΔV/ΔI`. Reconnect varied loads and compare currents with the equivalent prediction. Never dead-short a live network to measure a short-circuit current.
| load R (ohm) | measured I (A) | predicted I from equivalent (A) |
|---|---|---|
| 33 |  |  |
| 67 |  |  |
| 100 |  |  |
| 220 |  |  |
**Calculations.** Percent error per load. Discuss source-resistance effects.
**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all. Verify the bleeder is wired before energising: without it, open-circuit measurement back-feeds about 20 mA into the 6 V supply (the L2 precaution).
**Viva.** When does deactivation fail to give `R_th`? (Dependent sources present.)


### Bench prediction — L4 predictions with Chapter 2 numbers

L4 (Thevenin/Norton) bench networks mirror the Chapter 2 Norton worked example (Worked Example 2.6): predicted `Vth = 8.00 V`, `Rth = 66.7 Ω`, `IN = Vth/Rth = 0.120 A` at the L4 bench values, before wiring anything. Never measure `IN` with a dead short: use the L4 half-voltage method (a load equal to `Rth` pulls the terminal voltage to `Vth/2`) or the slope of the measured V–I bench line, whose intercept is `Vth` and whose slope magnitude is `Rth`.

Measured Vth within meter-class tolerance (Section 12.5.1 error language) validates both wiring and theory. Any direct current measurement still carries meter burden — loading literacy again (Example B.2) — which is why the half-voltage and slope methods above are preferred over a short-circuit reading. Deviation hunts follow the pre-lab preparation checklist: continuity first, component second, theory last. Record source internal resistance where the bench supply contributes it; Thevenin equivalents nest.

**Simulation & verification cross-check (SPICE / Python).** Thevenin: build the L4 network in ngspice (`V1...`, resistors), `.op` for `Vth`, and a `0.5·Vth` load point for the half-voltage `Rth` check; or SymPy: solve node voltages symbolically and read `Vth = Voc`, `Rth = Vth/Isc`. Bench, sim and Ch.2 theory must agree to meter class.
## B.5 Experiment L5 — RC charging transient

**Aim.** Observe capacitor charging and estimate the time constant.
**Apparatus.** DC supply, changeover (SPDT) switch, resistor, capacitor, DSO or data logger, stopwatch.
**Circuit.** Supply → changeover (SPDT) switch pole → R → C → ground; DSO across C. Pole to supply charges C through R (record rise); pole thrown to ground discharges C through R (record fall) — R must bridge C in both positions.

![Figure B.5: L5 schematic: RC charging/discharging via SPDT switch, DSO across C](../06_BOOK_ASSETS/figures/lab05_l5_rc_transient.png)

**Parts (bench values).** Supply 10 V DC; R = 10 kΩ; C = 47 µF electrolytic (τ = 0.47 s class — time with stopwatch as cross-check); DSO 1 MΩ input ≫ R.
**Theory link.** Chapter 3, Section 3.1.
**Procedure.** Charge from zero. Record voltage at timed instants.
Plot `v_C` against `t`. Mark the 63.2 percent point.
| t (ms) | v_C (V) |
|---|---|
| 1 |  |
| 2 |  |
| 3 |  |
| 4 |  |
**Calculations.** Experimental `τ` from the 63.2 percent crossing. Compare with `RC`.
**Precautions.** Discharge the capacitor before rewiring. DSO ground clip to the 0 V rail only (Section B.0 warning): the clip is mains-earthed.
**Viva.** Why does current start maximum? What limits charging speed?


### Bench prediction — bench predictions for L5 and L6

L5 (RC transient) predicts τ before wiring: with the bench values `R = 10 kΩ`, `C = 47 µF`, `τ = 0.4700 s`. Students then verify the 63.2 percent crossing near 0.47 s and the 99.3 percent settling near 2.35 s. Prediction-then-measurement is the experiment; measurement alone is tourism. L6 (AC series power factor) predicts current from computed |Z| before energising. Lamp-wattmeter readings must separate active power from apparent power exactly as Chapter 4 drills.

Observation tables carry both predicted and measured columns. Discrepancy beyond the error budget (meter class, component tolerance — capacitors often ±20 percent) triggers a wiring audit, not data smoothing. Tolerance literacy: a 470 µF electrolytic may honestly measure 380–560 µF. Bench "errors" inside tolerance bands are component truths. Record ambient temperature for resistance experiments (Section 1.2.3 temperature law). Photograph settings; memory edits itself unkindly by viva time.

### Bench prediction — L5 half-life reading

With bench `τ = 0.4700 s`, the discharge half-life is `0.3258 s` (half-life spacing method; semilog version in Worked Example B.4). Students mark successive halving points (100→50→25→12.5 percent of initial) on the trace; equal spacing confirms exponential purity. Unequal spacing exposes amplifier slew limits or probe loading before any theory is blamed. Semilog straightness (Worked Example B.4) is the report-grade version of the same check.

### Bench prediction — semilog slope reading

**Worked Example B.4 — slope gives tau.**

**Problem:** Discharge trace plotted as ln(v) versus t is straight with measured slope `−2.1277 s^-1` (bench network R = 10 kΩ, C = 47 µF). Find τ from the semilog slope.

**Solution:**

1. Bench network τ = 0.47 s → slope `= −1/0.47 = −2.1277 s^-1`.

2. Students fit the straightedge, read Δ(ln v)/Δt from two distant points, invert for τ.

3. Endpoint-only readings (63.2 percent crossing) remain acceptable cross-checks.

4. Curvature in the semilog plot betrays non-exponential behaviour: amplifier saturation, probe loading, or a second time constant entering.

**Engineering check:** Report both extraction methods with their spread as uncertainty input. ✓

### Bench prediction — settling-time reporting

Quote settling as 5τ (99.33 percent) by default (Worked Example 3.3; Section 3.5.8). Precision contexts (12-bit settling) need ≈8τ; control-loop contexts quote 2 percent settling bands separately. State the percentage band with every settling claim. Bench stopwatch resolution limits early-τ reading; oscilloscope cursors extend it.

**Simulation & verification cross-check (SPICE / Python).** RC transient: ngspice `.tran` with the L5 values, or Python overlay `vC = V(1 − e^(−t/τ))` on the DSO capture; semilog slope of `(V − vC)` must give `−1/τ`.
## B.6 Experiment L6 — AC series circuit and power factor

**Aim.** Measure impedance and power factor of series RL and RC circuits.
**Apparatus.** AC supply (isolated, fused), resistor, coil/capacitor, voltmeters, ammeter, wattmeter.
**Circuit.** Isolated AC source → ammeter → series R–L (power-factor run) or R–C; voltmeters across the series pair and across the reactive element; wattmeter across the whole pair.

![Figure B.6: L6 schematic: AC series circuit, voltmeters and wattmeter connections](../06_BOOK_ASSETS/figures/lab06_l6_ac_series_pf.png)

**Parts (bench values).** Isolation transformer 230/110 V fused; R = 47 Ω/5 W; choke L ≈ 0.3 H (XL ≈ 94 Ω at 50 Hz) or C = 10 µF/450 V; variac 0–110 V on the secondary, run at ≤30 V (RL run: I = 0.2849 A, resistor dissipation 3.81 W; RC run: I = 0.0932 A, resistor dissipation 0.409 W); meters true-rms 0–1 A / 0–30 V.
**Theory link.** Chapter 4, Sections 4.4 to 4.5.
**Procedure.** Measure supply voltage, element voltages and current.
Compute `|Z|`, phase angle and pf (three-voltmeter check). Repeat with wattmeter direct power reading.
**Observations.** Tables: `V, V_R, V_X, I` and wattmeter reading — Predicted, Measured, % Error columns.
**Calculations.** `pf = P/(VI)`. Compare with `R/|Z|`.
**Precautions.** Isolated supply only. Mind capacitor stored charge.
**Viva.** Why do element voltages sum vectorially, not arithmetically?

## B.7 Experiment L7 — Series resonance

**Aim.** Locate resonance by current maximum and find `Q` and bandwidth.
**Apparatus.** Variable-frequency AC source, R, L, C, ammeter, voltmeters.
**Circuit.** Function generator → ammeter → series R-L-C loop; voltmeter across R (resonant voltage), across L alone for `V_L` and across C alone for `V_C` (magnification readings); sweep frequency through resonance.

![Figure B.7: L7 schematic: series RLC loop with VL magnification measurement](../06_BOOK_ASSETS/figures/lab07_l7_series_resonance.png)

**Parts (bench values).** Generator 0.02–20 kHz sine (20 Hz–20 kHz); R = 10 Ω; L = 0.1 H; C = 25.33 µF film (f0 ≈ 100 Hz class, Q ≈ 6.3 — the Chapter 5 bench network; or the Worked Example B.5 bench set R = 47 Ω, L = 100 mH, C = 2.533 µF giving f0 = 316.2 Hz, Q = 4.23); ammeter 0–200 mA with drive limited to ≤2 V rms at resonance on the main set (`I = V/10 ≤ 0.2 A`; on the B.5 set `I = V/47`, so 0.2 A allows ≈9.4 V drive); for 10 V drive use a 0–1 A meter and expect ≈63 V across the coil on the main set (≈42 V on the B.5 set).
**Theory link.** Chapter 5, Section 5.3.
**Procedure.** Sweep frequency in steps. Record current and coil/capacitor voltages.
Plot current against frequency. Read peak (`f0`) and the half-power points (`I = Ipeak/√2 = 0.7071·Ipeak`) on either side.
**Observations.** Table: `f (Hz) | I (A) | V_L (V) | V_C (V)` (steps: 0.7f0, 0.85f0, 0.95f0, f0, 1.05f0, 1.15f0, 1.3f0).
**Calculations.** `Q0 = f0/BW`. Voltage magnification `V_L/V` at resonance.
**Precautions.** Limit resonant voltage rise. Watch component ratings.
**Viva.** Why can coil voltage exceed supply voltage safely here?


### Bench prediction — L7 resonance bench design

**Worked Example B.5 — predicting the bench peak.**

**Problem:** Series network for L7: `L = 100 mH`, `C = 2.533 µF`, `R = 47 Ω` (component values chosen for bench frequencies). Find the predicted resonant frequency f0.

**Solution:**

1. Resonant frequency: `f0 = 1/(2π√(LC)) = 316 Hz`.

```
Quality factor: Q0 = ω0L/R = (2π × 316 × 0.1)/47 = 4.2275
```

2. Bandwidth: `Δf = f0/Q = 74.80 Hz`.

3. Signal generator sweeps 100 Hz to 1 kHz; current peaks near 316 Hz at `V/R` (resistive).

4. Half-power points near 281.0 Hz and 355.8 Hz (74.8 Hz apart, geometrically centred: product `= f0^2`) confirm Q from the trace — the exact roots of Worked Example B.6, not the arithmetic-symmetric shortcut.

5. Component tolerance (±10 percent capacitors common) shifts f0 by ±5 percent — prediction bands, not points, are honest bench expectations.

**Engineering check:** Worked Examples B.5–B.6 carry these predicted landmarks for the report's prediction column. ✓

### Bench prediction — L7 half-power readings

**Worked Example B.6 — bandwidth from the trace.**

**Problem:** Bench network of Example B.5: f0 = 316 Hz, Q = 4.2275. Find the bandwidth Δf from the trace data.

**Solution:**

1. `Bandwidth: Δf = f0/Q = 316/4.2275 = 74.803 Hz`.

2. Half-power frequencies (exact roots, Chapter 5 Section 5.3.2 — geometric, not arithmetic, symmetry): `f1 = 281 Hz`; `f2 = 356 Hz` (product `= 316^2` ✓; the arithmetic shortcut would misplace `f1` by 2.2 Hz at this Q).

3. Procedure: peak current first (resonance), then sweep to 0.7071×peak on each side.

4. Generator frequency resolution (±1 Hz class) contributes ±2 Hz bandwidth uncertainty — under 3 percent here.

5. Component tolerance shifts (Worked Example B.5) move f1/f2 together; Q from measured Δf stays robust.

**Engineering check:** Report Q by both routes (f0/Δf and ω0L/R predicted) and reconcile within uncertainty. ✓

**Simulation & verification cross-check (SPICE / Python).** Resonance: `.ac` sweep 50–200 Hz on the L7 series loop; peak current and `f0 = 1/(2π√(LC))`, half-power points at `f0/Q0` spacing must match the bench sweep table.
## B.8 Experiment L8 — Transformer open- and short-circuit tests

**Aim.** Determine equivalent-circuit parameters and efficiency estimate.
**Apparatus.** Single-phase transformer, variac, voltmeters, ammeters, wattmeters.
**Circuit.** OC test: HV side open, variac raises LV to rated volts, wattmeter + ammeter + voltmeter on the energised (LV) side. SC test: LV shorted through ammeter, variac raised until rated current flows (start near 5% rated voltage).

![Figure B.8: L8 schematic: transformer open-circuit test (a) and short-circuit test (b)](../06_BOOK_ASSETS/figures/lab08_l8_transformer_tests.png)

**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac 0–260 V/5 A isolated; wattmeter 0–300 V/5 A; meters as listed. Warning: HV terminals barricaded during OC test.
**Theory link.** Chapter 8, Sections 8.3 to 8.6.
**Procedure.** OC test at rated voltage on the LV side: record `V0, I0, P0`.
SC test: short LV, raise HV until rated current flows: record `V_sc, I_sc, P_sc`.
**Observations.** Test tables with instrument ranges noted — Predicted, Measured, % Error columns.
**Calculations.** `R_c, X_m` from OC; `R_eq, X_eq` from SC; regulation and efficiency.
**Precautions.** SC voltage is small: keep hands clear, short link rated for full current.
**Viva.** Why test OC at rated voltage but SC at rated current?


**Simulation & verification cross-check (SPICE / Python).** Transformer OC/SC: ngspice coupled-inductor model (`K` coupling) or the Ch.8 T-equivalent in SymPy; `Rc`, `Xm` from OC and `Req`, `Xeq` from SC must reproduce both bench tests to a few percent.
## B.9 Experiment L9 — Three-phase power by two wattmeters

**Aim.** Measure balanced three-phase power and power factor.
**Apparatus.** Three-phase supply (isolated), balanced load, two wattmeters.
**Circuit.** Three-phase supply → two wattmeters (current coils in the R and B lines respectively, both pressure coils referenced to the common Y line) → balanced resistive/inductive load. Swap one pressure-coil connection to verify sign discipline.

![Figure B.9: L9 schematic: two-wattmeter connection on a three-phase load](../06_BOOK_ASSETS/figures/lab09_l9_two_wattmeter.png)

**Parts (bench values).** Isolated 415 V three-phase via variac pair or transformer; lamp/resistive bank ≈1–3 kW per phase plus inductive ballast for pf ≈0.8 run; wattmeters 0–20 A/500 V.
**Theory link.** Chapter 6, Section 6.4; Chapter 12, Section 12.3.
**Procedure.** Connect wattmeters in standard two-wattmeter arrangement.
Record `W1, W2` at several loads. Reverse one meter if it reads negative; subtract then.
| load | W1 | W2 | sum | pf from tan formula |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** `P = W1 ± W2`; `tan φ = √3(W2-W1)/(W1+W2)`.
**Precautions.** Phase sequence matters for meter roles. Label lines R, Y, B.
**Viva.** When does one wattmeter read negative?


### Bench prediction — L9 wattmeter prediction

Lamp loads at pf ≈ 1.0 split total power evenly between wattmeters (tanφ ≈ 0, Example 6.5 method). Adding an inductive load unbalances readings per the difference law. Prediction column: compute W1, W2 from measured total power and circuit pf before connecting meters. Reversed-lead events (negative reading) at pf below 0.5 are predicted phenomena, not wiring faults — record signed values with the reversal noted.

### Bench prediction — L9 prediction table

Prediction columns per the report discipline of Section B.0: lamp-only (pf ≈ 1: equal wattmeters), lamp-plus-inductor (difference law, Chapter 6 two-wattmeter example scaled to bench), reversed-lead checks. Signed readings logged with connection notes preserve viva defensibility. Component tolerances (lamp resistance varies with temperature) widen prediction bands — stated in the report, not hidden.
## B.10 Experiment L10 — DC shunt motor characteristics

**Aim.** Record speed and torque behaviour of a DC shunt motor.
**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, two spring balances (one per brake end).
**Circuit.** DC supply → starter rheostat → armature (field directly across supply for shunt connection); prony brake on shaft with spring balances read at each load step; record V, Ia, N and brake force.

![Figure B.10: L10 schematic: DC shunt motor with starter rheostat and prony brake](../06_BOOK_ASSETS/figures/lab10_l10_dc_shunt_motor.png)

**Parts (bench values).** Shunt motor 220 V, ≈0.5–1 kW, 1500 rpm class, Ra ≈ 2 Ω; starter rheostat 100 Ω; prony brake drum radius 0.15 m with two spring balances 0–50 N, one per end; tachometer 0–3000 rpm. Torque is measured, not inferred: brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings in newtons at brake radius `r` in metres (if the balance reads kilograms, `T = (m1 − m2)·g·r`). Weigh both hangings with the brake unloaded and loaded.
**Theory link.** Chapter 9, Sections 9.3 to 9.5.
**Procedure.** Start through starter steps. Load in steps.
Record `V, I_a, N` at each load. Note field rheostat effect on speed.
| load torque | speed | armature current |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** Developed power `E_b I_a`; efficiency stages.
**Precautions.** Never open the field circuit while running (overspeed danger).
**Viva.** Why does shunt-motor speed fall slightly with load?


### Bench prediction — machine experiments care points

L10's DC machine runs demand field-circuit continuity checks before armature energisation (shunt field failure → overspeed, Section 9.7). Rotation direction is verified with a bump start before coupling loads. Loading steps follow starter discipline: current bounded, brush condition observed. Induction experiments (L11) add sequence verification before first run (Section 6.6.9): reversed rotation on coupled pumps damages seals.

Transformer tests (L8) respect open-circuit test voltages: rated voltage on the test winding only, never improvised higher. Instrument transformers in use during machine labs obey the never-open CT rule (Section 12.5.1 clinic). Every machine experiment ends with controlled shutdown: load off, field reset, supply isolated, shaft at rest confirmed.
## B.11 Experiment L11 — Induction motor slip and starting

**Aim.** Measure slip under load and observe starting methods.
**Apparatus.** Cage induction motor, brake load, tachometer, ammeter, star-delta starter.
**Circuit.** Supply → isolator → star-delta starter → motor stator; brake load on shaft; tachometer on shaft end; clamp meter (peak-hold/inrush mode) on one line for starting-current capture.

![Figure B.11: L11 schematic: induction motor supply chain with star-delta starter and clamp meter](../06_BOOK_ASSETS/figures/lab11_l11_induction_motor.png)

**Parts (bench values).** Cage motor 1–3 kW, 400 V delta, 1440 rpm class; prony/generator brake; optical tachometer; true-rms clamp meter with inrush hold.
**Theory link.** Chapter 10, Sections 10.2 to 10.5.
**Procedure.** Run at no load and loaded steps. Record speed each time.
Compare DOL and star starting currents with a clamp meter in peak/inrush-hold mode — the DOL transient lasts only a few cycles, and a slow averaging clamp understates it badly.
| load | speed | slip | starting current (each method) |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
**Calculations.** Slip percent. Starting current ratio star/DOL (≈1/3).
**Precautions.** Secure coupling. Do not stall the motor for readings.
**Viva.** Why must rotor speed stay below synchronous speed under load?
**Variant (wound rotor).** With a slip-ring motor, add external rotor resistance in steps. Speed falls and starting torque rises at fixed load. Record speed against rotor resistance (the wound-rotor speed-control experiment).


**Simulation & verification cross-check (SPICE / Python).** Slip: compute `s = (ns − nr)/ns` from the bench speeds and overlay `Pg` split `s: (1−s)` (Ch.10) on measured input power; torque `T = Pm/ωr` cross-checks the brake/torque reading if fitted.
## B.12 Experiment L12 — Energy-meter constant

**Aim.** Verify the meter constant and measure energy with a known load.
**Apparatus.** Induction energy meter, known resistive load, wattmeter, stopwatch.
**Circuit.** Supply → energy meter → calibrated resistive load (heaters); wattmeter in parallel at the load for independent power reading; disc revolutions counted over a timed window.

![Figure B.12: L12 schematic: energy meter and independent wattmeter on a resistive load](../06_BOOK_ASSETS/figures/lab12_l12_energy_meter.png)

**Parts (bench values).** Single-phase induction meter, constant 1200 rev/kWh class (read nameplate); heater load 1–2 kW at 230 V; stopwatch ±0.1 s; wattmeter cross-check.
**Theory link.** Chapter 12, Section 12.3.2.
**Procedure.** Run a measured wattage. Count disc revolutions in timed intervals.
| time | revolutions | wattmeter watts |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** `K = revolutions/kWh`. Compare with nameplate.
**Precautions.** Disc creep check: no load, voltage applied, disc must not rotate continuously.
**Viva.** Why does the disc stop when load is removed (braking magnet)?

## B.13 Experiment L13 — Bridge devices: rectifier, CE amplifier, op-amp `[Combined BEEE Bridge]`

**Aim.** Observe half/full-wave rectification, CE gain and inverting-amplifier gain.
**Apparatus.** Low-voltage AC source, diodes, resistors, BJT, op-amp, DSO, multimeter.
**Circuit.** Three bench sub-circuits on one board: (a) bridge rectifier 12 V AC → 1N4007 bridge → 220 Ω resistive load (470 µF reservoir switched out for the average run, reconnected afterwards); (b) CE stage 12 V divider-biased with bypassed emitter; (c) op-amp inverting stage ±12 V with RF/Rin = 10.

![Figure B.13: L13 schematic: bridge rectifier (a), CE amplifier (b), inverting op-amp (c)](../06_BOOK_ASSETS/figures/lab13_l13_bridge_devices.png)

**Parts (bench values).** Transformer 230/12 V; bridge 1N4007 ×4, load 220 Ω + 470 µF reservoir (switched out for run (a)'s average reading); BC547-class BJT, divider 47 kΩ/10 kΩ, RE 1 kΩ, RC 2.2 kΩ; TL071-class op-amp (LM358 acceptable; 741 only if no alternative is stocked), Rin 10 kΩ, RF 100 kΩ.
**Theory link.** Appendix A, Sections A.1 to A.3.
**Procedure.** (a) Rectifier with resistive load only (capacitor disconnected): record average output. Then reconnect the capacitor and record the peak-held output.
(b) CE stage: set bias, measure input/output sine amplitudes. (c) Inverting op-amp: vary `R_f`, record gain.
**Observations.** Waveform sketches/tables per sub-experiment — Predicted, Measured, % Error columns for each measured quantity.
**Calculations.** Bridge (full-wave) resistive average vs `2V_m/π`; `V_m/π` is the half-wave figure, for comparison only. Gains vs formulas.
**Precautions.** Observe diode polarity and op-amp supply rails. Limit input amplitude.
**Viva.** Why does measured CE gain fall below `-g_m R_C` at large signals? (Clipping/saturation.)


**Simulation & verification cross-check (SPICE / Python).** Rectifier/CE/op-amp: ngspice `.tran` (rectifier + filter ripple), `.op` + `.tf` (CE gain), and ideal-op-amp algebra (gain `−Rf/Rin`) three-way agreement before trusting any one of them; note where the 747-class saturation/waveform clipping actually appears.
## B.14 Experiment L14 — Range extension and meter loading

**Aim.** Extend a movement's range and quantify loading error.
**Apparatus.** PMMC movement, shunt stock, multiplier resistors, supplies, reference meters.
**Circuit.** Movement (50 Ω, 1 mA class) with interchangeable parallel shunts for current ranges and series multipliers for voltage ranges; reference meter in series for calibration runs.

![Figure B.14: L14 schematic: ammeter shunt (a) and voltmeter multiplier (b)](../06_BOOK_ASSETS/figures/lab14_l14_range_extension.png)

**Parts (bench values).** PMMC 1 mA/50 Ω (voltmeter sensitivity 1000 Ω/V); manganin shunts 0.005 Ω–5 Ω decade set; multiplier stock 1 kΩ–230 kΩ; reference DMM class 0.5.
**Theory link.** Chapter 12, Sections 12.1 to 12.2.
**Procedure.** Build shunt and multiplier ranges.
Measure a known current/voltage with and without the extended meter in circuit.
| true value | with-meter value | error percent |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** Shunt/multiplier design values vs used values. Loading discussion.
**Precautions.** Respect shunt current rating and multiplier voltage rating.
**Viva.** Why does a good voltmeter need high resistance?


### Bench prediction — meter loading demonstrated

**Worked Example B.7 — the voltmeter that lies.**

**Problem:** Divider: 10 V source, two 100 kΩ resistors; unloaded midpoint sits at exactly 5 V. Find the loaded midpoint voltage.

**Solution:**

1. Analog voltmeter rated 10 kΩ/V on its 10 V range presents 100 kΩ input resistance.

2. Connected across the lower 100 kΩ, the parallel combination becomes 50 kΩ.

3. Loaded midpoint: `10 × 50/(100 + 50) = 3.3333 V`.

4. The meter honestly reports the node it created. Error: −33.3 percent, from loading alone.

5. Digital meters present ≈10 MΩ; the same node reads `10 × 99.01/(100 + 99.01) ≈ 4.9751 V`, error under 0.5 percent.

6. Rule: meter resistance must exceed circuit resistance by two orders for 1 percent class work.

7. Appendix B L14 stages exactly this demonstration. Students who witness loading once never forget it.

**Engineering check:** Loading arithmetic is Chapter 2 division wearing a laboratory coat. ✓
## B.15 Experiment L15 — Instruments familiarisation and component testing

**Aim.** Identify and correctly use laboratory instruments; test R, L and C samples.
**Apparatus.** Digital multimeter, function generator, DSO, regulated DC supply, decade box samples.
**Circuit.** DMM and DSO measure the same nodes in turn (loading comparison): decade-box resistor chain DC 0–10 V, then function-generator sine 1 kHz–1 MHz into decade loads.

![Figure B.15: L15 schematic: DMM/DSO loading comparison on decade chain and sine source](../06_BOOK_ASSETS/figures/lab15_l15_familiarisation.png)

**Parts (bench values).** DMM (10 MΩ input class); DSO 1 MΩ∥15 pF, ×1 and ×10 probes; decade box 1 Ω–1 MΩ; generator 2 MHz class.
**Theory link.** Chapter 12, Sections 12.1 to 12.2.
**Procedure.** (a) Multimeter: measure DC/AC volts, current, resistance; continuity and diode modes.
(b) Function generator: set frequency/amplitude; verify on DSO. (c) DSO: measure peak voltage, period, frequency (`f = 1/T`). (d) Test unknown R (colour/resistance mode), L (inductance mode), C (capacitance mode).
**Observations.** Tables per instrument with range and reading — Predicted, Measured, % Error columns where a reference value exists.
**Calculations.** Percent deviation of measured R, L, C from marked values.
**Precautions.** Never connect ohmmeter to a live circuit. DSO earth lead to mains earth only with isolation understood.
**Viva.** Why must resistance be measured with power off? What does DSO time/division knob set?

## B.16 Experiment L16 — Domestic wiring, boards, switching and earthing

**Aim.** Wire a domestic lighting circuit safely on a training board.
**Apparatus.** Training board with service-main terminals (isolated supply), energy meter, distribution board with MCBs/fuse, lamps, two-way and three-way switches, earth electrode/pit model, earth tester.
**Circuit.** Isolated service-main → energy meter → distribution board (main switch, MCBs per circuit) → lighting circuits with two-way (staircase) and three-way switching; earth electrode model with tester leads to board earth bar. No live mains work — all switching observed dead or on the isolated training supply.

![Figure B.16: L16 schematic: dead domestic board with meter, main switch and MCB circuits](../06_BOOK_ASSETS/figures/lab16_l16_domestic_wiring.png)

**Parts (bench values).** Training board with 230 V isolated incomer; MCBs 6 A/16 A Type B; earth pit model with adjustable electrode resistance 0.5–100 Ω; two-way switches ×2, intermediate (crossover) switch ×1 for the three-point staircase sub-circuit.
**Theory link.** Chapter 12, Section 12.4.
**Procedure.** Identify service mains, meter board and distribution board connections.
Wire one-way switching. Rewire for two-way control of one lamp from two points. Extend to three-way (staircase) control. Fit fuse/MCB per circuit; verify ratings. Measure earth resistance of the electrode. Test RCCB (if fitted) with test button.
**Observations.** Wiring diagram, device ratings table, earth resistance reading.
**Calculations.** Load current per circuit vs protective rating. Touch-voltage estimate from measured earth resistance (Chapter 12, Worked Example 12.7 method).
**Precautions.** Board supply isolated and fused. No live rewiring. Earth lead continuity checked before energising.
**Viva.** Where does the fuse belong: phase or neutral? Why? What does an RCCB compare?

## B.17 Experiment L17 — Transformer polarity and ratio tests

**Aim.** Determine polarity marks, turns ratio and voltage ratio of a single-phase transformer.
**Apparatus.** Single-phase transformer, variac (isolated), voltmeters, DC battery with centre-zero galvanometer or AC polarity kit.
**Circuit.** Ratio: variac raises primary to a measured voltage, secondary open-circuit volts recorded. Polarity: battery pulse (or AC kick) on primary, centre-zero galvanometer on secondary — kick direction gives dot correspondence.

![Figure B.17: L17 schematic: transformer ratio test (a) and polarity pulse test (b)](../06_BOOK_ASSETS/figures/lab17_l17_polarity_ratio.png)

**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac isolated; DC supply 6 V pulse with push-switch; centre-zero galvanometer 0–50 µA class or LED polarity kit.
**Theory link.** Chapter 8, Sections 8.1 to 8.2 and Section 8.7.4 (polarity marks).
**Procedure.** Ratio: energise primary at reduced voltage; measure both voltages; `a = V1/V2`.
Polarity (AC method): join one primary terminal to one secondary terminal; apply small AC; compare voltage across the unjoined pair sum/difference to identify dotted terminals.
**Observations.** Tables: applied voltage, both winding voltages, joined-pair voltages.
**Calculations.** `a` from voltages. Polarity conclusion with terminal sketch.
**Precautions.** Reduced voltage only. Treat both windings as live. Discharge after tests.
**Viva.** Why do parallel-operation transformers need known polarity? What does the dot mean?

## B.18 Error analysis, uncertainty propagation and graph discipline

### writing the laboratory report

A report is assessed in fixed order: aim, apparatus, theory in two lines, circuit, procedure, observations table (raw readings, no erasures), calculations, graph, result, sources of error, precautions. Results must state numbers with units. "Thevenin voltage measured 4.79 V against 4.80 V predicted" is a result. "Experiment verified" is not.

Tabulate before calculating; calculate before graphing. Calibration records (meter class, range) belong in the apparatus list. Photograph bench wiring before energising; the photograph defends the procedure later. Sign-off viva questions sample any line of the report. Own every number. Worked examples in this appendix provide the predicted values for bench comparison.

### error analysis at the bench

**Worked Example B.8 — percentage error.**

**Problem:** True supply 5 V; bench meter reads 4.90 V. Find the signed percentage error of the reading.

**Solution:**

1. `Error: 4.90 − 5 = −0.10 V`.

2. `Percentage: −0.10/5 × 100 = −2%`.

3. Full-scale accuracy class dominates such discrepancies.

4. Zero error: subtract the zero reading from every observation.

5. Loading error: a 10 kΩ/V analog meter on a high-resistance node drags voltage down.

6. Reduce it with higher-resistance meters or buffer amplifiers.

7. Repeat readings scatter randomly; averaging suppresses random error only.

8. Systematic error (wrong range factor, probe attenuation ×10 forgotten) survives averaging.

9. Check probe switch positions before blaming physics. Everyone has.

**Engineering check:** Significant figures: report to the finest reliable digit, one guard digit beyond. ✓

### graph conventions

Label both axes with quantity and unit, every time. Choose scales starting at zero unless the range forbids it. Plot points as small circles; never hide raw points behind the fitted line. Straight-line fits pass by eye through the cloud centroid. Slope and intercept get physical units and meanings stated in text.

Resonance curves (L7) plot current against frequency, peak marked. Charge curves (L5) fit exponential shape; linearise via logarithms when required. Saturation curves (transformer magnetisation, L8) show the knee honestly; do not force straight lines. Graph title states experiment identity for filing. Poorly labelled graphs are the commonest report defect in laboratory work.

### pre-lab preparation checklist

1. Write the aim in one sentence.
2. Predict values from the chapter theory and worked examples before touching components.
3. List apparatus with ranges and ratings.
4. Sketch the circuit with component values pre-filled.
5. Note hazards specific to this experiment (rotating shaft, inductive kick, 230 V rails).
6. Prepare blank observation tables with units in headers.
Predictions turn bench surprises into learning instead of confusion. When measured and predicted disagree beyond error budget, stop and diagnose. Most bench faults are wiring faults. Trace continuity before substituting parts. Component failure is rarer than connection failure by an order of magnitude.

### uncertainty statements

Report results as value ± uncertainty with the basis named: meter class, tolerance stack, repeat scatter. Example phrasing: "4.79 V ± 0.10 V (class-1 meter, 10 V range, full-scale basis)". Full-scale accuracy basis (Section 12.5.1 error language) converts class percent into absolute volts at the range in use, not at the reading.

Repeat readings scatter; their standard deviation estimates random uncertainty. Systematic terms dominate student benches usually. Significant figures follow from the uncertainty digit: round the value to match. Viva questions probe whether stated uncertainties are decorous or decorative. Honest uncertainty is a professional signature, not an admission of weakness.

### repeat readings and mean

**Worked Example B.9 — five readings of one voltage.**

**Problem:** Bench readings: 4.78, 4.80, 4.79, 4.81, 4.79 V. Find the mean and standard deviation of the five readings.

**Solution:**

1. `Mean: (4.78 + 4.80 + 4.79 + 4.81 + 4.79)/5 = 23.97/5 = 4.794 V`.

2. Scatter (range) is 0.03 V; standard deviation ≈ 0.0114 V class.

3. Report: `4.794 V` with scatter noted, rounded to the uncertainty digit as `4.79 ± 0.02 V` style (uncertainty statements).

4. Averaging suppresses random scatter as `1/√N`; it does nothing for systematic class error (Worked Example B.8 percentage-error method; Section 12.5.1 error language).

5. Distinguish the two error families in every report's error section. State the distinction explicitly in every report.

**Engineering check:** Outliers beyond three scatter-widths invite remeasurement, not silent deletion. ✓

### report prediction columns

Observation tables in Appendix B carry predicted and measured columns side by side wherever predictions are made (Section B.0 report discipline). Discrepancy analysis names the dominant error family: loading (Example B.2), tolerance, class accuracy, or wiring. Rewiring between prediction and measurement invalidates the comparison; photograph final wiring (Extended study: writing the laboratory report) before energising. Viva defence rehearses from the two columns: theory predicted, bench confirmed within named uncertainty.

### Uncertainty propagation (root-sum-square)

When a result combines measured quantities, uncertainties combine too. For `y = f(x1, x2,...)`, the standard (root-sum-square) propagation is

```
δy = √[ Σ (∂y/∂x_i · δx_i)² ]
```

Two fractional rules cover most bench formulae (independent errors):

- **Quotient/product** (`R = V/I`, `P = VI`): `(δy/y)^2 = (δx1/x1)^2 + (δx2/x2)^2` — relative uncertainties add in quadrature.
- **Power** (`P = I^2R`): the exponent multiplies the relative uncertainty: `δP/P = √[(2·δI/I)^2 + (δR/R)^2]`.

**Worked bench example.** `V = 5.00 ± 0.05 V` (1.00%), `I = 0.100 ± 0.002 A` (2.00%). `R = V/I = 50.0 Ω`; `δR/R = √(1.00^2 + 2.00^2)% = 2.24%`; `δR = 1.12 Ω`. Report `R = 50.0 ± 1.1 Ω` — and note the current meter, not the voltmeter, dominates the uncertainty budget. **Common trap:** adding uncertainties linearly (1% + 2% = 3%) overstates independent errors; and quoting `R = 50 Ω` from 3-figure meters invents precision the bench never had.


## B.19 Viva bank (rapid revision)

- State KCL and KVL in one sentence each.
- When is superposition invalid? (Nonlinear elements present.)
- Why is `R_th` by deactivation wrong with dependent sources?
- Give `f0` and `Q` formulas for series resonance.
- Star-delta starting: current ratio and torque ratio?
- OC test versus SC test: what does each measure?
- Energy meter constant units?
- What happens if field circuit of a running shunt motor opens?
- Why does a single-phase induction motor need a starting aid?
- Thermocouple or moving-iron: which reads AC directly and why?

### Viva strategy — viva strategy

Expect: principle in one line, formula meaning, why this instrument, what changes if a component changes, safety rule for this bench. Answer with a number whenever one exists. "The time constant doubles" beats "it changes". Connect each experiment backward: L4 uses Chapter 2; L7 uses Chapter 5; L11 uses Chapter 10.

Section B.18 rapid bank drills the recurring ten questions. Admit uncertainty precisely ("unmeasured; would use...") rather than bluffing. Method narration — how you would measure an unknown quantity — is part of the report. Keep the report open; referencing your own table is professional, not weak.

### Viva strategy — viva opening moves

Expect the first question on aim-in-one-sentence (Section B.0 report discipline). Rehearse it. Second: "what happens if R doubles?" — answer with the formula consequence, then the bench consequence. Third: safety rule specific to this bench (Section B.0). Rotating, high-voltage and inductive-kick benches each own one. Close every answer with a number or a stated uncertainty. Numbers end arguments; adjectives do not.

# Appendix C — Formula Handbook and Solved Answer Key

Handbook half; problem answers are original and were computed with Python (sympy/cmath) before writing.

## C.0 How to use this appendix

Part 1 collects every formula in the book, chapter by chapter. Part 2 keys every end-of-chapter problem. Work problems from the chapter statements first. Use this appendix to check method and units, not to replace attempts.

## C.1 Formula handbook by chapter

### Chapter 0 — Toolkit
- Complex: `M=√(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`. (angle by the four-quadrant rule when `a<0`)
- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`. (two unknowns only, `D≠0`; Gaussian elimination beyond 2×2)
- First order: `x(t)=x_final+(x0-x_final) e^(-t/τ)`. Charge `q=∫ i dt`; energy `w=∫ p dt`. (linear constant-coefficient; τ derived in Ch.3, shape only here)
- Second order: `α` vs `ω0`; `ωd=√(ω0^2-α^2)` when underdamped (`α<ω0`).

### Chapter 1 — DC laws
- `v=iR`, `G=1/R`, `R=ρl/A`, `R2=R1[1+α(T2-T1)]`. (linear resistor, fixed temperature for `v=iR` and `G=1/R`; `α` form valid near the reference temperature)
- Series `R_eq=ΣR`. Parallel `G_eq=ΣG`, two-branch `R1 R2/(R1+R2)`. (linear resistors, DC or resistive AC magnitudes)
- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`. (unloaded divider — no load current drawn from the tap; two linear branches)
- Power forms `P=VI=I^2 R=V^2/R`. Energy `w=Pt` (steady DC, or cycle-averaged AC with rms values).

### Chapter 2 — Theorems
- Superposition: independent sources one at a time; powers never superpose. (linear networks only; dependent sources stay in every sub-circuit)
- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`. (linear one-port; `Rth` by test source when dependent sources make `Voc/Isc` indeterminate)
- Max power: `RL=Rth`, `P_max=Vth^2/(4 Rth)`. (resistive DC Thevenin source; conjugate match `ZL=Zth*` for AC)
- Source transform: `V` series `R` equals `V/R` parallel `R`. (terminal equivalence only — internal power and efficiency change)
- Delta to star divide by 3 (balanced). Star to delta multiply by 3. (balanced groups only; unbalanced uses the corner-product form)
- Unbalanced Δ→Y: `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(sum)`, `ZC = ZCA·ZBC/(sum)` — corner products over the perimeter sum (Chapter 2, Worked Example 2.11).

### Chapter 3 — Transients
- Continuity: `v_C` and `i_L` cannot jump. (non-degenerate circuits with finite power; degenerate capacitor/inductor loops obey `q`/`λ` conservation instead)
- RC: `τ=RC`. RL: `τ=L/R` (R = Thevenin resistance at the element, independent sources killed, dependent sources alive).
- Series RLC: `α=R/(2L)`, `ω0=1/√(LC)`. Parallel RLC: `α=1/(2RC)`, `ω0=1/√(LC)`. (source-free natural response)
- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`. (boundary `α=ω0` between ringing and creeping)

### Chapter 4 — Sinusoidal steady state
- Sine values: `Vrms=Vm/√(2)`, `Vavg=2Vm/π`, form factor 1.1107, peak factor 1.4142.
- `Z_R=R`, `Z_L=j ω L`, `Z_C=-j/(ω C)`, `X_L=2 π f L`, `X_C=1/(2 π f C)`. (single-frequency sinusoidal steady state, cosine-reference RMS phasors)
- Series `Z=R+j(X_L-X_C)`. Parallel: add admittances `Y=1/Z` with signed susceptance `Y=G+jB`, `B_C=+ωC`, `B_L=−1/(ωL)`. (one frequency at a time; never mix phasors across frequencies)
- `pf=cos(φ)`, lagging inductive, leading capacitive. (sinusoidal single-frequency; `φ` = voltage angle minus current angle)

### Chapter 5 — Power and resonance
- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`. (sinusoidal steady state, passive sign convention; `Q` positive inductive)
- Complex power `S=V I* = P+jQ`. (RMS phasors, passive sign convention)
- Correction: `Q_C=P(tan(φ1)-tan(φ2))`, `C=Q_C/(ω V^2)`. (parallel capacitor at fixed load voltage and frequency; linear load)
- Resonance `f0=1/(2 π √(LC))`. Series `Q0=(1/R) √(L/C)`, `BW=f0/Q0`. (series RLC; practical parallel tank anti-resonates exactly at `fp` with `Z=L/(RC)`)
- Parallel `Q_p=R_p/√(L/C)`. (`R_p` = equivalent parallel loss resistance across the tank)

### Chapter 6 — Three phase
- Star: `V_L=√(3) V_ph`, `I_L=I_ph`. Delta: `V_L=V_ph`, `I_L=√(3) I_ph`. (balanced sinusoidal three-phase only)
- Balanced `P=√(3) V_L I_L cos(φ)=3 V_ph I_ph cos(φ)`. (balanced sinusoidal load; instantaneous total power is constant)
- Two wattmeters: `W1+W2=P` (any 3-wire load, Blondel); `tan(φ)=√(3)(W2-W1)/(W1+W2)` (balanced sinusoidal only).

### Chapter 7 — Magnetics
- `B=μ H`, `μ=μ0μr`, `μ0=4π×10^-7`. (linear unsaturated material; `μr` constant)
- `L=N^2 μ A/l`. Stored energy `(1/2) L i^2`. (closed uniform core, linear, no gap/fringing)
- Coupling `M=k √(L1 L2)`, `k≤1`. Aiding `L1+L2+2M`; opposing `L1+L2−2M`. (linear; signs by dot convention)

### Chapter 8 — Transformers
- EMF `E=4.44 f Φ_m N`. Ratio `E1/E2=N1/N2=a`. (sinusoidal flux, same Φ in both windings)
- OC test: `R_c=V^2/Pc`. SC test: `R_eq=Psc/Isc^2`, `Zeq=Vsc/Isc`. (OC at rated V/f; SC at rated current)
- Regulation approx `R% cos(φ) ± X% sin(φ)`. (linearised; exact phasor check at high %Z)
- Efficiency `η=Pout/(Pout+Pcore+x^2 Pcu_FL)`. Max at `x^2 Pcu_FL=Pcore`. (`x` = load fraction; core loss constant at rated V)

### Chapter 9 — DC machines
- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`. (mutually perpendicular `B`, `i`, `v`)
- Generator `Eg=(P/A) Φ Z N/60`. (`Φ` per pole; `A` parallel paths as wound)
- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`. (`Eb=kΦω` at constant flux)

### Chapter 10 — Induction motors
- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`. (running slip definition)
- `Pcu_r=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω_s`. (exact split; torque divides by synchronous speed)
- Star start: line current and torque each 1/3 of DOL values. (delta-run motor)

### Chapter 11 — Synchronous and special
- `f=PN/120`, `N=120f/P`. (locked synchronous speed)
- Stepper: `θs = 360°/(N_states × Nr)` full-step. (count excitation states: VR `N_states=m`; hybrid bipolar/unipolar `N_states=2m` as named — datasheets vary)
- Synchronous phasor: `Ef = V + j Ia Xs` (generator convention; round rotor, saturated `Xs` at the operating point, `Ra` neglected)
- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`. (round rotor; salient adds `(3V^2/2)(1/Xq−1/Xd)sin2δ`)

### Chapter 12 — Measurements and safety
- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`. (movement FSD current/voltage as rated)
- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`. (sinusoidal; `K` in rev/kWh)
- Protection rating: above load current, below conductor damage current. (coordination inequality)

- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`. (null balance, linear ratio arms)
- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`. (TT-style parallel pair as drawn; TN-S metallic loop differs)

### Appendix A — Bridge constants
- Diode Si drop approx 0.7 V; LED approx 2 V. (mA bias region; colour-dependent for LED)
- Rectifier averages: half-wave `Vm/π`, full-wave `2Vm/π`. (ideal diodes, resistive load, no filter capacitor)
- BJT `IC=βIB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`. (forward active, emitter bypassed, `ro` neglected)
- Op-amp inverting gain `-Rf/Rin`. (negative feedback; output within rails minus headroom)

### Quick-check worked examples (formula handbook companions)

Each mini-example recomputes a handbook formula with fresh numbers, so the tables can never be misapplied silently. Compute along; the answer should match before you read the final line.

**QC1 — resistance and temperature (Chapter 1).**
Copper, 10 Ω at 20°C, α = 0.00393/°C, at 75°C: `R = 10[1 + 0.00393(55)] = 12.2 Ω`.

**QC2 — maximum power (Chapter 2).**
`Vth = 20 V`, `Rth = 8 Ω`: `Pmax = Vth^2/4Rth = 400/32 = 12.5 W` at `RL = 8 Ω`.

**QC3 — RL time constant (Chapter 3).**
`L = 0.5 H`, `R = 10 Ω`: `τ = L/R = 0.0500 s`. Current reaches 63.21 percent of final value in one τ.

**QC4 — series RL power (Chapter 4).**
`R = 30 Ω`, `XL = 40 Ω`, 230 V: `Z = 50 Ω`, `I = 4.6000 A`, `P = I^2R = 635 W`, pf = 0.6000 lagging.

**QC5 — resonance (Chapter 5).**
`L = 0.1 H`, `C = 25.3 µF`: `f0 = 1/(2π√(LC)) = 100 Hz`; with `R = 10 Ω`, `Q0 = 6.2832`, bandwidth `15.9155 Hz`.

**QC6 — balanced star power (Chapter 6).**
400 V line, `Zph = 16 + j12 Ω`: `Iph = 11.5 A`, `P = 3·Iph^2·16 = 6.4000 kW`.

**QC7 — gap inductance (Chapter 7).**
`N = 200`, `A = 5×10^-4 m^2`, `g = 1 mm`: `L = N^2μ0A/g = 0.0251 H` (0.0251 H unrounded).

**QC8 — transformer regulation (Chapter 8).**
R% = 5, X% = 8.6603, pf 0.8 lagging: `regulation ≈ 5(0.8) + 8.6603(0.6) = 9.1962%`.

**QC9 — DC machine torque (Chapter 9).**
`Eb = 220 V`, `Ia = 50 A`, 1500 rpm: `Pm = 11000 W`, `T = 11000/157.0796 = 70.0282 N·m`.

**QC10 — slip split (Chapter 10).**
`Pg = 10 kW`, `s = 0.04`: rotor copper `400 W`; mechanical `9600 W`.

**QC11 — alternator speed (Chapter 11).**
8 poles, 50 Hz: `N = 120×50/8 = 750 rpm`.

**QC12 — illuminance (Chapter 12).**
400 cd at 4 m: `E = 400/16 = 25 lux`; at 8 m, `6.2500 lux`.

### Unit conversions worth memorising

- 1 HP (imperial) = 746 W. 1 kWh = 3.6 MJ.
- 1 mile = 1.609 km; 1 inch = 25.4 mm; 1 foot = 0.3048 m.
- Angular speed: rpm × 2π/60 = rad/s. 1500 rpm = 157.0796 rad/s.
- Frequency: ω = 2πf. 50 Hz ↔ 314.1593 rad/s.
- Temperature: °C to K adds 273.15. Resistance temperature law uses differences, so °C intervals equal kelvin intervals.
- φ angles: cos φ = P/S; sin φ = Q/S; tan φ = Q/P. Keep the power triangle beside every calculation.

### Formula selection heuristics

- "Maximum power to load" → Thevenin match (Chapter 2).
- "Initial current/voltage after switching" → continuity rules (Chapter 3).
- "Average power under sinusoid" → ½VmIm·cos(angle between them) or Vrms·Irms·cos (Chapter 4).
- "Sharply tuned / selective" → resonance Q and bandwidth (Chapter 5).
- "Balanced three-phase" → per-phase reduction, ×3 (Chapter 6).
- "Iron saturates / gap added" → reluctance with B-H check (Chapter 7).
- "Peak efficiency load" → losses equal condition (Chapter 8).
- "Torque at speed" → developed power divided by ω (Chapters 9-10).
- "Exact speed regardless of load" → synchronous relations (Chapter 11).
- "Meter range extension" → shunt/multiplier factors (Chapter 12).
Heuristic first, formula second, substitution third. That order prevents most avoidable errors.

### Quick-check conversions (second set)

**QC13 — horsepower to watts.** 5 HP motor input class: `5 × 746 = 3730 W`.
### Revision workflow

1. Read the chapter summary box aloud. Mark any line you cannot explain.
2. Re-derive that line from the handbook formula (Appendix C.1).
3. Solve one quick-check (QC) with the book closed.
4. Attempt the chapter problems; check against the answer key (C.2).
5. For numerical chapters, verify power balance or its analogue before moving on.
This loop converts reading time into assessment readiness efficiently. Formula memorisation without the QC drill decays within days; drilled routes persist.

### Independent cross-check habit

Every QC value above was computed twice by independent routes inside its chapter (density vs circuit energy, Vth vs short-circuit current, two torque divisions). Adopt the habit: any answer computed by a second route in the margin is nearly error-proof. Time spent checking one line beats re-deriving five.

### Error-pattern index

- Line/phase confusion → Chapter 6 clinic (Section 6.9).
- Continuity violations at t = 0+ → Chapter 3 clinic (Section 3.6).
- VA for W substitution → Chapters 4–5, 8 clinic.
- OC/SC test swap → Chapter 8 clinic (Section 8.8).
- Slip language on synchronous machines → Chapter 11 clinic (Section 11.4).
- CT secondary open-circuit → Chapter 12 clinic (Section 12.5.1).
Review the matching clinic before re-attempting failed problems. Clinics exist because errors repeat predictably.

### Pre-assessment checklist

- Can I state every symbol with units before computing? (Chapter 0)
- Did I choose series (impedance) or parallel (admittance) language deliberately? (Chapter 4)
- Does generated power equal absorbed power in my solution? (Chapter 2)
- Did I check saturation, stability margin, or thermal limit where relevant? (Chapters 7–10)
- Are answers in watts, vars and VA kept distinct? (Chapters 5, 8)
Tick each line against the matching chapter clinic. Prepared candidates rehearse the checklist, not just the formulae.

### Final revision circuit

1. Recompute QC1–QC13 closed-book; mark misses.
2. Re-read only the clinics matching each miss (error-pattern index).
3. Re-attempt the corresponding chapter problems (answer key C.2).
4. Verify one power balance and one energy audit by hand.
Answered drills persist; merely read ones decay. The circuit takes under an hour per chapter and compounds across the book.

### Cross-chapter constants worth keeping

- √2 = 1.4142 (rms conversions, √3 partner values)
- √3 = 1.7321 (three-phase geometry)
- ln2 = 0.6931 (half-lives: t½ = 0.6931τ)
- e⁻¹ = 0.3679 (one-time-constant landmarks)
- π = 3.1416 (ω = 2πf; 50 Hz → 314.1593 rad/s)
- 2π/60 = 0.1047 (rpm → rad/s: 1500 rpm = 157.0796 rad/s)
Constants carried to four decimals cost nothing and prevent rounding cascades in chained machine calculations.

### Completion checklist for the book

- Chapter 0 toolkit before Chapter 1 (no assumed prerequisites).
- Every chapter problems attempted against the C.2 answer key before reading solutions logic.
- Clinics reviewed after each problem set (error-pattern index).
- Appendix B experiments predicted before wiring (Appendix B bench-predictions and report-prediction-columns extended studies).
- Portal sims and quizzes used per chapter QR panels.
The book is engineered so that this checklist, followed honestly, substitutes for external coaching material.

### Index of worked examples by chapter

CH00: Worked Examples 0.1–0.14 (14). CH01: Worked Examples 1.1–1.15 (15). CH02: Worked Examples 2.1–2.13 (13). CH03: Worked Examples 3.1–3.15 (15). CH04: Worked Examples 4.1–4.15 (15). CH05: Worked Examples 5.1–5.13 (13). CH06: Worked Examples 6.1–6.11 (11). CH07: Worked Examples 7.1–7.11 (11). CH08: Worked Examples 8.1–8.12 (12). CH09: Worked Examples 9.1–9.12 (12). CH10: Worked Examples 10.1–10.9 (9). CH11: Worked Examples 11.1–11.10 (10). CH12: Worked Examples 12.1–12.13 (13). Appendix A: Worked Examples A.1–A.17 (17). Appendix B: Worked Examples B.1–B.9 (9). Appendix C: QC1–QC13 (13).

CH11: Worked Examples CH11.1–CH11.10 (10). CH12: Worked Examples CH12.1–CH12.13 (13). A: Worked Examples A.1–A.17 (17). B: Worked Examples B.1–B.9 (9). Appendix C: QC1–QC13 (13). Chapters 1–6 are numbered strictly sequentially in this edition; later chapters keep stable draft labels with gaps where drills were cut. Use find-on-page in the PDF for any value.


## C.2 Answer key (all values computed in Python before writing)

Authorship note: every problem statement in Chapters 0-12 and Appendix A is newly written for this book. Only standard problem archetypes (textbook-style quantities) are shared with the wider literature. Values below come from the chapter calculation scripts (sympy/cmath verified). Rounding policy: mathematically exact integers (pole counts, turns, steps, teeth) are printed as integers — quoting an exact integer as a decimal (e.g., `6.0000 poles`) is an error, full stop

### Chapter 0 problems
- **P0.1**: 13.7 - j37.6
- **P0.2**: 1 + j0
- **P0.3**: 60 degrees
- **P0.4**: (a) 35.36 V rms (b) 325.3 V peak
- **P0.5**: XL → ∞, XC → 0; series RC tends to pure R
- **P0.6**: undefined (0∠θ is the zero phasor at every θ)
- **P0.7**: 7.33 + j3.66 = 8.2 angle 26.5 deg
1. Formula: Add rectangular components, then convert: magnitude and angle from the sums.
2. Substitution: `6∠-40° = 4.60 - j3.86`; `8∠70° = 2.74 + j7.52`; sum `7.3324 + j3.6608 = 8.1955∠26.5°`
- **P0.8**: j5.0 = 5.0 angle 90.0 deg
1. Formula: Divide magnitudes, subtract angles: `10∠60° / 2∠-30°`.
2. Substitution: `= 5∠90° = j5.0`
- **P0.9**: x = 3.6, y = 2.6
1. Formula: Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.
2. Substitution: `x = (16×4 − 2×14)/10 = 3.6`; `y = (3×14 − 1×16)/10 = 2.6`
- **P0.10**: x = 2, y = 3
1. Formula: Determinant `D = 2×3 − 1×1 = 5`.
2. Substitution: `x = (7×3 − 11×1)/5 = 2`, `y = (2×11 − 1×7)/5 = 3`
- **P0.11**: resistance, Ω (ohm) — instance: 3 V / 2 A = 1.5 Ω
1. Formula: Dimensional identification: V/A = ohm, [M L² T⁻³ I⁻²] is resistance.
2. Substitution: instance: `3 V / 2 A = 1.5000 Ω`
- **P0.12**: 0.2867 Ω
1. Formula: `R = ρL/A` for a uniform conductor.
2. Substitution: `R = 1.72×10^-8×25/1.5×10^-6 = 0.2867 Ω`
- **P0.13**: 4.33∠27.3801°
1. Formula: Polar division: magnitudes divide, angles subtract: `13∠67.4° / 3∠40°`.
2. Substitution: `13/3 = 4.3333`; angle `67.4 − 40 = 27.3801°`
- **P0.14**: -80 V
1. Formula: `vL = L·di/dt` at `t = 0`: `di/dt(0) = −8×50 = −400 A/s`.
2. Substitution: `vL(0) = 0.2 × (−400) = −80.0 V`
- **P0.15**: x = 3.57, y = 2.14
1. Formula: Determinant `D = 2×3 − (−1)×1 = 7`; Cramer numerators `Dx = 5×3 − (−1)×10 = 25`, `Dy = 2×10 − 5×1 = 15`.
2. Substitution: `x = 25/7 = 3.5714`, `y = 15/7 = 2.1429`
- **P0.16**: 36.79% remains after one τ; 4.98% remains after 60 ms (3τ)
1. Formula: Remaining fraction after time `t` is `e^(−t/τ)`.
2. Substitution: `t = τ`: `e^-1 = 0.3679`; `t = 3τ`: `e^-3 = 0.0498`
- **P0.17**: α = 250.0 /s, ω₀ = 316 rad/s, ω_d = 194 rad/s; underdamped
1. Formula: Damped frequency `ωd = √(ω0^2 − α^2)`; underdamped when `α < ω0`.
2. Substitution: `ωd = √(316^2 − 250^2) = 193.65 rad/s < ω0` (underdamped)
- **P0.18**: |Z| = √(R² + (ωL)²), θ = tan⁻¹(ωL/R) (e.g. R = 3 Ω, ωL = 4 Ω: |Z| = 5 Ω)
1. Formula: Polar conversion of `R + jωL`: magnitude is the root-sum-square, angle its arctangent.
2. Substitution: `|Z| = √(9 + 16) = 5 Ω` for the instance; `θ = tan^-1(ωL/R)`
- **P0.19**: s = −100 (double root); critically damped
1. Formula: Roots of `s^2 + 2αs + ω0^2 = 0` are `s = −α ± √(α^2 − ω0^2)`; here `α = 100`, `ω0 = 100`.
2. Substitution: `s = −100 ± 0 = −100` (repeated root); `α = ω0` is the critical-damping boundary
- **P0.20**: transpose [[0, −2], [1, −3]]; det = 2; eigenvalues −1, −2
1. Formula: `det(sI − A) = s^2 − (trace A)s + det A`.
2. Substitution: trace `= −3`, det `= 0×(−3) − 1×(−2) = 2`; `s^2 + 3s + 2 = 0` gives `s = −1, −2`
- **P0.21**: ⟨x⟩ = 0.50, ⟨x⟩² = 0.25, ⟨x²⟩ = 0.34 (36% above ⟨x⟩²); ⟨x²⟩ enters I²R loss
1. Formula: `⟨x^2⟩ = (x1^2 + x2^2)/2` for equal halves; Jensen: `⟨x^2⟩ ≥ ⟨x⟩^2`.
2. Substitution: `⟨x⟩ = 0.5`; `⟨x^2⟩ = (0.04 + 0.64)/2 = 0.34`; loss uses `⟨x^2⟩` (Chapter 8)

### Chapter 1 problems

- **P1.1**: I = 4.0 A, P = 192.0 W
- **P1.2**: 1.72 ohm
- **P1.3**: 6.2 ohm
- **P1.4**: supply current → 12 A; load voltage → 0
- **P1.5**: positive (absorbed): p = +VI by the passive convention
- **P1.6**: 3.57 V
1. Formula: Loaded divider: the lower arm is the track section in parallel with the load.
2. Substitution: `Rlow = 2000∥10000 = 1670 Ω`; `V = 10×1670/(3000 + 1670) = 3.5714 V`
- **P1.7**: 6 A (4 Ω), 4 A (6 Ω), 2 A (12 Ω) (exact for the round-number network)
1. Formula: Parallel branches share one voltage; conductances add: `V = Itotal/Gtotal`.
2. Substitution: `G = 0.25 + 0.1667 + 0.0833 = 0.5000 S`; `V = 24 V`; branches `6.0000`, `4.0000`, `2.0000 A`
- **P1.8**: 16 V
1. Formula: Voltage divider over the 6 Ω piece: `24 × 6/(3 + 6)`.
2. Substitution: `24 × 6/9 = 16.0 V`
- **P1.9**: I = 0.8000 A; V6 = 4.8 V
1. Formula: Net emf around the loop: `12 − 4 = 8 V`; current `I = emf/Rtotal`.
2. Substitution: `I = 8/10 = 0.8000 A`; `V6 = 0.8000×6 = 4.8000 V`
- **P1.10**: VA = 15.5 V; VB = 6.36 V
1. Formula: Nodal equations at A and B (two unknowns, no supernode needed).
2. Substitution: `3VA − VB = 40` and `−VA + 4VB = 10` give `VA = 170/11 = 15.5 V`, `VB = 6.3636 V`
- **P1.11**: I = 2.31 A, VL = 46.2 V, Pcable = 4.26 W
1. Formula: Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I^2·Rcable`.
2. Substitution: `I = 48/20.8 = 2.3077 A`; `VL = 2.3077×20 = 46.1538 V`; `Pcable = 2.3077^2×0.8 = 4.2604 W`
- **P1.12**: i1 = 2.27 A, i2 = 0.4545 A
1. Formula: Mesh equations (both clockwise, shared 3 Ω): `5i1 − 3i2 = 10` and `−3i1 + 4i2 = −5` (mesh-2 source opposes clockwise travel — a drop).
2. Substitution: from mesh 2, `i1 = (4i2 + 5)/3`; in mesh 1: `5(4i2+5)/3 − 3i2 = 10` gives `11i2 = 5`, `i2 = 0.4545 A`, `i1 = 2.2727 A`
- **P1.13**: VL = 11.4 V; IL = 1.89 A; PL = 21.5 W; η = 20.3%
1. Formula: Ladder reduction from the load end: `Rdown = 2 + 6 = 8 Ω`; parallel `8∥6 = 3.4286 Ω`; source current `Itot = 24/(2 + 3.4286)`.
2. Substitution: `Itot = 24/5.4286 = 4.4211 A`; shunt voltage `24 − 2×4.4211 = 15.2 V`; `IL = 15.2/8 = 1.8947 A`; `VL = 11.4 V`; `PL = VL·IL = 21.5 W`; `η = 21.5/(24 × 4.4211) = 20.3%` (the 6 Ω shunt and both 2 Ω arms take the rest).
- **P1.14**: I1 = Is·R2/(R1 + R2) (e.g. Is = 5 A, R1 = 6 Ω, R2 = 4 Ω: I1 = 2 A)
1. Formula: Parallel branches share voltage `V`: `I1 = V/R1`, `I2 = V/R2`, `Is = I1 + I2`; eliminate V.
2. Substitution: `V = Is·(R1R2/(R1+R2))`; `I1 = V/R1 = Is·R2/(R1+R2) = 5×4/10 = 2 A`
- **P1.15**: R = 52.9 Ω; P = 756 W (constant-R assumption)
1. Formula: `R = V^2/P` at rating; then `P = V^2/R` at 200 V.
2. Substitution: `R = 230^2/1000 = 52.9 Ω`; `P = 200^2/52.9 = 756 W`
- **P1.16**: d = 0.5917 mm
1. Formula: `R = ρL/A` gives `A = ρL/R`; diameter from `A = πd^2/4`.
2. Substitution: `A = 1.1×10^-6×2/8 = 2.75×10^-7 m^2`; `d = √(4A/π) = 0.5917 mm`
- **P1.17**: load +45 W absorbed, source −45 W absorbed; sum 0
1. Formula: Loop current `I = 15/5 = 3 A`; load absorbs `I^2R`; source absorbs `−15I` (delivering).
2. Substitution: `P_load = 9×5 = 45 W`; `P_source(absorbed) = −15×3 = −45 W`; sum `0`
- **P1.18**: i = 96 mA, v_load = 7.49 V
- **P1.19**: 2.5 mm²: Rₗₒₒₚ = 0.206 Ω, drop 0.72%, heating 13.2 W (1.5 mm² fails drop at 1.20%)
### Chapter 2 problems

- **P2.1**: I = 1.33 A, V_load = 13.3 V
- **P2.2**: 1.0 A
- **P2.3**: I_N = 6.0 A in parallel with 3 ohm
- **P2.4**: ideal voltage source Vth; Isc = Vth/Rth → ∞ (bounded only by real source resistance)
- **P2.5**: dependent sources are part of the network (linearity is preserved only with them present in each sub-problem)
- **P2.6**: Vth = 24.0 V, Rth = 6.0 Ω
1. Formula: Open-circuit (removable 3 Ω load removed): `Vth = 24 V` (no current in the 6 Ω feed, so no drop); `Rth = 6 Ω` (source shorted, load removed).
2. Substitution: `Vth = 24.0 V`, `Rth = 6.0 Ω` (check: load current `24/(6+3) = 2.6667 A`)
- **P2.7**: Vth = 4.5 V, Rth = 1.5 Ω
1. Formula: Open circuit KCL at A gives Vth; test-source conductance sum gives Rth (source shorted).
2. Substitution: `VA(1/6 + 1/4 + 0.25) = 18/6 = 3` gives `VA = 4.5 V`; `Rth = 1/(0.6667) = 1.5 Ω`
- **P2.8**: 20.0 V
1. Formula: Divider: `V = 30 × 6/(3+6)`.
2. Substitution: `V = 20.0 V`
- **P2.9**: 6.0 V
1. Formula: Single-source divider: `V = 9 × 4/(2+4)`.
2. Substitution: `V = 6.0 V`
- **P2.10**: 30 ohm per arm
1. Formula: Balanced star→delta: each delta branch is three times a star arm.
2. Substitution: `3 × 10 = 30 Ω` per arm
- **P2.11**: 8.57 V
1. Formula: Nodal: `(VA − 12)/2 + (VA − 6)/1 + VA/4 − 3 = 0`.
2. Substitution: `VA(0.5 + 1 + 0.25) = 6 + 6 + 3 = 15`; `VA = 15/1.75 = 8.5714 V`
- **P2.12**: VA = 10.5 V
1. Formula: Superposition — each source alone with the other shorted; `VA = VA1 + VA2`.
2. Substitution: `VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5 V`
- **P2.13**: forward V2 = 6.4 V; reverse V1 = 2.46 V; Zt = 4 Ω both ways
1. Formula: Forward: input `8/(1+4) = 1.6 A`, output `1.6×4 = 6.4 V`. Reverse: input `8/(9+4)` A, output `8×4/13 = 2.4615 V`. Transfer impedance (shared arm) is 4 Ω both ways.
2. Substitution: forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`
Note: voltage gains differ (0.8000 forward, 0.3077 reverse); reciprocity equates transfer impedances, not voltage gains.
- **P2.14**: Pₘₐₓ = 4.5 W at R_L = 8 ohm
1. Formula: Maximum power transfer: `RL = Rth`; `Pmax = Vth^2/(4·Rth)`.
2. Substitution: `Pmax = 144/32 = 4.5 W` at `RL = 8 Ω`
- **P2.15**: V_A = 7.06 V
1. Formula: KCL at A: `(VA−15)/5 + VA/10 + VA/8 = 0`, so `VA·(1/5+1/10+1/8) = 15/5`.
2. Substitution: `VA = 3/0.425 = 7.0588 V`
- **P2.16**: VA = 8.18 V, VB = -1.82 V
1. Formula: Supernode: `VA − VB = 10` and combined KCL `(VA − 12)/3 + VA/5 + VB/5 = 0`.
2. Substitution: `VA(1/3 + 2/5) = 12/3 + 10/5 = 6`; `VA = 8.1818 V`, `VB = −1.8182 V`
- **P2.17**: Rth = -10 Ω (Voc = Isc = 0; ratio 0/0 undefined)
1. Formula: Test source: `itest = vtest/10 − 0.2·vtest`; `Rth = vtest/itest`.
2. Substitution: `itest = −0.1·vtest`; `Rth = −10 Ω` (negative resistance: the dependent source delivers power)
- **P2.18**: RL = Rth (derivative zero at RL = Rth; e.g. Vth 20 V, Rth 2 Ω: PL,max = 50 W)
1. Formula: `dPL/dRL = 0` on `Vth^2·RL/(Rth+RL)^2` gives `(Rth+RL)^2 − 2RL(Rth+RL) = 0`, i.e. `RL = Rth`.
2. Substitution: `PL,max = Vth^2/(4Rth) = 400/8 = 50.0 W` at `RL = Rth`
- **P2.19**: RL = 18 Ω; P = 18 W
1. Formula: Efficiency `η = RL/(RL + Rth) ≥ 0.9` gives `RL ≥ 9·Rth = 18 Ω`; power `PL = Vth^2RL/(Rth+RL)^2`.
2. Substitution: `PL = 400×18/20^2 = 18.0 W`
- **P2.20**: i1 = 2.35 A, i2 = 0.5882 A
1. Formula: Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent source opposes clockwise mesh-2 travel — a drop).
2. Substitution: `−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`
- **P2.21**: Vth = 5.56 V, Rth = 2.22 Ω, I_load = 0.769 A
- **P2.22**: Zin = 2.50 Ω, gain = 0.400, V2 = 4.80 V, I1 = 4.80 A
### Chapter 3 problems

- **P3.1**: 0.5413 A
- **P3.2**: 7.59 V
- **P3.3**: 0.8647 (86.47%)
- **P3.4**: vC(0+) = vC(0-); vC(∞) = 0 (source-free discharge)
- **P3.5**: 9 J (all dissipated in R)
- **P3.6**: 4.32 V
1. Formula: Charging from zero: `vC(t) = Vs(1 − e^(−t/RC))`, `τ = RC`.
2. Substitution: `τ = 1000 × 10^-5 = 10 ms`; `vC(20 ms) = 5(1 − e^-2) = 4.3233 V`
- **P3.7**: 0.4852 A
1. Formula: Source-free decay: `i(t) = I0·e^(−t/τ)`, `τ = L/R`.
2. Substitution: `τ = 0.1/10 = 10 ms`; `i(5 ms) = 0.8·e^-0.5 = 0.4852 A`
- **P3.8**: 9.057 V
1. Formula: Step response between limits: `vC = V∞ + (vC0 − V∞)e^(−t/τ)`.
2. Substitution: `τ = 2000 × 50×10^-6 = 0.1 s`; `vC(τ) = 12 − 8e^-1 = 9.057 V`
- **P3.9**: 2.53 A
1. Formula: Current rises to `V/R`: `i(t) = (V/R)(1 − e^(−t/τ))`, `τ = L/R`.
2. Substitution: `τ = 0.3/6 = 0.05 s`; `i(τ) = 4(1 − e^-1) = 2.5285 A`
- **P3.10**: s1 = -20.1 /s, s2 = -4980 /s
1. Formula: `s^2 + 2αs + ω0^2 = 0` with `α = R/2L = 2500`, `ω0^2 = 100000`.
2. Substitution: `s = −2500 ± √(2500^2 − 100000) = −2500 ± 2480` giving `−20.1` and `−4980 /s`
- **P3.11**: 3.16 V
1. Formula: `τ = RC = 0.01 s`; `vC = 5(1 − e^(−t/τ))` at `t = τ`.
2. Substitution: `5(1 − e^(−1)) = 3.1606 V`
- **P3.12**: s² + 200s + 100000 = 0; roots -100 ± j300 /s (underdamped)
1. Formula: `det(sI − A) = s^2 + (R/L)s + 1/(LC)` with `A = [[0, 1/C],[−1/L, −R/L]]`.
2. Substitution: `s^2 + 200s + 100000 = 0`; `s = −100 ± √(10000 − 100000) = −100 ± j300`
- **P3.13**: α = 200.0, ω₀ = 316 rad/s, ω_d = 245 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (α < ω0: underdamped).
2. Substitution: `α = 40/0.2 = 200 /s`; `ω0 = 316 rad/s`; `ωd = 245 rad/s`
- **P3.14**: α = 200.0, ω₀ = 1000 rad/s, ω_d = 980 rad/s; underdamped
1. Formula: Parallel RLC: `α = 1/(2RC)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (underdamped).
2. Substitution: `α = 1/(2×250×10^-5) = 200 /s`; `ω0 = 1000 rad/s`; `ωd = 980 rad/s`
- **P3.15**: τ = 0.4700 s, i0 = 2.4 mA, vC(0.5) = 8.28 V
1. Formula: `τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.
2. Substitution: `τ = 10000×47×10^-6 = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`
- **P3.16**: A = -0.5 A
1. Formula: Underdamped current `i(t) = e^(−αt)(C1·cos ωdt + A·sin ωdt)`. With `i(0) = 0` the cosine coefficient vanishes (`C1 = 0`); `A = −0.5 A` is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.
2. Substitution: With vC0 = 15 V in the Example 3.7 circuit, `A = -0.5 A`
- **P3.17**: i(t) = 3 - 2e⁻²⁰ᵗ A; tau = 0.0500 s, Iss = 3 A
1. Formula: Complete response `i = Iss + (i0 − Iss)e^(−t/τ)`, `τ = L/R`.
2. Substitution: `Iss = 24/8 = 3 A`; `τ = 0.4/8 = 0.05 s`; `i = 3 − 2e^(−20t) A`
- **P3.18**: i(t) = i(0)e^(−t/τ), τ = L/R (e.g. L = 0.1 H, R = 10 Ω: τ = 0.0100 s)
1. Formula: Separate variables: `di/i = −(R/L)dt`; integrate with `i(0+) = i(0−)`.
2. Substitution: `ln i = −(R/L)t + const`; `τ = 0.1/10 = 0.0100 s` is the 63.2% decay time
- **P3.19**: R = 179 Ω
1. Formula: Critical: `α = ω0`, i.e. `R = 2√(L/C)`.
2. Substitution: `R = 2√(0.2/25×10^-6) = 2√8000 = 178.8854 Ω`
- **P3.20**: Rseen = 2857 Ω, τ = 28.6 ms
- **P3.21**: i = 1.333 A each; lost 0.0667 J of 0.200 J
### Chapter 4 problems

- **P4.1**: 120.2082 V
- **P4.2**: 15.708 ohm
- **P4.3**: 159 ohm
- **P4.4**: I = 6.0 A, in phase (0 deg)
- **P4.5**: series RL → R (pure resistance); series RC → ∞ (capacitor opens)
- **P4.6**: leads by 90°; Q absorbed is negative (delivers vars)
- **P4.7**: |Z| = 40.0 ohm, I = 2.5 A, pf = 0.6 lagging
1. Formula: `Z = R + jXL`; `|Z| = √(R^2+XL^2)`; `I = V/|Z|`; `pf = R/|Z|` (lagging).
2. Substitution: `|Z| = √(24^2+32^2) = 40.0 Ω`; `I = 2.5 A`; `pf = 0.6 lagging`
- **P4.8**: Z = 11.3137 angle -45.0 deg, I = 4.42 angle 45.0 deg
1. Formula: `Z = 8 + j(6−14) = 8 − j8`; `I = 50∠0°/Z`.
2. Substitution: `Z = 11.3137∠-45° Ω`; `I = 4.4194∠45° A`
- **P4.9**: 3.66 A
1. Formula: Pure inductor: `XL = 2πfL`; `I = V/XL`.
2. Substitution: `XL = 2π×50×0.2 = 62.83 Ω`; `I = 230/62.83 = 3.6606 A`
- **P4.10**: 3.61 A
1. Formula: Pure capacitor: `I = V·ωC`.
2. Substitution: `I = 230 × 2π×50 × 50×10^-6 = 3.6128 A`
- **P4.11**: Vrms = 141.4214 V, Vavg = 127 V
1. Formula: Sine averages: `Vrms = Vm/√2`; half-cycle average `= 2Vm/π`.
2. Substitution: `Vrms = 200/√2 = 141.4214 V`; `Vavg = 127.324 V`
- **P4.12**: I = 4.0 angle -53.1 deg A
1. Formula: `I = V/Z` with `Z = 15 + j20 = 25∠53.1° Ω`.
2. Substitution: `I = 100∠0°/25∠53.1° = 4.0∠-53.1° A`
- **P4.13**: I = 2.33∠72.3° A
1. Formula: `Z = 30 + j(31.4159 − 125.6637) = 30 − j94.2478 Ω`, `|Z| = 98.9 Ω`.
2. Substitution: `I = 230/98.9 = 2.3254 A` leading (capacitive) by `72.3°`
- **P4.14**: I = 19.7∠-24° A
1. Formula: Admittances add: `Y = 1/(3 + j4) + 1/(6 − j8) = 0.18 − j0.08 S`.
2. Substitution: `I = 100×Y`: magnitude `100×0.1970 = 19.7 A` at `−24°`
- **P4.15**: Vth = 60.9∠29.2° V, Zth = 2.66 + j1.48 Ω, I = 8.92∠42° A
1. Formula: Divider: `Vth = 120(3 + j4)/(9 + j4)`; `Zth = 6∥(3 + j4)`; then `I = Vth/(Zth + ZL)`.
2. Substitution: `Vth = 53.2 + j29.7 V`; `I = 6.6298 + j5.9669 A` (8.9195∠42°)
- **P4.16**: 159 Hz
1. Formula: Resonance: `f0 = 1/(2π√(LC))`.
2. Substitution: `f0 = 1/(2π√(0.1×10^-5)) = 159.1549 Hz`
- **P4.17**: VA = 50∠0° V
1. Formula: Nodal at A: `(VA − 100)/(10 + j10) + VA/20 + VA/(j20) = 0`; total admittance `0.1 − j0.1 S`.
2. Substitution: `VA = [100/(10 + j10)]/(0.1 − j0.1) = 50∠0° V`
- **P4.18**: θ = tan⁻¹[(ωL − 1/(ωC))/R]; at resonance θ = 0° (instance R = 30, ωL − 1/(ωC) = 40: θ = 53.1°)
1. Formula: `Z = R + j(ωL − 1/(ωC))`; angle from rectangular components; resonance zeroes the bracket.
2. Substitution: `tan^-1(40/30) = 53.1°` for the instance; resonance bracket `= 0`
- **P4.19**: C = 67.5 µF
1. Formula: Unity pf needs `ωL = 1/(ωC)`: `C = 1/(ω^2L)` at ω = 314.1593 rad/s.
2. Substitution: `C = 1/((314.1593)^2×0.15) = 67.5 µF`
- **P4.20**: P50 = 76.1 W, P100 = 3.19 W, total 79.3 W
- **P4.21**: peak asymmetric current 6.88 A at 8.61 ms (steady-state peak 4.93 A); source 230∠−90° V cosine-reference switched at voltage zero, τ = 10.0 ms
### Chapter 5 problems

- **P5.1**: 977.5 W
- **P5.2**: 159 Hz
- **P5.3**: 0 W for both (reactive only)
- **P5.4**: energy oscillates between L and C; the source supplies only the loss component through Rd
- **P5.5**: S = 5000 VA, pf = 0.6 lagging
1. Formula: `S = √(P^2+Q^2)`; `pf = P/S`, lagging for inductive Q.
2. Substitution: `S = √(3000^2+4000^2) = 5000 VA`; `pf = 0.6 lagging`
- **P5.6**: Q_C = 3000 var, C = 181 uF
1. Formula: Correction vars `QC = P·(tanφ1 − tanφ2)` with tanφ2 = 0 at unity; then `C = QC/(ω·V^2)`.
2. Substitution: `QC = 4000 × 0.75 = 3000 var`; `C = 181 µF`
- **P5.7**: Q0 = 5 (exact)
1. Formula: At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.
2. Substitution: `ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`
- **P5.8**: X_C = 67.7 ohm, I = 3.4 A
1. Formula: `XC = 1/(ωC)`; `I = V/XC`.
2. Substitution: `XC = 1/(2π×50×47×10^-6) = 67.7 Ω`; `I = 3.3961 A`
- **P5.9**: fp = 158 Hz, Rd = 500 Ω (exact at fp), Qp = 10
1. Formula: `f0 = 1/(2π√(LC))`; `Rd = L/(RC)`; `Qp = Rd/√(L/C)`.
2. Substitution: `f0 = 159.1549 Hz`; `Rd = 0.05/(5×20×10^-6) = 500 Ω`; `Qp = 500/50 = 10`
- **P5.10**: Qc = 3460 var; C = 208 µF
1. Formula: `Qc = P(tanφ1 − tanφ2)`; `C = Qc/(ωV^2)`.
2. Substitution: `tanφ1 = 1.0202`, `tanφ2 = 0.3287`; `Qc = 5000×0.6915 = 3460 var`; `C = 208 µF`
- **P5.11**: Q0 = 8 (exact)
1. Formula: `Q = f0/BW`.
2. Substitution: `Q = 200/25 = 8.0`
- **P5.12**: 31.8 Hz
1. Formula: Bandwidth `Δf = f0/Q` using the P5.8 resonant frequency and quality factor.
2. Substitution: `Δf = 159.1549/5 = 31.831 Hz`
- **P5.13**: 100.0 V
1. Formula: At resonance the inductor voltage magnifies: `VL = Q·V`.
2. Substitution: `VL = 5 × 20 = 100.0 V`
- **P5.14**: 159 Hz (same LC product 1.0e-6 as P5.2)
1. Formula: `f0 = 1/(2π√(LC))`; compare the LC product with P5.3.
2. Substitution: `f0 = 1/(2π√(0.2×5×10^-6)) = 159.1549 Hz` (same LC product 10⁻⁶ as P5.3)
- **P5.15**: I_before = 61.5 A, Q_C = 10000 var
1. Formula: Before: `I = P/(V·pf)`. Correction vars to unity: `QC = P·tanφ` with `tanφ = 1` at pf 0.7071.
2. Substitution: `I = 10000/(230 × 0.7071) = 61.5 A`; `QC = 10000 var`
- **P5.16**: pmax = P + |S|, pmin = P − |S| (instance P = 120, Q = 160: 320 W / −80 W)
1. Formula: Regroup sinusoidal terms: oscillation amplitude `√(P^2 + Q^2) = |S|` about mean P.
2. Substitution: `120 ± 200` gives `320.0 W` and `−80.0 W` for the instance
- **P5.17**: C = 2530 pF
1. Formula: `C = 1/((2πf0)^2·L)`.
2. Substitution: `C = 1/((2π×10^6)^2×10×10^-6) = 2530 pF`
- **P5.18**: C = 0.539 µF, Rd = 43.6 kΩ
- **P5.19**: exact |H| = 0.0995 (−20.0 dB), phase −84.3°; asymptote −20 dB (one decade past fc)
- **P5.20**: ω0 = 3160 rad/s, ζ = 0.0999, Q0 = 5.00; peaks (ζ < 1/√2): ω_peak = 3130 rad/s, |H|max = 5.03 (+14.0 dB)
- **P5.21**: asymptotes meet at −18.06 dB; exact |H(f0/10)| = −37.98 dB (asymptote −38.06 dB)
### Chapter 6 problems

- **P6.1**: 416 V
- **P6.2**: Iₚₕ = 10.0 A
- **P6.3**: 3980 W
- **P6.4**: W1 (R-line): cos(30° + 60°) = cos90° = 0
- **P6.5**: 0 A (three equal phasors 120° apart sum to zero)
- **P6.6**: 18.3 kW
1. Formula: Balanced three-phase power: `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 415 × 30 × 0.85 = 18.3 kW`
- **P6.7**: P = 4800 W, φ = 40.9°, pf = 0.7559 lagging
1. Formula: Sum `W1 + W2 = P`; `tanφ = √3(W2 − W1)/(W1 + W2)` (W2 is the larger, B-line meter).
2. Substitution: `tanφ = √3×2400/4800 = 0.8660`; `φ = 40.9°`; `pf = cosφ = 0.7559`
- **P6.8**: 13.9 A
1. Formula: Delta branch current `Iph = VL/R`; line current `IL = √3·Iph`.
2. Substitution: `IL = √3 × 400/50 = 13.9 A`
- **P6.9**: 17.3 kVA
1. Formula: Apparent power `S = √3·VL·IL`.
2. Substitution: `S = √3 × 400 × 25 = 17.3 kVA`
- **P6.10**: 17.3 kVA
1. Formula: Open-delta capacity is `√3` times one unit rating (0.5774 = 1/√3 of the 30 kVA closed bank, or 0.866 of the two surviving units' 20 kVA total).
2. Substitution: `√3 × 10 = 17.3 kVA`
- **P6.11**: IN = 5 A
1. Formula: Neutral current is the phasor sum `IA + IB + IC` (with sign by the chosen reference direction).
2. Substitution: `(10 − 5 − j8.6603) + (−2.5 + j4.3301) = 2.5 − j4.3301`; magnitude `5.0000 A`
- **P6.12**: VNn = 46∠−60° V
1. Formula: `VNn = (VA/ZA + VB/ZB + VC/ZC)/(1/ZA + 1/ZB + 1/ZC)` with VA = 230∠0° etc.
2. Substitution: numerator `23 + 23∠−120° + 11.5∠120° = 5.75 − j9.9593`; divided by `0.25 S` gives `23 − j39.8 V = 46∠−60°`
- **P6.13**: 27.2 A in that phase conductor
1. Formula: Single-phase load on one phase: `I = P/(Vph·cosφ)` in that conductor.
2. Substitution: `I = 5000/(230 × 0.8) = 27.2 A`
- **P6.14**: W1 = 957 W, W2 = 7360 W, sum = 8310 W
1. Formula: Two-wattmeter readings (Section 6.4 convention, W1 on the R line): `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`.
2. Substitution: `φ = 53.1°`; `W1 = 8000·cos(83.1°) = 957 W`; `W2 = 8000·cos(-23.1°) = 7360 W`; sum `8310 W`
- **P6.15**: Iₚₕ = 36.2 A
1. Formula: Total power `P = 3·Vph·Iph·cosφ` (star), so `Iph = P/(3·Vph·cosφ)`.
2. Substitution: `Iph = 20000/(3 × 230 × 0.8) = 36.2 A`
- **P6.16**: VL = 398 V
1. Formula: `VRY = VR − VY = Vph(1.5 + j0.866) = √3·Vph∠30°`.
2. Substitution: `√3 × 230 = 398 V`
- **P6.17**: IL = 180 A
1. Formula: `P = √3·VL·IL·cosφ` solved for IL.
2. Substitution: `IL = 100000/(√3×400×0.8) = 180 A`
- **P6.18**: 7.86 kW and 19.86 kW; total 27.71 kW; bank 34.64 kVA
- **P6.19**: Z = 2.00 pu on the 100 MVA base; fault level 50.0 MVA; I_fault = 2.62 kA
- **P6.20**: V0 = 20∠−60° V, V1 = 210∠0° V, V2 = 20∠60° V; the earth-fault event is the zero-sequence (earth-return) component, with negative sequence braking induction rotors
- **P6.21**: VNn = 46∠−60° V; Ia = Ib = 8.43 A, Ic = 5.52 A; P = 4.06 kW
### Chapter 7 problems
- **P7.1**: H = 2000 A/m, B = 3.02 T (linear model; real core saturates well below this)
- **P7.2**: ℛ ≈ 2.0×10⁵ A-t/Wb (data carry 1–3 s.f.; unrounded calculator value 198944)
- **P7.3**: Req = 120000 A-t/Wb; φ = 5 mWb (exact for the stated round numbers)
- **P7.4**: aiding 0.19 H; opposing 0.11 H
- **P7.5**: 637 A-t
- **P7.6**: φ = 3.02 × 10⁻³ Wb (3.02 mWb), B = 0.7540 T
1. Formula: Reluctance of P7.2 core `ℛ = l/(μ0·μr·A)`; flux `Φ = F/ℛ`; `B = Φ/A`.
2. Substitution: `ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10^-3 Wb (3.0159 mWb)`; `B = 0.7540 T`
- **P7.7**: 0.6032 H
1. Formula: Inductance `L = N^2/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `L = 400^2 × 4π×10^-7 × 600 × 10^-3/0.2 = 0.6032 H`
- **P7.8**: M = 0.27 H
1. Formula: Mutual inductance `M = k·√(L1·L2)`.
2. Substitution: `M = 0.9 × √(0.2 × 0.45) = 0.27 H`
- **P7.9**: 1.0 T
1. Formula: Flux density `B = Φ/A`.
2. Substitution: `B = 2×10^-3/(2×10^-3) = 1.0 T`
- **P7.10**: φ = 0.0006702 Wb
1. Formula: Flux `Φ = N·I/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `Φ = 100 × 4π×10^-7 × 800 × 2×10^-3/0.3 = 0.0006702 Wb`
- **P7.11**: ℛ ≈ 9.9×10⁵ A-t/Wb
1. Formula: `ℛ = l/(μ0·μr·A)`.
2. Substitution: `0.3/(μ0×800×3×10^-4) = 9.95×10^5 ≈ 9.9×10^5 A-t/Wb`
- **P7.12**: Req ≈ 7.14×10⁴ A-t/Wb
1. Formula: `℘eq = ℘1 + ℘2`; `ℛeq = 1/℘eq`.
2. Substitution: `Req = 1/(1/100000 + 1/250000) = 71400 ≈ 7.14×10^4 A-t/Wb`
- **P7.13**: L = 0.0349 H (34.9 mH)
1. Formula: `L = N^2/(ℛi + ℛg)` with series reluctances.
2. Substitution: `ℛi = 7.96×10^5`, `ℛg = 9.95×10^5`; `L = 62500/1790493 ≈ 0.0349 H`
- **P7.14**: 0.11 H
1. Formula: Series opposition: `L = L1 + L2 − 2M` with L1, L2, M from P7.8.
2. Substitution: `L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`
- **P7.15**: H_gap ≈ 7.96×10⁵ A/m (gap dominates mmf)
1. Formula: In air `B = μ0·H`, so `H = B/μ0` — the gap takes almost all the mmf.
2. Substitution: `H = 1/(4π×10^-7) = 7.96×10^5 A/m`
- **P7.16**: k = 0.8
1. Formula: Coupling coefficient `k = M/√(L1·L2)`.
2. Substitution: `k = 0.12/√(0.09 × 0.25) = 0.8`
- **P7.17**: Φ = 3.75 mWb, L = 1.25 H, W = 1.41 J
1. Formula: `Φ = N·I/ℛ`; `L = N^2/ℛ`; `W = ½·L·I^2`.
2. Substitution: `Φ = 500×1.5/200000 = 3.7500 mWb`; `L = 500^2/200000 = 1.2500 H`; `W = 0.5×1.25×1.5^2 = 1.4063 J`
- **P7.18**: Leq = L1 + L2 + 2M (instance L1 = 0.1, L2 = 0.05, M = 0.02: 0.1900 H)
1. Formula: Series current i in both; total voltage `v = v1 + v2 = (L1 + M)i' + (M + L2)i'` by dots-aiding signs.
2. Substitution: `Leq = 0.1 + 0.05 + 2×0.02 = 0.1900 H` for the instance
- **P7.19**: N = 134 turns (134 ideal)
1. Formula: `L = N^2/ℛtotal` gives `N = √(L·ℛtotal)`; round up to whole turns.
2. Substitution: `N = √(0.01×1790000) = 134` → `134 turns`
- **P7.20**: Mmax = 0.200 H; M = 0.25 H gives Wmin = −0.1125 J < 0: impossible
1. Formula: `Wmin = ½L1i1^2(1 − M^2/(L1L2))` at `i2 = −M·i1/L2` (opposing).
2. Substitution: `M ≤ √(0.1×0.4) = 0.2 H`; `i1 = 2 A`, `i2 = −1.25 A`: `W = 0.2 + 0.3125 − 0.625 = −0.1125 J`
- **P7.21**: |Vout| = 11.15 V (unchanged magnitude, reversed polarity); i2 = 1.12∠−45.8° A
1. Formula: Mutual terms change sign: `−jωM` off-diagonals.
2. Substitution: `i1 = 3.3051∠−78.3° A` (unchanged); `i2 = 0.7773 − j0.7997 A` = −(aiding i2); `|Vout| = 11.15 V`, phase reversed 180°

### Chapter 8 problems
- **P8.1**: 639 V
- **P8.2**: 100.0 (100:1)
- **P8.3**: 30.0 W
- **P8.4**: on OC the applied voltage is rated, so core loss and magnetising current are at full-load values; on SC the voltage is tiny and under-represents the core
- **P8.5**: x* = 0.5000; etamax = 94%
- **P8.6**: 200.0 A
1. Formula: Ideal transformer current ratio inverse to voltage ratio: `I2 = I1·(V1/V2)`, ratio 100 meaning 11000 V → 110 V.
2. Substitution: `I2 = 2 × 100 = 200.0 A`
- **P8.7**: 460.0 ohm
1. Formula: No-load (core-loss) resistance `Rc = V^2/Pc`.
2. Substitution: `Rc = 230^2/115 = 460.0 Ω`
- **P8.8**: 31.74 ohm (HV)
1. Formula: SC test: `Req = Psc/Irated^2` with `Irated = 5000/2300 A`.
2. Substitution: `Req = 150/(5000/2300)^2 = 31.74 Ω` (HV)
- **P8.9**: 95.7%
1. Formula: Efficiency `η = Pout/(Pout + Pc + Pcu)`.
2. Substitution: `η = 4500/(4500 + 90 + 110) = 95.7%`
- **P8.10**: 230.0 V
1. Formula: Ideal ratio: `V2 = V1·N2/N1`.
2. Substitution: `V2 = 2300 × 100/1000 = 230.0 V`
- **P8.11**: Icirc = 5% of rated (5 A on a 100 A rating)
1. Formula: Mismatch EMF `0.5% × 230 = 1.15 V` drives current through two `%Z` impedances in series.
2. Substitution: `Icirc/Irated = 0.005/(2×0.05) = 5.00%`
- **P8.12**: Rc = 1150 Ω; Xm = 235 Ω
1. Formula: Core-loss component `Iw = I0·cosφ`; magnetising `Im = I0·sinφ`; `Rc = V/Iw`, `Xm = V/Im`.
2. Substitution: `Iw = 0.2 A`, `Rc = 230/0.2 = 1150 Ω`; `Im = 0.9798 A`, `Xm = 230/0.9798 = 235 Ω`
- **P8.13**: Zeq = 4 Ω, Req = 3.2 Ω, Xeq = 2.4 Ω; %Z = 5%
1. Formula: `Zeq = Vsc/Isc`; `Req = Psc/Isc^2`; `Xeq = √(Zeq^2 − Req^2)`; `%Z = Vsc/Vrated × 100`.
2. Substitution: `Zeq = 20/5 = 4 Ω`; `Req = 80/25 = 3.2 Ω`; `Xeq = √(16 − 10.24) = 2.4 Ω`; `%Z = 5.00%`
- **P8.14**: x = 0.9045
1. Formula: Maximum efficiency when copper loss equals core loss: `x^2·Pcu,fl = Pc`, so `x = √(Pc/Pcu,fl)`.
2. Substitution: `x = √(90/110) = 0.9045`
- **P8.15**: 95.8%
1. Formula: At the optimum x from P8.14, output `= x·4500 W`; losses `= 90 + x^2·110 = 180 W` (equal at the optimum).
2. Substitution: `ηmax = 4070/(4070 + 180) = 95.8%`
- **P8.16**: lagging 4.55%; leading -0.7118%
1. Formula: `reg ≈ R%·cosφ + X%·sinφ` (lagging, +) / `R%·cosφ − X%·sinφ` (leading)`.
2. Substitution: lagging `2.40×0.8 + 4.3863×0.6 = 4.5518%`; leading `1.92 − 2.6318 = −0.7118%`
- **P8.17**: 652 VA winding
1. Formula: Autotransformer winding handles the fraction `(V1−V2)/V1` of throughput VA.
2. Substitution: `5000 × 30/230 = 652 VA` winding
- **P8.18**: maximum regulation (largest drop) at lagging pf with `tanφ = X%/R% = 1.83` (R% = 2.40, X% = 4.39, φ = 61.3°). At leading pf the `X%·sinφ` term subtracts instead of adding, so a low-R% unit rises in voltage (negative regulation) on leading loads.
1. Formula: Differentiate `R%·cosφ + X%·sinφ` with respect to φ: derivative zero at `tanφ = X%/R%`.
2. Substitution: `tanφ* = 4.3863/2.40 = 1.8276`; `φ* = 61.3°`
- **P8.19**: N1 = 2590 turns (use 2590); N2 = 259 turns (use 259)
1. Formula: `E = 4.44·f·Φm·N` per winding at rated rms voltage.
2. Substitution: `N1 = 2300/(4.44×50×0.004) = 2590`; `N2 = 259.01`
- **P8.20**: lagging: approx 9.80%, exact 9.99%; leading: approx −3.40%, exact −2.75%
1. Formula: Exact `V20 = V2 + I2(R2 + jX2)`, `%Reg = (|V20|/|V2| − 1)×100`.
2. Substitution: lagging `Δ = 0.098 + j0.0392 pu` → `9.986%`; leading `Δ = −0.0034 + j0.0532 pu` → `−2.753%`
- **P8.21**: η_day = 95.0% (Eout 94.4, Ecore 2.40, ECu 2.574 kWh); naive copper 72.5 W vs true 107 W
1. Formula: Energies `∝ ⟨x⟩`, `⟨x^2⟩` over 24 h; `η = Eout/(Eout+Ecore+ECu)`.
2. Substitution: `⟨x⟩ = 0.4917`, `⟨x^2⟩ = 0.3575`; `ECu = 300×0.3575×24/1000 = 2.574 kWh`; `η = 94.4/99.37 = 95.0%`

### Chapter 9 problems
- **P9.1**: 9.0 N
- **P9.2**: 3.375 V
- **P9.3**: 300.0 W
- **P9.4**: 1400 rpm
- **P9.5**: factor 1.25 (ω = Eb/(kΦ) with Φ × 0.8)
- **P9.6**: 150.0 V
1. Formula: Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`.
2. Substitution: `Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`
- **P9.7**: 17.1887 N·m
1. Formula: Developed power `Pm = Eb·Ia`; torque `T = Pm/ω` with `ω = 2πN/60`.
2. Substitution: `T = 180 × 12/(1200 × 2π/60) = 17.1887 N·m`
- **P9.8**: 90.0%
1. Formula: Efficiency `η = Pout/(Pout + Ploss1 + Ploss2)`.
2. Substitution: `η = 3600/(3600 + 250 + 150) = 90.0%`
- **P9.9**: Eb = 222 V, kΦ = 1.77, T = 35.3326 N·m
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.
2. Substitution: `Eb = 230 − 20×0.4 = 222 V`; `ω = 125.6637 rad/s`; `kΦ = 222/125.6637 = 1.7666`; `T = 1.7666×20 = 35.3326 N·m`
- **P9.10**: 4440 W
1. Formula: Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.
2. Substitution: `Pm = 222 × 20 = 4440 W`
- **P9.11**: 18.0 N
1. Formula: Lorentz force `F = B·i·l`.
2. Substitution: `F = 0.6 × 40 × 0.75 = 18.0 N`
- **P9.12**: extra rheostat = 460 Ω (total field resistance 920 Ω)
1. Formula: Halving If at fixed V needs double total resistance: `Rtotal = V/(If/2)`.
2. Substitution: `If = 230/460 = 0.5 A`; halved to `0.25 A` needs total `230/0.25 = 920 Ω`, i.e. `460 Ω` extra
- **P9.13**: Eb = 210 V; kPhi = 1.34 V·s/rad
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω` with ω = 1500×2π/60.
2. Substitution: `Eb = 230 − 20 = 210 V`; `kΦ = 210/157.0796 = 1.3369`
- **P9.14**: Eb = 206 V
1. Formula: `Eb = V − Ia(Ra + Rse)`.
2. Substitution: `Eb = 230 − 30×0.8 = 206.0 V`
- **P9.15**: factor 1.33
1. Formula: At fixed terminal voltage Eb ≈ V is constant and `Eb ∝ Φ·n`, so speed scales as `1/Φ`.
2. Substitution: Flux ×0.75 `→` speed factor `1/0.75 = 1.3333`
- **P9.16**: 9.07 N·m at 1000 rpm; 10.1 N·m at 900 rpm
1. Formula: `T = P/ω` with `ω = 2πN/60`; at constant power torque trades inversely with speed.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`; at 900 rpm `ω = 94.2478 rad/s`, `T = 950/94.2478 = 10.1 N·m` (same power, slower shaft, proportionally larger torque — the control implication).
- **P9.17**: 1110 rpm
1. Formula: `n ∝ 1/Φ` at fixed voltage (resistance drop neglected).
2. Substitution: `n2 = 1000/0.9 = 1110 rpm`
- **P9.18**: T = kΦ·Ia = 1.34 × 40 = 53.5 N·m (constant-sign average: commutator reverses ia at dM/dθ sign changes, θ = 0, π)
- **P9.19**: Rf2 = 253 Ω (23 Ω rheostat added)
1. Formula: Below saturation `Φ ∝ If` and speed `∝ 1/Φ`, hence speed `∝ 1/If` (the unsaturated approximation the stem states); 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.
2. Substitution: `If1 = 1.0 A`; `If2 = 0.9091 A`; `Rf2 = 230/0.9091 = 253.0 Ω`
- **P9.20**: ω = 225.6 rad/s, Ia = 39.1 A; eigenvalues −7.84, −42.4 /s
1. Formula: Steady pair from model; roots of `(La·s + Ra)(J·s + B) + kΦ^2 = 0`.
2. Substitution: `200 = 0.5Ia + 0.8ω`, `0.8Ia = 20 + 0.05ω` → `ω = 225.6`, `Ia = 39.1`; `0.002s^2 + 0.1005s + 0.665 = 0`
- **P9.21**: add 57.5 Ω (total 287.5 Ω); kΦ falls to 0.96; T at 30 A falls 36.0 → 28.8 N·m
1. Formula: Speed `∝ 1/If`; `T = kΦ·Ia`.
2. Substitution: `If = 1/1.25 = 0.8 A`; `Rtot = 230/0.8 = 287.5 Ω`; `kΦ = 1.2×0.8 = 0.96`

### Chapter 10 problems
- **P10.1**: 3000 rpm
- **P10.2**: 4.0%
- **P10.3**: 750 rpm
- **P10.4**: s = 0.0333; f2 = 1.67 Hz
- **P10.5**: P = 6 poles (exact integer)
- **P10.6**: 2.5 Hz
1. Formula: Rotor (slip) frequency `fr = s·f`.
2. Substitution: `fr = 0.05 × 50 = 2.5 Hz`
- **P10.7**: 143.2394 N·m
1. Formula: Torque from air-gap power: `T = Pg/ωs`, `ωs = 2π·ns/60`.
2. Substitution: `T = 15000/(1000 × 2π/60) = 143.2394 N·m`
- **P10.8**: 14400 W
1. Formula: Mechanical developed power `Pm = (1−s)·Pg`.
2. Substitution: `Pm = 0.96 × 15000 = 14400 W`
- **P10.9**: 600.0 W
1. Formula: Rotor copper loss `Pcu,r = s·Pg`.
2. Substitution: `Pcu,r = 0.04 × 15000 = 600 W`
- **P10.10**: 1460 rpm
1. Formula: Rotor speed `nr = (1−s)·ns`.
2. Substitution: `nr = 0.97 × 1500 = 1455 rpm`
- **P10.11**: s = 0.03 (3%)
1. Formula: Slip `s = (ns − nr)/ns`.
2. Substitution: `s = (1500 − 1455)/1500 = 0.03` (3%)
- **P10.12**: sm = 0.2216
1. Formula: `sm = R2'/√(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `sm = 0.5/√(0.09 + 4.9997) = 0.5/2.2561 = 0.2216`
- **P10.13**: T = 51.9 N·m
1. Formula: `T = 3·I2'^2(R2'/s)/ωs` with `I2' = Vth/|Zth + Z2'/s|`.
2. Substitution: `I2' = 200/√((0.5 + 13.3)^2 + 2.2^2) = 14.3 A`; `T = 51.9 N·m`
- **P10.14**: Zbr = 2.50∠32° Ω per phase (Req = 2.12 Ω, Xeq = 1.32 Ω)
1. Formula: `Zbr = V/I` magnitude and angle; components from cos/sin of 32°.
2. Substitution: `|Zbr| = 100/40 = 2.5 Ω` at `+32°` (inductive: current lags voltage); `Req = 2.5cos32° = 2.12 Ω`, `Xeq = 2.5sin32° = 1.32 Ω`
- **P10.15**: 30.0 A; 10.4 kVA full-load; 20.8 kVA star-start
1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase^2` falls to `(1/√3)^2 = 1/3` of DOL torque — torque and line current both scale by exactly one-third (Chapter 10, Section 10.5).
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`; `SFL = √3 × 400 × 15 = 10400 VA`; `Sstar = √3 × 400 × 30 = 20800 VA`.
- **P10.16**: 31.831 N·m
1. Formula: `T = Pg/ωs` at `ns = 1500 rpm`.
2. Substitution: `T = 5000/(1500 × 2π/60) = 31.831 N·m`
- **P10.17**: shaft 9200 W, eta = 83.6%
1. Formula: Developed power `Pm = (1−s)·Pg`; shaft power subtracts friction/mechanical loss: `Pshaft = Pm − Pfric`; overall `η = Pshaft/(Pg + stator loss)`.
2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `Pshaft = 9600 − 400 = 9200 W`; `η = 9200/11000 = 83.6%`
- **P10.18**: sm = R2'/√(Rth² + (Xth + X2')²) (instance R2' = 0.4, Rth = 0.5, Xtot = 2.2: sm = 0.1773)
1. Formula: Torque `∝ (R2'/s)/[(Rth + R2'/s)^2 + (Xth + X2')^2]`; set derivative to zero and solve for s.
2. Substitution: instance: `0.4/√(0.25 + 4.84) = 0.1773`
- **P10.19**: R2' = 2.26 Ω
1. Formula: Maximum torque at `s = 1` needs `R2' = √(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `R2' = √(0.25 + 4.84) = 2.2561 Ω`
- **P10.20**: 131.5 V/phase (227.7 V line) at 25 Hz incl. boost; 75 Hz: flux 0.667 pu, breakdown ×0.444
1. Formula: `V/f` scaling plus `Vboost ≈ I·R1`; above base `Φ ∝ 1/f`.
2. Substitution: ideal `230.9/2 = 115.5 V`; boost `20×0.8 = 16 V` → `131.5 V/phase`; 75 Hz `Φ = 50/75 = 0.667 pu`, `Tbr ∝ Φ^2 = 0.444`
- **P10.21**: Req = 0.800 Ω, Xeq = 1.83 Ω; R2′ = 0.400 Ω, X1 = X2′ = 0.917 Ω; Vth = 224∠0.7° V, Rth = 0.377 Ω, Xth = 0.894 Ω; sm = 0.216, Tmax = 215 N·m

### Chapter 11 problems
- **P11.1**: 50.0 Hz
- **P11.2**: dP/ddelta = 31200 W/rad at delta = 30°
- **P11.3**: 10° per step; 36 steps/rev (exact integers)
- **P11.4**: dP/dδ → 0 (Pmax·cos90° = 0): no restoring torque; the machine pulls out of synchronism beyond δ = 90°
- **P11.5**: absorbs reactive (lagging) vars: Ef < the over-excited value makes Q negative at fixed V
- **P11.6**: 28.6479 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 3000/(1000 × 2π/60) = 28.6479 N·m`
- **P11.7**: Ef = 266∠9.4° V per phase
1. Formula: `I = P/(3·V·pf)` at angle −36.9°; `Ef = V + j·Ia·Xs`.
2. Substitution: `I = 15000/(3×230×0.8) = 27.2 A`; `Ef = 230 + j2×27.2∠−36.9° = 262.6087 + j43.5 V`
- **P11.8**: 50.0 Hz
1. Formula: Frequency `f = P·N/120`.
2. Substitution: `f = 10 × 600/120 = 50.0 Hz`
- **P11.9**: 444.0 V
1. Formula: EMF equation per phase: `E = 4.44·f·Φm·N`.
2. Substitution: `E = 4.44 × 50 × 0.01 × 200 = 444.0 V`
- **P11.10**: 314.1593 rad/s
1. Formula: Synchronous angular speed `ωs = 2πf`.
2. Substitution: `ωs = 2π × 50 = 314.1593 rad/s`
- **P11.11**: 1.8° per step
1. Formula: Bipolar hybrid: `θs = 360°/(2·m·Nr)`.
2. Substitution: `θs = 360/(2×2×50) = 1.8°`
- **P11.12**: Q = 10300 var (delivered, lagging load side)
1. Formula: `Q = (3V/Xs)(Ef·cosδ − V)` with δ = 30°.
2. Substitution: `Q = 345 × (260 − 230) = 10300 var`
- **P11.13**: P = 33000 W (approx; exact 3·230·280/2·sin20°)
1. Formula: `P3φ = (3·V·Ef/Xs)·sinδ`.
2. Substitution: `P = 96600 × 0.34202 = 33000 W`
- **P11.14**: 1200 rpm; 125.6637 rad/s; 1.88°
1. Formula: `ns = 120·f/P`; `ωm = 2π·ns/60`; bipolar hybrid step angle `β = 360°/(2·m·Nr)`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`; `ωm = 2π × 1200/60 = 125.6637 rad/s`; `β = 360/(2 × 4 × 24) = 1.8750°`.
- **P11.15**: 2.09 kW
1. Formula: Mechanical power `P = T·ω` with `ω = 2πN/60`.
2. Substitution: `P = 20 × 1000 × 2π/60 = 2.0944 kW`
- **P11.16**: 0.72 degrees
1. Formula: Step angle (bipolar hybrid) `= 360/(2 × rotor teeth × phases)`.
2. Substitution: `360/(2 × 50 × 5) = 0.72°`
- **P11.17**: 200 steps/rev (exact)
1. Formula: Steps per revolution `= 360/step angle` from P11.11.
2. Substitution: `360/1.8 = 200 steps/rev`
- **P11.18**: dP/dδ = Pmax·cosδ = 90774.3072 W/rad at δ = 20°
1. Formula: Real part of `3·V·[(Ef∠δ − V)/(jXs)]*` simplifies to `(3VEf/Xs)sinδ`.
2. Substitution: `dP/dδ = 96600 × cos20° = 90774.3072 W/rad`
- **P11.19**: Xs ≤ 1.29 Ω per phase
1. Formula: `Pmax = 3VEf/Xs ≥ 150000` solved for Xs.
2. Substitution: `Xs ≤ 3×230×280/150000 = 1.2880 Ω`
- **P11.20**: lagging |Ef| = 184.2 V; leading |Ef| = 325.4 V
1. Formula: `Ia = P/(V·pf)` lagging at -36.87 deg, leading at +36.87 deg; `Ef = V − jXs·Ia`.
2. Substitution: `|Ia| = 16.30 A`; lagging `Ef = 151.7 − j104.3 V` → `184.2 V`; leading `Ef = 308.3 − j104.3 V` → `325.4 V`
- **P11.21**: ω = 250 rad/s; E = 30 V, I = 5.0 A, P = 150 W
1. Formula: `I = T/kt`; `E = V − I·R`; `ω = E/ke`.
2. Substitution: `I = 0.6/0.12 = 5 A`; `E = 36 − 6 = 30 V`; `ω = 30/0.12 = 250 rad/s`; `P = E·I = 150 W`

### Chapter 12 problems
- **P12.1**: 1000 Ω/V
- **P12.2**: 0.0100 Ω (0.01 Ω exact)
- **P12.3**: 4.69 A
- **P12.4**: MI torque ∝ I² (always deflecting the same way, responds to RMS); PMMC torque ∝ I (reverses with current, reads average)
- **P12.5**: PMMC: Td ∝ I and restoring torque ∝ θ, so θ ∝ I (uniform). MI: Td ∝ I², so θ ∝ I² (cramped low end)
- **P12.6**: 1990 W
1. Formula: Wattmeter reads average power `P = V·I·cosφ`.
2. Substitution: `P = 230 × 10 × 0.866 = 1991.8 W`
- **P12.7**: RE ≤ 0.5000 Ω
1. Formula: `RE ≤ Vt,max/If`.
2. Substitution: `RE ≤ 25/50 = 0.5 Ω`
- **P12.8**: I = 6.52 A; choose next standard fuse above load (10 A class), below conductor rating
1. Formula: Load current `I = P/V`; fuse rating chosen above load current (standard 10 A).
2. Substitution: `I = 1500/230 = 6.5217 A`; choose next standard fuse above load (10 A)
- **P12.9**: 3100 W
1. Formula: Balanced three-phase: `P = 3·Vph·Iph·cosφ`.
2. Substitution: `P = 3 × 230 × 5 × 0.9 = 3105 W`
- **P12.10**: 3000 revolutions
1. Formula: Revolutions `= K × P × t` with energy in kWh.
2. Substitution: `rev = 1000 × 2 × 1.5 = 3000 revolutions`
- **P12.11**: Rx = 940 Ω
1. Formula: `Rx = R2·R3/R1` at balance (Section 12.3.3).
2. Substitution: `Rx = 470×200/100 = 940 Ω`
- **P12.12**: Rmult(10 V) = 9950 Ω, Rmult(50 V) = 49950 Ω, sensitivity = 1000 Ω/V
1. Formula: Total resistance `Rtot = Vrange/Ig`; multiplier `Rmult = Rtot − Rm`; sensitivity `S = 1/Ig` Ω/V.
2. Substitution: `Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 10000 − 50 = 9950 Ω`; `Rtot(50 V) = 50/0.001 = 50000 Ω`, `Rmult = 49950 Ω`; `S = 1/0.001 = 1000 Ω/V`
- **P12.13**: 0.3 kWh
1. Formula: `Energy = P × t`.
2. Substitution: `1 kW × 0.3 h = 0.3 kWh`
- **P12.14**: If = 10.6 A; Vtouch = 209 V; Ibody = 209 mA. The 10.64 A fault will not trip a 16 A/32 A MCB; a 30 mA RCD is required to clear the fault in milliseconds.
1. Formula: Parallel pair `RE ∥ Rbody`; `Ifault = V/(Rloop + RE ∥ Rbody)`; `Vtouch = Ifault × (RE ∥ Rbody)`; `Ibody = Vtouch/Rbody`.
2. Substitution: `RE ∥ Rbody = 20×1000/1020 = 19.6 Ω`; `Ifault = 230/(2.0 + 19.6) = 10.6 A`; `Vtouch = 10.6 × 19.6 = 209 V`. 10.64 A < 16 A, so no MCB trip; RCD required.
- **P12.15**: E = 39.7887 lux
1. Formula: `E = Φ/(4πd^2)` for isotropic emission.
2. Substitution: `E = 2000/(4π×2^2) = 39.7887 lux`
- **P12.16**: Ifault = 19.5 A; Vtouch = 191 V; Ibody = 382 mA
1. Formula: Wet-skin parallel model: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.
2. Substitution: `Rpar = 9.8039 Ω`; `Ifault = 19.5 A`; `Vtouch = 191 V`; `Ibody = 382.06 mA`
- **P12.17**: 2770 W
1. Formula: Balanced total power `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 400 × 5 × 0.8 = 2770 W`
- **P12.18**: Td = 4 µN·m (4×10⁻⁶ N·m) for the instance
1. Formula: Each side conductor carries `F = BIl`; two sides at radius w/2 give torque `2·F·(w/2)·N`.
2. Substitution: `Td = 100×0.2×2×10^-4×0.001 = 4×10^-6 N·m`
- **P12.19**: Rsh = 0.0025 Ω (0.002500 Ω)
1. Formula: `Rsh = Rm/(m − 1)`, `m = 20/0.001 = 20000`.
2. Substitution: `Rsh = 50/19999 = 0.0025001 Ω`
- **P12.20**: RE=20: 10.17 A, 199 V, 199 mA; RE=5: 28.8 A, 143 V, 144 mA; neither trips 32 A — RCD required
1. Formula: `If = V/(Rext + RE∥Rbody)`; `Vt = If·(RE∥Rbody)`.
2. Substitution: RE=20: `par = 19.61 Ω`, `If = 10.17 A`, `Vt = 199.5 V`; RE=5: `28.84 A`, `143.5 V`
- **P12.21**: reads 9.52 V (−4.76%); corrected 10.00 V
1. Formula: Loaded lower arm `100k ∥ 1M`; correction `×(1 + Rs/Rv)`.
2. Substitution: `90.91 kΩ`; `Vmeas = 20×90.91/190.91 = 9.524 V`; `×(1 + 50/1000) = 10.00 V`

### Appendix A problems
- **PA.1**: 159.1549 Hz
- **PA.2**: silicon ≈ 0.6–0.7 V; ideal = 0 V with zero resistance above the knee
- **PA.3**: gain → 0 like 1/f; op-amp gain-bandwidth and slew limits dominate in practice
- **PA.4**: 350 ohm
1. Formula: Series resistor from KVL: `R = (Vs − Vf)/If`.
2. Substitution: `R = (9 − 2)/0.020 = 350 Ω`
- **PA.5**: 108.2254 V
1. Formula: Full-wave average: `Vdc = 2Vm/π` (ideal diodes).
2. Substitution: `Vdc = 2×170/π = 108.2254 V`
- **PA.6**: 2.0 mA
1. Formula: BJT current gain: `IC = β·IB`.
2. Substitution: `IC = 50 × 40 µA = 2.0 mA`
- **PA.7**: ideal −12.0 V; a non-rail-to-rail op-amp on ±12 V rails cannot deliver −12.0 V (needs 1–2 V headroom) — output saturates near −10.5 V
- **PA.8**: gain -15.0
1. Formula: Inverting gain: `Av = −Rf/Rin`.
2. Substitution: `Av = −33/2.2 = −15.0`
- **PA.9**: Av = -188
1. Formula: `gm = Ic/VT` with `VT = 25 mV`; bypassed emitter `Av = −gm·RC`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `Av = −0.040×4700 = -188`
- **PA.10**: 19.0986 V
1. Formula: Half-wave average: `Vdc = Vm/π` (ideal diode).
2. Substitution: `Vdc = 60/π = 19.0986 V`
- **PA.11**: -1.5 V
1. Formula: Summing amplifier `vo = −(RF/R1)V1 − (RF/R2)V2` (virtual earth).
2. Substitution: `vo = −(10/10)(1) − (10/10)(0.5) = −1.5000 V`
- **PA.12**: RL,min = 79.6875 Ω
1. Formula: Series current `Is = (Vs − Vz)/Rs`; the zener keeps at least `Iz,min`, so `IL,max = Is − Iz,min` and `RL,min = Vz/IL,max`.
2. Substitution: `Is = (12 − 5.1)/100 = 0.069 A`; `IL,max = 0.069 − 0.005 = 0.064 A`; `RL,min = 5.1/0.064 = 79.6875 Ω`
- **PA.13**: -2 V
1. Formula: Differentiator `vo = −RC·dvin/dt` (constant input slope).
2. Substitution: slope `2 V/ms = 2000 V/s`; `vo = −(10000 × 0.1×10^-6) × 2000 = −2 V`
- **PA.14**: 103.1864 V
1. Formula: Half-wave average with diode drop `Vdc ≈ Vm/π − VD/2`.
2. Substitution: `Vm = 325.2691 V` (230√2 peak); `Vdc ≈ 325.2691/π − 0.7/2 = 104 − 0.35 = 103.1864 V`
- **PA.15**: 7078 Ω (7.08 kΩ)
1. Formula: `Rin(base) = (β+1)(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2` (Example A.14).
2. Substitution: `Rin(base) = 101×(25 + 470) = 49995 Ω`; `49995 ∥ 8245.6 Ω = 7078 Ω`
- **PA.16**: follows within -5 V to +5 V; clipped outside
1. Formula: Ideal biased clipper passes the input between its reference rails and clamps at the rails outside them.
2. Substitution: rails at `+5 V` and `−5 V`: `−5 V ≤ vo ≤ +5 V` passes unchanged; beyond ±5 V the output is clipped at the rail
- **PA.17**: Av = −gm·RC (instance gm = 40 mS, RC = 4.7 kΩ: −188)
1. Formula: Bypassed emitter sits at AC ground; `vce = −gm·vbe·RC`, so `Av = vce/vbe = −gm·RC` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `Av = −0.040×4700 = -188`
- **PA.18**: RC = 5000 Ω
1. Formula: `Av = −gm·RC` solved for `RC = |Av|/gm` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `RC = 200/0.040 = 5000 Ω`
- **PA.19**: ID = 3.13 mA, VDS = 2.63 V ≥ VGS−Vth = 2.50 V (saturation, barely); gm = 2.50 mS, Av = −7.50
- **PA.20**: rd = VT/ID = 25 mV/2.00 mA = 12.5 Ω; vacross = 200 mV × 12.5/500 = 5.00 mV rms
