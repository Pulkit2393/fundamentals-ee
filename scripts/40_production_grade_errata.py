#!/usr/bin/env python3
"""Production-grade errata pass: phasor-product correction, cosine/RMS convention
lock, Legendre co-energy rewrite, Thevenin superposition+test-source proof,
Gaussian elimination replacing 3x3 Cramer's rule, exact half-power roots,
tank series-to-parallel transform, R2'/s derivation, regulation base fix,
Xm exact value, duplicate-example rescales, problem upgrades, phantom-lab
removals, digital instrumentation subsection. Strictly idempotent.
All new numbers verified in SymPy (see /tmp/verify40.py run record)."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
LOG = []
EDITS = [0]

def load(name):
    p = next(D.glob(name))
    return p, p.read_text(encoding="utf-8")

def rep(text, old, new, label):
    if new in text:
        return text
    n = text.count(old)
    if n != 1:
        LOG.append(f"ANCHOR-FAIL({n}) {label}")
        return text
    EDITS[0] += 1
    return text.replace(old, new, 1)

def block(text, pattern, new, label):
    """Replace regex-matched block (DOTALL, non-greedy to end marker in pattern)."""
    if new.strip()[:60] in text:
        return text
    m = re.search(pattern, text, re.S)
    if not m:
        LOG.append(f"BLOCK-MISS {label}")
        return text
    EDITS[0] += 1
    return text[:m.start()] + new + text[m.end():]

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t,
"""With three unknowns, write the coefficient determinant `D` of the 3×3 array.
Replace one column at a time by the constants column to get `Dx`, `Dy`, `Dz`.
Then `x = Dx/D`, `y = Dy/D`, `z = Dz/D`.
A 3×3 determinant is evaluated by expanding along any row or column.
Computer algebra was used to prepare every three-unknown answer in this book.
You are expected to set up the arrays correctly and check by substitution.
Chapter 2 uses this method for three-mesh circuits.""",
"""With three or more unknowns, determinants stop paying: four 3×3 determinants mean dozens of multiplications, and rounding hides inside each. Gaussian elimination is the book's method beyond 2×2. Stack the equations, then eliminate one unknown at a time: subtract a multiple of the first equation from each later equation to push zeros under the diagonal, then a multiple of the second from the third. The result is triangular; back-substitution then reads the unknowns off from last to first. The operations are reversible, so the solution set never changes, and the row count tells you at a glance whether the system is singular, dependent, or inconsistent. Chapter 2 writes three-mesh circuits exactly this way (and Modified Nodal Analysis generalises the stacking to whole networks).
Set up the array correctly, eliminate systematically, and still check by substitution in the original equations.""",
"CH00 0.5.2 Gaussian rewrite")
t = rep(t, "### 0.11.1 Three unknowns by Cramer's rule",
        "### 0.11.1 Three unknowns by Gaussian elimination", "CH00 0.11.1 heading")
t = rep(t,
"""1. Computer algebra gives `x = 1`, `y = 2`, `z = 3`.

2. Always write the three determinants explicitly.

3. Arithmetic slips, not method slips, dominate errors here.""",
"""1. Eliminate: second minus twice first gives `−3y − z = −9`, i.e. `3y + z = 9`. Third minus first gives `y − 2z = −4`.

2. Back-substitute: from `z = 9 − 3y` in `y − 2z = −4`: `y − 18 + 6y = −4`, so `7y = 14`, `y = 2`, then `z = 3`, and `x = 6 − 2 − 3 = 1`.

3. Check in the originals: `1 + 2 + 3 = 6` ✓; `2 − 2 + 3 = 3` ✓; `1 + 4 − 3 = 2` ✓. Arithmetic slips, not method slips, dominate errors here.""",
"CH00 Ex0.16 elimination steps")
t = rep(t,
"""**Q4.** When is Cramer's rule useless?
**Answer:** When the determinant is zero. Dependent or contradictory equations follow; reinterpret the circuit.""",
"""**Q4.** When is Cramer's rule useless?
**Answer:** When the determinant is zero (dependent or contradictory equations follow; reinterpret the circuit) — and, by hand, beyond 2×2, where Gaussian elimination (Section 0.5.2) replaces it.""",
"CH00 Q4 answer")
t = rep(t, "A sinusoid has the form `v(t) = V_m sin(ωt + θ)`.",
"""A sinusoid has the form `v(t) = V_m sin(ωt + θ)`.
Chapter 0 keeps the sine reference for waveform bookkeeping; Chapters 4 onward use cosine-reference RMS phasors `v(t) = Re{V e^(jωt)}` (Section 4.3), with `sin(ωt+θ) = cos(ωt+θ−90°)` converting between them.""",
"CH00 phasor convention note")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t,
"""A node is any junction of three or more branches.""",
"""A node is any point where two or more elements meet; an essential node joins three or more branches and carries a KCL equation. A two-element junction (a plain series connection) is a node but needs no equation — a trivial node.""",
"CH01 node definition")
t = rep(t,
"""Kirchhoff's voltage law (KVL) states energy conservation around a loop.""",
"""Kirchhoff's voltage law (KVL) states energy conservation around a loop. Behind the lumped rule sits the field law `∮E·dl = −dΦ/dt ≈ 0` at circuit scale (Section 1.0.1, negligible enclosed flux change), so voltage drops are path-independent and KVL is exact for lumped loops — not an approximation pasted on afterwards.""",
"CH01 KVL field grounding")
t = rep(t, "resistivity `1.68×10⁻⁸ Ω·m`", "resistivity `1.72×10⁻⁸ Ω·m`", "CH01 Ex1.18 rho stem")
t = rep(t, "`One-way resistance: R = ρl/A = 1.68×10⁻⁸ × 50 / 2.5×10⁻⁶ = 0.336 Ω`",
        "`One-way resistance: R = ρl/A = 1.72×10⁻⁸ × 50 / 2.5×10⁻⁶ = 0.344 Ω`", "CH01 Ex1.18 R")
t = rep(t, "2. At 16 A the one-way drop is `0.336 × 16 = 5.376 V`; the loop (go and return) doubles this to 10.752 V, about 4.7 percent of 230 V.",
        "2. At 16 A the one-way drop is `0.344 × 16 = 5.504 V`; the loop (go and return) doubles this to 11.008 V, about 4.79 percent of 230 V.", "CH01 Ex1.18 drops")
t = rep(t, "4. Heating check: `I²R` per conductor is `256 × 0.336 = 86.016 W` dissipated along the run — the economic cost of undersizing, paid forever as energy.",
        "4. Heating check: `I²R` per conductor is `256 × 0.344 = 88.064 W` dissipated along the run — the economic cost of undersizing, paid forever as energy.", "CH01 Ex1.18 heating")
