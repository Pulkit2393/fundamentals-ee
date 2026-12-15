#!/usr/bin/env python3
"""82: CH03 master-rewrite edits (anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Physical picture opening ------------------------------------------------
PIC = """**Physical picture first.** A capacitor stores energy in an electric field (`(1/2)·C·v²`). Pushing extra charge onto its plates raises the voltage, just as pumping water into a rigid tank raises the water level — and a tank's level cannot jump in zero time, because water must actually flow through the pipe. The capacitor voltage is that water level: finite currents change it only gradually. An inductor stores energy in a magnetic field (`(1/2)·L·i²`). Its current is like the speed of a heavy flywheel: torque (voltage) changes the speed steadily, but no finite torque instantly spins a flywheel from rest to full speed. Where the analogies stop: a tank's level is one number, but a capacitor's charge can also be removed by an impulse current (Section 3.6.11) — the water analogy then needs an impossibly large pipe flow in zero time, which is exactly the degenerate case the `q`/`λ` conservation laws handle. Keep the tank and flywheel for every ordinary circuit; switch to charge/flux bookkeeping only when the topology offers no resistive path to control the change."""
rep("Stored energy cannot jump in zero time with finite power.",
    PIC + "\n\nStored energy cannot jump in zero time with finite power.")

# --- 2. Parallel RLC parity derivation + full worked example --------------------
OLD = """A parallel group obeys the dual equation.
Now `α = 1/(2RC)` and `ω0 = 1/√(LC)` still hold.
Large parallel resistance means light damping.
Small parallel resistance means heavy damping.
That reversal from the series case traps many students.
Series resistance damps by opposition in the loop.
Parallel resistance damps by draining the node."""
NEW = """The parallel group receives full parity with the series loop. KCL at the top node (all currents leaving: capacitor, resistor, inductor) gives the integro-differential equation

```
C·dv/dt + v/R + (1/L)·∫v dt = 0        (iL(0) absorbed into the integral constant)
```

Differentiate once to remove the integral: `C·v'' + v'/R + v/L = 0`, i.e.

```
v'' + (1/(RC))·v' + (1/(LC))·v = 0   →   α = 1/(2RC),  ω0 = 1/√(LC)
```

— the same `ω0`, but `α` now *shrinks* as `R` grows. Critical damping (`α = ω0`) gives `R_crit = (1/2)·√(L/C)` (Section 3.4.3). Why the flip? In the series loop the resistor damps by *opposing* the circulating current, so more resistance means more opposition and faster decay. In the parallel group the resistor damps by *draining* the node: a small `R` is a wide-open drain (heavy damping, quick death), while a large `R` barely leaks current, so the LC tank rings almost freely (light damping). Same energy, opposite plumbing.

**Worked Example 3.24 — source-free parallel RLC, end to end.** (Numbered out of sequence here in the draft; the chapter renumbering pass settles it.)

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

1. `α = 1/(2RC) = 1/(2×250×10⁻⁴) = 20 s⁻¹`; `ω0 = 1/√(0.1×10⁻⁴) = 316 rad/s`; `ωd = √(ω0² − α²) = √(100000 − 400) = 315.6 rad/s`. Since `α < ω0`, underdamped.
2. `v(0+) = 10 V` (continuity). KCL at `0+`: `C·dv/dt(0+) + 10/250 + 0 = 0` → `dv/dt(0+) = −0.04/10⁻⁴ = −400 V/s`.
3. Form `v(t) = e^(−20t)·[10·cos(ωd·t) + B·sin(ωd·t)]`. Differentiate and set `t = 0`: `−200 + B·ωd = −400` → `B = −200/315.6 = −0.634`. So `v(t) = e^(−20t)·[10·cos(315.6t) − 0.634·sin(315.6t)] V`.
4. Inductor current from KCL, `iL = −C·dv/dt − v/R`: the cosine terms cancel exactly (that cancellation *is* `iL(0-) = 0`), leaving `iL(t) = 0.317·e^(−20t)·sin(315.6t) A`.

**Engineering check:** substitute into KCL: `C·v' + v/250 + iL ≡ 0` at `t = 0, 5 ms, 20 ms` (residuals below `10⁻¹⁶` in exact arithmetic) ✓; limits `v(0+) = 10 V`, `iL(0+) = 0`, both decay to zero ✓.

**Common trap:** using the series formula `α = R/(2L)` here. Parallel damping rewards *small* `R` with heavy damping — the opposite of the series loop."""
rep(OLD, NEW)

