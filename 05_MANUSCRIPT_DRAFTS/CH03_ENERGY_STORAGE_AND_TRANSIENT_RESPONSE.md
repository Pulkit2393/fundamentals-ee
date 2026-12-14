# Chapter 3 — Energy Storage and Transient Response

RC and RL step/natural response, initial conditions. — series/parallel RLC regimes. `[Advanced Extension]` — complete-response bookkeeping and critical-damping design.

### Why This Matters

Steady-state formulas describe circuits that have forgotten how they got there, but hardware lives in the transition. Breakers, relay contacts, and power transistors survive or fail in the first milliseconds after switching, when inductor current and capacitor voltage, which cannot change instantly, force voltage spikes, inrush currents, and energy dissipation that steady-state theory never predicts. First-order transient templates turn those milliseconds into computable exponentials with one time constant each. Designing clamps, snubbers, and discharge paths is designing for this interval, and Chapter 3 builds the tools before later chapters need them.

## 3.0 Storage elements remember

An inductor stores energy in its magnetic field: `w_L = (1/2) L i_L²`.
A capacitor stores energy in its electric field: `w_C = (1/2) C v_C²`.
Stored energy cannot jump in zero time with finite power.
Therefore inductor current and capacitor voltage are continuous.
They cannot change instantly unless an infinite impulse acts.
Every transient in this chapter follows from that one sentence.

Two constitutive laws govern the elements:

```
inductor:    v_L = L di_L/dt
capacitor:   i_C = C dv_C/dt
```

Kirchhoff's laws (Chapter 1) plus these two laws give one differential equation
per independent storage element.
Chapter 0, Sections 0.8 and 0.9, taught how to solve those equations.
This chapter applies the recipes to circuits.

## 3.1 RC circuits: charging and discharging

### 3.1.1 Charging from rest

A source `Vs` charges capacitor `C` through resistor `R`.
KVL gives `RC dv_C/dt + v_C = Vs`.
Time constant is `T = RC`.
With `v_C(0) = 0`:

```
v_C(t) = Vs (1 - e^(-t/T))        i_C(t) = (Vs/R) e^(-t/T)
```

At `t = 0` the capacitor acts like a short circuit.
Current is maximal: `Vs/R`.
At large `t` the capacitor acts like an open circuit.
Current falls to zero.
Voltage rises to `Vs`.

**Worked Example 3.1 — RC charging.**

**Problem:** `Vs = 10 V`, `R = 2 kΩ`, `C = 100 µF`, initially uncharged. Find the time constant and the capacitor voltage response vC(t).

**Solution:**

1. Time constant: `T = 2000 × 100×10^-6 = 0.2 s`.

2. Initial charging current: `10/2000 = 0.005 A = 5 mA`.

3. Voltage after one time constant: `10(1 - e^-1) = 6.3212 V`.

**Engineering check:** After five time constants (1 s) the capacitor is essentially full. ✓

### 3.1.2 Natural discharge

With the source disconnected, the capacitor empties through `R`:

```
v_C(t) = V0 e^(-t/T)        T = RC
```

**Worked Example 3.2 — RC discharge.**

**Problem:** `C = 47 µF`, `R = 1 kΩ`, initial voltage 12 V. Find the time constant and the discharge voltage vC(t).

**Solution:**

1. `T = 1000 × 47×10^-6 = 0.047 s`.

2. After one time constant: `v_C = 12 e^-1 = 4.4146 V`.

**Engineering check:** Each additional `T` multiplies the remainder by `e^-1 ≈ 0.3679`. ✓

## 3.2 RL circuits

### 3.2.1 Current rise from rest

A source `Vs` drives inductor `L` through resistor `R`.
KVL gives `L di_L/dt + R i_L = Vs`.
Time constant is `T = L/R`.
With `i_L(0) = 0`:

```
i_L(t) = (Vs/R) (1 - e^(-t/T))
```

Dual behaviour to the RC case appears.
At `t = 0` the inductor acts like an open circuit.
At large `t` it acts like a short circuit (its winding resistance aside).

**Worked Example 3.3 — RL charging.**

**Problem:** `Vs = 20 V`, `R = 5 Ω`, `L = 0.5 H`, initially de-energised. Find the time constant and the charging current iL(t).

**Solution:**

1. Time constant: `T = 0.5/5 = 0.1 s`.

2. Final current: `20/5 = 4 A`.

3. Current after one time constant: `4(1 - e^-1) = 2.5285 A`.

4. Initial rate of rise: `di/dt at 0 = Vs/L = 40 A/s`.

**Engineering check:** Computer algebra verified that this `i_L(t)` satisfies the circuit equation exactly (residual zero). ✓

### 3.2.2 Combining inductors and capacitors

Inductors combine like resistors when they share current (series) or voltage (parallel): series inductors aiding (fluxes add) give `Leq = L1 + L2`, and aiding flux sign flips for opposing connection (`Leq = L1 + L2 − 2M` with mutual term M, Chapter 7). Parallel inductors give `1/Leq = 1/L1 + 1/L2` (uncoupled). Capacitors combine in the dual way: parallel shares voltage, so `Ceq = C1 + C2`; series shares charge, so `1/Ceq = 1/C1 + 1/C2`. The pairing is worth memorising as a table: inductors in series add like resistors in series; capacitors in series combine reciprocally like resistors in parallel — because the shared variable, not the element, decides.

