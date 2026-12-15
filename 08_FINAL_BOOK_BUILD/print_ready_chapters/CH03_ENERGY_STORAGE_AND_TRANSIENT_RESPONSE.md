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

![Figure 3.1: RC charging transient](../../06_BOOK_ASSETS/figures/fig04_rc_charging.png)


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

![Figure 3.2: RL current rise](../../06_BOOK_ASSETS/figures/fig05_rl_rise.png)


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

![Figure 3.3: Series RLC ringdown](../../06_BOOK_ASSETS/figures/fig06_series_rlc_ringdown.png)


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

Plan: repeated root; response form (A + B·t)·e<sup>−αt</sup>.


**Solution:**

1. `α = 63.2/0.2 = 316 s^-1`; `ω0 = 1/√(0.1 × 100×10^-6) = 316 rad/s`. Equal, so critically damped with repeated root `s = −316 s^-1`.

2. Form `i(t) = (A1 + A2·t)·e^(−316t)`. Initial current zero gives `A1 = 0`.

3. Slope at zero: `di/dt(0+) = −vC(0)/L = −10/0.1 = −100 A/s = A2`, so `i(t) = −100·t·e^(−316t) A`.

4. Peak magnitude at `t = 1/α = 3.1623 ms`: `|i| = 100 × 0.00316 × e^(−1) = 0.1163 A`, negative sign meaning current flows opposite to the passive reference direction — physically, discharge.

**Engineering check:** Critical damping reaches zero fastest without overshoot — the `t·e^(−αt)` shape rises once (in magnitude) and decays, never crossing zero. ✓

**Common trap:** critical damping is α = ω0 exactly; rounding R breaks the repeated-root form. (See also the Common Errors Clinic, Section 3.6.)

**Worked Example 3.10 — forced step response (2nd order).**

**Problem:** Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF` (α = 100 s<sup>-1</sup>, ωd = 300 rad/s), zero initial conditions. A 10 V DC step is applied at t = 0. Find `vC(t)` and its value at 5 ms.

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

**Common trap:** energy depends on Cf and v<sup>2</sup> only — changing R changes rate, not total joules. (See also the Common Errors Clinic, Section 3.6.)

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
