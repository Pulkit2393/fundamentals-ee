# Chapter 0 — Mathematical and Physical Toolkit for Electrical Engineers

Prerequisite toolkit, taught in full so that no earlier mathematics is assumed.

### Why This Matters

Every result in this book is a number with a unit, an angle, or a decaying exponential, so the toolkit comes first. On the bench, a misplaced decimal or a degree-radian slip can destroy a component before theory is tested. Complex algebra turns sine-wave calculus into rotation arithmetic, phasors compress steady-state AC behaviour into one complex division, and standard templates solve RC and RL switching directly. Dimensional and order-of-magnitude checks then run through every chapter as cheap insurance: unbalanced units or absurd sizes mean the answer is wrong whatever the algebra says.

## 0.0 How to use this chapter

Electrical engineering uses a small set of mathematical ideas again and again. This toolkit is an overview of the whole book's mathematics, and the prerequisite base for the electronics bridge in Appendix A.
This chapter teaches every one of those ideas.
Nothing later in the book needs mathematics beyond this chapter.
Read the sections in order the first time.
Later, return only to the section you need.

Each section follows the same pattern.
First comes a plain idea in everyday words.
Then comes the symbol and the equation.
Then comes a worked example with numbers checked by computer algebra.
Finally comes a short check you can do yourself.

Symbols used in this chapter are defined where they first appear.
Units are stated with every numerical result.
Angles are in degrees unless the word radian is stated.

## 0.1 SI units, prefixes and symbols

### 0.1.1 The seven base units you will meet

Physics measurements are built from base units.
Only a few base units appear in this book.

| Quantity | Symbol | SI unit | Unit symbol |
|---|---|---|---|
| length | `l` | metre | m |
| mass | `m` | kilogram | kg |
| time | `t` | second | s |
| electric current | `i` | ampere | A |
| temperature | `T` | kelvin | K |
| amount of substance | `n` | mole | mol |
| luminous intensity | `I_v` | candela | cd |

Every other electrical unit is made from these.
Voltage is energy per unit charge.
Its unit is the volt, symbol V.
Resistance is voltage per unit current.
Its unit is the ohm, symbol Ω.
Power is energy per unit time.
Its unit is the watt, symbol W.

### 0.1.2 Prefixes for very large and very small values

Electrical values span an enormous range.
A laboratory current may be milliamperes.
A transmission voltage may be hundreds of kilovolts.
Prefixes keep the numbers readable.

| Prefix | Symbol | Means | Example |
|---|---|---|---|
| mega | M | 10^6 | 2 MW = 2 × 10^6 W |
| kilo | k | 10^3 | 47 kΩ = 47 × 10^3 Ω |
| milli | m | 10^-3 | 250 mA = 0.250 A |
| micro | µ | 10^-6 | 10 µF = 10 × 10^-6 F |
| nano | n | 10^-9 | 47 nF = 47 × 10^-9 F |
| pico | p | 10^-12 | 100 pF = 100 × 10^-12 F |

A common slip is to confuse `M` with `m`.
Capital `M` means mega, a million.
Lower-case `m` means milli, a thousandth.
Write `MW` for megawatt and `mW` for milliwatt.
They differ by a factor of one billion.

**Worked Example 0.1 — prefix conversion.**

**Problem:** A capacitor is marked 4700 pF. Find its value in microfarads.

**Solution:**

1. 4700 pF = 4700 × 10^-12 F = 4.7 × 10^-9 F.

2. In microfarads this is 0.0047 µF.

**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF, and 0.0047 µF agrees with that expectation. ✓

### 0.1.3 RMS voltage of the supply mains

Household supply is quoted as an rms value.
For a sine wave, rms value means peak divided by √2.

**Worked Example 0.2 — peak from rms.**

**Problem:** Indian household supply is 230 V rms. Find the peak voltage.

**Solution:**

1. Its peak voltage is 230 × √2 = 325.27 V.

2. The voltage actually reaches ±325.27 V twice in every cycle.

**Engineering check:** Insulation and capacitor ratings must exceed the peak, not the rms figure. ✓

## 0.2 Dimensions: a free error detector