### 3.2.3 Switching onto AC: the transient term

An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution. The switching instant decides how large the transient is: switching at the voltage peak starts the steady-state current near its own peak in opposition, minimising the transient; switching at voltage zero maximises it.

**Worked Example 3.20 — switched-AC RL transient.**

**Problem:** Series RL: `R = 10 Ω`, `L = 0.1 H`, switched onto `230 V rms, 50 Hz` at the voltage zero crossing, with zero initial current. Find the current expression and the transient magnitude.

**Solution:**

1. Steady-state impedance: `Z = 10 + j31.4159 Ω`, `|Z| = 32.9691 Ω`, angle `72.3432°`. Steady current: `Iss = 230/32.9691 = 6.9762 A rms` lagging by `72.3432°`; peak value `9.8659 A`.

2. Time constant: `τ = L/R = 0.01 s` (decay rate `R/L = 100 s⁻¹`).

3. Complete response: `i(t) = 9.8659·sin(314.1593t − 72.3432°) + K·e^(−100t) A`. Initial condition `i(0+) = 0`: `K = −9.8659·sin(−72.3432°) = +9.4011 A`.

4. So `i(t) = 9.8659·sin(314.1593t − 72.3432°) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.

**Engineering check:** At `t = 0`: `9.8659·sin(−72.3432°) = −9.4011 A` cancels the transient term exactly. ✓

## 3.3 Non-zero initial energy and complete response

Real switching rarely starts from rest.
Continuity fixes the starting value.
The standard shape (Chapter 0, Section 0.8) then needs only the final value.

```
x(t) = x_final + (x(0+) - x_final) e^(-t/T)
```

Continuity says `v_C(0+) = v_C(0-)` and `i_L(0+) = i_L(0-)`.
Find `x(0-)` from the pre-switch steady circuit.
Find `x_final` from the post-switch steady circuit.
Find `T` from the resistance seen by the storage element after switching.

**Worked Example 3.4 — charging from a part-charged state.**

**Problem:** Source 15 V charges `C = 10 µF` through `R = 1 kΩ`, initial capacitor voltage 5 V. Find the time constant and the capacitor voltage response vC(t).

**Solution:**

1. Time constant: `T = 1000 × 10×10^-6 = 0.01 s`.

```
Response: v_C(t) = 15 + (5 - 15) e^(-t/0.01) = 15 - 10 e^(-100t) V
```

2. At one time constant: `v_C = 15 - 10 e^-1 = 11.3212 V`.

**Engineering check:** *Check limits:* at `t = 0` the formula gives 5 V ✓. As `t` grows it tends to 15 V ✓

### 3.3.1 Time constant from the terminals `[Advanced Extension]`

The resistance in `T = RC` or `T = L/R` is the Thevenin resistance
seen by the storage element (Chapter 2).
Kill independent sources, then measure resistance from the element's terminals.
Dependent sources stay alive, so use a test source if deactivation is unclear.

**Worked Example 3.5 — resistance seen by a capacitor.**

**Problem:** From a capacitor's terminals, 2 kΩ and 3 kΩ both lead to killed sources. Find the resistance seen by the capacitor.

**Solution:**

1. Seen resistance: `2000 ∥ 3000 = 1200 Ω`.

```
With C = 10 µF: T = 1200 × 10×10^-6 = 0.012 s
```

**Engineering check:** The parallel combination, not the larger resistor, sets the speed. ✓

## 3.4 Series and parallel RLC: source-free response

### 3.4.1 Series RLC

A series loop of `R`, `L`, `C` with initial energy obeys:

```
L d²q/dt² + R dq/dt + q/C = 0        (q = capacitor charge, i = dq/dt)
α = R/(2L)        ω0 = 1/√(LC)        ωd = √(ω0² - α²)  when α < ω0
```

Regimes follow Chapter 0, Section 0.9.
Underdamped current has the form `i(t) = e^(-αt) (A1 cos ωd t + A2 sin ωd t)`.
Two initial values fix `A1` and `A2`.
Continuity gives `v_C(0+)` directly.
KVL at `t = 0+` gives `di/dt(0+)`.

**Worked Example 3.6 — underdamped series ring-down.**

**Problem:** Loop: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, ω0, ωd and the ring-down current i(t).

**Solution:**

1. Damping and natural frequency first; the two initial conditions then fix the ring-down coefficients:

```
α = 20/(2×0.1) = 100 s^-1
```

```
ω0 = 1/√(0.1 × 100×10^-6) = 316.2278 rad/s
```

```
ωd = √(316.2278² - 100²) = 300 rad/s. Underdamped
```

```
KVL at t = 0+: L di/dt + R i + v_C = 0 gives di/dt(0+) = -10/0.1 = -100 A/s
```

```
With i(0) = 0, write i(t) = A e^(-100t) sin(300t)
```

2. Slope at zero: `A × 300 = -100`, so `A = -0.3333 A`.

```
At t = 5 ms: i = -0.3333 × e^-0.5 × sin(1.5) = -0.2017 A
```

3. The negative sign means current flows opposite to the assumed discharge direction.

**Engineering check:** Energy sloshes between `L` and `C` while `R` removes it. ✓

**Derivation (characteristic equation).** For the source-free series RLC loop, KVL gives `L·di/dt + R·i + (1/C)∫i dt = 0`; differentiating once: `i'' + (R/L)·i' + (1/LC)·i = 0`. Writing `2α = R/L` and `ω0² = 1/(LC)` gives the standard form `s² + 2αs + ω0² = 0` for trial solutions `e^(st)`. The roots `s = −α ± √(α² − ω0²)` select the regime: real distinct roots (α > ω0) overdamped, repeated root (α = ω0) critically damped, complex pair (α < ω0) underdamped. Three worked source-free cases follow with the Section 3.6.9 component set `L = 0.1 H`, `C = 100 µF`.

