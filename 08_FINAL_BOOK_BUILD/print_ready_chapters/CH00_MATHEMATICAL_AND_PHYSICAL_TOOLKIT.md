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
| mega | M | 10<sup>6</sup> | 2 MW = 2 × 10<sup>6</sup> W |
| kilo | k | 10<sup>3</sup> | 47 kΩ = 47 × 10<sup>3</sup> Ω |
| milli | m | 10<sup>-3</sup> | 250 mA = 0.250 A |
| micro | µ | 10<sup>-6</sup> | 10 µF = 10 × 10<sup>-6</sup> F |
| nano | n | 10<sup>-9</sup> | 47 nF = 47 × 10<sup>-9</sup> F |
| pico | p | 10<sup>-12</sup> | 100 pF = 100 × 10<sup>-12</sup> F |

A common slip is to confuse `M` with `m`. Capital `M` means mega, a million. Lower-case `m` means milli, a thousandth. Write `MW` for megawatt and `mW` for milliwatt. They differ by a factor of one billion.

**Worked Example 0.1 — prefix conversion.**

**Problem:** A capacitor is marked 4700 pF. Find its value in microfarads.

```
capacitor marking 4700 pF -> microfarads
ladder: pF ->(÷1000) nF ->(÷1000) µF
```

Plan: climb the prefix ladder pF→nF→µF, dividing by 1000 each step.


**Solution:**

1. 4700 pF = 4700 × 10<sup>-12</sup> F = 4.7 × 10<sup>-9</sup> F.

2. In microfarads this is 0.0047 µF.

**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF, and 0.0047 µF agrees with that expectation. ✓

![Figure 0.1: Complex plane and phasor representation](../../06_BOOK_ASSETS/figures/fig01_complex_plane.png)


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

![Figure 0.2: Sinusoid and rotating phasor](../../06_BOOK_ASSETS/figures/fig02_sinusoid_phasor.png)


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

2. So `L i^2` has units (V·s/A) × A<sup>2</sup> = V·A·s = W·s = J.

3. Energy units match on both sides.

4. For `L = 0.5 H` and `i = 2 A`, energy is `(1/2)(0.5)(2^2) = 1.0 J`.

5. A capacitor stores `w_C = (1/2) C v^2`; capacitance has units farad = coulomb per volt, so `C v^2` has units (C/V) × V<sup>2</sup> = C·V = J, matching the inductor chain.

```
For C = 100 µF and v = 100 V, energy is (1/2)(100 × 10^-6)(100^2) = 0.5
J
```

**Engineering check:** Limiting cases: at i = 0 the inductor energy vanishes, and at v = 0 the capacitor energy vanishes; the unit chain henry·A<sup>2</sup> = (V·s/A)·A<sup>2</sup> = J confirms no hidden dimensionless factor ✓.

**Common trap:** forgetting the ½ in ½Li<sup>2</sup> and ½Cv<sup>2</sup> when checking the numeric energy. (See also the Common Errors Clinic, Section 0.11.)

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

3. Check by magnitude: √(86.60<sup>2</sup> + 50.00<sup>2</sup>) = 100.

4. Check by angle: tan<sup>-1</sup>(50.00/86.60) = 30°.

**Engineering check:** Both checks pass. ✓

### 0.3.3 Arithmetic rules

Addition and subtraction are easiest in rectangular form. Add the real parts together. Add the imaginary parts together. Multiplication and division are easiest in polar form. Magnitudes multiply or divide. Angles add or subtract.

**Common trap:** reading the angle from tan<sup>-1</sup>(b/a) without the four-quadrant check. (See also the Common Errors Clinic, Section 0.11.)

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

1. Denominator magnitude squared: 3<sup>2</sup> + 4<sup>2</sup> = 25.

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

![Figure 0.3: Series RLC circuit and its underdamped current response](../../06_BOOK_ASSETS/figures/fig28_series_rlc_underdamped.png)


### 0.7.2 Notation used from Chapter 7 onward: partials, loop integrals, traveling waves

Three notations appear later without further warning, so they are fixed here. Partial derivative `∂W'm/∂θ|i` means: differentiate with respect to rotor angle `θ` while holding current `i` fixed (the `|i` subscript names what is held). The torque formulas of Chapters 7, 9 and 11 are partial derivatives of this kind. Loop integral `∮E·dl` means: walk once round a closed path and add `E` dotted with each small step `dl`.

Its value is minus the rate of change of magnetic flux through the loop (Faraday's law, Section 1.4.2). A plain `∫` over a straight interval (Section 0.7.1) needs no closed path. Traveling wave `F(θ,t) = Fm·cos(θ − ωt)` means: at fixed `θ` the value oscillates in time, and the whole pattern slides in `θ` at speed `ω` (Chapter 10). Dot and cross products (`A·B`, `A×B`, Section 9.1) are taken as defined there: dot gives a scalar strength, cross gives a directed perpendicular.

### 0.7.3 Matrices ahead: transpose and 2×2 eigenvalues

Chapter 2 stacks nodal equations as `Gv = i`. The transpose (rows become columns) of a passive reciprocal conductance matrix equals the matrix itself; dependent sources break that symmetry (Worked Example 2.2) — checking symmetry is a free audit on any assembled `G`.

Eigenvalues of a 2×2 state matrix `A` are the roots of `det(sI − A) = 0`, a quadratic `s^2 − (trace A)s + det A = 0`. Negative real eigenvalues are decay rates: one state gives `s = −1/τ` (Chapter 3), two states give two rates (Worked Example 3.12). No eigenvalue machinery beyond solving that quadratic is ever needed in this book.

**Common trap:** integrating e<sup>−t</sup> as 2[e<sup>−t</sup>] instead of [2e<sup>−t</sup>]₀^∞ with the minus sign. (See also the Common Errors Clinic, Section 0.11.)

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

- SI prefixes span from pico (10<sup>-12</sup>) to mega (10<sup>6</sup>). Capital `M` and lower-case `m` differ by 10<sup>9</sup>.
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
- **P0.12** Estimate the resistance of 25 m of copper wire of 1.5 mm<sup>2</sup> cross-section (`ρ = 1.72×10^-8 Ω·m`). State whether the result is milliohms or ohms. `[B]`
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
