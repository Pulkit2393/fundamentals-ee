# Chapter 0 — Mathematical and Physical Toolkit for Electrical Engineers

Prerequisite toolkit, taught in full so that no earlier mathematics is assumed.

### Why This Matters

Every result in this book is a number with a unit, an angle, or a decaying exponential, so the toolkit comes first. On the bench, a misplaced decimal or a degree-radian slip can destroy a component before theory is tested. Complex algebra turns sine-wave calculus into rotation arithmetic, phasors compress steady-state AC behaviour into one complex division, and standard templates solve RC and RL switching directly. Dimensional and order-of-magnitude checks then run through every chapter as cheap insurance: unbalanced units or absurd sizes mean the answer is wrong whatever the algebra says.

## 0.0 How to use this chapter

Electrical engineering uses a small set of mathematical ideas again and again. This toolkit is an overview of the whole book's mathematics, and the prerequisite base for the electronics bridge in Appendix A. This chapter teaches every one of those ideas. Nothing later in the book needs mathematics beyond this chapter. Read the sections in order the first time. Later, return only to the section you need.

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

**Solution:**

1. 4700 pF = 4700 × 10<sup>-12</sup> F = 4.7 × 10<sup>-9</sup> F.

2. In microfarads this is 0.0047 µF.

**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF, and 0.0047 µF agrees with that expectation. ✓

![Figure 0.1: Complex plane and phasor representation](../../06_BOOK_ASSETS/figures/fig01_complex_plane.png)


### 0.1.3 RMS voltage of the supply mains

Household supply is quoted as an rms value. For a sine wave, rms value means peak divided by √2.

**Worked Example 0.2 — peak from rms.**

**Problem:** Indian household supply is 230 V rms. Find the peak voltage.

**Solution:**

1. Its peak voltage is 230 × √2 = 325.27 V.

2. The voltage actually reaches ±325.27 V twice in every cycle.

**Engineering check:** Insulation and capacitor ratings must exceed the peak, not the rms figure. ✓

![Figure 0.2: Sinusoid and rotating phasor](../../06_BOOK_ASSETS/figures/fig02_sinusoid_phasor.png)


## 0.2 Dimensions: a free error detector

Every physical quantity has dimensions. Length is `L`, time is `T`, and current is `I` in dimension notation. Voltage has dimensions of energy divided by charge. Energy is power times time. Charge is current times time. So voltage dimensions reduce to power divided by current.

With mass `M`, length `L`, time `T` and current `I` as the fundamentals, the seven working signatures are: energy `[M L^2 T^-2]`; charge `[I T]`; voltage `V` = energy/charge = `[M L^2 T^-3 I^-1]`; resistance `Ω` = V/I = `[M L^2 T^-3 I^-2]`; power `W` = energy/time = `[M L^2 T^-3]`; inductance `H` (from `v = L di/dt`) = `[M L^2 T^-2 I^-2]`; capacitance `F` = charge/voltage = `[M^-1 L^-2 T^4 I^2]`. Every formula in this book can be audited against these signatures.

A correct equation has identical dimensions on both sides. This gives a powerful checking habit. After deriving any formula, compare the dimensions of both sides. If they differ, the formula is wrong. No calculation can rescue a dimensionally wrong formula.

**Worked Example 0.3 — dimension check of `P = VI`.**

**Problem:** Power dimensions: watts = joules per second. Find the dimensions of power and check that `V I` has the same dimensions.

**Solution:**

1. Voltage times current: (joules per coulomb) × (coulombs per second) = joules per second.

2. Both sides are joules per second.

**Engineering check:** The formula passes the dimension check. ✓

**Worked Example 0.4 — stored energy dimensions.**

**Problem:** An inductor stores energy `w_L = (1/2) L i^2` (take `L = 0.5 H`, `i = 2 A` for the numeric check) and a capacitor stores `w_C = (1/2) C v^2` (take `C = 100 µF`, `v = 100 V`). Find the dimensions of the stored-energy expressions and their values at these points.

**Solution:**

1. Inductance has unit henry = volt-second per ampere.

2. So `L i^2` has units (V·s/A) × A<sup>2</sup> = V·A·s = W·s = J.

3. Energy units match on both sides.