**Worked Example 3.17 — overdamped ring-down worked.**

**Problem:** Series RLC: `R = 2000 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, the characteristic roots, and i(t).

**Solution:**

1. `α = R/(2L) = 2000/0.2 = 10000 s⁻¹`; `ω0² = 1/(LC) = 100000 rad²/s²`. Since α > ω0, overdamped.

2. Roots of `s² + 20000s + 100000 = 0`: `s1 = −5.0013 s⁻¹`, `s2 = −19994.9987 s⁻¹` (both real, negative).

3. Form `i(t) = A1·e^(s1·t) + A2·e^(s2·t)`. Initial current zero: `A1 + A2 = 0`.

4. KVL at t = 0+: `L·di/dt(0+) = −vC(0) = −10`, so `di/dt(0+) = −100 A/s`. Slope condition: `A1·s1 + A2·s2 = −100` with `A2 = −A1`: `A1·(−5.0013 + 19994.9987) = −100` gives `A1 = −0.0050025 A`, `A2 = +0.0050025 A`.

5. `i(t) = 0.0050025·(e^(−19994.9987t) − e^(−5.0013t)) A`: a fast 50 µs spike term dies instantly, leaving the slow `−5.0013 s⁻¹` tail (time constant ≈ 0.2 s).

**Engineering check:** Slow-root dominance: at t = 10 ms the fast exponential is `e^(−200) ≈ 0`, and |i| ≈ `0.0050025·e^(−0.05) = 0.0048 A`. ✓

**Worked Example 3.18 — critically damped ring-down worked.**

**Problem:** Series RLC: `R = 63.2456 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, ω0, and i(t).

**Solution:**

1. `α = 63.2456/0.2 = 316.2278 s⁻¹`; `ω0 = 1/√(0.1 × 100×10⁻⁶) = 316.2278 rad/s`. Equal, so critically damped with repeated root `s = −316.2278 s⁻¹`.

2. Form `i(t) = (A1 + A2·t)·e^(−316.2278t)`. Initial current zero gives `A1 = 0`.

3. Slope at zero: `di/dt(0+) = −vC(0)/L = −10/0.1 = −100 A/s = A2`, so `i(t) = −100·t·e^(−316.2278t) A`.

4. Peak magnitude at `t = 1/α = 3.1623 ms`: `|i| = 100 × 0.0031623 × e^(−1) = 0.1163 A`, negative sign meaning current flows opposite to the assumed passive discharge direction.

**Engineering check:** Critical damping reaches zero fastest without overshoot — the `t·e^(−αt)` shape rises once (in magnitude) and decays, never crossing zero. ✓

**Worked Example 3.19 — forced step response (2nd order).**

