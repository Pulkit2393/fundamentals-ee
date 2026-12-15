#!/usr/bin/env python3
"""96: CH09 Pass-2 edits — triangular M(theta) derivation, self-excitation example, torque-speed laws, P9.18 rewrite."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Triangular-M derivation at end of 9.1 -------------------------------------------
TRI = """
**Rigorous derivation of `T = kΦ·Ia` from co-energy (triangular `M(θ)`).** Take one armature coil and the field (circuit 1, fixed current `i_f`); mutual inductance between field and coil varies with rotor angle `θ`. Idealise iron as infinitely permeable with concentrated poles: `M(θ)` is a *triangular* wave (linear rise/fall between neutral zones as the coil sweeps between poles) peaking at `+M0` at `θ = 0, 2π` (coil in the magnetic neutral zone, maximum linkage) and troughing at `−M0` at `θ = π` (next neutral zone, coil reversed under the opposite pole). Co-energy cross term `M(θ)·i_f·i_a` gives torque `T = i_f·i_a·(dM/dθ)` (Section 7.6.2). Read the four rows against `θ` together:

```
θ:        0        π/2        π        3π/2       2π
M(θ):    +M0  ∖     0    ∖   −M0  ∕      0    ∕  +M0     triangular wave
dM/dθ:   −2M0/π  |     −2M0/π  |    +2M0/π  |    +2M0/π   square wave, flips at EXTREMA of M
i_a(θ):    +Ia  |        +Ia        |     −Ia        |    −Ia  commutated at θ = 0, π, 2π
T(θ):    const sign, |T| = i_f·Ia·2M0/π  in BOTH halves  →  unidirectional torque
```

The commutator reverses `i_a` at `θ = 0, π, 2π` — the **extrema of `M(θ)`**, where `dM/dθ` changes sign and the coil emf `e = i_f·ω·dM/dθ` crosses zero (the magnetic neutral axis of Section 9.2's generator discussion). Reversing there keeps `i_a·(dM/dθ)` single-signed: average torque `⟨T⟩ = i_f·Ia·2M0/π`, which in machine constants is exactly `T = kΦ·Ia` with `kΦ ∝ i_f` (unsaturated). **Common trap (the 90° error):** reversing `i_a` where `M(θ) = 0` (midway between poles, `|dM/dθ|` maximum) flips the product's sign every half-cycle — average torque zero. Brushes sit on the neutral axis *because* that is where `dM/dθ` changes sign, not where `M` vanishes. In a real slotted machine the teeth (Maxwell stress through the gap) carry this torque physically; `F = Bil` on the buried copper is the equivalent bookkeeping that totals to the same `kΦ·Ia`.
"""
rep("\n## 9.2 DC generator", TRI + "\n## 9.2 DC generator")

# --- 2. Self-excitation worked example at end of 9.2.2 ------------------------------------
# OCC (piecewise linear, 1500 rpm): (0,0) (.5,60) (1,110) (1.5,145) (2,180) (2.5,200) (3,215)
# Rf=100: segment 1.0-1.5: Eg=110+70(If-1)=100If -> If=4/3, Eg=133.3
# Rcrit: initial slope 60/0.5=120 ohm; Ncrit(Rf=100) = 1500*100/120 = 1250 rpm
EXC = """
**Worked Example 9.21 — buildup, critical resistance and critical speed from a tabulated OCC.** At 1500 rpm the measured open-circuit characteristic (piecewise linear) is:

| `If` (A) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| `Eg` (V) | 0 | 60 | 110 | 145 | 180 | 200 | 215 |

```
Eg ^
   |                 _--- OCC (saturating)
   |              _--‾
   |           _-•  <- Rf = 100 Ω line meets OCC here (If=1.33A, Eg=133V)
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

**Common trap:** `Rcrit` is the *initial-slope* resistance, not `Eg/If` at the operating point (here 100 Ω by construction). Quoting the operating-point ratio as "critical" misjudges buildup margins by the whole saturation bend."""
rep("\n## 9.3 DC motor", EXC + "\n## 9.3 DC motor")

# --- 3. Torque-speed laws in 9.3 -----------------------------------------------------------
TS = """
**Torque–speed laws (derived, not sketched).** With `E_b = kΦ·ω` and `V = E_b + Ia·Ra`, and `T = kΦ·Ia`:

*Shunt / separately excited* (`Φ` constant): eliminate `Ia = T/(kΦ)`:

```
ω = V/(kΦ) − (Ra/(kΦ)²)·T
```

A straight line: no-load speed `V/(kΦ)`, drooping slightly under load (`Ra` small). *Unsaturated series motor* (`Φ = c·Ia`, so `T = kc·Ia²`): `Ia = √(T/(kc))`, and with total resistance `R_tot`:

```
ω = V/√(kc·T) − R_tot/(kc)
```

Hyperbolic: torque is huge at standstill (`T ∝ Ia²` — why series motors start trams and hoists), but as `T → 0` the first term **diverges**: an unloaded series motor runs away toward destructive speed. Never belt-drive or unload a series motor without a load guarantee.
"""
rep("Torque follows from `P_m = T ω`.", "Torque follows from `P_m = T ω`." + TS)

# --- 4. P9.18 stem rewrite (triangular-M derivation, same numeric instance) -----------------
rep("- **P9.18** Derive `T = kΦ·Ia` from co-energy (`T = ∂W′m/∂θ|i`) for a slotted machine, and evaluate T for `kΦ = 1.3369`, `Ia = 40 A`. `[C]`",
    "- **P9.18** A single armature coil has triangular mutual inductance `M(θ)` with the field: `+M0` at `θ = 0, 2π`, `−M0` at `θ = π` (θ electrical). Field current `i_f` is fixed. (a) Sketch/tabulate `M(θ)`, `dM/dθ`, the commutated `i_a(θ)` and `T(θ) = i_f·i_a·dM/dθ` over `0 ≤ θ ≤ 2π`, marking where the commutator must reverse `i_a` and why. (b) Hence derive `T = kΦ·Ia` and evaluate for `kΦ = 1.3369 N·m/A`, `Ia = 40 A`. `[C]`")

P.write_text(t)
print("96 DONE")