4. For `L = 0.5 H` and `i = 2 A`, energy is `(1/2)(0.5)(2^2) = 1.0 J`.

5. A capacitor stores `w_C = (1/2) C v^2`; capacitance has units farad = coulomb per volt, so `C v^2` has units (C/V) × V<sup>2</sup> = C·V = J, matching the inductor chain.

```
For C = 100 µF and v = 100 V, energy is (1/2)(100 × 10^-6)(100^2) = 0.5 J
```

**Engineering check:** Limiting cases: at i = 0 the inductor energy vanishes, and at v = 0 the capacitor energy vanishes; the unit chain henry·A<sup>2</sup> = (V·s/A)·A<sup>2</sup> = J confirms no hidden dimensionless factor ✓.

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

Euler's relation links the two forms in one line:

```
M∠θ  =  M (cos θ + j sin θ)  =  M e^(jθ)
```

**Worked Example 0.5 — polar to rectangular and back.**

**Problem:** Convert `100∠30°` to rectangular form.

**Solution:**

1. `a = 100 cos 30° = 86.60 and b = 100 sin 30° = 50.00`.

2. `So 100∠30° = 86.60 + j50.00`.

3. Check by magnitude: √(86.60<sup>2</sup> + 50.00<sup>2</sup>) = 100.

4. Check by angle: tan<sup>-1</sup>(50.00/86.60) = 30°.

**Engineering check:** Both checks pass. ✓

### 0.3.3 Arithmetic rules

Addition and subtraction are easiest in rectangular form. Add the real parts together. Add the imaginary parts together. Multiplication and division are easiest in polar form. Magnitudes multiply or divide. Angles add or subtract.

**Worked Example 0.6 — addition in rectangular form.**

**Problem:** Add `3∠50°` and `4∠-30°`.

**Solution:**

1. Rectangular parts: `3∠50° = 1.9284 + j2.2981` and `4∠-30° = 3.4641 - j2`.

```
Sum: (1.9284 + 3.4641) + j(2.2981 - 2) = 5.3925 + j0.2981
```

2. Back to polar form: magnitude 5.4007, angle 3.16°.

3. So the sum is `5.4007∠3.16°`.

**Engineering check:** both inputs point mostly to the right, so the sum must point mostly to the right with a small positive angle — and the sum does point mostly right. ✓

**Worked Example 0.7 — multiplication in polar form.**

**Problem:** Multiply `(2 + 3j)` by `(1 - j)`.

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

**Worked Example 0.8 — reciprocal.**

**Problem:** Find `1/(3 + j4)`.

**Solution:**

1. Denominator magnitude squared: 3<sup>2</sup> + 4<sup>2</sup> = 25.

```
1/(3 + j4) = (3 - j4)/25 = 0.12 - j0.16
```

2. In polar form this is `0.2∠-53.13°`.

**Engineering check:** multiply back: `(3 + j4)(0.12 - j0.16) = 0.36 + 0.64 + j(-0.48 + 0.48) = 1`. ✓

## 0.4 Phasors: freezing a rotating arrow

### 0.4.1 From sine wave to phasor

A sinusoid has the form `v(t) = V_m cos(ωt + θ)`. Here `V_m` is the peak value, `ω` the angular frequency in radians per second, `θ` the phase angle at time zero. This book locks one phasor convention from here on: cosine reference with RMS values, `v(t) = Re{√2·V·e^(jωt)}` where the RMS phasor is `V = (V_m/√2)∠θ`.

Sine-written waves convert by `sin(ωt+θ) = cos(ωt+θ−90°)`, so a sine-form wave `V_m sin(ωt+θ)` has RMS phasor `(V_m/√2)∠(θ−90°)`. All sinusoids in one circuit share the same `ω`. So their phasors can be added and divided like complex numbers. Differentiation becomes multiplication by `jω`. Integration becomes division by `jω`. Chapter 4 uses these two facts on every page.

Worked conversion: `v(t) = 50 sin(ωt + 30°)` equals `50 cos(ωt − 60°)` (since `sin(x) = cos(x − 90°)`), so its locked RMS phasor is `(50/√2)∠−60° = 35.3553∠−60°`. State the reference once, then never change it mid-problem.

**Worked Example 0.9 — sine phasor to cosine phasor.**