Every physical quantity has dimensions.
Length is `L`, time is `T`, and current is `I` in dimension notation.
Voltage has dimensions of energy divided by charge.
Energy is power times time.
Charge is current times time.
So voltage dimensions reduce to power divided by current.
With mass `M`, length `L`, time `T` and current `I` as the fundamentals, the five working signatures are: energy `[M L² T⁻²]`; charge `[I T]`; voltage `V` = energy/charge = `[M L² T⁻³ I⁻¹]`; resistance `Ω` = V/I = `[M L² T⁻³ I⁻²]`; power `W` = energy/time = `[M L² T⁻³]`; inductance `H` (from `v = L di/dt`) = `[M L² T⁻² I⁻²]`; capacitance `F` = charge/voltage = `[M⁻¹ L⁻² T⁴ I²]`. Every formula in this book can be audited against these signatures.

A correct equation has identical dimensions on both sides.
This gives a powerful checking habit.
After deriving any formula, compare the dimensions of both sides.
If they differ, the formula is wrong.
No calculation can rescue a dimensionally wrong formula.

**Worked Example 0.3 — dimension check of `P = VI`.**

**Problem:** Power dimensions: watts = joules per second. Find the dimensions of power and check that `V I` has the same dimensions.

**Solution:**

1. Voltage times current: (joules per coulomb) × (coulombs per second) = joules per second.

2. Both sides are joules per second.

**Engineering check:** The formula passes the dimension check. ✓

**Worked Example 0.4 — stored energy dimensions.**

**Problem:** An inductor stores energy `w_L = (1/2) L i^2`. Find the dimensions of the stored-energy expressions.

**Solution:**

1. Inductance has unit henry = volt-second per ampere.

2. So `L i^2` has units (V·s/A) × A^2 = V·A·s = W·s = J.

3. Energy units match on both sides.

4. For `L = 0.5 H` and `i = 2 A`, energy is `(1/2)(0.5)(2^2) = 1.0 J`.

5. A capacitor stores `w_C = (1/2) C v^2`.

```
For C = 100 µF and v = 100 V, energy is (1/2)(100 × 10^-6)(100^2) = 0.5 J
```

**Engineering check:** Limiting case: at i = 0 both stored energies vanish, and the unit chain henry·A² = (V·s/A)·A² = J confirms no hidden dimensionless factor ✓.

## 0.3 Complex numbers: two numbers in one symbol

### 0.3.1 Why complex numbers appear in circuits

Alternating quantities have a size and a phase.
A single ordinary number cannot carry both facts.
A complex number carries both facts at once.
That is its only job in this book.

A complex number is written `a + jb`.
Here `a` is the real part and `b` is the imaginary part.
The symbol `j` means √−1.
Engineers write `j` because `i` is already used for current.
No physical wire carries an "imaginary" current.
The `j` part simply records a 90-degree phase shift.

### 0.3.2 Rectangular form and polar form

Rectangular form lists the two parts directly: `a + jb`.
Polar form lists a magnitude and an angle: `M∠θ`.
The magnitude is `M = √(a² + b²)`.
The angle is `θ = tan^-1(b/a)`, with care about the quadrant.
Conversion back to rectangular form uses:

```
a = M cos θ        b = M sin θ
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

3. Check by magnitude: √(86.60² + 50.00²) = 100.

4. Check by angle: tan^-1(50.00/86.60) = 30°.

**Engineering check:** Both checks pass. ✓

### 0.3.3 Arithmetic rules

Addition and subtraction are easiest in rectangular form.
Add the real parts together.
Add the imaginary parts together.
Multiplication and division are easiest in polar form.
Magnitudes multiply or divide.
Angles add or subtract.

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

6. Direct expansion confirms it: `(2 + 3j)(1 - j) = 2 - 2j + 3j - 3j² = 5 + j`,

**Engineering check:** because `j² = -1`. ✓

### 0.3.4 The conjugate

The conjugate of `a + jb` is `a - jb`.
Its angle has the opposite sign.
Its magnitude is unchanged.
Conjugates appear when power is computed from phasors in Chapter 5.
Division by a complex number uses its conjugate:

```
1/(a + jb) = (a - jb) / (a² + b²)
```

**Worked Example 0.8 — reciprocal.**

**Problem:** Find `1/(3 + j4)`.

**Solution:**

1. Denominator magnitude squared: 3² + 4² = 25.

```
1/(3 + j4) = (3 - j4)/25 = 0.12 - j0.16
```

2. In polar form this is `0.2∠-53.13°`.

**Engineering check:** multiply back: `(3 + j4)(0.12 - j0.16) = 0.36 + 0.64 + j(-0.48 + 0.48) = 1`. ✓

## 0.4 Phasors: freezing a rotating arrow

### 0.4.1 From sine wave to phasor

A sinusoid has the form `v(t) = V_m sin(ωt + θ)`.
Here `V_m` is the peak value.
`ω` is the angular frequency in radians per second.
`θ` is the phase angle at time zero.
The phasor of this sinusoid is `**V** = V_m∠θ` when the sine form is the reference.
All sinusoids in one circuit share the same `ω`.
So their phasors can be added and divided like complex numbers.
Differentiation becomes multiplication by `jω`.
Integration becomes division by `jω`.
Chapter 4 uses these two facts on every page.

A cosine reference is equally common.
Since `sin(x) = cos(x - 90°)`, the same physical wave
`v(t) = 50 sin(ωt + 30°)` also equals `50 cos(ωt - 60°)`.
Its cosine-reference phasor is `50∠-60°`.
State the reference once, then never change it mid-problem.

**Worked Example 0.9 — sine phasor to cosine phasor.**

**Problem:** Wave: `v(t) = 50 sin(ωt + 30°)`. Find the cosine-reference form of the wave.

**Solution:**

1. Sine-reference phasor: `50∠30°`.

2. Cosine form: `v(t) = 50 cos(ωt - 60°)`.

3. Cosine-reference phasor: `50∠-60°`.

4. The 50 is a peak amplitude, not an rms value: the rms value of this wave is `50/√2 = 35.36 V`. Phasors in this example carry peak amplitudes; Chapter 4 fixes one convention for power work.

5. Instantaneous value at `t = 0`: the cosine form gives `50 cos(−60°) = 25 V`.

6. Both forms agree, as they must.

**Engineering check:** at `t = 0` the wave value is `50 sin 30° = 25 V`. ✓

### 0.4.2 Impedance in one paragraph

Impedance `**Z**` is phasor voltage divided by phasor current.
A resistor has impedance `R`, a pure real number.
An inductor has impedance `jωL`, purely imaginary and positive.
A capacitor has impedance `1/(jωC) = -j/(ωC)`, purely imaginary and negative.
Chapter 4 derives each of these results.
Here they are stated only so the symbols are not strangers later.

## 0.5 Determinants and Cramer's rule

### 0.5.1 Solving two equations at once

Many circuit steps produce two unknown quantities at once.
The unknowns might be two mesh currents.
Or a voltage together with a current.
Cramer's rule solves such pairs by determinants.
Residual checking by substitution then confirms the answer.

For equations `a1 x + b1 y = c1` and `a2 x + b2 y = c2`,
define `D = a1 b2 - a2 b1`.
If `D` is not zero, the solution is:

```
x = (c1 b2 - c2 b1) / D        y = (a1 c2 - a2 c1) / D
```

If `D = 0`, the equations are either dependent or contradictory.
Dependent equations describe the same line.
Contradictory equations describe parallel lines that never meet.
In circuits, `D = 0` usually signals a degenerate circuit model
worth re-examining, not a number to force through the formula.

**Worked Example 0.10 — Cramer's rule for two unknowns.**

**Problem:** Solve `3x + 2y = 12` and `x + 4y = 12`.

**Solution:**

1. `D = 3(4) - 1(2) = 10`.

2. `x = (12×4 - 12×2)/10 = 24/10 = 2.4`.

3. `y = (3×12 - 1×12)/10 = 24/10 = 2.4`.

**Engineering check:** *Check by substitution:* `3(2.4) + 2(2.4) = 12` ✓ and `2.4 + 4(2.4) = 12` ✓

### 0.5.2 Three unknowns

With three unknowns, write the coefficient determinant `D` of the 3×3 array.
Replace one column at a time by the constants column to get `Dx`, `Dy`, `Dz`.
Then `x = Dx/D`, `y = Dy/D`, `z = Dz/D`.
A 3×3 determinant is evaluated by expanding along any row or column.
Computer algebra was used to prepare every three-unknown answer in this book.
You are expected to set up the arrays correctly and check by substitution.
Chapter 2 uses this method for three-mesh circuits.

## 0.6 Differentiation: measuring the rate of change

### 0.6.1 The derivative as a slope

Differentiation measures how fast a quantity changes.
The derivative of `f(t)` is written `df/dt`.
For a power, `d(t^n)/dt = n t^(n-1)`.
Differentiation is linear.
The derivative of a sum is the sum of derivatives.
Constants vanish: the derivative of a constant is zero.

Three derivative facts carry the whole book:

```
d/dt [sin(ωt)] = ω cos(ωt)
d/dt [cos(ωt)] = -ω sin(ωt)
d/dt [e^(t/T)] = (1/T) e^(t/T)
```

The chain rule handles an inner function.
If `y = g(u)` and `u` depends on `t`, then `dy/dt = (dg/du)(du/dt)`.
In words: multiply the outer rate by the inner rate.

**Worked Example 0.11 — slope of a sine wave.**

**Problem:** Let `v(t) = 5 sin(20t)` volts, with `t` in seconds. Find `dv/dt` as a function of time.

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

An inductor obeys `v = L di/dt`.
A capacitor obeys `i = C dv/dt`.
Both laws say a voltage or current is a rate of change.
Chapter 3 is built entirely on these two laws.

## 0.7 Integration: accumulation and area

### 0.7.1 The integral as an accumulated amount

Integration undoes differentiation.
The integral of `f(t)` is written `∫ f(t) dt`.
A definite integral accumulates between two times.
Charge is the prime example: `q = ∫ i dt`.
Energy is likewise accumulated power: `w = ∫ p dt`.
Units confirm the meaning.
Ampere-seconds are coulombs of charge.
Watt-seconds are joules of energy.

Useful integrals mirror the derivatives of Section 0.6:

```
∫ sin(ωt) dt = -cos(ωt)/ω
∫ cos(ωt) dt = sin(ωt)/ω
∫ e^(-t/T) dt = -T e^(-t/T)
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