**Problem:** Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF` (α = 100 s⁻¹, ωd = 300 rad/s), zero initial conditions. A 10 V DC step is applied at t = 0. Find `vC(t)` and its value at 5 ms.

**Solution:**

1. Particular solution (steady state): capacitor acts open, so `vC(∞) = 10 V`.

2. Homogeneous form: `vC(t) = 10 + e^(−100t)·(C1·cos(300t) + C2·sin(300t))`. Zero initial voltage: `C1 = −10`.

3. Initial current zero means `dvC/dt(0+) = 0` (since `i = C·dvC/dt`). Differentiating: `−100·C1 + 300·C2 = 0`, so `C2 = 100·C1/300 = −3.3333`.

4. `vC(t) = 10 − e^(−100t)·(10·cos(300t) + 3.3333·sin(300t)) V`.

5. At t = 5 ms: `e^(−0.5) = 0.6065`; bracket `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.3251 = 4.0325`; `vC = 10 − 0.6065 × 4.0325 = 7.5543 V`.

**Engineering check:** The capacitor voltage overshoots 10 V later in the cycle (underdamped step response), then settles — the sine coefficient C2 is what lets `vC` start flat, as zero initial current requires. ✓

### 3.4.2 Parallel RLC

A parallel group obeys the dual equation.
Now `α = 1/(2RC)` and `ω0 = 1/√(LC)` still hold.
Large parallel resistance means light damping.
Small parallel resistance means heavy damping.
That reversal from the series case traps many students.
Series resistance damps by opposition in the loop.
Parallel resistance damps by draining the node.

### 3.4.3 Critical damping values

Series critical resistance: `R_crit = 2√(L/C)`.
Parallel critical resistance: `R_crit = (1/2)√(L/C)`.
These set the boundary between ringing and creeping.
Measurement instruments are designed near critical damping (Chapter 12).
Surge suppressors exploit the overdamped side.

### 3.4.4 State-space form

Storage elements are states: with `x1 = vC` and `x2 = iL` for the series RLC loop, KVL and the capacitor law give `dx1/dt = x2/C` and `dx2/dt = −(R/L)·x2 − x1/L`, i.e. `ẋ = Ax` with `A = [[−R/L, −1/L], [1/C, 0]]` (source-free; an input adds a `Bu` term). The eigenvalues of A — roots of `det(sI − A) = 0` — are the characteristic roots of Section 3.4: `det(sI − A) = s² + (R/L)s + 1/(LC) = s² + 2αs + ω0²`. For the Section 3.6.9 values (R = 2000 Ω): `s² + 20000s + 100000 = 0`, roots `−5.0013` and `−19994.9987 s⁻¹`, matching the overdamped worked example exactly. State-space is therefore not a second theory: it is the same characteristic equation wearing matrix clothes, and the form that generalises to multi-state systems.

## 3.5 Step response bookkeeping `[Advanced Extension]`

For a forced second-order circuit, write:

```
x(t) = x_forced(t) + x_natural(t)
```

`x_forced` is the post-switch steady response (constant for DC step).
`x_natural` is the source-free solution of Section 3.4.
Match both initial values at `t = 0+`.
Continuity supplies `v_C(0+)` and `i_L(0+)`.
KVL/KCL at `0+` supplies one derivative.
Substitution into the circuit equation is the final check, as in Section 3.2.

## 3.6 Deep dives

### 3.6.1 RL discharge and voltage sign

**Worked Example 3.7 — inductor discharge.**

**Problem:** `L = 0.5 H`, `R = 10 Ω`, initial current 3 A, source removed at `t = 0`. Find the time constant and the decaying current i(t).

**Solution:**

1. Time constant: `T = 0.5/10 = 0.05 s`.

2. Current: `i(t) = 3 e^(-t/0.05)` A.

3. At one time constant: `i = 3 e^-1 = 1.1036 A`.

4. Right after switching, inductor voltage is `v_L = -iR = -30 V` in passive sign convention.

5. Negative means the inductor now supplies power, opposing the reference drop.

6. Sign discipline prevents the classic error of reporting +30 V.

**Engineering check:** State the reference direction before the sign. ✓

### 3.6.2 Complete response from a negative start

**Worked Example 3.8 — step from below zero.**

**Problem:** A 20 V step drives `R = 1 kΩ`, `C = 47 µF`. Initial capacitor voltage is −5 V. Find the time constant and the capacitor voltage response vC(t).

**Solution:**

1. `T = 1000 × 47×10^-6 = 0.047 s`.

2. `Response: v_C(t) = 20 + (-5 - 20) e^(-t/0.047) = 20 - 25 e^(-t/0.047) V`.

3. At one time constant: `v_C = 20 - 25 e^-1 = 10.803 V`.

4. Negative starts occur after polarity-reversed pre-charge. The recipe is unchanged.

**Engineering check:** Limits check: `t=0` gives −5 V ✓. Large `t` gives 20 V ✓

### 3.6.3 Discharge energy does not depend on R `[Advanced Extension]`

**Worked Example 3.9 — resistor-independent energy.**

**Problem:** `C = 100 µF` at 100 V discharges through any resistor. Find the stored energy and state where it goes on discharge.

**Solution:**

1. Stored energy: `(1/2)(100×10^-6)(100²) = 0.50 J`.

2. All of it ends as heat in the resistor, whatever `R` is.

3. Smaller `R` merely delivers the same joules faster (higher peak power).

**Engineering check:** Energy conservation audits transient solutions: integrate or compare endpoints. ✓

### 3.6.4 Pioneer spotlight: Heaviside and operational thinking

Oliver Heaviside (1850–1925) recast circuit theory into operational form.
Differentiation became multiplication, integration became division.
Steinmetz phasors (Chapter 0) are the sinusoidal branch of that programme.
Modern Laplace-domain analysis in later courses is its full flowering.
BEE scope needs only the time-domain recipes here.
Knowing the lineage helps: Chapter 0 algebra and Chapter 3 exponentials are one idea twice.

### 3.6.5 Common errors clinic

- **Jumping `v_C` or `i_L`.** Continuity forbids it (finite instruments assumed).
- **Wrong post-switch resistance.** Redraw after switching; then find `R_seen`.
- **Forgetting the final value.** Source-free shape misapplied to driven circuits.
- **Sign of inductor voltage on discharge.** Passive sign gives negative. Say so explicitly.
- **Time constant in wrong units.** Seconds only after µF→F and kΩ→Ω conversions.

### 3.6.6 Concept check

**Q1.** Why is capacitor current maximal at charging start? *Answer:* Voltage across R is maximal (capacitor at zero volts).
**Q2.** What sets discharge speed in RC? *Answer:* `T = RC` with R seen by the capacitor.
**Q3.** Overdamped, critical, underdamped in order of `α` vs `ω0`? *Answer:* `α>ω0`, `α=ω0`, `α<ω0`.
**Q4.** Final value after infinite time with DC source? *Answer:* Steady-state circuit value (capacitor open, inductor short).

### Extended study: RL step response with numbers

**Worked Example 3.7 — energising a coil.**

**Problem:** `L = 0.5 H`, `R = 10 Ω`, step source 100 V applied at t = 0, initial current zero. Find i(t) and its values at one, three and five time constants.

**Solution:**

1. Time constant: `τ = L/R = 0.5/10 = 0.05 s`.

2. Final current: `i(∞) = 100/10 = 10 A`.

```
Response: i(t) = 10(1 - e^(-20t)) A
```

3. At one time constant (0.05 s): `i = 10(1 - e^-1) = 6.3212 A` (63.21 percent).

4. At three time constants (0.15 s): `i = 10(1 - e^-3) = 9.5021 A` (95.02 percent).

5. At five time constants: 99.33 percent, conventionally "steady".

6. Initial slope: `di/dt = V/L = 200 A/s`.

**Engineering check:** Slope matches L·di/dt = v at t = 0+. ✓

### Extended study: RC discharge energy

**Worked Example 3.8 — where stored energy goes.**

**Problem:** Capacitor 1000 µF charged to 100 V, discharged through a resistor. Find the stored energy and the heat dissipated on discharge.

**Solution:**

1. `Stored energy: ½CV² = 0.5 × 0.001 × 10000 = 5 J`.

2. All 5 J ends as resistor heat, whatever the resistance value.

3. Resistance only sets the timescale: `τ = RC`.

4. With R = 1 kΩ: `τ = 1000 × 0.001 = 1 s`.

5. Voltage after 1 s: `100·e^-1 = 36.7879 V`.

6. Energy remaining: `½C × 36.7879² = 0.6767 J` (13.53 percent).

7. Energy decays twice as fast as voltage (the square law).

8. Capacitor discharge through short circuits is violent precisely because τ collapses.

**Engineering check:** Bleeder resistors in power supplies exist to drain this energy safely. ✓

### Extended study: second-order damping cases `[Advanced Extension]`

Series RLC: undamped natural frequency `ω0 = 1/√(LC)`.
For `L = 0.1 H`, `C = 100 µF`: `ω0 = 316.2278 rad/s`, `f0 = 50.3292 Hz`.
Damping coefficient `α = R/(2L)`. Critical resistance: `R_crit = 2√(L/C) = 63.2456 Ω`.

- **Underdamped (R = 20 Ω):** `α = 100`. Damped frequency `ωd = √(ω0² − α²) = 300.0000 rad/s` (`fd = 47.7465 Hz`). Rings with decaying envelope `e^(-100t)`.
- **Critically damped (R = 63.2456 Ω):** `α = ω0`. Fastest non-oscillatory return.
- **Overdamped (R = 2000 Ω):** `α = 10000 s⁻¹`, `ω0² = 100000 rad²/s²`. Roots of `s² + 2αs + ω0² = 0`: `s1 = -5.0013 s⁻¹`, `s2 = -19994.9987 s⁻¹`. Slow root dominates the tail.

Quality factor `Q = ω0/(2α) = √(L/C)/R` summarises the same physics.
High Q rings long. Low Q settles fast.
Chapter 5 resonance is this circuit driven sinusoidally at `ω0`.

### Extended study: switching sequences in practice

Real switches move in milliseconds, not instants.
Contact bounce can re-strike arcs in inductive circuits.
Pre-insertion resistors tame capacitor energisation transients.
Thyristor soft-starters ramp voltage to avoid step transients entirely.
The ideal-step model remains the design baseline: fast enough switches approximate it well.
When measured waveforms ring beyond prediction, suspect stray inductance or capacitance first.
Parasitic ringing at switch nodes is a layout problem before it is a theory problem.
Snubber networks (resistor-capacitor across switches) absorb that energy deliberately.

### Extended study: continuity rules formalised

Inductor current: continuous unless infinite voltage is applied.
Capacitor voltage: continuous unless infinite current is applied.
Finite sources, finite resistors: continuity always holds in this book's circuits.
Use the rule to write initial conditions without solving anything.
`i_L(0+) = i_L(0−)` and `v_C(0+) = v_C(0−)` are the two sentences to memorise.
Impulse sources (mathematical idealisations) break continuity deliberately.
Ordinary switches never apply infinite voltage or current in the ideal model.
Examiners test continuity relentlessly. It is the cheapest marks in the chapter.

### Extended study: Laplace viewpoint (awareness) `[Advanced Extension]`

The Laplace transform turns differential equations into algebra.
Replace `d/dt` by the complex variable `s`; initial conditions become source terms.
Transfer functions `H(s)` then describe every linear network uniformly.
Poles of `H(s)` are the natural frequencies of Chapter 3.
Resonance peaks of Chapter 5 are pole proximity effects on the imaginary axis.
Stability is pole location: left half-plane means decay.
Full Laplace machinery belongs to later courses.
BEE scope: recognise `s`-domain language when it appears in advanced references.

### Extended study: RC charging on the bench scale

**Worked Example 3.9 — the laboratory time constant.**

**Problem:** Bench network: `R = 10 kΩ`, `C = 47 µF`, step source 100 V (scaled exercise; the laboratory uses smaller, safe voltages with identical ratios). Find the time constant and the voltage at one time constant.

**Solution:**

1. Time constant: `τ = RC = 10000 × 47×10⁻⁶ = 0.47 s`.

2. Capacitor voltage: `v(t) = 100(1 − e^(−t/0.47)) V`.

3. At one time constant (0.47 s): `v = 63.2121 V`.

4. At five time constants (2.35 s): `v = 99.3262 V`, conventionally complete.

5. At t = 1 s exactly: `v = 100(1 − e^(−2.1277)) = 88.0884 V`.

6. Initial charging current: `I0 = V/R = 100/10000 = 10 mA`, decaying with the same τ.

7. Charge delivered eventually: `Q = CV = 47×10⁻⁶ × 100 = 4.70 mC`.

8. Half the source energy is lost in the resistor during ideal charging, whatever R is chosen; R sets only the pace. That elegant independence surprises students and rewards derivation.

**Engineering check:** Appendix B L5 measures τ by the 63.2 percent crossing. Choose R and C so τ sits near 0.5 s: fast enough to observe, slow enough to record. Tau engineering is an experimental-design skill. ✓

### Extended study: RL freewheel decay

**Worked Example 3.10 — current after source removal.**

**Problem:** Inductor `L = 0.2 H` carrying 10 A, disconnected from its source and left across `R = 5 Ω` (freewheel path). Find the time constant and the freewheel current decay i(t).

**Solution:**

1. Time constant: `τ = L/R = 0.2/5 = 0.04 s`.

2. Current decays as `i(t) = 10·e^(−t/0.04) A`.

```
Half-life: τ·ln 2 = 0.04 × 0.6931 = 0.0277 s
```

3. This decay is precisely the back-EMF hazard of Section 3.5 quantified: interrupt the path instead of providing it, and the same energy seeks an arc across the opening contact.

4. Flyback diodes across relay coils give this current a permanent safe home. Snubbers serve the same master in power electronics.

5. Stored energy `½LI0² = 10 J` ends entirely as resistor heat; the decay shape only schedules its delivery.

6. Motor armature slowing (Chapter 9 dynamic braking) is this circuit with mechanical storage added.

**Engineering check:** Whenever a schematic shows a coil switched by a transistor, look for the freewheel element. Its absence is a defect, not a simplification. ✓

### Extended study: energy bookkeeping in transients `[Advanced Extension]`

Conservation audits transients as strictly as steady states. Initial stored energy plus source energy delivered during the transient equals final stored energy plus heat dissipated.
Charging a capacitor through a resistor from an ideal voltage source delivers `CV²` from the source: half stored (`½CV²`), half heated, for any R. Charging through an inductor overshoots symmetrically; the ringing of Section 3.8 extended study is the overshoot made visible.
Series RLC energy shuttles between electric (`½Cv²`) and magnetic (`½Li²`) forms each quarter cycle, leaking through R continuously. The envelope decay rate α (Section 3.8) is the leak rate.
Practical consequence: snubber resistors and discharge bleeder resistors are sized for energy per operation times operations per second, i.e. average watts. Pulse ratings and continuous ratings answer different questions.
Superconducting magnets store megajoules in `½LI²`; quench protection dumps that energy into deliberate resistive paths. The Chapter 3 equations scale unchanged across fifteen orders of magnitude, which is why examiners set them at both scales.

### Extended study: measuring transients in the laboratory

Appendix B L5 charges a capacitor through a resistor and records voltage against time. Two extraction methods agree within bench error. The 63.2 percent crossing reads τ directly from the graph. The tangent-at-origin method extrapolates the initial slope to the final-value asymptote; their intersection sits at exactly t = τ. Students should compute both and report the spread as part of uncertainty.
Oscilloscope triggering must be stable at the step instant; otherwise successive sweeps smear the curve. Single-shot capture or a triggered sweep synchronized to the switch is mandatory for honest records.
Probe loading matters: a ×1 probe presents roughly 1 MΩ with large capacitance that can distort fast transients. Use ×10 probes for anything quicker than milliseconds.
Source resistance adds to the circuit R. Function generators present 50 Ω output impedance; series experiments must include it in τ calculations when R is small. Thevenin thinking (Chapter 2) applies to test equipment too.
Switch bounce re-triggers charging steps on mechanical switches. Electronic stepping (function generator square wave) avoids the artefact entirely and is the professional choice.
Record switch model and probe setting in the report. Reproducibility demands it.

### Extended study: dualities worth memorising `[Advanced Extension]`

Inductor current mirrors capacitor voltage. Inductor voltage mirrors capacitor current. Series RL charging mirrors parallel RC charging. Source-free RL decay mirrors source-free RC decay with τ formulas exchanged.
Memorised duality pairs halve the formulae load: learn one side, derive the other by swapping quantities.
Resistance ↔ conductance, voltage ↔ current, series ↔ parallel, loop ↔ node. The Laplace impedance `sL` mirrors the capacitive admittance `sC`.
Examiners exploit duality by asking the mirror question. Candidates who recognise the mirror answer instantly.
Graph duality appears too: charge curves and flux-linkage curves share shapes.
Draw one transient sketch carefully; every other transient in the family is that sketch relabelled.

### Extended study: capacitor charge sharing `[Advanced Extension]`

**Worked Example 3.11 — the missing energy.**

**Problem:** Capacitor C1 = 10 µF charged to 100 V connects abruptly to identical uncharged C2 = 10 µF. Find the final common voltage and the energy lost in sharing.

**Solution:**

1. `Initial energy: ½C1V² = 0.5 × 10×10⁻⁶ × 10000 = 0.05 J`.

2. Charge conservation forces a common final voltage: total charge `1000 µC` spreads over 20 µF, giving 50 V on each.

3. Final stored energy: `2 × ½ × 10×10⁻⁶ × 50² = 0.025 J`.

4. Fully half the initial energy vanished — radiated or heated in the connecting resistance during the brief transient, however small that resistance is.

5. This is the two-capacitor paradox, resolved by admitting the impulse current and its losses. Ideal zero-resistance connection is the singular limit examiners love.

6. Battery charging parallels the lesson: direct capacitor charging wastes half the source energy in the limit. Inductive (resonant) charging recovers it, which modern switched-mode chargers exploit.

**Engineering check:** Always audit charge and energy separately. Charge conserves; energy audits reveal hidden losses. ✓

### Extended study: source-free responses unified

Every source-free first-order circuit decays as `e^(−t/τ)` toward zero. RC discharge: τ = RC. RL decay: τ = L/R. The initial value is set by continuity (Section 3.6 extended study); the shape is universal.
Generalisations: multiple storage elements give sums of exponentials (one per element in uncoupled cases, coupled modes in RLC). Chapter 3 second-order theory is exactly the two-element coupled case.
Time-constant extraction from measured curves (Appendix B) works identically for both families: 63.2 percent crossing or log-slope.
Semilog plots straighten exponentials: `ln(v) = ln(v0) − t/τ`. Slope gives −1/τ directly. Bench curve-fitting by eye becomes straightedge work.
Decay language ("half-life", "settling time 5τ") transfers across electrical, thermal and mechanical first-order systems throughout engineering.

### Extended study: discharge landmarks unified

One exponential, read at fixed fractions of the time constant, replaces a family of separate drills. Voltage and current fall as `e^(-t/τ)`; stored energy falls as the square, `e^(-2t/τ)`, so energy landmarks run twice as fast as the quantities that carry them. Growth processes mirror decay: `1 − e^(-t/τ)` reaches half value at the same instant decay reaches its half.

| Landmark | 1τ | 2τ | 3τ | 5τ |
|---|---|---|---|---|
| Voltage or current remaining (percent) | 36.79 | 13.53 | 4.98 | 0.67 |
| Stored energy remaining (percent) | 13.53 | 1.83 | 0.25 | 0.0045 |
| Bench capacitor voltage from 100 V (τ = 0.47 s) | 36.7879 V | 13.5335 V | 4.9787 V | 0.6738 V |
| Bench inductor current from 10 A (τ = 0.05 s) | 3.6788 A | 1.3534 A | 0.4979 A | 0.0674 A |

**Worked Example 3.12 — half-life and landmarks on the bench RC.**

**Problem:** Bench network of the laboratory time-constant example: `R = 10 kΩ`, `C = 47 µF`, so `τ = 0.47 s`. Find the half-life and read the discharge landmarks.

**Solution:**

1. `Half-life: t½ = τ·ln 2 = 0.47 × 0.6931 = 0.3258 s`.

2. After each half-life the remaining voltage halves: 100 → 50 → 25 → 12.5 percent steps every `0.3258 s` — the same curve read at powers of one-half instead of at whole time constants.

**Engineering check:** Charging landmarks are the complements: 63.2 / 86.5 / 95.0 / 99.3 percent reached at 1τ / 2τ / 3τ / 5τ, which is why oscilloscope traces are sanity-checked by eye against these percentages before anything is measured precisely. ✓

Energy landmarks halve twice as fast (square law): a capacitor storing `5 J` falls to `5·e^-2 = 0.6767 J` (13.53 percent) after one τ, because energy squares the voltage ratio (36.79 percent squared). The inductor row tells the same story in amperes, starting from the 10 A steady current under 100 V of Example 3.7: at one τ the freewheel current is `3.6788 A`, at two τ `1.3534 A`, at three τ `0.4979 A`.
Radioactive decay, capacitor discharge and drug clearance share this landmark vocabulary because the mathematics is identical; examiners probe exactly the voltage-versus-energy half-life distinction (factor two) that the table makes unavoidable.
Pulsed-power engineers budget shot energy at these landmarks: a discharge bank delivers most of its joules inside the first time constant whatever the resistor — resistance chooses when, not how much. Thermal fusing integrates `I²R` likewise: energy-based trip curves are this chapter's integrals wearing protection costumes.

### Extended study: inductor energy delivery

**Worked Example 3.14 — sixteen joules looking for a path.**

**Problem:** Inductor `L = 0.5 H` carrying 8 A. Find the stored energy.

**Solution:**

1. Inductor `L = 0.5 H` carrying 8 A stores `E = ½LI² = 0.5 × 0.5 × 64 = 16 J`.

2. Freewheel decay across R: all 16 J becomes resistor heat with τ = L/R scheduling.

3. Interrupt the path instead and those 16 J seek an arc at the opening gap — the Section 3.5 hazard at industrial scale.

4. Relay coils store millijoules; motor field windings store kilojoules. The protection philosophy scales, the equation does not change.

5. Magnet quench systems (superconducting coils) dump megajoules into external resistors designed for both joules and discharge voltage.

**Engineering check:** Specify freewheel paths by energy and voltage, not by habit. ✓

### Extended study: piecewise switching sequences `[Advanced Extension]`

Multi-step circuits change topology at switch instants. Solve each interval with its own τ and initial conditions inherited by continuity (Section 3.6 extended study) from the previous interval's end values.
Example pattern: charge RC for 5τ (steady), discharge through a second resistor for 3τ, recharge through a third. Each segment is a first-order exponential patched at the joints.
State-space continuity at joints is the whole method: capacitor voltages and inductor currents carry over; everything else resets.
Cash register of segment initial values prevents the classic error of restarting from the source value at every joint.
Digital simulators patch identically at internally detected events. The mathematics predates the software by a century.
Examination questions with two switches are this patching discipline under time pressure.

### Extended study: state-space formulation `[Advanced Extension]`

The two continuity rules of this chapter are already a state model. Take the state vector `x = [vC, iL]<sup>T</sup>` — exactly the two quantities that cannot jump. For the series RLC loop driven by `vs`:

`dvC/dt = iL/C`
`diL/dt = (−vC − R·iL + vs)/L`

In matrix form `ẋ = A·x + B·u` with input `u = vs`, the coefficient matrix `A` carries `0` and `1/C` on its first row and `−1/L`, `−R/L` on its second; the input vector `B` is `[0, 1/L]<sup>T</sup>`. Read physically: capacitor voltage integrates its current, inductor current integrates its net voltage — state continuity is just those two integrators refusing to jump.

This is also how simulators solve the same circuit. SPICE-class solvers internally form first-order state equations of exactly this shape for every dynamic element, discretise them at each time step (companion models), and adapt the step where states move fastest. Nothing in the software invents new physics: the patching discipline of the piecewise-switching subsection above is the solver's event handling, and the eigenvalues of `A` are the damping rates of the second-order section wearing matrix dress. Examiners at analytical-extension level ask for `A` and `B` of a stated circuit; the recipe is always one row per storage element, each row from its own constitutive law.

## 3.7 Chapter summary

- `v_C` and `i_L` are continuous. Stored energy cannot jump.
- RC: `T = RC`. RL: `T = L/R`. Resistance is the Thevenin resistance at the element.
- Complete response: `x(t) = x_final + (x(0+) - x_final) e^(-t/T)`.
- Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`. Parallel RLC: `α = 1/(2RC)`.
- `α > ω0` overdamped, `α = ω0` critical, `α < ω0` underdamped with `ωd = √(ω0²-α²)`.