**Problem:** Wave: `v(t) = 50 sin(ωt + 30°)`. Find the cosine-reference form of the wave.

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

**Solution:**

1. `D = 3(4) - 1(2) = 10`.

2. `x = (12×4 - 12×2)/10 = 24/10 = 2.4`.

3. `y = (3×12 - 1×12)/10 = 24/10 = 2.4`.

**Engineering check:** *Check by substitution:* `3(2.4) + 2(2.4) = 12` ✓ and `2.4 + 4(2.4) = 12` ✓

### 0.5.2 Three unknowns

With three or more unknowns, determinants stop paying: four 3×3 determinants mean dozens of multiplications, and rounding hides inside each. Gaussian elimination is the book's method beyond 2×2. Stack the equations, then eliminate one unknown at a time: subtract a multiple of the first equation from each later equation to push zeros under the diagonal, then a multiple of the second from the third. The result is triangular; back-substitution then reads the unknowns off from last to first.

The operations are reversible, so the solution set never changes, and the row count tells you at a glance whether the system is singular, dependent, or inconsistent. Chapter 2 (Section 2.1.3) writes stacked nodal systems exactly this way, as `Gv = i`, and Modified Nodal Analysis generalises the stacking to whole networks. Set up the array correctly, eliminate systematically, and still check by substitution in the original equations.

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

**Worked Example 0.11 — slope of a sine wave.**

**Problem:** Let `v(t) = 5 sin(20t)` volts, with `t` in seconds. Find `dv/dt` as a function of time and its value at `t = 0.1 s`.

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

## 0.7 Integration: accumulation and area

### 0.7.1 The integral as an accumulated amount

Integration undoes differentiation. The integral of `f(t)` is written `∫ f(t) dt`. A definite integral accumulates between two times. Charge is the prime example: `q = ∫ i dt`. Energy is likewise accumulated power: `w = ∫ p dt`. Units confirm the meaning. Ampere-seconds are coulombs of charge. Watt-seconds are joules of energy.

Useful integrals mirror the derivatives of Section 0.6:

```
∫ sin(ωt) dt = -cos(ωt)/ω
∫ cos(ωt) dt = sin(ωt)/ω
∫ e^(-t/τ) dt = -τ e^(-t/τ)
```

**Worked Example 0.12 — definite integral over an interval.**

**Problem:** Evaluate `∫ from 0 to 0.5 of 4 cos(10t) dt`.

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

**Worked Example 0.13 — total charge from a decaying current.**

**Problem:** A current `i(t) = 2 e^(-t)` amperes flows for `t ≥ 0`. Find the total charge delivered.

**Solution:**

1. Total charge is `∫ from 0 to infinity of 2 e^(-t) dt`.

2. The antiderivative is `-2 e^(-t)`.

3. At infinity this is 0.

4. At zero it is -2.

5. Total charge = 0 - (-2) = 2 coulombs.

6. Average current near 0.7 A over 3 s gives about 2 C.

7. The exact value 2 C is plausible.

**Engineering check:** current starts at 2 A, decaying on a 1-second scale over roughly 3 seconds. ✓

## 0.8 First-order differential equations: one storage element

### 0.8.1 The model equation

A circuit with one inductor or one capacitor changes exponentially. Its governing equation has the form:

```
τ (dx/dt) + x = x_final
```

Here `x` is the current or voltage of interest. `τ` is the time constant, measured in seconds (not the temperature symbol `T` of Section 0.1.1). `x_final` is the value `x` approaches as time grows large. This single shape covers every first-order circuit in Chapter 3.

### 0.8.2 The standard solution shape

With initial value `x(0) = x0`, the solution is:

```
x(t) = x_final + (x0 - x_final) e^(-t/τ)
```

Read it as three facts. The term `x_final` is where the quantity is heading. The bracket is the starting gap from that destination. The exponential shrinks the gap smoothly to zero. After one time constant, the gap is `e^-1 = 0.3679` of its start. So the quantity has covered `1 - 0.3679 = 0.6321`, about 63 percent, of the journey.

**Worked Example 0.14 — RL charging, verified by substitution.**

**Problem:** A series RL circuit has constant voltage `V`, resistance `R`, inductance `L`. Find the charging current `i(t)` and verify it by substitution.

**Solution:**