t = rep(t,
"- **P1.14** Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and a dependent voltage source `2·i1` (rise in mesh-2 clockwise direction), clockwise i2. Find i1 and i2. `[B]`",
"- **P1.14** Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and an independent 5 V source (rise in the mesh-2 clockwise direction), clockwise i2. Find i1 and i2. `[B]`",
"CH01 P1.14 dependent-source removed")
t = rep(t,
"- **P1.15** Five amperes flow for two minutes through a conductor. Find the charge transferred in coulombs. `[C]`",
"- **P1.15** A 50 µF capacitor is charged from 120 V through 10 kΩ. Find the final charge, the stored energy, and the time constant. `[C]`",
"CH01 P1.15 upgraded")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t,
"""**Structural proof (Thevenin).** Any linear one-port obeys an affine terminal law `V = a − R·I` (two unknowns, fixed by two measurements: open-circuit voltage and any one loaded point). The Thevenin claim is that this law is the whole behaviour of the port: the port's interior can be replaced by one source `Vth = a` in series with one resistance `Rth = R` without changing any terminal current for any load, because an affine law has exactly two degrees of freedom and the equivalent circuit supplies exactly two. Norton's form is the same line read as `I = Isc − V/Rth`. Substitution (Chapter 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.""",
"""**Structural proof (Thevenin, by superposition and a test source).** Apply superposition at the port. (a) With the port open and the internal independent sources active, the terminal voltage is `V = Voc`. (b) Deactivate every independent source (voltage sources shorted, current sources opened) and drive the port with an external test current source `itest` drawn from the positive terminal: dependent sources stay active, and the port voltage that results is `V = Rth·itest`, where `Rth` is whatever resistance the deactivated interior presents — the external test-source method of Section 2.1.1. (c) Superpose (a) and (b): with the sources live and a load drawing current `I` from the port, `V = Voc − Rth·I`. That affine law is therefore derived, not assumed: `Vth = Voc` and `Rth` from step (b) reproduce every terminal pair the interior can produce, which is exactly the claim of Thevenin's theorem. Norton's form is the same line read as `I = Isc − V/Rth` with `Isc = Voc/Rth`. Substitution (Section 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.""",
"CH02 Thevenin proof rewrite")
t = rep(t,
"""The theorem content is identical:""",
"""For larger systems the same matrix is solved by Gaussian elimination (Chapter 0, Section 0.5.2); Modified Nodal Analysis extends it with source currents as extra unknowns where a voltage source meets a node directly. The theorem content is identical:""",
"CH02 MNA pointer")
t = rep(t,
"""5. This book needs only the balanced case for motor starting (Chapter 10).

**Engineering check:** Unbalanced conversion is left as guided reading in Appendix C notes. ✓""",
"""5. Unbalanced groups need the general formulas. With delta branch impedances `ZAB`, `ZBC`, `ZCA` (branches AB, BC, CA), the equivalent star branches are `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(ZAB+ZBC+ZCA)`, `ZC = ZCA·ZBC/(ZAB+ZBC+ZCA)` — products sharing the corner, over the perimeter sum. Balanced check: all branches `Z` give `Z/3` per star arm, recovering step 2. (The balanced case is the one motor starting in Chapter 10 needs; the general form belongs in every unbalanced analysis and in Appendix C.)""",
"CH02 unbalanced delta-star formulas")
t = rep(t,
"With 8 V driving port 1 (port 2 open), find the open-circuit voltage at port 2; repeat reversed (8 V at port 2) and compare transfer impedances. `[B]`",
"With 8 V driving port 1 (port 2 open), find the open-circuit voltage at port 2; repeat reversed (8 V at port 2) and compare transfer impedances. (Reciprocity equates transfer impedances, not voltage gains: the two voltage ratios differ because the port arms differ.) `[B]`",
"CH02 P2.13 reciprocity note")
t = rep(t,
"- **P2.19** Design: a source has Vth = 20 V, Rth = 2 Ω. Choose RL for at least 90% delivery efficiency; find RL and the delivered power at that choice. `[C]`",
"""- **P2.19** Design: a source has Vth = 20 V, Rth = 2 Ω. Choose RL for at least 90% delivery efficiency; find RL and the delivered power at that choice. `[C]`
- **P2.20** Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and a dependent voltage source `2·i1` (rise in mesh-2 clockwise direction), clockwise i2. Find i1 and i2. `[B]`""",
"CH02 P2.20 dependent-source problem moved in")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t,
"""Chapter 0, Sections 0.8 and 0.9, taught how to solve those equations.
This chapter applies the recipes to circuits.""",
"""Chapter 0, Sections 0.8 and 0.9, taught how to solve those equations.
This chapter applies the recipes to circuits.
**Zero-input / zero-state view.** Every complete response splits as `x(t) = ZIR + ZSR`: the zero-input response (initial stored energy alone, independent sources dead) plus the zero-state response (source drive acting from rest). The first-order template `x_final + (x(0+) − x_final)·e^(−t/T)` is exactly that sum: `x_final` is the zero-state steady term and the exponential carries the zero-input decay that enforces the initial condition. Naming the split matters: superposition (Chapter 2) is what licenses it, and second-order circuits below are read the same way.""",
"CH03 ZIR/ZSR box")
t = rep(t,
"""KVL gives `RC dv_C/dt + v_C = Vs`.
Time constant is `T = RC`.""",
"""KVL gives `RC dv_C/dt + v_C = Vs`.
Written as `dv_C/dt = (Vs − v_C)/(RC)`, separation of variables `dv_C/(Vs − v_C) = dt/(RC)` integrates to the exponential below — the Chapter 0 template is this integration, done once here in circuit dress.
Time constant is `T = RC`.""",
"CH03 3.1.1 separation derivation")
t = rep(t,
"""KVL gives `L di_L/dt + R i_L = Vs`.
Time constant is `T = L/R`.""",
"""KVL gives `L di_L/dt + R i_L = Vs`.
Written as `di_L/dt = (Vs − R·i_L)/L`, separation of variables `di_L/(Vs − R·i_L) = dt/L` integrates (left side `−(1/R)·ln(Vs − R·i_L)`) to `i_L(t) = (Vs/R)(1 − e^(−Rt/L))` with `i_L(0) = 0` — the dual of the RC integration in Section 3.1.1.
Time constant is `T = L/R`.""",
"CH03 3.2.1 separation derivation")
t = rep(t,
"""3. Complete response: `i(t) = 9.8659·sin(314.1593t − 72.3432°) + K·e^(−100t) A`. Initial condition `i(0+) = 0`: `K = −9.8659·sin(−72.3432°) = +9.4011 A`.

4. So `i(t) = 9.8659·sin(314.1593t − 72.3432°) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.

**Engineering check:** At `t = 0`: `9.8659·sin(−72.3432°) = −9.4011 A` cancels the transient term exactly. ✓""",
"""3. Complete response: `i(t) = 9.8659·sin(314.1593t − 1.2626) + K·e^(−100t) A` (the 72.3432° lag written in radians, as a sine argument demands: 72.3432° = 1.2626 rad). Initial condition `i(0+) = 0`: `K = −9.8659·sin(−1.2626) = +9.4011 A`.

4. So `i(t) = 9.8659·sin(314.1593t − 1.2626) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero. (The phasor shortcut used in step 1 is formalised in Chapter 4; here it is borrowed arithmetic, flagged as such.)

**Engineering check:** At `t = 0`: `9.8659·sin(−1.2626) = −9.4011 A` cancels the transient term exactly. ✓""",
"CH03 Ex3.20 radians fix")
t = rep(t,
"""(source-free; an input adds a `Bu` term)""",
"""(source-free as written; with a source `u = Vs(t)` in the same loop, `ẋ = Ax + Bu` with `B = [[0], [1/L]]` — one input column per independent source, one row per state, by the same KVL/capacitor-law bookkeeping; capacitor-only loops and inductor cut-sets can force impulsive states, degenerate cases flagged here so the matrix form is never trusted blindly on multi-loop topologies)""",
"CH03 3.4.4 B matrix")
t = rep(t, "## 3.7 Chapter summary",
"""**Worked Example 3.21 — parallel RLC step response.** The series examples above have a parallel dual worth one full solution, because tank energy (Chapter 5) is this circuit ringing.

**Problem:** Parallel `R = 100 Ω`, `L = 0.1 H`, `C = 25 µF`, all initially relaxed. A 1 A DC current step is applied at `t = 0`. Find `v(t)` and `i_L(t)`.

**Solution:**

1. Characteristic roots: `α = 1/(2RC) = 200 s⁻¹`, `ω0 = 1/√(LC) = 632.4555 rad/s`, so `ωd = √(ω0² − α²) = √(400000 − 40000) = 600 rad/s` — underdamped.

2. Capacitor voltage form `v(t) = e^(−αt)(A cos ωdt + B sin ωdt)`. `v(0) = 0` gives `A = 0`. KCL at `t = 0+` (inductor current still zero, resistor current zero): `C·dv/dt(0+) = 1 A`, so `dv/dt(0+) = 1/C = 40000 V/s` and `B·ωd = 40000`, `B = 66.6667 V`.

3. `v(t) = 66.6667·e^(−200t)·sin(600t) V`. Steady state `v(∞) = 0`: the inductor ends as a short carrying the full 1 A.

4. Inductor current by integration, `i_L(t) = (1/L)∫v dt`: `i_L(t) = 1 − e^(−200t)·(cos 600t + (1/3)·sin 600t) A` (zero at `t = 0` ✓, tending to 1 A ✓).

**Engineering check:** Energy sloshes between L and C under the `e^(−200t)` envelope while R drains it — the time-domain face of Chapter 5's parallel resonance. ✓

## 3.7 Chapter summary""",
"CH03 parallel RLC example added")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t,
"""Differentiation has become multiplication by `jω` — proved, not asserted — and products of sinusoids at one frequency behave the same way, so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`.""",
"""Differentiation has become multiplication by `jω` — proved, not asserted — so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`. Only linear operations map this way: sums and derivatives at one frequency are safe, but products are not — `Re{V·e^(jωt)}·Re{I·e^(jωt)}` is not `Re{V·I·e^(j2ωt)}`, because a product of sinusoids creates DC and `2ω` terms. That failure is exactly why average power needs the conjugate product `S = V·I*` (Chapter 5) and why instantaneous power pulsates at twice the frequency.""",
"CH04 phasor product correction")
t = rep(t,
"""Mixing conventions mid-calculation is a reliable error generator. This book defaults to RMS phasors for power chapters and amplitude phasors where waveforms are drawn. Declaring the convention on the rough page costs one line and prevents the confusion.""",
"""Mixing conventions mid-calculation is a reliable error generator. This book defaults to RMS phasors throughout Chapters 4–8; amplitude (peak) phasors appear only inside an explicitly written waveform equation `v(t) = Re{V e^(jωt)}`, and the factor ½ in `P = ½VmIm·cosφ` must then be carried through every power step. Declaring the convention on the rough page costs one line and prevents the confusion.""",
"CH04 4.8.11 convention tightening")
t = rep(t,
"**Worked Example 4.7 — RL branch paralleled with a capacitor.**",
"**Worked Example 4.7 — RL branch paralleled with a capacitor (fresh numbers).**", "CH04 Ex4.7 title")
t = rep(t,
"**Problem:** Branch 1 of Example 4.5 (`30 + j40 Ω`) across 230 V, paralleled with a pure capacitor `XC = 100 Ω`. Find the total line current and the improved power factor.",
"**Problem:** Branch 1: `25 + j60 Ω` (a fresh branch, not Example 4.5's) across 230 V, paralleled with a pure capacitor `XC = 120 Ω`. Find the total line current and the improved power factor.", "CH04 Ex4.7 stem rescaled")
t = rep(t,
"1. Branch 1 (Example 4.5): `30 + j40 Ω` across 230 V draws `I1 = 4.60∠−53.1301° A = 2.76 − j3.68 A`.",
"1. Branch 1: `25 + j60 Ω` across 230 V draws `I1 = 230/65 ∠−67.3801° = 3.5385∠−67.3801° A = 1.3611 − j3.2663 A` (starting pf `25/65 = 0.3846` lagging).", "CH04 Ex4.7 step1")
t = rep(t,
"2. Branch 2: pure capacitor `XC = 100 Ω` draws `I2 = 230/100 ∠90° = 2.30∠90° A = j2.30 A`.",
"2. Branch 2: pure capacitor `XC = 120 Ω` draws `I2 = 230/120 ∠90° = 1.9167∠90° A = j1.9167 A`.", "CH04 Ex4.7 step2")
t = rep(t,
"3. Total line current: `I = I1 + I2 = 2.76 − j1.38 A`.",
"3. Total line current: `I = I1 + I2 = 1.3611 − j1.3496 A`.", "CH04 Ex4.7 step3")
t = rep(t,
"Magnitude: |I| = √(2.76² + 1.38²) = 3.0858 A. Angle: atan(−1.38/2.76) = −26.565°",
"Magnitude: |I| = √(1.3611² + 1.3496²) = 1.9167 A. Angle: atan(−1.3496/1.3611) = −44.7603°", "CH04 Ex4.7 fence")
t = rep(t,
"4. Power factor improves from 0.60 to `cos(26.565°) = 0.8944` lagging without any wattage change (capacitor consumes none).",
"4. Power factor improves from 0.3846 to `cos(44.7603°) = 0.7101` lagging without any wattage change (capacitor consumes none).", "CH04 Ex4.7 step4")
t = rep(t,
"5. Reactive balance: inductive 846.4 var against capacitive `230 × 2.3 = 529.0 var`, net 317.4 var lagging.",
"5. Reactive balance: inductive `230 × 3.2663 = 751.2 var` against capacitive `230 × 1.9167 = 440.8 var`, net 310.4 var lagging.", "CH04 Ex4.7 step5")
t = rep(t,
"**Engineering check:** Active power stays 634.80 W: check `230 × 3.0858 × 0.8944 = 634.8 W`. ✓",
"**Engineering check:** Active power stays 313.0 W: check `230 × 1.9167 × 0.7101 = 313.0 W` against branch 1 alone, `230 × 3.5385 × 0.3846 = 313.0 W`. ✓", "CH04 Ex4.7 check")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t,
"""Bandwidth (between half-power frequencies) is:""",
"""Derivation: half power means `|Z|² = 2R²`, i.e. `(ωL − 1/(ωC))² = R²`. Taking roots, `ωL − 1/(ωC) = ±R`; multiplying by `ω/L`-form `ω² ∓ (R/L)·ω − 1/(LC) = 0` gives the exact half-power angular frequencies `ω1,2 = ∓α + √(α² + ω0²)` with `α = R/(2L)`. Subtracting the roots, `Δω = R/L = ω0/Q`, hence `BW = Δf = R/(2πL) = f0/Q` in hertz. The product `ω1·ω2 = ω0²` (geometric mean at `ω0`) is the exact statement behind every "symmetric approximation": arithmetic symmetry `f0 ± Δf/2` errs increasingly as Q falls.

Bandwidth (between half-power frequencies) is:""",
"CH05 5.3.2 bandwidth derivation")
t = rep(t,
"6. Half-power frequencies: `100 ± 7.9577 Hz`.",
"6. Half-power frequencies (exact roots, Section 5.3.2): `f1 = 92.3584 Hz`, `f2 = 108.2739 Hz` — geometrically centred (`f1·f2 = 10000 = f0²`), not arithmetically symmetric.", "CH05 Ex5.9 step6 exact roots")
t = rep(t,
"""1. At anti-resonance the tank presents a purely resistive impedance, the dynamic resistance:""",
"""1. A coil whose loss sits in series (R with L) converts, near `ω0`, to a parallel resistance: series-to-parallel conversion at fixed frequency gives `Rp = R(1 + QL²)` with `QL = ω0L/R`, which for `QL ≫ 1` relaxes to `Rp ≈ QL²·R = (ω0L)²/R = L/(RC)`. The tank's anti-resonance peak is that value, the dynamic resistance `Rd` (here `QL = 6.2832`, so the relaxation is fair but not exact: `R(1+QL²) = 404.7848 Ω` at `ω0` versus `Rd = 394.7841 Ω`). At anti-resonance the tank therefore presents a purely resistive impedance:""",
"CH05 tank transform derivation")
t = rep(t,
"""1. Half-power (3 dB) frequencies: `f1 = 100 − 7.9577 = 92.0423 Hz`; `f2 = 100 + 7.9577 = 107.9577 Hz`. (For high Q the edges sit symmetrically in angular frequency; exact roots differ negligibly here.)""",
"""1. Half-power (3 dB) frequencies, exact roots of Section 5.3.2 with `α = R/(2L) = 50 rad/s` and `ω0 = 628.3185 rad/s`: `ω1,2 = ∓50 + √(50² + 628.3185²)`, giving `f1 = 92.3584 Hz` and `f2 = 108.2739 Hz`. The arithmetic-symmetric shortcut `f0 ± Δf/2` would print 92.0423 / 107.9577 Hz — wrong by 0.32 Hz already at `Q = 6.28`, and the error grows as Q falls. Geometric check: `92.3584 × 108.2739 = 10000.0 = f0²` ✓.""",
"CH05 Ex5.8 exact half-power roots")
t = rep(t,
""" Slope reasoning comes first; points second.""",
""" In `s`-language the same curves are pole diagrams: the series RLC band-pass `H(s) = sRC/(s² + (R/L)s + 1/(LC))` carries poles at `s = −α ± √(α² − ω0²)` (Section 3.4.4's characteristic roots), and `α` sets both the bandwidth (Section 5.3.2) and the corner rounding seen here. Negative feedback and filter synthesis later in a controls course are pole placement by other names.
 Slope reasoning comes first; points second.""",
"CH05 5.6.3 pole language")
t = rep(t,
"**Worked Example 5.13 — hundred-volt drive.**",
"**Worked Example 5.13 — off-resonance drive at 120 Hz.**", "CH05 Ex5.13 title")
t = rep(t,
"**Problem:** Series branch of Worked Example 5.9 at resonance (pure 10 Ω) driven by 100 V. Find the current.",
"**Problem:** Series branch of Worked Example 5.9 (`R = 10 Ω`, `L = 0.1 H`, `C = 25.3303 µF`, resonant at 100 Hz) driven by 100 V at 120 Hz. Find the current and the element voltages.", "CH05 Ex5.13 stem")
t = rep(t,
"1. Same branch at resonance (pure 10 Ω) driven by 100 V: current `I = 100/10 = 10 A`; coil and capacitor voltages each `10 × 62.8319 = 628.319 V`.",
"1. At 120 Hz: `ω = 753.9822 rad/s`, `XL = 75.3982 Ω`, `XC = 52.3599 Ω`, net `X = 23.0384 Ω` inductive, `|Z| = √(10² + 23.0384²) = 25.1151 Ω`. Current `I = 100/25.1151 = 3.9817 A`.", "CH05 Ex5.13 step1")
t = rep(t,
"2. Supply 100 V produces 628 V across storage elements — magnification Q = 6.2832 applied directly.",
"2. Element voltages: `VL = I·XL = 3.9817 × 75.3982 = 300.2113 V`; `VC = I·XC = 3.9817 × 52.3599 = 208.4800 V`. Off resonance the magnifications no longer match and neither equals `Q × 100 V` — Q-times-supply is a resonance-only relation.", "CH05 Ex5.13 step2")
t = rep(t,
"**Worked Example 5.14 — fractional bandwidth.**",
"**Worked Example 5.14 — selectivity design: choosing R.**", "CH05 Ex5.14 title")
t = rep(t,
"**Problem:** Series branch of Worked Example 5.9: resonance at `f0 = 100 Hz` with quality factor `Q = 6.2832`. Find the fractional bandwidth in percent.",
"**Problem:** A receiver front-end must pass 100 Hz but halve the current at 130 Hz for the same drive voltage. Using the series branch elements of Worked Example 5.9 (`L = 0.1 H`, `C = 25.3303 µF`), find the largest series resistance R meeting the specification, and the resulting Q.", "CH05 Ex5.14 stem")
t = rep(t,
"1. Bandwidth: `Δf = f0/Q = 100/6.2832 = 15.9155 Hz`.",
"1. Halved current means `|Z(130 Hz)| = 2R` (resonant current is `V/R`). At 130 Hz: `XL = 81.6814 Ω`, `XC = 48.3322 Ω`, net `X = 33.3492 Ω`. The condition `R² + X² = (2R)²` gives `X² = 3R²`, so `Rmax = X/√3 = 19.2542 Ω`.", "CH05 Ex5.14 step1")
t = rep(t,
"2. Fractional bandwidth: `Δf/f0 × 100 = 15.9155%`.",
"2. Resulting `Q = ω0L/R = 62.8319/19.2542 = 3.2632`, fractional bandwidth `1/Q = 30.6%`. Any R above 19.2542 Ω fails the 130 Hz rejection; below it, selectivity improves at the price of insertion loss and component voltage stress (Worked Example 5.13's numbers).", "CH05 Ex5.14 step2")
t = rep(t,
"**Engineering check:** Since `Q = f0/Δf`, fractional bandwidth is simply `100/Q` percent: `100/6.2832 = 15.9155%`. Both routes agree. ✓",
"**Engineering check:** At `R = 19.2542 Ω`: `|Z(130)| = √(19.2542² + 33.3492²) = 38.5084 Ω = 2R` ✓ — current exactly halved against resonance, as specified.", "CH05 Ex5.14 check")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t,
"""explain the universal choice of three-phase transmission.
Quantitative copper comparisons belong to power-system courses.
Here the qualitative reasons suffice for BEE scope.""",
"""explain the universal choice of three-phase transmission.
The copper claim quantifies in four lines. Fix line voltage `VL`, transmitted power `P`, power factor, distance `l`, and allowed loss. Single-phase (two wires): `I1 = P/(VL·pf)`, loss `2·I1²·ρl/A1`. Three-phase star (three wires): `I3 = P/(√3·VL·pf) = I1/√3`, loss `3·I3²·ρl/A3`. Equal loss at equal distance gives `A3 = A1/2` per conductor, so total metal `3·A3 = 1.5·A1` against single-phase `2·A1`: three-phase needs 0.75 of the copper (a 25 percent saving) at the same line voltage — the comparison must hold `VL` fixed, never 230 V against 400 V.""",
"CH06 copper derivation")
t = rep(t, "(415 V delta motor)", "(415 V, delta-connected motor load)", "CH06 Ex6.12 gloss")
t = rep(t, "## 6.8 Chapter summary",
"""**Worked Example 6.17 — feeding a delta load through line impedance.** Every balanced example so far assumed `Zline = 0`; real feeders do not oblige, and the delta load then forces a `Δ→Y` conversion before the per-phase circuit exists.

**Problem:** A 400 V (line) balanced source feeds a balanced delta load (branch impedance `30 + j40 Ω`) through line impedance `0.5 + j1.5 Ω` per conductor. Find the line current, the load phase voltage, and the power delivered to the load.

**Solution:**

1. Convert the load: `ZY = ZΔ/3 = 10 + j13.3333 Ω` per phase (Section 2.7). The source phase voltage is `400/√3 = 230.9401 V`.

2. Per-phase loop: `Ztot = (0.5 + j1.5) + (10 + j13.3333) = 10.5 + j14.8333 Ω`, `|Ztot| = 18.1730 Ω`. Line (phase) current: `I = 230.9401/18.1730 = 12.7075 A`.

3. Load phase voltage: `Vph,load = I·|ZY| = 12.7075 × 16.6667 = 211.7915 V` — the line impedance has already dropped about 19 V per phase before the load sees anything.

4. Power to the load: `P = 3 × I² × 10 = 3 × 161.4806 × 10 = 4844.4071 W`. Line loss (`3 × I² × 0.5 = 242.2 W`) is spent delivering it: end-to-end efficiency `4844.4/(4844.4 + 242.2) = 95.24%`.

**Engineering check:** With `Zline = 0` the load would take `3 × (230.9401² × 10/277.7778) = 5760 W`; the feeder impedance both starves the load voltage and taxes the transfer — exactly why delta loads are never analysed from the source terminals alone. ✓

## 6.8 Chapter summary""",
"CH06 line-impedance delta example")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t,
"""Even the classical machines sit inside the formula: with excitation holding flux linkage instead of current, the companion energy `W = ∫i dλ` differentiates to the same torque with the roles exchanged — DC and synchronous torque from moving conductors one way, reluctance torque from moving iron the other. One derivative rule, three machine families: that unification is why analytical-extension syllabi teach co-energy early.""",
"""Energy and co-energy are Legendre duals: `W(λ, θ) + W'm(i, θ) = Σλk·ik` over the coils. Both functions give the same total torque, but the held-constant variable flips the sign: `T = +∂W'm/∂θ` at constant current, versus `T = −∂W/∂θ` at constant flux linkage (at fixed `λ` the source absorbs the extra stored energy as the rotor moves, reversing the sign of the mechanical output). Neither function owns a machine family — the bookkeeper simply picks whichever variable the circuit actually holds. For two coils the co-energy generalises to `W'm(i1, i2, θ) = (1/2)L1(θ)i1² + (1/2)L2(θ)i2² + M(θ)i1i2`, giving `T = (1/2)i1²·dL1/dθ + (1/2)i2²·dL2/dθ + i1i2·dM/dθ`. The cross term `i1i2·dM/dθ` is the working torque of every doubly-excited machine: in a DC machine the commutator reverses the armature current `i2` as `M(θ)` changes sign each pole pitch, so the cross term stays positive and averages to `T = kΦ·Ia` (Chapter 9, Section 9.1) — conductor force and co-energy are the same torque read at two levels. The self terms are the alignment (reluctance) torque of Chapter 11's salient machines. Dots in coupled-coil diagrams (Section 7.4) mark terminals whose voltages rise together for increasing flux; every sign on `M` above follows that marking, never memory.""",
"CH07 7.6.2 Legendre rewrite")
t = rep(t,
"Measurement beats modelling at wide gaps. The laboratory gap experiment exists for this reason.",
"Measurement beats modelling at wide gaps — which is why gap dominance is confirmed against measured magnetising current (Chapter 8 open-circuit test) rather than trusted from geometry alone.", "CH07 phantom gap lab removed")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = rep(t,
"""Refer all values to one side by `a²` scaling.""",
"""**Derivation (coupled coils to T-equivalent).** Refer the secondary to the primary (`a = N1/N2`, primed quantities, `I2'` flowing out of the positive secondary terminal). Chapter 7's coupled-coil equations, at angular frequency `ω`:
`V1 = R1I1 + jωL1I1 − jωM·I2'` and `V2' = jωM·I1 − jωL2'I2' − R2'I2'`.
Name the magnetising inductance `Lm = M²/L2` (primary reference) and split each self-inductance as magnetising plus leakage: `L1 = (L1 − Lm) + Lm`, `L2' = (L2' − a²Lm) + a²Lm`. With `Im = I1 − I2'` the equations regroup into `V1 = R1I1 + jX1I1 + jXm·Im` and `V2' = jXm·Im − jX2'I2' − R2'I2'`, where `X1 = ω(L1 − Lm)`, `X2' = ω(L2' − a²Lm)`, `Xm = ωLm`. Read as a circuit: leakage arms `R1 + jX1` and `R2' + jX2'` in series with the shunt branch `jXm` between them — the T-equivalent, derived rather than narrated. (Moving the shunt branch to the primary terminals, neglecting the small drops across it, gives the cantilever approximate circuit of most hand calculations.)
Refer all values to one side by `a²` scaling.""",
"CH08 8.4 KVL derivation")
t = rep(t,
"""4. Divide by the rated secondary voltage and multiply by 100, defining `R% = I_rated·R2/V_rated × 100` and `X% = I_rated·X2/V_rated × 100`: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. Rated secondary voltage equals the no-load voltage at rated primary voltage, so the rating base and the no-load base coincide; Section 8.5 defines percent regulation on the full-load voltage, and that basis is used consistently here and in Worked Examples 8.4–8.5.""",
"""4. Divide by the full-load secondary voltage `V2` and multiply by 100, defining `R% = I_rated·R2/V2,rated × 100` and `X% = I_rated·X2/V2,rated × 100` on the rated (full-load) base of Section 8.5: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. The rated base is the full-load voltage by definition — it is not the no-load voltage `V2₀`, which is higher by roughly the regulation itself. Replacing `V2₀` by `V2` in the denominator of step 3 changes the result only at second order (the same order already discarded), so the full-load base costs nothing and matches the definition used throughout this chapter.""",
"CH08 regulation base fix")
t = rep(t,
"""Maximum efficiency occurs when copper loss equals core loss:""",
"""Differentiate before asserting: with `x` the load fraction, output `x·S·pf` (writing `S` for rated throughput), `η(x) = x·S·pf/(x·S·pf + Pcore + x²·Pcu,FL)`. The quotient derivative collapses to numerator proportional to `Pcore − x²·Pcu,FL`, vanishing exactly when `x²·Pcu,FL = Pcore`. Maximum efficiency occurs when copper loss equals core loss:""",
"CH08 8.6 calculus derivation")
t = rep(t,
"3. Magnetising reactance (approx., neglect Rc branch current detail): `Xm ≈ V/I0 = 266.6667 Ω`.",
"3. Magnetising component (vector subtraction, exact): core-loss component `Iw = P0/V = 120/400 = 0.3000 A`; magnetising component `Im = √(1.50² − 0.3000²) = 1.4697 A`; `Xm = V/Im = 400/1.4697 = 272.1655 Ω`.", "CH08 Ex8.20 Xm exact")
t = rep(t,
"4. Refined vector subtraction gives Xm ≈ 271 Ω; the approximation suffices for BEE tests.",
"4. The crude `V/I0 = 266.6667 Ω` (ignoring the core-loss component) understates `Xm` by 2 percent; the vector subtraction above is the subtraction to quote.", "CH08 Ex8.20 step4")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "## 9.3 DC motor",
"""### 9.2.2 Self-excitation and critical field resistance

A shunt generator needs no external exciter: residual flux in the poles generates a small emf `E0` at speed, that emf drives current through the parallel field winding, the current strengthens the flux, and the strengthened flux generates more emf — voltage bootstraps itself upward along the open-circuit characteristic (OCC) until the field-resistance line `Ef = If·Rf` meets the saturation curve. Two conditions govern whether buildup happens at all. Polarity must aid the residual flux (reverse the field connections or prime the field briefly if it does not). And `Rf` must lie below the critical resistance `Rcrit`, the slope of the tangent to the OCC at the origin: above `Rcrit` the resistance line never catches the curve and voltage stalls near `E0`; below it, buildup proceeds to the intersection point, where saturation caps further rise. More speed lowers the effective critical resistance in proportion (the OCC stretches vertically with speed while the `Rf` line does not), which is why a machine that builds up at rated speed may fail to build up when cranked slowly. Compounding and separate excitation (Section 9.2.1) are arrangements for controlling exactly this equilibrium.

## 9.3 DC motor""",
"CH09 shunt buildup subsection")
t = rep(t,
"**Problem:** Machine data: `V = 250 V`, `R_a = 12 Ω` (textbook-scale example). Find the running armature current and the starting current at standstill.",
"**Problem:** Machine data: `V = 250 V`, `R_a = 1.2 Ω`, running back emf `E_b = 244 V`. Find the running armature current and the starting current at standstill.", "CH09 Ex9.5 stem")
t = rep(t,
"1. `Running with E_b = 190 V: I_a = (250 - 190)/12 = 5 A`.",
"1. `Running with E_b = 244 V: I_a = (250 − 244)/1.2 = 5 A`.", "CH09 Ex9.5 step1")
t = rep(t,
"2. At standstill without a starter: `I_a = 250/12 = 20.8333 A`.",
"2. At standstill without a starter: `I_a = 250/1.2 = 208.3333 A` — over forty times running current, because back emf (the machine's own brake) is zero at `ω = 0`.", "CH09 Ex9.5 step2")
t = rep(t,
"3. Fourfold excess explains the starter requirement.",
"3. A fortyfold excess explains the starter requirement: Section 9.3's stepped starter inserts resistance that the back emf progressively replaces as speed rises.", "CH09 Ex9.5 step3")
t = rep(t,
"**Engineering check:** Armature copper loss running: `5² × 12 = 300 W`. ✓",
"**Engineering check:** Armature copper loss running: `5² × 1.2 = 30 W` — 0.024 percent of terminal volts dropped in the winding, the realistic scale a `12 Ω` armature (60 V drop at 5 A) would have destroyed. ✓", "CH09 Ex9.5 check")
t = rep(t,
"- **P9.16** Power developed is 950 W at 1000 rpm. Find torque. `[C]`",
"- **P9.16** Power developed is 950 W at 1000 rpm. Find torque. If the same shaft power is delivered at 900 rpm instead, find the new torque and comment on the control implication. `[C]`", "CH09 P9.16 upgraded")
t = rep(t,
"- **P9.19** Design field control: shunt motor field at 230 V has Rf1 = 230 Ω. Choose total field resistance for 1.10× no-load speed (flux inversely proportional to If). `[C]`",
"- **P9.19** Design field control: shunt motor field at 230 V has Rf1 = 230 Ω (field current 1.0 A). Choose total field resistance for 1.10× no-load speed, assuming unsaturated flux proportional to field current, so speed (inversely proportional to flux) is inversely proportional to If. `[C]`", "CH09 P9.19 stem fixed")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t,
"""## 10.3 Power flow and torque

Power crosses the air gap magnetically.""",
"""## 10.3 Power flow and torque

**Derivation (why the rotor branch is `R2'/s`).** At rotor frequency `sf` the rotor loop obeys `E2 = I2(R2 + jsX2)` with rotational emf `E2 = s·E20` proportional to slip, because the field sweeps past the rotor conductors at relative speed `s·ωs` (`E ∝ relative speed × flux`). Divide the whole equation by `s`: `E20 = I2(R2/s + jX2)`. One slip-frequency ampere produces the same rotating MMF as one stator-frequency ampere, so refer by `a²` (Chapter 8 referral): the stator sees `E20'` behind `R2'/s + jX2'`. Resistance divides by `s` because emf and reactance both scale with `s` while rotor resistance does not. Split `R2'/s = R2' + R2'(1−s)/s`: the first term, dissipating `3|I2'|²R2' = s·Pg`, is rotor copper loss; the second, delivering `3|I2'|²R2'(1−s)/s = (1−s)·Pg`, is the mechanical power. Air-gap power `Pg = 3|I2'|²R2'/s` thus divides in the exact ratio `s : (1−s)` under the fence below — derived, not asserted.

Power crosses the air gap magnetically.""",
"CH10 R2'/s derivation")
t = rep(t,
"1. Per-phase no-load voltage: `Vph = 400/√3 = 230.9401 V`. Core-loss resistance (stator copper at 6 A neglected against the stated 900 W, an approximation to declare): `Rc = Vph²/(900/3) = 53333.3/300 = 177.7778 Ω`.",
"1. Per-phase no-load voltage: `Vph = 400/√3 = 230.9401 V`. The 900 W no-load input is not all core loss: stator copper takes `3 × 6² × 0.4 = 43.2 W`, leaving `856.8 W` of core loss plus friction and windage lumped together, so the extracted `Rc = Vph²/(856.8/3) = 186.7414 Ω` is an apparent (core + rotational) resistance, declared as such. Separating the two needs the standard two-voltage no-load test (core loss ∝ V², friction roughly constant) — one test alone cannot.", "CH10 Ex10.15 step1 friction separation")
t = rep(t,
"2. Magnetising current: core component `Ic = 230.9401/177.7778 = 1.299 A`; magnetising component `Imag = √(6² − 1.2990²) = 5.8577 A`; `Xm = 230.9401/5.8577 = 39.4251 Ω`.",
"2. Magnetising current from the apparent `Rc`: core component `Ic = 230.9401/186.7414 = 1.2367 A`; magnetising component `Imag = √(6² − 1.2367²) = 5.8712 A`; `Xm = 230.9401/5.8712 = 39.3346 Ω` (slightly understated because friction inflates the `Ic` share — the declared approximation of step 1).", "CH10 Ex10.15 step2")
t = rep(t,
"Rotor currents alternate at 2 Hz: slow enough to image thermally.",
"Rotor currents alternate at 2 Hz: slow enough to image thermally. (The equivalent circuit of Section 10.3 is exactly this `s`-scaling made algebraic.)", "CH10 Ex10.5 notation tie")
t = rep(t,
"""Once rotating, the dominant forward field sustains operation.""",
"""Once rotating, the dominant forward field sustains operation.
Quantitatively this is the double-revolving-field decomposition: a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions (Section 10.1). The rotor therefore sees slip `s` against the forward field and slip `2−s` against the backward field, and the single-phase equivalent circuit is the series sum of the two directional rotor branches (`Z = Zf + Zb`, each a magnetising branch in parallel with its slip-scaled rotor branch — `R2'/s` forward, `R2'/(2−s)` backward). At standstill `s = 2−s = 1`: the torques cancel exactly and ZIR-style starting torque is zero, as stated above. Running near `s ≈ 0`, the backward branch sits near blocked-rotor impedance and contributes loss without useful torque — the intrinsic efficiency penalty of single-phase operation, removed only by the auxiliary-winding tricks named above.""",
"CH10 double-revolving field")
t = rep(t,
"- **P10.15** DOL inrush is six times a 15 A full-load current. Find star-start line current. `[C]`",
"- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque falls by more than the current ratio suggests. `[C]`", "CH10 P10.15 upgraded")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t,
"Three consequences structure the rest of the chapter.",
"""Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V²/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above.
Three consequences structure the rest of the chapter.""", "CH11 salient-pole term")
t = rep(t, "## 11.3 Special motors survey",
"""### 11.2.4 Measuring Xs: open-circuit and short-circuit tests

`Xs` is measured, not guessed. Open-circuit test: drive the unloaded alternator at rated speed, vary field current, record terminal voltage — the open-circuit characteristic (OCC). Short-circuit test: short the terminals, vary field current, record armature current — rated current is reached at a field current `If,sc`. At that same field current the OCC gives the internal emf `Ef` that the short-circuit current overcomes, so per phase `Xs = Ef/(√3·Isc,ph)` in star terms `Xs = Ef,ph/Isc` (armature resistance Ra, measured separately by a DC millivolt drop test at standstill, is usually a few percent of Xs and is neglected in the power-angle formulas with the neglect stated). Non-linearity of the OCC (saturation) makes synchronous-reactance values test-dependent; the unsaturated value from the initial slope and the saturated value at rated voltage bracket practice, and nameplate `Xs` states which. This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes.

## 11.3 Special motors survey""", "CH11 OCC/SCC subsection")
t = rep(t,
"Your laboratory meets an open-loop stepper (Appendix B); contrast its honesty limits.",
"An open-loop stepper makes the same point on any bench: commanded steps are assumed, never verified, which is its honesty limit.", "CH11 phantom stepper lab removed")
t = rep(t,
"Nameplate data (Appendix B L11) validates the choice afterwards.",
"Nameplate data validates the choice afterwards.", "CH11 wrong lab cite removed")
t = rep(t,
"- **P11.14** Find synchronous speed: 6 poles at 60 Hz. `[C]`",
"- **P11.14** (a) Find synchronous speed and rotor mechanical angular speed for a 6-pole generator at 60 Hz. (b) A bipolar hybrid stepper has 24 rotor teeth and 4 phases. Find its step angle. `[C]`", "CH11 P11.14 upgraded")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t,
"That contrast is why a TT electrode must be paired with a 30 mA RCD, which senses the imbalance directly and clears the fault in milliseconds.",
"That contrast is why a TT electrode must be paired with a 30 mA RCD, which senses the imbalance directly and clears the fault in milliseconds. The TT loop also carries the source transformer's earth resistance `RB` in series with `RE`, lowering fault current still further and throwing more of the 230 V drop outside the protected installation — one more reason the RCD, not the MCB, carries TT protection duty.", "CH12 TT RB note")
t = rep(t, "## 12.8 Chapter summary",
"""### 12.7.21 Modern digital instrumentation

Analog movements (Sections 12.4–12.5) survive in laboratories, but measurement practice is digital, and its error physics differs. An ADC samples a waveform at `fs`; sampling below twice the highest significant frequency aliases components into false low frequencies, so anti-alias filtering or adequate `fs` is a measurement-design decision, not a detail. A digital storage oscilloscope presents `1 MΩ ∥ ~15 pF` at its input: at 50 Hz that parallel pair draws about `230 µA` at 230 V (loading a high-impedance node measurably), and at 10 MHz the 15 pF alone is a `≈1.06 kΩ` shunt — probe compensation (a ×10 probe's 9 MΩ divider trimmed against its own capacitance) exists to keep that load from rewriting the circuit under test, and the compensated probe's effective input is `10 MΩ ∥ ~10–15 pF`. Bench true-RMS digital multimeters compute RMS from samples, so crest factor (Chapter 4) and bandwidth, not form factor, set their accuracy on distorted waves — the average-responding meter's `1.1107` assumption is designed out. Two classical torque laws complete the picture: the electrodynamometer wattmeter develops mean torque proportional to `V·I·cosφ` (hence reads average power directly, Section 12.5's relative), and the induction energy meter's aluminium disc torque follows the same average-power law through eddy currents — both are Chapter 7 co-energy derivatives wearing instrument dress, now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.

## 12.8 Chapter summary""", "CH12 digital instrumentation subsection")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t,
"""Silicon forward drop at working currents is about 0.7 V.""",
"""Silicon forward drop at working currents is about 0.7 V.
Quantitatively the junction obeys the Shockley equation `I = IS(e^(V/VT) − 1)`, with `IS` the saturation current and thermal voltage `VT = kT/q ≈ 25 mV` at room temperature (`25.85 mV` at 300 K exactly; this book uses 25 mV throughout). Differentiating at the bias point gives the small-signal diode resistance `rd = VT/I`, and the transistor transconductance used everywhere below follows the same law: since `IC = IS·e^(VBE/VT)`, `gm = dIC/dVBE = IC/VT`, hence `re = 1/gm = VT/IE` — derived from the exponential, not quoted.""", "APP_A Shockley equation")
t = rep(t,
"""4. Collector current approximately IE (alpha near 1).

5. Stiff divider (divider current ≫ base current) keeps bias stable.""",
"""4. With `β = 100` stated (a bias point without β is unfinished): base current `IB = IE/(β+1) = 1.4053/101 = 0.0139139 mA = 13.9139 µA`, and collector current `IC = β·IB = 1.3914 mA` (approximately `IE`, alpha near 1).

5. Stiff-divider check: divider current `12/(47+10) kΩ = 210.5 µA` is about fifteen times `IB`, so base loading shifts `VB` by under 7 percent — the stiffness rule quantified. (Thevenin view: `Rth = 47∥10 = 8.2456 kΩ` behind `VB,th = 2.1053 V`.)""", "APP_A divider beta fix")
t = rep(t,
"""Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction).""",
"""Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction).
Quantitative device equations (the bridge's one MOSFET model): with `k = μCox(W/L)` and threshold `VT`,
triode: `ID = k[(VGS − VT)VDS − VDS²/2]` (`VDS < VGS − VT`);
saturation: `ID = (k/2)(VGS − VT)²(1 + λVDS)` (`VDS ≥ VGS − VT`, `λ` the channel-length modulation). On-resistance in deep triode is `≈ 1/[k(VGS − VT)]` — the "millivolts when on" of the switch picture, with its controlling variables named.""", "APP_A MOSFET equations")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t,
"**Apparatus.** DC motor coupled to brake/generator load, supplies, tachometer.",
"**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, spring balance. Torque is measured, not inferred: brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings at brake radius `r` (weigh both hangings with the brake unloaded and loaded).", "APP_B L10 torque measurement")
t = rep(t,
"Compare DOL and star starting currents with a clamp meter.",
"Compare DOL and star starting currents with a clamp meter in peak/inrush-hold mode — the DOL transient lasts only a few cycles, and a slow averaging clamp understates it badly.", "APP_B L11 inrush hold")
t = rep(t,
"Saturation curves (L15) show the knee honestly; do not force straight lines.",
"Saturation curves (transformer magnetisation, L8) show the knee honestly; do not force straight lines.", "APP_B saturation lab cite fixed")
t = rep(t,
"2. Half-power frequencies (symmetric approximation): `f1 = 316.2296 − 37.4015 = 278.8281 Hz`; `f2 = 353.6311 Hz`.",
"2. Half-power frequencies (exact roots, Chapter 5 Section 5.3.2 — geometric, not arithmetic, symmetry): `f1 = 281.0322 Hz`; `f2 = 355.8352 Hz` (product `= 316.2296²` ✓; the arithmetic shortcut would misplace `f1` by 2.2 Hz at this Q).", "APP_B ExB.6 exact roots")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t,
"- Delta to star divide by 3 (balanced). Star to delta multiply by 3.",
"""- Delta to star divide by 3 (balanced). Star to delta multiply by 3.
- Unbalanced Δ→Y: `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(sum)`, `ZC = ZCA·ZBC/(sum)` — corner products over the perimeter sum (Chapter 2, Worked Example 2.10).""",
"APP_C C.1 unbalanced delta-star bullet")
t = rep(t,
"""- **P1.14**: i1 = 2.3529 A, i2 = 0.5882 A
1. Formula: Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent rise moved to the drop side).
2. Substitution: `−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`""",
"""- **P1.14**: i1 = 2.2727 A, i2 = 0.4545 A
1. Formula: Mesh equations (both clockwise, shared 3 Ω): `5i1 − 3i2 = 10` and `−3i1 + 4i2 = −5` (mesh-2 source is a rise in the clockwise direction).
2. Substitution: from mesh 2, `i1 = (4i2 + 5)/3`; in mesh 1: `5(4i2+5)/3 − 3i2 = 10` gives `11i2 = 5`, `i2 = 0.4545 A`, `i1 = 2.2727 A`""",
"APP_C P1.14 replaced")
t = rep(t,
"""- **P1.15**: 600 C
1. Formula: Charge: `Q = I·t` with t in seconds.
2. Substitution: `Q = 5 × 120 = 600 C`""",
"""- **P1.15**: 6.0000 mC; 0.3600 J; 0.5000 s
1. Formula: Final charge `Q = C·V`; stored energy `W = (1/2)CV²`; charging time constant `τ = RC`.
2. Substitution: `Q = 50×10⁻⁶ × 120 = 6.0000 mC`; `W = 0.5 × 50×10⁻⁶ × 120² = 0.3600 J`; `τ = 10×10³ × 50×10⁻⁶ = 0.5000 s`""",
"APP_C P1.15 replaced")
t = rep(t,
"2. Substitution: forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`",
"""2. Substitution: forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`
Note: voltage gains differ (0.8000 forward, 0.3077 reverse); reciprocity equates transfer impedances, not voltage gains.""",
"APP_C P2.13 reciprocity note")
t = rep(t,
"""2. Substitution: `PL = 400×18/20² = 18.0 W`
### Chapter 3 problems""",
"""2. Substitution: `PL = 400×18/20² = 18.0 W`
- **P2.20**: i1 = 2.3529 A, i2 = 0.5882 A
1. Formula: Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent rise moved to the drop side).
2. Substitution: `−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`
### Chapter 3 problems""",
"APP_C P2.20 inserted")
t = rep(t,
"""- **P9.16**: 9.0718 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`""",
"""- **P9.16**: 9.0718 N·m at 1000 rpm; 10.0798 N·m at 900 rpm
1. Formula: `T = P/ω` with `ω = 2πN/60`; at constant power torque trades inversely with speed.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`; at 900 rpm `ω = 94.2478 rad/s`, `T = 950/94.2478 = 10.0798 N·m` (same power, slower shaft, proportionally larger torque — the control implication).""",
"APP_C P9.16 replaced")
t = rep(t,
"1. Formula: Co-energy derivative at constant current gives `T = kΦ·Ia` (kΦ constant at fixed flux).",
"1. Formula: Doubly-excited co-energy `W'm = (1/2)L1If² + (1/2)L2Ia² + M(θ)If·Ia` (Section 7.6.2); the cross term differentiates to `If·Ia·dM/dθ`, and the commutator reverses `Ia` in step with the sign of `M(θ)` each pole pitch, so the pitch average is `T = kΦ·Ia` with `kΦ = If·⟨dM/dθ⟩` (Section 9.1).",
"APP_C P9.18 derivation")
t = rep(t,
"1. Formula: Speed `∝ 1/Φ ∝ 1/If`; 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.",
"1. Formula: Below saturation `Φ ∝ If` and speed `∝ 1/Φ`, hence speed `∝ 1/If` (the unsaturated approximation the stem states); 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.",
"APP_C P9.19 formula fixed")
t = rep(t,
"""- **P10.15**: 30.0 A
1. Formula: Star starting cuts line current to one third of DOL: `Istar = IDOL/3`.
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`""",
"""- **P10.15**: 30.0 A; 10.3923 kVA full-load; 20.7846 kVA star-start
1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase²` falls to 1/9 of DOL torque while current falls only to 1/3 — torque falls faster than current.
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`; `SFL = √3 × 400 × 15 = 10392.3 VA`; `Sstar = √3 × 400 × 30 = 20784.6 VA`.""",
"APP_C P10.15 replaced")
t = rep(t,
"""- **P11.14**: 1200.0 rpm
1. Formula: `ns = 120·f/P`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`""",
"""- **P11.14**: 1200.0 rpm; 125.6637 rad/s; 1.8750°
1. Formula: `ns = 120·f/P`; `ωm = 2π·ns/60`; bipolar hybrid step angle `β = 360°/(2·m·Nr)`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`; `ωm = 2π × 1200/60 = 125.6637 rad/s`; `β = 360/(2 × 4 × 24) = 1.8750°`.""",
"APP_C P11.14 replaced")
# scoped sqrt(3) symbol fixes in four substitution lines
for label in ("P6.7", "P6.10", "P6.11", "P12.17"):
    m = re.search(rf"- \*\*{re.escape(label)}\*\*:(.*?)(?=\n- \*\*|\n### |\Z)", t, re.S)
    if m and "1.732" in m.group(1):
        seg = m.group(1).replace("1.732", "√3")
        t = t[:m.start(1)] + seg + t[m.end(1):]
        EDITS[0] += 1
    elif not m:
        LOG.append(f"APP_C block miss {label}")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