A circuit with one inductor or one capacitor changes exponentially.
Its governing equation has the form:

```
T (dx/dt) + x = x_final
```

Here `x` is the current or voltage of interest.
`T` is the time constant, measured in seconds.
`x_final` is the value `x` approaches as time grows large.
This single shape covers every first-order circuit in Chapter 3.

### 0.8.2 The standard solution shape

With initial value `x(0) = x0`, the solution is:

```
x(t) = x_final + (x0 - x_final) e^(-t/T)
```

Read it as three facts.
The term `x_final` is where the quantity is heading.
The bracket is the starting gap from that destination.
The exponential shrinks the gap smoothly to zero.
After one time constant, the gap is `e^-1 = 0.3679` of its start.
So the quantity has covered `1 - 0.3679 = 0.6321`, about 63 percent, of the journey.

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

**Engineering check:** Time constant here is `T = L/R`. ✓

### 0.8.3 Recipes used in Chapter 3

For any first-order circuit, follow five steps.
First, find the final value with the switch in its final position for a long time.
Second, find the initial value from continuity of inductor current or capacitor voltage.
Third, find the time constant from the resistance seen by the storage element.
Fourth, write the standard shape with your three numbers.
Fifth, differentiate your answer and substitute back into the circuit equation.
Step five catches almost every algebra slip.

## 0.9 Second-order differential equations: two storage elements

### 0.9.1 The model equation and its two numbers

A circuit with both an inductor and a capacitor oscillates or settles sluggishly.
Its equation has the form:

```
d²x/dt² + 2α (dx/dt) + ω0² x = forcing
```

Here `ω0` is the undamped natural angular frequency, in radians per second.
`α` is the neper frequency, also in radians per second.
The name "neper" honours the unit of decay used in logarithms.
Both numbers are computed from the circuit constants in Chapter 3.
Only their meaning is fixed here.

### 0.9.2 Three damping regimes

Compare `α` with `ω0`.
If `α > ω0`, the response is overdamped.
It decays without crossing the final value.
If `α = ω0`, the response is critically damped.
It returns fastest without overshoot.
If `α < ω0`, the response is underdamped.
It oscillates while decaying.
The oscillation angular frequency is `ωd = √(ω0² - α²)`.

**Worked Example 0.15 — series RLC regime identification.**