1. Kirchhoff's law gives `L di/dt + R i = V`.

2. The solution with zero initial current is `i(t) = (V/R)(1 - e^(-Rt/L))`.

```
Substitute back: di/dt = (V/R)(R/L) e^(-Rt/L) = (V/L) e^(-Rt/L)
```

```
Then L di/dt + R i = V e^(-Rt/L) + V(1 - e^(-Rt/L)) = V
```

3. The equation is satisfied exactly.

4. Computer algebra confirmed this residual is identically zero.

**Engineering check:** Time constant here is `τ = L/R`. ✓

### 0.8.3 Recipes used in Chapter 3

For any first-order circuit, follow five steps. First, find the final value with the switch in its final position for a long time. Second, find the initial value from continuity of inductor current or capacitor voltage. Third, find the time constant from the resistance seen by the storage element. Fourth, write the standard shape with your three numbers. Fifth, differentiate your answer and substitute back into the circuit equation. Step five catches almost every algebra slip.

## 0.9 Second-order differential equations: two storage elements

### 0.9.1 The model equation and its two numbers

A circuit with both an inductor and a capacitor oscillates or settles sluggishly. Its equation has the form:

```
d²x/dt² + 2α (dx/dt) + ω0² x = forcing
```

Here `ω0` is the undamped natural angular frequency, in radians per second. `α` is the neper frequency, also in radians per second. The name "neper" honours the unit of decay used in logarithms. Both numbers are computed from the circuit constants in Chapter 3. Only their meaning is fixed here.

### 0.9.2 Three damping regimes

Compare `α` with `ω0`. If `α > ω0`, the response is overdamped. It decays without crossing the final value. If `α = ω0`, the response is critically damped. It returns fastest without overshoot. If `α < ω0`, the response is underdamped. It oscillates while decaying. The oscillation angular frequency is `ωd = √(ω0^2 - α^2)`.

**Worked Example 0.15 — series RLC regime identification.**