## 3.8 Problems

**Section A — conceptual.**
- **P3.1** Find the time constant of `R = 4.7 kΩ`, `C = 22 µF`. `[A]`
- **P3.2** Find the time constant of `L = 0.25 H`, `R = 12.5 Ω`. `[A]`
- **P3.3** What fraction of total change completes after two time constants? `[A]`

**Section B — standard.**
- **P3.4** A 5 V source charges `C = 10 µF` through `R = 1 kΩ` from zero. Find `v_C` at 20 ms. `[B]`
- **P3.5** An inductor `L = 100 mH` discharges through `R = 10 Ω` from 0.8 A. Find current at 5 ms. `[B]`
- **P3.6** A 12 V source charges through 2 kΩ a 50 µF capacitor initially at 4 V. Find `v_C` after one time constant. `[B]`
- **P3.7** A 24 V source drives `L = 0.3 H` in series with 6 Ω from rest. Find current after one time constant. `[B]`

**Section C — extension.**
- **P3.8** Series RLC has `R = 40 Ω`, `L = 0.1 H`, `C = 100 µF`. Find `α`, `ω0`, `ωd` and the regime. `[C]`
- **P3.9** Parallel RLC has `R = 250 Ω`, `L = 0.1 H`, `C = 10 µF`. Find `α`, `ω0`, `ωd` and the regime. `[C]`
- **P3.10** Find the critical series resistance for `L = 0.1 H`, `C = 100 µF`. `[C]`
- **P3.11** In Worked Example 3.6, replace initial capacitor voltage by 15 V. Find the sine coefficient `A` in the underdamped current. `[C]`
- **P3.12** A capacitor sees 2 kΩ and 3 kΩ to killed sources. With `C = 10 µF`, find the time constant in milliseconds. `[C]`

Answers to all problems are in Appendix C.