# --- 3. Complete the two-state ladder example ------------------------------------
OLD_END = "No single `RC` product describes this circuit; the eigenvalues of A are the generalisation of `−1/τ` to multi-state systems."
NEW_END = """No single `RC` product describes this circuit; the eigenvalues of A are the generalisation of `−1/τ` to multi-state systems. Eigenvalues alone are not yet the answer — the student still needs the waveform. Continue: eigenvectors from `(A − sI)·φ = 0` give `φ2/φ1 = (200 + s)/100`, so the slow mode (`s1 = −38.2`) has `φ1 = [1, 1.618]` (both capacitors moving together — the **common mode**, charging through both resistors) and the fast mode (`s2 = −261.8`) has `φ2 = [1, −0.618]` (opposite signs — the **differential mode**, charge equalising between `C1` and `C2`). For a 10 V step from rest, `x(∞) = [10, 10]`; write `x(t) = x(∞) + c1·φ1·e^(s1·t) + c2·φ2·e^(s2·t)` and impose `x(0) = [0, 0]`: `c1 + c2 = −10` and `1.618·c1 − 0.618·c2 = −10`, giving `c1 = −7.24`, `c2 = −2.76`. The complete step responses are

```
vC1(t) = 10 − 7.24·e^(−38.2t) − 2.76·e^(−261.8t)   V
vC2(t) = 10 − 11.71·e^(−38.2t) + 1.71·e^(−261.8t)  V
```

**Engineering check:** `t = 0`: `vC1 = 10 − 7.24 − 2.76 = 0` ✓, `vC2 = 10 − 11.71 + 1.71 = 0` ✓. `t → ∞`: both tend to 10 V ✓. Derivatives at `0+`: `dvC1/dt = 38.2×7.24 + 261.8×2.76 = 1000 V/s = (Vs − 0)/(R·C1)` ✓; `dvC2/dt = 0` (node 2 still sees equal voltages) ✓. Physically: node 1 charges fast at first through its own resistor, then both creep together on the slow common mode while the fast differential mode dies in about 4 ms."""
rep(OLD_END, NEW_END)

# --- 4. Laplace mini-section rewrite ---------------------------------------------
s = t.index("### 3.6.6 Laplace viewpoint")
e = t.index("### 3.6.7 Concept check")
NEW_LAP = """### 3.6.6 Laplace viewpoint, made self-contained `[Advanced Extension]`

The Laplace transform turns differential equations into algebra. For a one-sided signal starting at `t = 0`:

```
F(s) = ∫₀^∞ f(t)·e^(−s·t) dt
```

**Derive the derivative rule once (integration by parts, three lines).** Let `u = e^(−s·t)`, `dv = f'(t)dt`, so `du = −s·e^(−s·t)dt`, `v = f(t)`:

```
L{f'} = [f(t)·e^(−s·t)]₀^∞ + s·∫₀^∞ f(t)e^(−s·t)dt = −f(0−) + s·F(s)
```

(assuming `f` does not blow up faster than the exponential decays — true for every circuit signal in this book). So `L{df/dt} = s·F(s) − f(0−)`. That single minus sign is the entire source of \"opposite polarities\": apply it to each storage law.

- **Inductor** (`v = L·di/dt`, passive sign): `VL(s) = L·(s·IL(s) − iL(0−)) = sL·IL(s) − L·iL(0−)`. The initial current appears as a *rise* opposing the passive drop — a series source of value `L·iL(0−)` aiding a rise in the current direction.
- **Capacitor** (`i = C·dv/dt`, passive sign): `IC(s) = C·(s·VC(s) − vC(0−)) = sC·VC(s) − C·vC(0−)`, rearranged `VC(s) = IC(s)/(sC) + vC(0−)/s`. The initial voltage appears as a *rise* in the current direction — a series source `vC(0−)/s` with `+` at the end where current enters.

Resistors keep `Z = R`. With those three branch rules any circuit becomes algebra.

**Worked re-solution (Example 3.4 in the `s`-domain).** `15 V` step source (`15/s`), `R = 1 kΩ`, `C = 10 µF`, `vC(0−) = 5 V`. KCL at the capacitor node, currents leaving: `(VC − 15/s)/R + sC·VC − C·vC(0−) = 0`. Substitute: `VC·(10⁻³ + 10⁻⁵s) = 0.015/s + 5×10⁻⁵`, so `VC(s) = (15/s + 0.05)/(1 + 0.01s) = (1500 + 5s)/(s(s + 100))`. Partial fractions: `VC(s) = 15/s − 10/(s + 100)`. Inverse transform: `vC(t) = 15 − 10·e^(−100t) V` — identical to the time-domain answer `(15 − 10·e^(−t/0.01)) V`, as it must be. The `s`-domain did not find new physics; it found the same physics by algebra instead of by guessing the template. That is precisely when Laplace earns its keep: many-state circuits and resolvent algebra where no single template exists.

"""
t = t[:s] + NEW_LAP + t[e:]
P.write_text(t)
print("82 DONE")