**Problem:** Series circuit: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`. Find α, ω0 and ωd, and state whether the response is underdamped, critically damped or overdamped.

**Solution:**

1. For this circuit `α = R/(2L) = 20/(0.2) = 100 s^-1`.

```
And ω0 = 1/√(LC) = 1/√(0.1 × 100×10^-6) = 316.23 rad/s
```

2. Since `α = 100 < ω0 = 316.23`, the response is underdamped.

3. Damped frequency: `ωd = √(316.23^2 - 100^2) = 300.00 rad/s`.

4. The damped frequency is 300 rad/s, close to ω0 because the damping here is light.

5. Light damping (α much smaller than ω0) leaves ωd barely below ω0, so the ring-down oscillates almost at the natural frequency.

**Engineering check:** Computer algebra verified all three figures. ✓

![Figure 0.3: Series RLC circuit and its underdamped current response](../../06_BOOK_ASSETS/figures/fig28_series_rlc_underdamped.png)


## 0.10 Exponentials, logarithms and decibels

### 0.10.1 The e-folding idea

Raising `e` to a power `−t/τ` shrinks by the factor `e` whenever `t` grows by `τ`. That shrinking step is called one time constant. After five time constants the remainder is below one percent. Engineers therefore say a transient is "over" after about `5τ`. Chapter 5 uses the decibel, which is a compressed logarithm for ratios:

```
ratio in decibels = 20 log10 (amplitude ratio)
```

A factor of ten in amplitude is 20 dB. A factor of two is about 6.02 dB. Memorise those two benchmarks and most decibel readings become estimates you can do mentally.

## 0.11 Deep dives

### 0.11.1 Three unknowns by Gaussian elimination

Mesh analysis applied to three meshes needs a 3×3 solve (Chapter 1, Section 1.5.1 works the basic two-mesh pattern; Worked Example 0.16 below works three unknowns). The pattern extends directly. Three unknowns: stack the equations and eliminate (Section 0.5.2), rather than expanding 3×3 determinants.

**Worked Example 0.16 — three-unknown system.**

**Problem:** Solve `x + y + z = 6`, `2x - y + z = 3`, `x + 2y - z = 2`.

**Solution:**

1. Eliminate: second minus twice first gives `−3y − z = −9`, i.e. `3y + z = 9`. Third minus first gives `y − 2z = −4`.

2. Back-substitute: from `z = 9 − 3y` in `y − 2z = −4`: `y − 18 + 6y = −4`, so `7y = 14`, `y = 2`, then `z = 3`, and `x = 6 − 2 − 3 = 1`.

3. Check in the originals: `1 + 2 + 3 = 6` ✓; `2 − 2 + 3 = 3` ✓; `1 + 4 − 3 = 2` ✓. Arithmetic slips, not method slips, dominate errors here.

4. Always substitute back. It costs ten seconds and saves the question.

**Engineering check:** `1+2+3 = 6` ✓, `2-2+3 = 3` ✓, `1+4-3 = 2` ✓

### 0.11.2 Energy decays twice as fast as voltage

Capacitor voltage decays as `e^(-t/τ)`. Stored energy `(1/2)Cv^2` therefore decays as `e^(-2t/τ)`. Energy halves faster than voltage falls.

**Worked Example 0.17 — capacitor energy decay.**

**Problem:** `C = 100 µF` charged to 50 V. Find the initially stored energy.

**Solution:**

1. Initial energy: `(1/2)(100×10^-6)(50^2) = 0.125 J`.

2. After one time constant, voltage is `50 e^-1 = 18.3939 V`.

3. Energy then is `0.125 × e^-2 = 0.0169 J`.

4. Voltage kept 36.79 percent. Energy kept only 13.53 percent.

**Engineering check:** That squared relationship returns in Chapter 3 discharge problems. ✓

### 0.11.3 Decibels without tears

Amplitude ratios use `20 log10`. Power ratios use `10 log10`. Halving an amplitude is −6.0206 dB. Doubling a power is +3.0103 dB. Memorise 6 dB per halving/doubling of amplitude and 3 dB per doubling of power. Chapter 5 bandwidth readings use exactly these benchmarks.

### 0.11.4 Source-free RL decay worked

**Worked Example 0.18 — inductor current decay.**

**Problem:** `L = 0.2 H`, `R = 10 Ω`, initial current 2 A, source removed. Find the time constant and the current decay `i(t)`.

**Solution:**

1. Time constant: `τ = L/R = 0.02 s`.

2. Current: `i(t) = 2 e^(-t/0.02)` A.

3. At one time constant: `i = 0.7358 A`.

**Engineering check:** The method is Chapter 0, Section 0.8 with `x_final = 0`. ✓

### 0.11.5 Pioneer spotlight: Steinmetz and the phasor

Charles Proteus Steinmetz (1865–1923) turned AC analysis into algebra. His insight was audacious in the 1890s. Treat a sine wave as a rotating arrow. Then multiplication by `jω` replaces differentiation. Generators, motors and transmission lines all became phasor diagrams. Modern simulation software still solves his equations, only faster. Every phasor diagram in Chapters 4 to 6 is his legacy.

### 0.11.6 Common errors clinic

**Error 1: adding magnitudes instead of phasors.**
Two voltages 138 V and 184 V in quadrature sum to 230 V, not 322 V. Vectors first, scalars second. Chapter 4 drills this.

**Error 2: degrees where radians are required.**
Calculators in radian mode expect `ωt` in radians. Trigonometric tables in textbooks often use degrees. State the mode. Convert explicitly: `1 rad = 57.2958°`.

**Error 3: `M` for milli.**
Mega is 10<sup>6</sup>, milli is 10<sup>-3</sup>. `MW` and `mW` differ by 10<sup>9</sup>. Write the prefix, then verify by magnitude.

**Error 4: forgetting the conjugate in reciprocals.**
`1/(3+j4)` is `(3-j4)/25`, not `1/3 - j/4`. Multiply by the conjugate over its magnitude squared.

**Error 5: negative time constants.**
`τ = RC` or `L/R` with positive component values is positive. A negative exponent sign in the solution is correct. A negative time constant itself signals an algebra slip.

### 0.11.7 Concept check (answers inline)

**Q1.** Why does `j` appear in phasor algebra?
**Answer:** `j` rotates by +90 degrees. Differentiation of a sine is a 90-degree shift, so `jω` performs it algebraically.

**Q2.** A formula gives energy in volts. What is wrong?
**Answer:** Energy must be joules. Volts alone are joules per coulomb. A charge or current factor is missing.

**Q3.** After two time constants, what fraction of a step remains?
**Answer:** `e^-2 = 0.1353` remains, so 86.47 percent is complete.

**Q4.** When is Cramer's rule useless?
**Answer:** When the determinant is zero (dependent or contradictory equations follow; reinterpret the circuit) — and, by hand, beyond 2×2, where Gaussian elimination (Section 0.5.2) replaces it.

**Q5.** Why check by substitution?
**Answer:** It verifies the original equations directly, catching transcription and arithmetic slips that determinant routines hide.

### 0.11.8 Complex-Number Drills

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

5. Multiply magnitudes and add angles as a check: `5 × 1.4142 = 7.0711`; `53.1301° - 45° = 8.1301°`.

**Engineering check:** Both routes agree. Circuits in Chapter 4 use this move hundreds of times. ✓

**Drill sequence for fluency.**
1. `(2 - j) + (5 + 3j) = 7 + 2j`. Addition stays rectangular.
2. `(6∠60°)(0.5∠-30°) = 3∠30°`. Multiplication prefers polar.
3. `1/(3 + 4j)`: rationalise to `(3 - 4j)/25 = 0.12 - 0.16j`. Magnitude 0.2, angle `-53.1301°`.
4. `(8∠120°)/(4∠30°) = 2∠90° = 2j`. Division subtracts angles.
Rule: add and subtract in rectangular. Multiply and divide in polar. Convert only at the boundary. Fewer conversions mean fewer errors.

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
- **P0.1** Convert `40∠-70°` to rectangular form. `[A]`
- **P0.2** Write `(3 + j4)(0.12 - j0.16)` without brackets and state the result. `[A]`
- **P0.3** A cosine has `cos θ = 0.5` and `sin θ = 0.866`. Find `θ` in degrees. `[A]`
- **P0.4** Find (a) the rms value of a 50 V peak sine wave, (b) the peak value of a 230 V rms sine wave. `[A]`
- **P0.5** Limiting case: as `ω → ∞`, what happens to `XL = ωL` and `XC = 1/(ωC)`? What does a series RC impedance tend to? `[A]`
- **P0.6** A phasor has magnitude M = 0. What is its angle θ? Why is the static angle meaningless here? `[A]`

**Section B — standard.**
- **P0.7** Add `6∠-40°` and `8∠70°`. Give the sum in rectangular and polar form. `[B]`
- **P0.8** Divide `10∠60°` by `2∠-30°`. Give the result in rectangular and polar form. `[B]`
- **P0.9** Solve by Cramer's rule: `3x + 2y = 16`; `x + 4y = 14`. Find x and y. `[B]`
- **P0.10** Solve `2x + y = 7` and `x + 3y = 11` by Cramer's rule. `[B]`
- **P0.11** A quantity has dimensions `[M L^2 T^-3 I^-2]`. Name the electrical quantity and give its unit symbol. `[B]`
- **P0.12** Estimate the resistance of 25 m of copper wire of 1.5 mm<sup>2</sup> cross-section (`ρ = 1.72×10^-8 Ω·m`). State whether the result is milliohms or ohms. `[B]`
- **P0.13** Convert `(5 + j12)` to polar form, then divide by `(3∠40°)`. Give magnitude and angle. `[B]`
- **P0.14** Current `i(t) = 8e^(−50t) A` flows in L = 0.2 H. Find vL at t = 0. `[B]`
- **P0.15** Solve by determinant: `2x − y = 5`; `x + 3y = 10`. Find x and y. `[B]`

**Section C — extension.**
- **P0.16** An RC circuit has `R = 10 kΩ` and `C = 2 µF`. Find the time constant in seconds, and the fraction of the total change completed after one time constant. `[C]`
- **P0.17** A series RLC circuit has `R = 100 Ω`, `L = 0.2 H`, `C = 50 µF`. Find `α`, `ω0` and `ωd`, and state the damping regime. `[C]`
- **P0.18** Derive magnitude and angle formulae for a series RL impedance `Z = R + jωL` from rectangular form. `[C]`
- **P0.19** Design: choose one E24 pair (R in kΩ, C in µF) giving a time constant τ = RC = 2 ms. State the pair and verify τ. `[C]`

Answers to all problems are in Appendix C.