**Problem:** Series circuit: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`. Find α, ω0 and ωd, and state whether the response is underdamped, critically damped or overdamped.

**Solution:**

1. For this circuit `α = R/(2L) = 20/(0.2) = 100 s^-1`.

```
And ω0 = 1/√(LC) = 1/√(0.1 × 100×10^-6) = 316.23 rad/s
```

2. Since `α = 100 < ω0 = 316.23`, the response is underdamped.

3. Damped frequency: `ωd = √(316.23² - 100²) = 300.00 rad/s`.

4. The damped frequency is 300 rad/s, close to ω0 because the damping here is light.

5. Light damping (α much smaller than ω0) leaves ωd barely below ω0, so the ring-down oscillates almost at the natural frequency.

**Engineering check:** Computer algebra verified all three figures. ✓

## 0.10 Exponentials, logarithms and decibels

### 0.10.1 The e-folding idea

Raising `e` to a power `t/T` shrinks by the factor `e` whenever `t` grows by `T`.
That shrinking step is called one time constant.
After five time constants the remainder is below one percent.
Engineers therefore say a transient is "over" after about `5T`.
Chapter 5 uses the decibel, which is a compressed logarithm for ratios:

```
ratio in decibels = 20 log10 (amplitude ratio)
```

A factor of ten in amplitude is 20 dB.
A factor of two is about 6.02 dB.
Memorise those two benchmarks and most decibel readings become estimates you can do mentally.

## 0.11 Deep dives

### 0.11.1 Three unknowns by Cramer's rule

Chapter 2 mesh analysis with three meshes needs a 3×3 solve.
The pattern extends directly.
Determinant `D` uses all nine coefficients.
Replace one column at a time by the constants to get `Dx`, `Dy`, `Dz`.

**Worked Example 0.16 — three-unknown system.**

**Problem:** Solve `x + y + z = 6`, `2x - y + z = 3`, `x + 2y - z = 2`.

**Solution:**

1. Computer algebra gives `x = 1`, `y = 2`, `z = 3`.

2. In examinations, write the three determinants explicitly.

3. Arithmetic slips, not method slips, cost marks here.

4. Always substitute back. It costs ten seconds and saves the question.

**Engineering check:** `1+2+3 = 6` ✓, `2-2+3 = 3` ✓, `1+4-3 = 2` ✓

### 0.11.2 Energy decays twice as fast as voltage

Capacitor voltage decays as `e^(-t/T)`.
Stored energy `(1/2)Cv²` therefore decays as `e^(-2t/T)`.
Energy halves faster than voltage falls.

**Worked Example 0.17 — capacitor energy decay.**

**Problem:** `C = 100 µF` charged to 50 V. Find the initially stored energy.

**Solution:**

1. Initial energy: `(1/2)(100×10^-6)(50²) = 0.125 J`.

2. After one time constant, voltage is `50 e^-1 = 18.3939 V`.

3. Energy then is `0.125 × e^-2 = 0.0169 J`.

4. Voltage kept 36.79 percent. Energy kept only 13.53 percent.

**Engineering check:** That squared relationship returns in Chapter 3 discharge problems. ✓

### 0.11.3 Estimation: wire resistance and drop

**Worked Example 0.18 — household wire drop estimate.**

**Problem:** A 20 m run (go and return = 40 m) of 1.5 mm² copper feeds a load. Find the voltage drop in the run.

**Solution:**

1. `Resistance: R = (1.72×10^-8 × 40)/(1.5×10^-6) = 0.4587 Ω`.

2. At 10 A, drop along the run is `4.5867 V`.

3. On a 230 V supply that is about 2 percent.

4. Wiring rules limit such drops for lighting quality.

**Engineering check:** Estimation like this belongs in every design conversation. ✓

### 0.11.4 Decibels without tears

Amplitude ratios use `20 log10`.
Power ratios use `10 log10`.
Halving an amplitude is −6.0206 dB.
Doubling a power is +3.0103 dB.
Memorise 6 dB per halving/doubling of amplitude and 3 dB per doubling of power.
Chapter 5 bandwidth readings use exactly these benchmarks.

### 0.11.5 Source-free RL decay worked

**Worked Example 0.19 — inductor current decay.**

**Problem:** `L = 0.2 H`, `R = 10 Ω`, initial current 2 A, source removed. Find the time constant and the current decay `i(t)`.

**Solution:**

1. Time constant: `T = L/R = 0.02 s`.

2. Current: `i(t) = 2 e^(-t/0.02)` A.

3. At one time constant: `i = 0.7358 A`.

**Engineering check:** The method is Chapter 0, Section 0.8 with `x_final = 0`. ✓

### 0.11.6 Pioneer spotlight: Steinmetz and the phasor

Charles Proteus Steinmetz (1865–1923) turned AC analysis into algebra.
His insight was audacious in the 1890s.
Treat a sine wave as a rotating arrow.
Then multiplication by `jω` replaces differentiation.
Generators, motors and transmission lines all became phasor diagrams.
Modern simulation software still solves his equations, only faster.
Every phasor diagram in Chapters 4 to 6 is his legacy.

### 0.11.7 Estimation: numbers before precision

Engineers estimate before they calculate precisely.
An estimate catches decimal-point disasters.
Example: household wiring drop was estimated in Worked Example 0.18.
The exact value was 4.5867 V on a 230 V supply, about 2 percent.
A student who first guesses "a few volts" will spot a 458 V answer instantly as nonsense.
Build the habit: predict magnitude and sign before algebra.
Then compute.
Then compare prediction with answer.
Disagreement means review, not acceptance.
Estimation also chooses instrument ranges.
A millivolt signal needs millivolt ranges.
A kilovolt bus needs kilovolt insulation.
Order-of-magnitude thinking is a safety skill, not a shortcut.

Dimensional estimation works too.
Energy in a charged capacitor must be volts squared times farads.
Volts squared times farads has units of joules.
Any formula missing the square is dimensionally impossible.
Section 0.2 gave the check. Practice it until it is automatic.

### 0.11.8 Common errors clinic

**Error 1: adding magnitudes instead of phasors.**
Two voltages 138 V and 184 V in quadrature sum to 230 V, not 322 V.
Vectors first, scalars second. Chapter 4 drills this.

**Error 2: degrees where radians are required.**
Calculators in radian mode expect `ωt` in radians.
Trigonometric tables in textbooks often use degrees.
State the mode. Convert explicitly: `1 rad = 57.2958°`.

**Error 3: `M` for milli.**
Mega is 10^6, milli is 10^-3.
`MW` and `mW` differ by 10^9.
Write the prefix, then verify by magnitude.

**Error 4: forgetting the conjugate in reciprocals.**
`1/(3+j4)` is `(3-j4)/25`, not `1/3 - j/4`.
Multiply by the conjugate over its magnitude squared.

**Error 5: negative time constants.**
`T = RC` or `L/R` with positive component values is positive.
A negative exponent sign in the solution is correct.
A negative time constant itself signals an algebra slip.

### 0.11.9 Concept check (answers inline)

**Q1.** Why does `j` appear in phasor algebra?
*Answer:* `j` rotates by +90 degrees. Differentiation of a sine is a 90-degree shift, so `jω` performs it algebraically.

**Q2.** A formula gives energy in volts. What is wrong?
*Answer:* Energy must be joules. Volts alone are joules per coulomb. A charge or current factor is missing.

**Q3.** After two time constants, what fraction of a step remains?
*Answer:* `e^-2 = 0.1353` remains, so 86.47 percent is complete.

**Q4.** When is Cramer's rule useless?
*Answer:* When the determinant is zero. Dependent or contradictory equations follow; reinterpret the circuit.

**Q5.** Why check by substitution?
*Answer:* It verifies the original equations directly, catching transcription and arithmetic slips that determinant routines hide.

### Extended study: complex-number drills

**Worked Drill 0.1 — multiply in rectangular, report in polar.**

**Problem:** Compute `(3 + 4j)(1 - j)`.

**Solution:**

1. `Expand: 3 - 3j + 4j - 4j² = 7 + j`.

2. Negative `j²` becomes positive real 4. That sign flip is the whole trick.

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
Rule: add and subtract in rectangular. Multiply and divide in polar.
Convert only at the boundary. Fewer conversions mean fewer errors.

### Extended study: first-order equation drill

**Worked Drill 0.2 — solve `dy/dt + 2y = 4`, `y(0) = 0`.**

**Problem:** Solve `dy/dt + 2y = 4` with `y(0) = 0`. Find `y(t)` and the steady-state value.

**Solution:**

1. Steady state: set `dy/dt = 0`, giving `y_ss = 4/2 = 2`.

2. Time constant: `1/2 = 0.5 s` (coefficient of y inverted).

3. Transient: `A·e^(-2t)`. Initial condition: `y(0) = 2 + A = 0`, so `A = -2`.

4. Complete solution: `y(t) = 2 - 2e^(-2t)`.

```
At t = 0.5 s: y = 2 - 2e^-1 = 1.2642
```

5. At `t = 2.5 s` (five time constants): `y = 2 - 2e^-5 = 1.9865`.

6. Chapter 3 RL and RC transients are this exact drill with current or voltage in place of y.

**Engineering check:** Second-order equations (Drill pattern in Section 0.9) govern RLC ringing and machine swings alike. ✓

### Extended study: reading graphs like an engineer

Axes first, curve second, numbers third.
State what the horizontal axis physically represents before interpreting slope.
Slope of charge versus time is current. Slope of flux linkage versus time is voltage.
Area under a power curve is energy. Area under a B-H loop is loss per cycle.
Every graph in later chapters rewards that order of operations.
Sketch axes with units on every rough calculation in examinations.
Markers reward labelled axes; untrained readers misread unlabelled curves.

### Extended study: estimation before precision

Order-of-magnitude checks catch keystroke errors.
A 230 V, 1 kW heater draws about 4.3 A, never 430 A.
A 10 ohm resistor at 10 V dissipates 10 W, not 1000 W.
Mains frequency is 50 Hz everywhere in India, so a millisecond is 1/20 cycle.
If a calculated angle exceeds 180° for a passive load, suspect a sign error.
Estimate first, compute second, sanity-check third.
That habit survives long after examinations end.

## 0.12 Chapter summary

- SI prefixes span from pico (10^-12) to mega (10^6). Capital `M` and lower-case `m` differ by 10^9.
- Dimensions must match on both sides of every equation. Check before calculating.
- Complex number `a + jb` equals `M∠θ` with `M = √(a²+b²)` and `a = M cos θ`, `b = M sin θ`.
- Add complex numbers in rectangular form. Multiply and divide in polar form.
- A phasor freezes a sinusoid into magnitude and angle. Differentiation multiplies by `jω`.
- Cramer's rule solves simultaneous linear equations. Always check by substitution.
- `∫ i dt` is charge. `∫ p dt` is energy.
- First-order response: `x(t) = x_final + (x0 - x_final) e^(-t/T)`.

## 0.13 Problems

**Section A — conceptual.**
- **P0.1** Convert `100∠30°` to rectangular form. `[A]`
- **P0.2** Write `(3 + j4)(0.12 - j0.16)` without brackets and state the result. `[A]`
- **P0.3** A cosine has `cos θ = 0.5` and `sin θ = 0.866`. Find `θ` in degrees. `[A]`
- **P0.4** Find (a) the rms value of a 50 V peak sine wave, (b) the peak value of a 230 V rms sine wave. `[A]`

**Section B — standard.**
- **P0.5** Add `6∠-40°` and `8∠70°`. Give the sum in rectangular and polar form. `[B]`
- **P0.6** Divide `10∠60°` by `2∠-30°`. Give the result in rectangular and polar form. `[B]`
- **P0.7** Solve `3x + 2y = 12` and `x + 4y = 12` by Cramer's rule. `[B]`
- **P0.8** Solve `2x + y = 7` and `x + 3y = 11` by Cramer's rule. `[B]`
- **P0.9** For `v(t) = 5 sin(20t)` volts, find `dv/dt` at `t = 0.1 s`. `[B]`
- **P0.10** Evaluate the definite integral of `4 cos(10t)` from `t = 0` to `t = 0.5`. `[B]`

**Section C — extension.**
- **P0.11** An RC circuit has `R = 10 kΩ` and `C = 2 µF`. Find the time constant in seconds, and the fraction of the total change completed after one time constant. `[C]`
- **P0.12** A series RLC circuit has `R = 100 Ω`, `L = 0.2 H`, `C = 50 µF`. Find `α`, `ω0` and `ωd`, and state the damping regime. `[C]`

Answers to all problems are in Appendix C.
