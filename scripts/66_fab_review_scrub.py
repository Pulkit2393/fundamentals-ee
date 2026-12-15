"""66 — Faculty-review scrub: outright technical errors + physics seams + hygiene.

Fixes the verified findings of the external review against 05_MANUSCRIPT_DRAFTS:
Ch5 Bode asymptote offset (-20log10 Q0) + exact parallel anti-resonance,
Ch7 constant-lambda balance + k<=1 proof, Ch8 all-day efficiency (Jensen) +
Gibbs attribution + exact regulation, Ch11 reactive-power convention,
App B L2/L4 bench safety, Ch1 KVL field origin + planarity, Ch2 worked
G-matrix + terminated two-port, Ch3 q/lambda conservation + dependent-source
tau + RC-ladder states + usable Laplace impedances, Ch4 cosine lock +
peak asymmetric current + two-frequency & AC-dependent examples,
Ch6 open-delta pf dependence + per-unit & Fortescue numerics,
Ch9 commutator geometry + tooth-torque honesty, Ch10 slip-speed proof +
V/f boost/flux-weakening, Ch11 winding-factor & OCC/SCC values + BLDC
quantitative example, App A alpha/(beta+1) + virtual-ground derivation +
conduction-angle ripple integral, App C rounding policy + targeted
false-precision fixes + regenerated worked-example index.
Every replacement asserts its anchor count. All new numbers were
recomputed independently (mpmath/numpy) before writing.
"""
import re
import pathlib

ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TEXTS = {}

def load(name):
    if name not in TEXTS:
        TEXTS[name] = (ROOT / name).read_text(encoding="utf-8")
    return TEXTS[name]

def rep(name, old, new, count=1):
    t = load(name)
    n = t.count(old)
    assert n == count, f"{name}: anchor count {n} != {count} for: {old[:90]!r}"
    TEXTS[name] = t.replace(old, new)

CH00 = "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"
CH01 = "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md"
CH02 = "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"
CH03 = "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"
CH04 = "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md"
CH05 = "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"
CH06 = "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
CH07 = "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"
CH08 = "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"
CH09 = "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"
CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
CH12 = "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"
APPA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
APPB = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"
APPC = "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"

# ---------------- CH00 ----------------
# New notation section before 0.8 (partials / loop integrals / traveling waves).
rep(CH00, "## 0.8 First-order differential equations: one storage element",
"""### 0.7.3 Notation used from Chapter 7 onward: partials, loop integrals, traveling waves

Three notations appear later without further warning, so they are fixed here.
Partial derivative `∂W'm/∂θ|i` means: differentiate with respect to rotor angle `θ` while holding current `i` fixed (the `|i` subscript names what is held). The torque formulas of Chapters 7, 9 and 11 are partial derivatives of this kind.
Loop integral `∮E·dl` means: walk once round a closed path and add `E` dotted with each small step `dl`. Its value is minus the rate of change of magnetic flux through the loop (Faraday's law, Section 1.4.2). A plain `∫` over a straight interval (Section 0.7.1) needs no closed path.
Traveling wave `F(θ,t) = Fm·cos(θ − ωt)` means: at fixed `θ` the value oscillates in time, and the whole pattern slides in `θ` at speed `ω` (Chapter 10). Dot and cross products (`A·B`, `A×B`, Section 9.1) are taken as defined there: dot gives a scalar strength, cross gives a directed perpendicular.

## 0.8 First-order differential equations: one storage element""")
# ODE templates stay in Ch0 only as mathematics; circuit setup belongs to Ch3.
rep(CH00, "This single shape covers every first-order circuit in Chapter 3.",
    "This single shape covers every first-order circuit in Chapter 3. It is presented here as mathematics only: Chapter 3 sets up each circuit equation from KVL/KCL first and uses this shape as the check on the result. Quoting the template without writing the circuit equation is formula substitution, not analysis.")
rep(CH00, "### 0.8.3 Recipes used in Chapter 3\n\nFor any first-order circuit, follow five steps.",
    "### 0.8.3 How Chapter 3 uses this shape (setup first)\n\nFor any first-order circuit, follow five steps — with the circuit equation written before any template is quoted.")
# Premature circuit problems become pure-mathematics problems.
rep(CH00, "- **P0.16** An RC circuit has `R = 10 kΩ` and `C = 2 µF`. Find the time constant in seconds, and the fraction of the total change completed after one time constant. `[C]`",
    "- **P0.16** A quantity decays as `x(t) = x0·e^(−t/τ)` with `τ = 20 ms`. What fraction of the initial value remains after one time constant, and what fraction remains after 60 ms? `[C]`")
rep(CH00, "- **P0.17** A series RLC circuit has `R = 100 Ω`, `L = 0.2 H`, `C = 50 µF`. Find `α`, `ω0` and `ωd`, and state the damping regime. `[C]`",
    "- **P0.17** The equation `s² + 2αs + ω0² = 0` has `α = 250 s⁻¹`, `ω0 = 316.23 rad/s`. Find the damped frequency `ωd = √(ω0² − α²)` and state the damping regime. `[C]`")
rep(CH00, "- **P0.19** Design: choose one E24 pair (R in kΩ, C in µF) giving a time constant τ = RC = 2 ms. State the pair and verify τ. `[C]`",
    "- **P0.19** Find the roots of `s² + 200s + 10000 = 0` and state the damping regime. `[C]`")

# ---------------- CH01 ----------------
# KVL is a conservative-field statement, not energy conservation.
rep(CH01, "### 1.4.2 Voltage law: energy around a loop",
    "### 1.4.2 Voltage law: the field round a lumped loop is conservative")
rep(CH01, "Kirchhoff's voltage law (KVL) states energy conservation around a loop. Behind the lumped rule sits the field law `∮E·dl = −dΦ/dt ≈ 0` at circuit scale (Section 1.0.1, negligible enclosed flux change), so voltage drops are path-independent and KVL is exact for lumped loops — not an approximation pasted on afterwards.",
    "Kirchhoff's voltage law (KVL) states that the algebraic sum of voltages round a lumped loop is zero. The reason is a field statement, not energy conservation: round any closed path, `∮E·dl = −dΦ/dt` (Faraday's law), where `Φ` is the magnetic flux threading the loop. In a lumped circuit the loop threads no external time-varying flux at circuit scale (Section 1.0.1: loop size `ℓ ≪ λ`, and no core or magnet sweeping flux through the wiring loop), so `∮E·dl ≈ 0`: the electric field outside the elements is conservative (`∇×E = 0` there) and voltage drops are path-independent. KVL then holds exactly for the lumped loop — but only because the enclosed-flux term vanishes; a loop threaded by a changing external flux (a pickup coil round a core) violates plain KVL by exactly `dΦ/dt`. Power balance is a separate consequence: summing `v_k i_k` over branches gives zero only when KCL and KVL hold together (Tellegen's theorem, Section 2.8). KVL alone conserves nothing.")
# Mesh analysis needs planarity.
rep(CH01, "Mesh analysis assigns one circulating current to each window (mesh).",
    "Mesh analysis assigns one circulating current to each window (mesh). A window exists only for a planar circuit graph — one drawable on paper without any branch crossing another. When a graph cannot be drawn crossing-free (the classic case is a bridge strapped across a bridge; complete-graph strapping in utility wiring is the practical example), mesh currents are undefined as drawn: use nodal analysis, or add an explicit node at every crossing and pay for the extra unknowns. Supermesh bookkeeping (Section 1.5.3) handles shared current sources, not crossings.")
# Delete the 1.6 stub (no cross-references to it exist).
rep(CH01, """## 1.6 Magnetic vocabulary, deferred to Chapter 7

Magnetomotive force, flux, reluctance, permeability, leakage, fringing and Faraday's law are developed in Chapters 7–8; Fleming's rules are stated in Chapter 9, once the circuit laws of this chapter are secure. Only one bridge sentence is needed here: a coil carrying current `i` links flux to current through inductance, defined and used in Chapter 3 for energy storage and in Chapter 7 for magnetic circuits.

""", "")
# Nonlinear load-line worked example at 1.7.5.
rep(CH01, "Recognising nonlinearity before applying linearity is professional judgement. Plot first. Theorise second.",
"""Recognising nonlinearity before applying linearity is professional judgement. Plot first. Theorise second.

**Worked Example 1.22 — a nonlinear load meets a source: the load line.**

**Problem:** A 10 V source with 100 Ω series resistance feeds a nonlinear load whose terminal law is `v = 50i + 200i²` (v in volts, i in amperes). Find the operating current without a linear-equivalent shortcut.

**Solution:**

1. Source line (the load line): source KVL gives `v = 10 − 100i` — a straight line on the `v–i` plane.
2. Load curve `v = 50i + 200i²` bends upward. The operating point is their intersection: `10 − 100i = 50i + 200i²`, i.e. `200i² + 150i − 10 = 0`.
3. Positive root: `i = (−150 + √(150² + 8000))/400 = 61.6 mA`. Load voltage: `v = 10 − 100(0.0616) = 3.84 V`.
4. Graphical audit: at 50 mA the source line sits at 5.00 V against the load curve's 3.00 V; at 70 mA the order has reversed (3.00 V against 4.48 V), so the crossing lies between, as found.

**Engineering check:** No single resistance describes this load (chord resistance at the crossing `3.84/0.0616 = 62.3 Ω`; slope resistance `dv/di = 50 + 400i = 74.6 Ω` there) — Chapter 2's linear theorems are forbidden until a small-signal linearisation about the crossing point is declared. ✓""")

# ---------------- CH02 ----------------
# Cramer out of the matrix section; Gaussian elimination leads.
rep(CH02, "Cramer's rule (Chapter 0) solves such systems determinant by determinant — exact but blind; Gaussian elimination solves the same system by operations that scale to large networks. For larger systems the same matrix is solved by Gaussian elimination (Chapter 0, Section 0.5.2);",
    "Gaussian elimination (Chapter 0, Section 0.5.2) solves the system by row operations that scale to large networks; Cramer's rule (Chapter 0, Section 0.5.1) is retained there for 2×2 systems only and is not used on matrices of this size.")
# Worked 3x3 G-matrix with entry-by-entry assembly and a dependent source.
rep(CH02, "and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).",
"""and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).

**Worked Example 2.21 — a conductance matrix built entry by entry, with a dependent source.**

**Problem:** Nodes A, B, C (ground is reference). A 12 V source reaches A through 2 Ω; A–B 3 Ω; B–C 4 Ω; C–ground 5 Ω; A–ground 4 Ω. A dependent current source injects `0.05·VA` (amperes per volt) from ground into B. Write `Gv = i` and solve by Gaussian elimination.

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

Note `G12 = −0.3333 ≠ G21 = −0.3833`: the dependent source sits in row B only, so G loses the symmetry that passive reciprocal networks enjoy (`G = Gᵀ`). Symmetry is a property to check, never an assumption.
5. Eliminate: from row 3, `VC = (0.25/0.45)VB = 0.5556VB`. Row 2 becomes `−0.3833VA + 0.6111VB = 0`, so `VB = 0.6273VA`. Row 1: `(1.0833 − 0.3333×0.6273)VA = 0.8742VA = 6`.
6. `VA = 6.86 V`, `VB = 4.31 V`, `VC = 2.39 V`.

**Engineering check:** Row audit: `1.0833(6.8631) − 0.3333(4.3050) = 6.000` ✓; `−0.3833(6.8631) + 0.7500(4.3050) − 0.2500(2.3917) = 0.000` ✓; `−0.2500(4.3050) + 0.4500(2.3917) = 0.000` ✓.""")
# Reciprocity: y12=y21 vs z12=z21 stated with the invertibility condition.
rep(CH02, "so the transfer admittance `Isc/12 = 0.096774 S` is identical in the two directions, exactly as reciprocity requires (`y12 = y21`, equivalent here to `z12 = z21`).",
    "so the transfer admittance `Isc/12 = 0.096774 S` is identical in the two directions, exactly as reciprocity requires. Naming matters: this short-circuit experiment measures the transfer admittance `y21`, so the equality proved here is `y12 = y21`. The open-circuit statement `z12 = z21` is the same reciprocity in the inverted parameter set, equivalent only when both sets exist — i.e. when the Y matrix is invertible (non-zero determinant) so that `Z = Y⁻¹` can be formed at all.")
# Graph buzzwords replaced by an honest two-line pointer.
rep(CH02, """Graph viewpoint (extension): branches and nodes form a graph.
A tree spans all nodes with the fewest branches.
Tie-set (fundamental loop) matrices write every KVL equation at once.
Cut-set matrices write every KCL equation at once.
Computer circuit simulators solve exactly those matrix equations.
Hand analysis in this book is the same mathematics, done transparently.""",
"""Graph viewpoint (extension, named only): branches and nodes form a graph, and every KVL/KCL equation of this chapter is a row of a tie-set (fundamental-loop) or cut-set matrix built from that graph. Simulator software assembles and factorises exactly those matrices; the hand methods above are their small transparent cases. Matrix construction from graphs belongs to advanced network theory and is not worked here.""")
# Terminated two-port solved numerically (extends 2.10.10).
rep(CH02, "6. Terminating a port in a load reduces the four parameters to a one-port driving-point impedance by substitution. Every earlier chapter's input impedance is a two-port collapsed this way.",
"""6. Terminating a port in a load reduces the four parameters to a one-port driving-point impedance by substitution. Every earlier chapter's input impedance is a two-port collapsed this way.
7. Terminated example (T-network of Example 2.8: 2 Ω–3 Ω–5 Ω, so `Z11 = 5 Ω`, `Z12 = Z21 = 3 Ω`, `Z22 = 8 Ω`). Terminate port 2 in `RL = 6 Ω` and drive port 1 with 24 V. Substituting `V2 = −I2·RL` into the Z equations and eliminating `I2` gives the loaded input impedance `Zin = Z11 − Z12·Z21/(Z22 + RL) = 5 − 9/14 = 4.3571 Ω` and the loaded gain `V2/V1 = Z21·RL/[Z11(Z22 + RL) − Z12·Z21] = 18/61 = 0.2951`.
8. Numbers: `I1 = 24/4.3571 = 5.5082 A`, `V2 = 0.2951 × 24 = 7.0820 V` — against the open-circuit gain `Z21/Z11 = 0.5` (`I2 = 0`): loading port 2 in 6 Ω pulls gain down to 0.2951 and input resistance from `Z11 = 5 Ω` (open-circuit) to 4.3571 Ω (loaded).""")

# ---------------- CH03 ----------------
# Continuity qualified; q/lambda conservation stated as the deeper law.
rep(CH03, """Stored energy cannot jump in zero time with finite power.
Therefore inductor current and capacitor voltage are continuous.
They cannot change instantly unless an infinite impulse acts.
Every transient in this chapter follows from that one sentence.""",
"""Stored energy cannot jump in zero time with finite power.
Therefore inductor current and capacitor voltage are continuous in every non-degenerate circuit — one containing a resistive path that controls the rate of change.
The deeper laws behind the exception are charge and flux-linkage conservation: round a loop containing only capacitors and voltage sources, charge is trapped on the isolated plate sets (`q(0+) = q(0−)`); round a cut-set containing only inductors and current sources, flux linkage is trapped (`λ(0+) = λ(0−)`). In those degenerate topologies an impulse redistributes charge or flux in zero time and `vC` or `iL` jumps — Worked Example 3.11 is exactly that case, and Section 3.4.4 flags it before any matrix form is trusted.
Every ordinary transient in this chapter follows from continuity; every singular one follows from `q`/`λ` conservation instead.""")
# Dependent-source time constant worked (promised by 3.3.1, never worked).
rep(CH03, "**Engineering check:** The parallel combination, not the larger resistor, sets the speed. ✓",
"""**Engineering check:** The parallel combination, not the larger resistor, sets the speed. ✓

**Worked Example 3.22 — a dependent source changes the time constant.**

**Problem:** Node A holds capacitor `C = 10 µF` to ground. A 2 kΩ resistor feeds A from a source (killed for the time-constant test). A dependent current source draws `0.25×10⁻³·VA` amperes from A to ground. Find `τ` seen by the capacitor.

**Solution:**

1. Test source at A's terminals (independent source killed, dependent source alive — the Section 3.3.1 rule): apply `Vtest`, read drawn current `Itest = Vtest/2000 + 0.25×10⁻³·Vtest`.
2. `Itest/Vtest = 0.50×10⁻³ + 0.25×10⁻³ = 0.75×10⁻³ S`, so `Rseen = 1/(0.75×10⁻³) = 1333.3 Ω` — the dependent source acts as an extra 0.25 mS leaving conductance in parallel.
3. `τ = Rseen·C = 1333.3 × 10×10⁻⁶ = 13.33 ms`, against the 20 ms the 2 kΩ resistor alone would suggest.

**Engineering check:** Dependent sources enter `Rseen` through the test-source conductance, never by deactivation — deactivating them here would overstate `τ` by 50 percent. ✓""")
# Two-state RC ladder state-space worked example.
rep(CH03, "State-space is therefore not a second theory: it is the same characteristic equation wearing matrix clothes, and the form that generalises to multi-state systems.",
"""State-space is therefore not a second theory: it is the same characteristic equation wearing matrix clothes, and the form that generalises to multi-state systems.

**Worked Example 3.23 — two-state RC ladder.** Two capacitors `C1 = C2 = 10 µF` in a ladder: source `Vs` —1 kΩ— node 1 (`C1` to ground) —1 kΩ— node 2 (`C2` to ground), states `x1 = vC1`, `x2 = vC2`. KCL at the two nodes (`1/(RC) = 100 s⁻¹` for both resistors):

```
dx1/dt = −200x1 + 100x2 + 100Vs
dx2/dt =  100x1 − 100x2
```

so `dx/dt = Ax + Bu` with `A = [[−200, 100], [100, −100]]`, `B = [[100], [0]]`. Eigenvalues of A: `det(sI − A) = s² + 300s + 10000 = 0` gives `s = −38.20, −261.80 s⁻¹` — two real time constants, `τ1 = 26.18 ms` (slow, both capacitors moving together) and `τ2 = 3.82 ms` (fast, charge exchanging between them). No single `RC` product describes this circuit; the eigenvalues of A are the generalisation of `−1/τ` to multi-state systems.""")
# Laplace stub expanded to usable s-domain impedances.
rep(CH03, "The Laplace transform turns differential equations into algebra. Replace `d/dt` by the complex variable `s`; initial conditions become source terms. Transfer functions `H(s)` then describe every linear network uniformly. Poles of `H(s)` are the natural frequencies of Chapter 3. Resonance peaks of Chapter 5 are pole proximity effects on the imaginary axis. Stability is pole location: left half-plane means decay. Full Laplace machinery belongs to later courses. BEE scope: recognise `s`-domain language when it appears in advanced references.",
    "The Laplace transform turns differential equations into algebra. Replace `d/dt` by the complex variable `s`: a resistor keeps `Z = R`, an inductor becomes `Z = sL`, a capacitor `Z = 1/(sC)`, and an initial capacitor voltage or inductor current becomes a series source (`vC(0)/s` in series with the capacitor impedance; `L·iL(0)` likewise in the inductor branch). Nodal and mesh analysis (Chapters 1–2) then run unchanged in the `s`-domain, and `H(s) = Vout(s)/Vin(s)` is the resulting ratio. Poles of `H(s)` are the natural frequencies already met: RC pole at `s = −1/τ`, RLC poles at `s = −α ± jωd`. Chapter 5's `jω` curves are `H(s)` read on the imaginary axis `s = jω`, and left-half-plane poles mean decay. Full transform tables belong to later courses; the impedance substitutions above are all this book uses.")
# Charge-sharing example derives q conservation explicitly.
rep(CH03, "2. Charge conservation forces a common final voltage: total charge `1000 µC` spreads over 20 µF, giving 50 V on each.",
    "2. Charge conservation (`q(0+) = q(0−)`, Section 3.0) forces a common final voltage: the trapped plate charge `C1 × 100 = 1000 µC` spreads over `C1 + C2 = 20 µF`, giving `1000 µC/20 µF = 50 V` on each. Capacitor voltage jumps here — allowed, because the impulse current redistributes the charge in zero time; the dual inductor statement is flux-linkage conservation `λ(0+) = λ(0−)` round an inductor-only cut-set.")
rep(CH03, "- `v_C` and `i_L` are continuous. Stored energy cannot jump.",
    "- `v_C` and `i_L` are continuous except in degenerate loops/cut-sets, where charge `q` and flux linkage `λ` conserve instead (Section 3.0, Example 3.11).")

# ---------------- CH04 ----------------
# Cosine-reference lock enforced in Example 4.2.
rep(CH04, """**Problem:** `v(t) = 100 sin(314t) V` across 20 Ω. Find the current and the average power.

**Solution:**

1. Current peak: `100/20 = 5 A`, in phase with voltage.""",
"""**Problem:** `v(t) = 100cos(314t − 90°) V` across 20 Ω (locked cosine-reference form, Section 0.4.1; the same wave as `100sin(314t)`). Find the rms current phasor, the current waveform and the average power.

**Solution:**

1. Locked phasor: `V = (100/√2)∠−90° = 70.7107∠−90° V`. Current peak `100/20 = 5 A` in phase with voltage: `I = 3.5355∠−90° A`, i.e. `i(t) = 5cos(314t − 90°) A`.""")
# Switching-transient theory rewritten in cosine form.
rep(CH04, "An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution. The switching instant decides how large the transient is: the decaying term starts by cancelling the steady-state current at the switching instant, so its initial size is `|Im·sin(ωt_switch − φ)|` — zero when switching at `ωt_switch = φ` (steady-state current itself zero) and largest at `ωt_switch = φ ± 90°`. Switching at the voltage zero in Worked Example 4.19 is near that worst case only because φ = 72.3432° is close to 90°.",
    "An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution. In locked cosine-reference form (Section 0.4.1) the source voltage switched at its zero is `Vm·cos(ωt − 90°)`, the steady current is `i_ss(t) = Im·cos(ωt − 90° − φ)`, and the transient starts at `K = −i_ss(t_switch)`: zero when `t_switch` makes `i_ss` itself zero (`ωt_switch = 90° + φ`), largest when `|i_ss(t_switch)| = Im`. Switching at the voltage zero in Worked Example 4.19 is near worst case only because `φ = 72.3432°` puts `cos(−90° − 72.3432°)` near its extreme.")
rep(CH04, "3. Complete response: `i(t) = 9.8659·sin(314.1593t − 1.2626) + K·e^(−100t) A` (the 72.3432° lag written in radians, as a sine argument demands: 72.3432° = 1.2626 rad). Initial condition `i(0+) = 0`: `K = −9.8659·sin(−1.2626) = +9.4011 A`.",
    "3. Complete response (cosine-reference, locked form): `i(t) = 9.8659·cos(314.1593t − 162.3432°) + K·e^(−100t) A` (source `230√2·cos(314.1593t − 90°)` lagged by `φ = 72.3432°`). Initial condition `i(0+) = 0`: `K = −9.8659·cos(−162.3432°) = +9.4011 A`.")
rep(CH04, "4. So `i(t) = 9.8659·sin(314.1593t − 1.2626) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.",
    """4. So `i(t) = 9.8659·cos(314.1593t − 162.3432°) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.
5. Peak asymmetric current (the quantity protection must survive): the first steady-state crest occurs at `ωt = 162.3432°`, `t = 9.02 ms`, where the transient still contributes `9.4011·e^(−0.902) = 3.81 A` in the same direction, giving `9.8659 + 3.81 = 13.68 A`. The true crest shifts slightly earlier, to 13.76 A at `t = 8.61 ms` — 1.39 times the steady-state peak and 1.97 times the steady-state rms current. Breaker making-current ratings (peak, Section 12.4) are set against this asymmetric figure, never against the 9.8659 A steady peak.""")
rep(CH04, "**Engineering check:** At `t = 0`: `9.8659·sin(−1.2626) = −9.4011 A` cancels the transient term exactly. ✓",
    "**Engineering check:** At `t = 0`: `9.8659·cos(−162.3432°) = −9.4011 A` cancels the transient term exactly. ✓")
# Two new worked examples: multi-frequency superposition; AC dependent-source Thevenin.
rep(CH04, "## 4.9 Chapter summary",
"""**Worked Example 4.24 — two frequencies, solved one frequency at a time.**

**Problem:** A series RL loop (`R = 10 Ω`, `L = 50 mH`) is driven by `100cos(314.16t) + 30cos(942.48t)` V (50 Hz and 150 Hz components, cosine-reference). Find the current waveform.

**Solution:**

1. Phasors never mix frequencies (Section 5.5.1): solve each component with its own impedance.
2. 50 Hz: `Z50 = 10 + j15.71 Ω`, `I50 = 100∠0°/Z50 = 5.3703∠−57.52° A`.
3. 150 Hz: `Z150 = 10 + j47.12 Ω`, `I150 = 30∠0°/Z150 = 0.6228∠−78.02° A`.
4. Sum in the time domain only: `i(t) = 5.3703cos(314.16t − 57.52°) + 0.6228cos(942.48t − 78.02°) A`.

**Engineering check:** At 150 Hz the inductor reactance triples, so the 30 V component drives barely an eighth of the 50 Hz current (0.6228 A against 5.3703 A) — frequency-by-frequency solution makes that reading unavoidable. ✓

**Worked Example 4.25 — AC Thevenin with a dependent source.**

**Problem:** Node A receives `100∠0° V` through `(10 + j10) Ω`. From A to ground hang a 20 Ω load and a dependent current source drawing `0.1·VA` (VA in volts) from A to ground. Find `Vth`, `Zth` at the load terminals and the load current.

**Solution:**

1. Open-circuit (load removed): KCL at A, `VAoc/(10+j10) + 0.1·VAoc = 100/(10+j10)`, so `Vth = VAoc = 40 − j20 = 44.72∠−26.57° V`.
2. `Zth` by test source (independent source killed, dependent alive): `Yth = 1/(10+j10) + 0.1 = 0.15 − j0.05 S`, `Zth = 1/Yth = 6 + j2 Ω`.
3. Load current: `I = Vth/(Zth + 20) = (40 − j20)/(26 + j2) = 1.4706 − j0.8824 = 1.7150∠−30.96° A`.

**Engineering check:** Direct nodal with the load connected: `VA = (5 − j5)/(0.20 − j0.05) = 29.41 − j17.65 V`, and `VA/20 = 1.4706 − j0.8824 A` — identical. The dependent source lowered `Zth` from `10 + j10 Ω` (source branch alone) to `6 + j2 Ω`: test-source measurement prices it exactly. ✓

## 4.9 Chapter summary""")

# ---------------- CH05 ----------------
# Q (var) vs Q0 (quality factor) disambiguation at first definitions.
rep(CH05, "Q = V_rms I_rms sin φ        reactive power, var (positive inductive; not quality factor)",
    "Q = V_rms I_rms sin φ        reactive power, var (positive inductive; not quality factor — the dimensionless quality factor is written Q0 from Section 5.3 onward)")
rep(CH05, "Q = ω0 L / R = 1/(ω0 C R) = (1/R) √(L/C)",
    "Q0 = ω0 L / R = 1/(ω0 C R) = (1/R) √(L/C)   (Q0 = quality factor, dimensionless)")
rep(CH05, "3. `Q = ω0 L/R = 1000 × 0.1/20 = 5`.", "3. `Q0 = ω0 L/R = 1000 × 0.1/20 = 5`.")
rep(CH05, "4. Bandwidth: `f0/Q = 31.831 Hz`.", "4. Bandwidth: `f0/Q0 = 31.831 Hz`.")
rep(CH05, "Branch currents circulate at `Q` times line current.",
    "Branch currents circulate at `Q0` times line current.")
rep(CH05, "Motor-starting practice avoids lingering near parallel resonance with supply inductance.",
    "Motor-starting practice avoids lingering near parallel resonance with supply inductance. A tank whose loss sits in series with the coil (the practical coil) shifts its unity-power-factor anti-resonance slightly below `f0` to `fp`; Worked Example 5.11 derives that shift and the exact `Rd` there.")
rep(CH05, "**Problem:** Tank: `L = 0.1 H`, `C = 10 µF`, loss modelled as `R_p = 1000 Ω` across it. Find f0, Q and the dynamic resistance of the tank.",
    "**Problem:** Tank: `L = 0.1 H`, `C = 10 µF`, loss modelled as `R_p = 1000 Ω` across it. Find f0, Q0 and the dynamic resistance of the tank.")
# Bode asymptote error (the headline Chapter 5 blunder).
rep(CH05, "For the second-order series RLC band-pass across R (Section 5.3 values): asymptotes rise at +20 dB/decade to the 0 dB peak at `ω0` and fall at −20 dB/decade beyond, phase swinging +90° → 0° → −90° through resonance. Sketch the asymptotes first; the exact curves round the corners.",
    "For the second-order series RLC band-pass across R (Section 5.3 values), `H(jω) = (R/L)jω/(ω0² − ω² + jωR/L)`: for `ω ≪ ω0`, `|H| ≈ ω/(Q0·ω0)` and for `ω ≫ ω0`, `|H| ≈ ω0/(Q0·ω)`. The asymptotes therefore rise at +20 dB/decade and fall at −20 dB/decade but meet at `ω0` at `1/Q0`, i.e. at `−20log10(Q0)` dB — not at the 0 dB exact peak. For the Section 5.3 tank (`Q0 = 6.2832`) they cross at −15.96 dB while the exact curve peaks at 0 dB; for `Q0 = 10` the asymptotes miss the peak by a full 20 dB. Phase swings +90° → 0° → −90° through resonance. Sketch the asymptotes first; the exact curves round the corners — upward, toward the peak, whenever `Q0 > 1`.")
rep(CH05, "4. Quality factor: `Q = ω0L/R = 62.8319/10 = 6.2832`.",
    "4. Quality factor: `Q0 = ω0L/R = 62.8319/10 = 6.2832`.")
rep(CH05, "Q measures both ringing persistence and steady-state sharpness.",
    "Q0 measures both ringing persistence and steady-state sharpness.")
rep(CH05, "Master `ω0 = 1/√(LC)` and `Q = ω0L/R`; the rest is commentary.",
    "Master `ω0 = 1/√(LC)` and `Q0 = ω0L/R`; the rest is commentary.")
# Example 5.11 rewritten around exact anti-resonance.
rep(CH05, "**Problem:** A coil `L = 0.1 H` with series loss `R = 10 Ω` parallels a lossless capacitor `C = 25.3303 µF` (the Worked Example 5.9 branch values regrouped), across a 10 V source. Resonance remains near `f0 = 100 Hz`. Find Rd, Q and the bandwidth of the tank.",
    "**Problem:** A coil `L = 0.1 H` with series loss `R = 10 Ω` parallels a lossless capacitor `C = 25.3303 µF` (the Worked Example 5.9 branch values regrouped), across a 10 V source. Find the unity-power-factor anti-resonance `fp`, the exact dynamic resistance `Rd` there, `Q0` and the bandwidth.")
rep(CH05, "1. A coil whose loss sits in series (R with L) converts, near `ω0`, to a parallel resistance: series-to-parallel conversion at fixed frequency gives `Rp = R(1 + QL²)` with `QL = ω0L/R`, which for `QL ≫ 1` relaxes to `Rp ≈ QL²·R = (ω0L)²/R = L/(RC)`. The tank's anti-resonance peak is that value, the dynamic resistance `Rd` (here `QL = 6.2832`, so the relaxation is fair but not exact: `R(1+QL²) = 404.7848 Ω` at `ω0` versus `Rd = 394.7841 Ω`). At anti-resonance the tank therefore presents a purely resistive impedance:",
    "1. Put the coil loss in the inductive branch and ask where tank voltage and line current are in phase (unity power factor). The tank admittance is `Y = 1/(R + jωL) + jωC`. Its imaginary part vanishes when `ω² = 1/(LC) − (R/L)²`, i.e. at the true anti-resonance `ωp = √(1/(LC) − (R/L)²)` (`fp = 98.73 Hz` here, just below the lossless `f0 = 100 Hz`). At `ωp` the real part is `Re(Y) = R/(R² + ωp²L²) = R/(L/C) = RC/L` exactly — the `R²` terms cancel against `ωp²L² = L/C − R²`. The tank impedance at anti-resonance is therefore the purely resistive dynamic resistance:")
rep(CH05, "Rd = L/(R·C) = 0.1/(10 × 25.3303×10⁻⁶) = 394.7841 Ω",
    "Rd = L/(R·C) = 0.1/(10 × 25.3303×10⁻⁶) = 394.7841 Ω   (exact at ωp, no approximation)")
rep(CH05, "2. Supply current at resonance is minimal: line current is just `V/Rd`. Quality factor `Q = ω0L/R = 62.8319/10 = 6.2832`, so the bandwidth (ideal-frequency convention) is `Δf = f0/Q = 100/6.2832 = 15.9155 Hz`.",
    "2. Supply current at anti-resonance is minimal and in phase: line current is just `V/Rd`. Quality factor `Q0 = ω0L/R = 62.8319/10 = 6.2832`, so the half-power bandwidth reads `Δf ≈ fp/Q0 ≈ 98.73/6.2832 = 15.71 Hz` (the `f0/Q0 = 15.9155 Hz` of Worked Example 5.9 is the series-tank reading of the same elements; the two differ by the `fp` shift, about 1.3 percent here).")
rep(CH05, "the circulating current is approximately `Q × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop, while the source supplies only the 25.33 mA loss component through Rd.",
    "the circulating current is `Q0 × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop at `fp`, while the source supplies only the 25.33 mA loss component through Rd.")
rep(CH05, "4. With coil resistance in the inductive branch, true anti-resonance shifts slightly to `fp = (1/2π)√(1/(LC) − (R/L)²) = 98.73 Hz`, just below the ideal 100 Hz; the Rd formula above uses the ideal-frequency approximation.",
    "4. Evaluating the same tank at exactly `f0 = 100 Hz` instead: `Z(jω0) = 394.784 − j62.832 Ω` — the real part is again `L/(RC)`, but the tank is net capacitive (line current leads voltage by 9.04°) because `ω0 > ωp`. `Rd` quoted without its frequency means the `ωp` value; at `f0` only `Re(Z)` equals `Rd`, not `Z` itself.")
# Examples 5.12 / 5.10 / 5.15: ideal-frequency apologies replaced by exact fp statements.
rep(CH05, "**Problem:** Tank of Worked Example 5.11: dynamic resistance `Rd = 394.7841 Ω` at 100 Hz anti-resonance. Find the line current at 230 V excitation.",
    "**Problem:** Tank of Worked Example 5.11: dynamic resistance `Rd = 394.7841 Ω` at anti-resonance `fp = 98.73 Hz`. Find the line current at 230 V excitation, and contrast excitation at exactly 100 Hz.")
rep(CH05, "1. Excited at 230 V: line current is minimal, `I = 230/394.7841 = 0.5826 A` (ideal-frequency value; at exactly 100 Hz the tank impedance is `394.784 − j62.832 Ω`, `|Z| = 399.75 Ω`, giving `0.5754 A`; the ideal-frequency approximation caveat is Worked Example 5.11 step 4).",
    "1. Excited at 230 V at `fp`: line current is minimal and in phase, `I = 230/394.7841 = 0.5826 A` exactly (`Z(jωp) = Rd`, Worked Example 5.11). At exactly 100 Hz the tank impedance is `394.784 − j62.832 Ω`, `|Z| = 399.75 Ω`, giving `0.5754 A` leading the voltage by 9.04° — close, but neither minimal nor in phase.")
rep(CH05, "(ideal-frequency line current; exactly at 100 Hz step 1 gives `100/399.75 = 0.2502 A`)",
    "(exact at `fp`; at 100 Hz, step 1's contrast gives `100/399.75 = 0.2502 A`)")
rep(CH05, "3. Circulating-to-line ratio ≈ Q = 6.2832 (ideal-frequency values), the parallel dual of series voltage magnification (Section 5.3).",
    "3. Circulating-to-line ratio = Q0 = 6.2832 at `fp`, the parallel dual of series voltage magnification (Section 5.3).")
rep(CH05, "2. Line current at anti-resonance: `230/394.7841 = 0.5826 A` (Worked Example 5.12; ideal-frequency value — the exact 100 Hz figure is in step 1 there).",
    "2. Line current at anti-resonance: `230/394.7841 = 0.5826 A` exactly at `fp` (Worked Example 5.12; the 100 Hz contrast figure is in step 1 there).")
rep(CH05, "3. Ratio 6.2832 = Q under the ideal-frequency convention, as duality demands (exact single-frequency ratios differ slightly — Worked Example 5.12 step 1; Example 5.11 step 4).",
    "3. Branch-to-line ratio at `fp` is exactly Q0 = 6.2832, as duality demands; at exactly 100 Hz the ratio differs slightly (Worked Example 5.12 step 1).")
rep(CH05, "2. The source supplies only `230 × 0.5826 = 133.998 W`-class real power at anti-resonance (resistive component; ideal-frequency value — the exact 100 Hz line current is `0.5754 A`, Worked Example 5.12 step 1), while internal circulation exceeds 800 var.",
    "2. The source supplies only `230 × 0.5826 = 134.0 W` real power at anti-resonance (exact at `fp`; at 100 Hz the line current is `0.5754 A`, Worked Example 5.12 step 1), while internal circulation exceeds 800 var.")
rep(CH05, "**Engineering check:** Quality factor by definition: `Q = f0/Δf = 100/15.9155 = 6.2832`. ✓ Matches `ω0L/R` from Section 5.3. Two routes, one number — the expected cross-check. ✓",
    "**Engineering check:** Quality factor by definition: `Q0 = f0/Δf = 100/15.9155 = 6.2832`. ✓ Matches `ω0L/R` from Section 5.3. Two routes, one number — the expected cross-check. ✓")
rep(CH05, "2. Resulting `Q = ω0L/R = 62.8319/19.2542 = 3.2633`, fractional bandwidth `1/Q = 30.6%`.",
    "2. Resulting `Q0 = ω0L/R = 62.8319/19.2542 = 3.2633`, fractional bandwidth `1/Q0 = 30.6%`.")
rep(CH05, "Three bench routes: bandwidth ratio `Q = f0/Δf` (Worked Example 5.9);",
    "Three bench routes: bandwidth ratio `Q0 = f0/Δf` (Worked Example 5.9);")
# Reflected impedance moved to its derivation home (preview stub only).
rep(CH05, "Two coils sharing flux exchange energy at resonance frequencies that split apart. Reflected impedance appears in the primary: `Z_reflected = (ωM)²/Z_secondary`. Tuned transformers in radio exploited that reflection for selectivity. Power transformers (Chapter 8) operate far from tuning: flat response is the goal. Mutual inductance `M = k√(L1L2)` (Chapter 7) quantifies coupling tightness. Loose coupling (k small) suits signal transfer. Tight coupling (k → 1) suits power. Resonant wireless power transfer revives these equations in modern products. BEE scope stops at recognising reflected reactance/resistance signs.",
    "Two coils sharing flux exchange energy at resonance frequencies that split apart, and a loaded secondary reflects an impedance into the primary. The derivation belongs with coupled coils (Chapter 7, Section 7.6.1) and the transformer T-equivalent built from it (Chapter 8, Section 8.4); only the result is needed here: `Z_reflected = (ωM)²/Z_secondary`, resistive when the secondary is resistive — which is why a tuned secondary can damp, or at critical coupling optimally load, the primary tank. Tuned transformers in radio exploited that reflection for selectivity. Power transformers (Chapter 8) operate far from tuning, where flat response is the goal. Mutual inductance `M = k√(L1L2)` (Chapter 7) quantifies coupling tightness.")
rep(CH05, "- Series resonance: `f0 = 1/(2π√(LC))`, `Q = (1/R)√(L/C)`, `BW = f0/Q`.",
    "- Series resonance: `f0 = 1/(2π√(LC))`, `Q0 = (1/R)√(L/C)`, `BW = f0/Q0`.")
rep(CH05, "- **P5.8** Find `Q` for series `R = 10 Ω`, `L = 50 mH`, `C = 20 µF` at resonance. `[B]`",
    "- **P5.8** Find `Q0` for series `R = 10 Ω`, `L = 50 mH`, `C = 20 µF` at resonance. `[B]`")
rep(CH05, "- **P5.11** Practical tank: `L = 0.05 H` with series loss `R = 5 Ω` in parallel with `C = 20 µF`. Find f0, Rd and Qp. `[B]`",
    "- **P5.11** Practical tank: `L = 0.05 H` with series loss `R = 5 Ω` in parallel with `C = 20 µF`. Find `fp` (unity-pf anti-resonance), `Rd` and `Qp`. `[B]`")
rep(CH05, "- **P5.13** A resonator has f0 = 200 Hz and bandwidth 25 Hz (half-power). Find Q. `[B]`",
    "- **P5.13** A resonator has f0 = 200 Hz and bandwidth 25 Hz (half-power). Find Q0. `[B]`")
rep(CH05, "- **P5.15** A series resonant circuit has `Q = 5`. With 20 V rms at resonance, find inductor voltage magnitude. `[C]`",
    "- **P5.15** A series resonant circuit has `Q0 = 5`. With 20 V rms at resonance, find inductor voltage magnitude. `[C]`")

# ---------------- CH06 ----------------
# Open-delta per-unit power stated with its power-factor dependence.
rep(CH06, "2. Each closed-delta unit is rated 100/3 = 33.3333 kVA. In open-delta service each surviving winding still carries the full line voltage times the full line current — its whole 33.3333 kVA rating — but the two units' complex powers stand ±30° about the bank phasor, so each unit's real delivery is `33.3333 × cos30° = 28.8675 kW` (per-unit pf 0.866) while the pair vector-sum to the 57.735 kVA of step 1. No unit is stranded under-loaded; the bank nonetheless loses 42.3 percent of closed-delta output — the geometric price of the missing limb.",
    "2. Each closed-delta unit is rated 100/3 = 33.3333 kVA. In open-delta service each surviving winding still carries the full line voltage times the full line current — its whole 33.3333 kVA rating — but the two units' complex powers stand ±30° about the bank phasor. Each unit's real delivery therefore depends on load power-factor angle `φ`: the units deliver `33.3333·cos(30° + φ)` and `33.3333·cos(30° − φ)` kW (the same ±30° geometry as the two wattmeters, Section 6.7.8). At unity pf (`φ = 0`) both read `33.3333 × cos30° = 28.8675 kW` and the pair vector-sums to the 57.735 kVA of step 1. At 0.8 lagging (`φ = 36.87°`) the split is uneven — `33.3333·cos66.87° = 13.09 kW` and `33.3333·cos(−6.87°) = 33.09 kW`, totalling 46.19 kW = 57.735 kVA × 0.8 — so the lightly-loaded unit's thermal margin cannot be spent by the other. The bank nonetheless loses 42.3 percent of closed-delta output — the geometric price of the missing limb.")
# Branch-vs-line drill given fresh numbers plus the open-branch case.
rep(CH06, "**Problem:** Delta load, `|Z| = 20 Ω` per branch (16 + j12), 400 V lines (Example 6.7). Find the branch current and the branch power.",
    "**Problem:** Delta load, `Z = 15 + j20 Ω` per branch (`|Z| = 25 Ω`, pf 0.8 lagging), 400 V lines. Find the branch current, branch power, total power and line current. Then one branch is disconnected (fused open): find the new total power and the three line currents.")
rep(CH06, """1. Branch current: `400/20 = 20 A`. Branch power: `I²R = 400 × 16 = 6400 W` per branch.

2. Total: `19200 W`. Line current: `34.641 A` (√3 × 20) — cables heat by line current, windings by branch current.

3. Fuse selection per line uses 34.641 A class; motor thermal models reconstruct branch stress internally.

4. Star reconnection of identical impedances drops total power to one-third: star at 400 V yields `6400 W` (Worked Example 6.6), while star at 415 V yields `6889 W` as in Worked Example 6.16. Connection is a power decision, not wiring taste.""",
"""1. Branch current: `400/25 = 16 A`. Branch power: `I²R = 256 × 15 = 3840 W` per branch.

2. Total: `11520 W`. Line current: `√3 × 16 = 27.713 A` — cables and fuses heat by line current, windings by branch current.

3. Fuse selection per line uses the 27.713 A class; motor thermal models reconstruct branch stress internally.

4. One branch open (the delta degenerates to a single-phase pair across two lines): the two surviving branches each still carry 16 A at 3840 W, so total falls to `7680 W` (two-thirds). Line currents become unequal: the line common to both surviving branches carries `√3 × 16 = 27.713 A`, the other two lines carry 16 A each. Protection set on balanced assumptions under-reads the loaded line by √3.

5. Star reconnection of the same impedances at 400 V drops total power to one-third of delta (`3840 W`, Worked Example 6.6 method): connection is a power decision, not wiring taste.""")
# Per-unit worked conversion (was a stub).
rep(CH06, "Three-phase per-unit uses line quantities consistently; the √3 factors cancel by construction.",
"""Three-phase per-unit uses line quantities consistently; the √3 factors cancel by construction.

**Worked Example 6.10 — one impedance, two bases.** A 50 kVA transformer has 8 percent impedance on its own base. On a 100 kVA base (same voltage base, carried through the turns ratio) its per-unit impedance is `0.08 × (100/50) = 0.16 pu`. Nothing physical changed; only the ruler did. Fault current on the 400 V side (base current `100000/(√3 × 400) = 144.34 A` on 100 kVA) is then `144.34/0.16 = 902 A` — the same prospective current the 50 kVA unit gives as `72.17/0.08 = 902 A` on its own base. Per-unit values always travel with their VA base; quoting `0.16 pu` without it is the standard examination trap.""")
# Fortescue stub given a numeric worked example.
rep(CH06, "Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.",
"""Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.

**Worked Example 6.11 — sequence components of a sagged phase.** `Van = 230∠0°`, `Vbn = 230∠−120°`, `Vcn = 200∠120°` V. With `a = e^{j120°}`: `V0 = (Van+Vbn+Vcn)/3 = 10.00∠−60° V`; `V1 = (Van+aVbn+a²Vcn)/3 = 220∠0° V`; `V2 = (Van+a²Vbn+aVcn)/3 = 10.00∠60° V`. A 30 V sag on one phase costs 10 V of positive-sequence voltage and creates 10 V each of zero- and negative-sequence voltage — negative sequence is why one-phasing overheats rotors: it drives a backward-rotating field against the rotor while the relay sees only 10 V of it.""")
rep(CH06, "Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.", "Zero-sequence currents need a neutral/earth return; their presence or absence diagnoses earthing arrangements on sight.")

# ---------------- CH07 ----------------
# Constant-lambda energy balance corrected (source exchanges zero energy at fixed lambda).
rep(CH07, "Both functions give the same total torque, but the held-constant variable flips the sign: `T = +∂W'm/∂θ` at constant current, versus `T = −∂W/∂θ` at constant flux linkage (at fixed `λ` the source absorbs the extra stored energy as the rotor moves, reversing the sign of the mechanical output).",
    "Both functions give the same total torque, but the held-constant variable flips the sign. The energy balance makes the sign inevitable: electrical input in a displacement `dθ` is `i·dλ`, stored-field change is `dW_fld`, and mechanical output is `T·dθ`, with `i·dλ = dW_fld + T·dθ`. At constant current the source supplies both the field increase and the mechanical work, so `T = +∂W'm/∂θ|i`. At constant flux linkage the induced emf is `e = dλ/dt = 0`, so the source exchanges zero energy (`e·i = 0`): the mechanical work comes solely from draining the field, `T·dθ = −dW_fld`, giving `T = −∂W/∂θ|λ`. The source absorbs nothing at fixed `λ`; the field pays.")
# Dot-marked schematic for the coupled-coils example.
rep(CH07, "**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with mesh currents i1 (primary, clockwise) and i2 (secondary, counterclockwise as drawn in the mesh equations), find both mesh currents and the load voltage magnitude.",
    """**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with mesh currents i1 (primary, clockwise) and i2 (secondary, counterclockwise as drawn in the mesh equations), find both mesh currents and the load voltage magnitude.

Schematic (dots at the top terminals of both coils; `i2` mesh circulates counter-clockwise so its current enters the dotted terminal of L2 on its way through the load):

```
source(+) ── 5Ω ── •L1• ──┬── •L2• ── 10Ω ──┐
                          (M)               │
source(−) ────────────────┴─────────────────┘
```""")
# k <= 1 proved from stored-energy non-negativity.
rep(CH07, """Stored energy: `W = ½L1i1² + ½L2i2² ± Mi1i2`.
Sign follows flux aiding or opposing.""",
"""Stored energy: `W = ½L1i1² + ½L2i2² ± Mi1i2`.
Sign follows flux aiding or opposing.
`W` must be non-negative for every current pair (a passive field cannot store negative energy). With the opposing sign, minimising over `i2` at fixed `i1` gives `i2 = ∓M·i1/L2` and a minimum `Wmin = ½L1i1²(1 − M²/(L1L2))`. Non-negativity (`Wmin ≥ 0`) forces `M² ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`. Equality (`k = 1`) is perfect coupling with zero leakage energy; every real core sits below it.""")

# ---------------- CH08 ----------------
# Exact regulation formula added to the derivation tail.
rep(CH08, "The ± sign carries the physics. State that the approximation neglects the quadrature drop's second-order effect on magnitude, exact by phasor geometry when needed.",
    "The ± sign carries the physics. The approximation neglects the quadrature drop's second-order effect on magnitude. Exact form, whenever percent impedance is large: with full-load secondary phasor `V2` as reference and load current `I2 = I_rated(cosφ ∓ j·sinφ)` (upper sign lagging), the no-load voltage is `V20 = V2 + I2(R2 + jX2)` and `%Reg_exact = (|V20|/|V2| − 1) × 100`. Worked Example 8.8 carries the exact-versus-approximate comparison at 10 percent impedance, where the approximation error reaches half a percentage point on leading loads.")
rep(CH08, "6. Low-impedance transformers regulate better but pass harsher fault currents.",
    """6. Low-impedance transformers regulate better but pass harsher fault currents.

7. Exact phasor check (this unit: R% = 5, X% = 8.6603, i.e. 10 percent impedance). Lagging: `Δ = (0.05 + j0.086603)(0.8 − j0.6) = 0.091962 + j0.039282 pu`, `|V20| = 1.092668 pu`, exact regulation 9.2668 percent against 9.1962 percent approximate. Leading: `Δ = (0.05 + j0.086603)(0.8 + j0.6) = −0.011962 + j0.099282 pu`, `|V20| = 0.993014 pu`, exact regulation −0.6986 percent against −1.1962 percent approximate — the linear formula overstates the voltage rise by half a percentage point at 10 percent impedance. At the 5 percent impedance of Examples 8.3–8.5 the error stays under about 0.12 percentage points and the approximation is safe.""")
# All-day efficiency rewritten on a true piecewise schedule (Jensen).
rep(CH08, """Distribution transformers stay energised 24 hours.
Core loss runs all day. Copper loss follows load.
Example unit (Examples 8.3-8.6): core 80 W always; copper 120 W at full load.
Suppose average load is 40 percent (x² = 0.16): average copper loss `120 × 0.16 = 19.2000 W`.
Average output at pf 0.8: `0.4 × 4000 = 1600 W`.
All-day efficiency: `1600/(1600 + 80 + 19.2) = 94.1620%`.
Designers therefore bias peak efficiency toward light load for distribution duty.
Power transformers peak near full load instead. Duty decides design.""",
"""Distribution transformers stay energised 24 hours.
Core loss runs all day. Copper loss follows load — as `x(t)²`, not as the square of the average load.
Example unit (Examples 8.3–8.6): core 80 W always; copper 120 W at full load (`x = 1`); full-load output 4000 W at pf 0.8.
Take a stated 24-hour schedule: 8 h at `x = 0.8`, 8 h at `x = 0.4`, 8 h at no load. Mean load fraction: `x̄ = (0.8 + 0.4 + 0)/3 = 0.40`. Mean squared load fraction: `⟨x²⟩ = (0.64 + 0.16 + 0)/3 = 0.2667`. The two differ — by Jensen's inequality `⟨x²⟩ ≥ ⟨x⟩²` always, with equality only for a perfectly flat load.
Energy audit over 24 h: output `0.40 × 4000 W × 24 h = 38.4 kWh`; core `80 × 24 = 1.92 kWh`; copper `120 × ⟨x²⟩ × 24 = 0.768 kWh` (equivalently `120 × (0.64×8 + 0.16×8) Wh`).
All-day efficiency: `38.4/(38.4 + 1.92 + 0.768) = 93.46%`.
(Short-cutting copper loss as `120 × x̄² = 19.2 W` would understate it here by a third — and by a factor of two on a 12 h-at-80-percent/12 h-off schedule: `⟨x²⟩ = 0.32` against `x̄² = 0.16`, average copper 38.4 W against 19.2 W at the same mean load.)
Designers therefore bias peak efficiency toward light load for distribution duty. Power transformers peak near full load instead. Duty decides design — integrated as `∫x(t)²dt`, never as `(∫x dt)²`.""")
# Gibbs attribution corrected.
rep(CH08, """Willard Gibbs mathematically founded transformer theory in 1884.
William Stanley built practical units and demonstrated AC distribution.
Together they made Chapter 8 testable technology within a decade.
OC and SC tests in Appendix B are their programme reduced to bench practice.""",
"""John Dixon Gibbs — not his Yale namesake Josiah Willard Gibbs, the thermodynamics physicist — with Lucien Gaulard built the first practical transformer distribution system, shown at Turin in 1884.
William Stanley, working for Westinghouse, turned that demonstration into efficient manufacturable units and the first commercial AC distribution networks.
Together they made Chapter 8 testable technology within a decade.
OC and SC tests in Appendix B are that programme reduced to bench practice.""")
# Example 8.18 de-duplicated: source impedance added on a common base.
rep(CH08, "**Problem:** 100 kVA unit of Example 8.10: LV full-load current 144.3376 A at 400 V. Find the prospective LV fault current at 8 percent impedance.",
    "**Problem:** 100 kVA unit of Example 8.10: LV full-load current 144.3376 A at 400 V, transformer impedance 8 percent. The feeding source (grid infeed through cable) adds a further 2 percent impedance on the same 100 kVA base. Find the prospective LV fault current with source impedance included, and the bracing-force relief it buys.")
rep(CH08, "1. At 8 percent impedance: prospective LV fault current `≈ 144.3376/0.08 = 1804.22 A` (source impedance neglected; real values sit lower).",
    "1. Impedances on a common base add: total `8% + 2% = 10%`. Prospective LV fault current `≈ 144.3376/0.10 = 1443.38 A` (against 1804.22 A for the transformer alone, Example 8.10 step 6 — always state whether source impedance is inside the figure).")
rep(CH08, "2. Busbar bracing forces scale with current squared (Section 7.7.13 force law): a 10 percent current excess adds 21 percent force. Margins are squared quantities.",
    "2. Busbar bracing forces scale with current squared (Section 7.7.13 force law): including the source impedance cuts fault current by 20 percent and bracing force by `1 − (1443.38/1804.22)² = 36.0%`. Margins are squared quantities — quote the impedance basis with every fault figure.")
rep(CH08, "**Engineering check:** Protection pickup settings coordinate between load current (144.3376 A class) and fault floor (1804.22 A class): a wide, forgiving window — the practical gift of percent impedance. ✓",
    "**Engineering check:** Protection pickup settings coordinate between load current (144.3376 A class) and fault floor (1443.38 A class on a 10 percent total basis): still a tenfold window — the practical gift of percent impedance. ✓")

# ---------------- CH09 ----------------
# Commutator geometry over one pole pitch; brushes on the electrical neutral axis.
rep(CH09, "A commutator rectifies alternating conductor emfs into DC at the brushes.",
    "A commutator rectifies alternating conductor emfs into DC at the brushes. The mechanism is geometric: as a coil rotates under a north pole its emf drives current one way round the armature, and half a pole pitch later, under the south pole, the emf reverses — yet the coil's two terminals swap brush contact at exactly that neutral crossing (segments on opposite brushes short the coil as it passes between poles). The connections therefore flip in step with the emf, and the brush pair always sees the same polarity: AC in the rotating coil, DC at the stationary brushes. Brushes sit on the magnetic neutral axis (the interpolar line where coil emf reverses); under load, armature reaction shifts that axis, which is why large machines use interpoles and historically brush shift (Section 9.7.4) — the brushes must track the electrical neutral, not the geometric one.")
# Slotted-rotor torque acts mainly on teeth (Maxwell stress / co-energy).
rep(CH09, "slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting on teeth as well as on the conductors in them.",
    "slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting mainly on the iron teeth: in a slotted rotor the conductors sit in slots largely shielded from the gap field, while tooth faces move through it under Maxwell stress, so co-energy, not `F = Bil` on buried copper, is the honest torque accounting (the two agree in total, which is why the conductor calculation survives as a bookkeeping shortcut).")
# Example 9.5 phantom-12-ohm editing scar removed.
rep(CH09, "**Engineering check:** Armature copper loss running: `5² × 1.2 = 30 W` — a 6 V drop on 250 V, i.e. 2.4 percent of terminal volts in the winding, the realistic scale a `12 Ω` armature (60 V drop at 5 A) would have destroyed. ✓",
    "**Engineering check:** Armature copper loss running: `5² × 1.2 = 30 W` — a 6 V drop on 250 V (2.4 percent of terminal volts), a plausible winding drop that leaves back-emf margin intact. At standstill the full 250 V would appear across that same 1.2 Ω (step 2), which is why the starter of Section 9.3 exists. ✓")

# ---------------- CH10 ----------------
# Kinematic proof: rotor MMF travels at synchronous speed in the stator frame.
rep(CH10, "A loaded induction motor must slip to work.",
    """A loaded induction motor must slip to work.

**Derivation (why the rotor MMF rotates at synchronous speed).** Rotor currents flow at slip frequency `sf`, so the rotor's own MMF wave travels relative to the rotor iron at slip speed `s·ωs`. Add the rotor's mechanical speed: `ωr + s·ωs = (1 − s)ωs + s·ωs = ωs`. In the stator frame the rotor MMF therefore rotates at exactly synchronous speed — locked to the stator traveling wave (Section 10.1), which is why it can exchange power through the air gap continuously instead of averaging to zero. Referring the rotor branch to stator frequency (`R2′/s`, Section 10.3) is this speed addition written as a circuit.""")
# Example 10.6 transformed from slip-split drill to full efficiency chain.
rep(CH10, "**Problem:** Air-gap power `Pg = 7.5 kW` at slip 0.03 (the Worked Example 10.5 operating point on a 6-pole, 1000 rpm machine). Find the rotor copper loss, the developed power and the torque.",
    "**Problem:** The Worked Example 10.5 operating point (6-pole, 1000 rpm class): air-gap power `Pg = 7.5 kW` at slip 0.03. Stator copper plus iron loss upstream of the gap is 1000 W; friction and windage downstream of the developed power claim 275 W. Build the full efficiency chain: rotor copper loss, developed power, shaft power, overall efficiency and torque.")
rep(CH10, """1. Rotor copper loss: `s·Pg = 0.03 × 7500 = 225 W`.

2. Mechanical developed power: `Pm = (1 − s)·Pg = 0.97 × 7500 = 7275 W`.""",
"""1. Rotor copper loss: `s·Pg = 0.03 × 7500 = 225 W`.

2. Mechanical developed power: `Pm = (1 − s)·Pg = 0.97 × 7500 = 7275 W`.""")
rep(CH10, "3. Shaft torque is a little less after friction/windage.\n\n4. Efficiency chain: stator copper + iron → Pg → rotor copper → Pm → shaft.\n\n5. Every induction-motor efficiency question is this chain with numbers attached.",
    """3. Shaft power: `7275 − 275 (friction/windage) = 7000 W`. Electrical input: `7500 (Pg) + 1000 (stator Cu + iron) = 8500 W`.

4. Overall efficiency: `η = 7000/8500 = 82.35%`. The chain reads: input 8500 W → stator losses 1000 W → gap power 7500 W → rotor copper 225 W → developed 7275 W → friction 275 W → shaft 7000 W, with torque `T = Pg/ωs` set at the gap, before friction takes its share.

5. Every induction-motor efficiency question is this chain with numbers attached — price each deduction from the data given, never net them in advance.""")
rep(CH10, "6. Slip doubling at fixed Pg doubles rotor heating at once.",
    "6. Slip doubling at fixed Pg doubles rotor heating at once (225 W → 450 W here) while shaft power falls by the same 225 W plus fan weakening.")
# V/f: low-frequency IR boost + above-base flux weakening.
rep(CH10, "4. Cooling: shaft fan delivery falls with speed; sustained low-speed full-torque duty needs forced ventilation review.",
    """4. Cooling: shaft fan delivery falls with speed; sustained low-speed full-torque duty needs forced ventilation review.

5. Low-frequency stator-resistance boost: `V/f` holds flux only if stator drop is negligible. The `IR1` drop does not scale with frequency, so at 40 Hz (0.8 pu voltage) a drop worth 5 percent of rated voltage at 50 Hz is 6.25 percent of the applied voltage — flux sags several percent and torque capability with it. Drives therefore add a low-frequency voltage boost (`Vboost ≈ I·R1`, tapered to zero at base frequency) at light load; the boost is current-dependent in good drives, a fixed offset in cheap ones (over-fluxing at no load is the tell-tale).
6. Above base speed the voltage ceiling (drive supply) caps `V`: flux falls as `1/f` (flux weakening — 60 Hz on a 50 Hz motor gives 0.83 pu flux) and breakdown torque falls roughly as `(V/f)²`, so constant-power operation replaces constant-torque operation. Step 3's `V/f` scaling is a below-base-speed law only.""")

# ---------------- CH11 ----------------
# One reactive-power convention, locked (absorbs negative Q / supplies lagging var to bus).
rep(CH11, """Overexcitation supplies leading (capacitive) vars (overcompensated operation).
Underexcitation absorbs lagging vars like an inductive load.""",
"""Overexcitation: the motor draws leading current — in passive (absorbed) sign convention it absorbs negative reactive power (`Q < 0`), equivalently it supplies lagging reactive power to the bus (overcompensated operation, synchronous-condenser duty).
Underexcitation: the motor draws lagging current and absorbs positive (inductive) reactive power like an inductive load.""")
# Winding factor priced numerically instead of left at 1.
rep(CH11, "Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used.",
    """Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used. Realistic factors: a coil short-pitched to 5/6 of pole pitch has `kp = sin(75°) = 0.9659`; a winding with 2 slots per pole per phase (`m = 3`, `q = 2`) has `kd = sin(π/6)/[2·sin(π/12)] = 0.9659`; together `kw = 0.9330` — the ceiling Chapter 8's `kw = 1` form overstates by about 7 percent. Fundamental emf scales with `kw`; space harmonics scale differently, which is why short-pitching is used deliberately despite the volt loss.""")
# Saturated vs air-gap-line Xs distinguished numerically.
rep(CH11, "This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes.",
    """This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes. Two values must never be conflated. The unsaturated (air-gap-line) reactance `Xs,unsat` comes from the initial OCC slope extended to the test field current — it prices the air-gap mmf per ampere and governs transients. The saturated value `Xs,sat` reads the OCC itself at rated voltage for the same field current — it governs rated-voltage load flow. Illustrative machine: the air-gap line gives internal emf 300 V at the field current where the OCC reads 230 V and short-circuit current is 20 A; then `Xs,unsat = 300/20 = 15 Ω` against `Xs,sat = 230/20 = 11.5 Ω`. Nameplate `Xs` states which value it carries; silently mixing them mis-prices both regulation and fault duty by the saturation gap.""")
rep(CH11, "3. pf 0.8 leading (overexcited): same 27.1739 A, but 3750 var delivered capacitive.",
    "3. pf 0.8 leading (overexcited): same 27.1739 A; the machine absorbs `Q = −3750 var` (passive sign) — equivalently it supplies 3750 var of lagging reactive power to the bus. (Say 'supplies lagging var to the bus' or 'absorbs negative Q'; 'delivers capacitive var' mixes the two conventions and is banned in this book.)")
rep(CH11, "delivering `9200 × 0.75 = 6900 var` capacitive.",
    "absorbing `Q = −9200 × 0.75 = −6900 var` (passive sign; supplies 6900 var lagging to the bus).")
rep(CH11, "2. Reactive power delivered: `Q = P·tan(acos 0.9) = 9200 × 0.4843 = 4455.7634 var` capacitive.",
    "2. Reactive power absorbed: `Qabs = −P·tan(acos 0.9) = −9200 × 0.4843 = −4455.76 var` (leading current, overexcited; the machine supplies 4.46 kvar of lagging reactive power to the bus).")
# Example 11.13 de-duplicated: leading-pf case (Ef deflates below V) instead of a third lagging drill.
rep(CH11, "**Problem:** Terminal `V = 230∠0° V`; load current `I = 15∠−36.8699° A` (pf 0.8 lagging); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Ef and the load angle δ.",
    "**Problem:** Terminal `V = 230∠0° V`; armature current `I = 15∠+36.8699° A` (pf 0.8 leading, underexcited generator duty, generator convention: current out of the machine); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Ef and the load angle δ, and contrast with the lagging case of Example 11.4.")
rep(CH11, """1. Current rectangular: `12 − j9 A`.

```
Reactance drop: I·jXs = (12 − j9)(j8) = 72 + j96 V
```

```
Generated emf: Ef = 230 + 72 + j96 = 302 + j96 V
```

```
Magnitude: |Ef| = √(302² + 96²) = 316.8912 V. Angle: atan(96/302) = 17.6345°
```

2. Compare Example 11.4 (Xs = 5 Ω, I = 10 A): Ef = 263.0589∠8.7462° V. Heavier current through larger reactance inflates Ef far above terminal voltage.

3. Field system must sustain that emf at rated lagging load — excitation ceiling sizing starts here.

**Engineering check:** Load angle δ here reads 17.6345° (Ef ahead of V), still on the stable sine slope (Section 11.4.4 hunting and damping). ✓""",
"""1. Current rectangular: `12 + j9 A`.

```
Reactance drop: I·jXs = (12 + j9)(j8) = −72 + j96 V
```

```
Generated emf: Ef = 230 − 72 + j96 = 158 + j96 V
```

```
Magnitude: |Ef| = √(158² + 96²) = 184.88 V. Angle: atan(96/158) = 31.28°
```

2. Leading current drags Ef down, not up: `|Ef| = 184.88 V < V = 230 V`, yet δ is still positive (Ef ahead of V) because the machine delivers 2760 W per phase-equivalent: check `P = (V·|Ef|/Xs)·sinδ = (230 × 184.88/8) × sin(31.28°) = 2760 W`, matching `V·Re(I*) = 230 × 12`. Underexcited operation needs less field, not more — the V-curve's left arm (Section 11.4.7).

3. Contrast at the same current magnitude and reactance: lagging (Example 11.4 pattern) inflates Ef above V; leading deflates it below V. Field ceiling sizes the lagging case; underexcitation stability limits (later courses) guard this one.

**Engineering check:** Load angle δ here reads 31.28° — still on the stable sine slope (Section 11.4.4 hunting and damping), but reached with a weaker field. ✓""")
# Quantitative BLDC/PMSM example in the special-motors survey.
rep(CH11, "BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit.",
"""BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit.

**Worked Example 11.15 — BLDC back-emf, current and torque from power balance.**

**Problem:** A 24 V BLDC motor (trapezoidal, six-step) has back-emf constant `ke = 0.080 V/(rad/s)` (line-to-line flat-top equivalent) and winding resistance 0.8 Ω in the conducting path. At `ωm = 250 rad/s` with 24 V applied, find the back-emf, line current, electromagnetic torque and torque constant.

**Solution:**

1. Back-emf: `E = ke·ωm = 0.080 × 250 = 20.0 V`. Voltage headroom over winding resistance: `24 − 20 = 4.0 V`.
2. Current: `I = 4.0/0.8 = 5.0 A` (two phases conducting under six-step drive).
3. Converted power `E·I = 100 W` must equal mechanical power `T·ωm`: `T = 100/250 = 0.400 N·m`.
4. Torque constant from the same balance: `kt = T/I = 0.080 N·m/A` — numerically equal to `ke` in SI units (volts per rad/s ↔ newton-metres per ampere), a units identity, not a coincidence. Sinusoidal PMSM drives write the same balance per phase with the `3/2` factor of Section 10.1's MMF sum absorbed into their own constant definitions; the trapezoidal six-step form here absorbs it into the line-to-line `ke`.

**Engineering check:** Stall (`ωm → 0`): `E → 0` and current is resistance-limited — the same standstill lesson as Example 9.5, now without brushes. Sensorless drives use `E` itself as the position signal once spinning. ✓""")

# ---------------- CH12 ----------------
rep(CH12, "This chapter explains the two classic mechanisms, range extension,\npower and energy metering, then domestic installation practice.",
    """This chapter explains the two classic mechanisms, range extension,
power and energy metering, then domestic installation practice.
Chapter map: Sections 12.0–12.4 (instruments, metering, protection, earthing) are core. Sections 12.5 onward (illumination photometry, tariffs, contractor estimating, power-plant survey) form the installations annex: examinable where a syllabus lists them, skippable without loss of the measurement thread — each annex section says so at its head.""")
# TN-S / TT fault loops drawn separately with distinct symbols (12.4.3 rewrite).
rep(CH12, """Earthing connects exposed metalwork to the general mass of earth.
During an insulation fault (a live conductor touching the metalwork) the fault loop runs source → line conductor → fault → earth path → back. A person touching the equipment bridges the same two points as the earth electrode, so body resistance `Rbody` stands in PARALLEL with earth-electrode resistance `RE` — not in series with it:

```
Ifault (TN-S) = Vph / [Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))]
Ifault (TT) = Vph / [Rsource + Rline + RB + (RE ∥ Rbody)]
Vtouch (TT) = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)
Vtouch (TN-S) = Ifault × (PE portion inside the installation)
Ibody = Vtouch / Rbody
```

Here `Rn` is the TN-S protective-earth return resistance and `RB` the source transformer's earth resistance in the TT loop (the TT fault returns through earth, electrode to electrode, never through a neutral conductor).
In TT, low `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing. **TN-S versus TT.** In a TN-S system the fault returns through a low-impedance protective-earth conductor (`Rext = 2.0 Ω` taken as the already-combined loop equivalent `Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))`, with local electrode `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A`, which trips a 16 A Type-B MCB magnetically in under 0.1 s, and the touch voltage is only the drop across the PE portion inside the installation. In a TT earth-electrode system (`RE = 10 Ω` or `100 Ω`) the return path is the electrode itself: `Ifault` falls to `19.3 A` or `2.48 A` — neither trips a 32 A MCB — while `Vtouch` remains `191 V` to `225 V`, lethal and persistent. That contrast is why a TT electrode must be paired with a 30 mA RCD, which senses the imbalance directly and clears the fault in milliseconds. The quoted TT currents already include the source transformer's earth resistance `RB` inside the 2.0 Ω external-loop lump of Worked Example 12.6 (source + line + `RB`), so no further lowering applies beyond them; a larger `RB` would throw more of the 230 V drop outside the protected installation — one more reason the RCD, not the MCB, carries TT protection duty.""",
"""Earthing connects exposed metalwork to the general mass of earth. Two fault loops must be drawn separately, because `RE` (the installation earth electrode) sits in different places in each:

```
TN-S loop: source → line conductor (Rline) → fault → PE conductor (RPE)
           → source neutral earth (RB at the transformer).
           The TT earth path (RE) is a parallel leakage path, outside
           the main fault loop.
           Ifault = Vph/(Rsource + Rline + RPE (+ RB))
           Vtouch = Ifault × RPE,inside  (PE drop, fault to earth bar)
TT loop:   source → line conductor (Rline) → fault → installation
           electrode RE → earth → source electrode RB → source.
           Ifault = Vph/(Rsource + Rline + RB + (RE ∥ Rbody))
           Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody ≫ RE)
Ibody = Vtouch/Rbody   (both systems; in TT the body stands in parallel
                        with RE, in TN-S across the PE-inside drop)
```

In TN-S the return is a metallic PE conductor of low resistance: fault current is large, protection trips magnetically in well under a cycle, and touch voltage is only the PE-portion drop for that brief interval. In TT the return is the earth itself, electrode to electrode: `RE` dominates the loop, fault current collapses, and the full `Ifault × RE` drop stands on the metalwork until something trips. Low `RE` in TT protects twice — it raises fault current toward trippable values and lowers the touch-voltage share — but against a 32 A overcurrent device even `RE = 10 Ω` leaves 19.3 A flowing indefinitely (Example 12.6), which is why TT installations pair the electrode with a 30 mA RCD (Section 12.4.4) that senses imbalance directly. **Worked contrast:** TN-S loop equivalent 2.0 Ω (source + line + PE): `Ifault = 230/2.0 = 115 A`, tripping a 16 A Type-B MCB magnetically in under 0.1 s. TT with `RE = 10 Ω` or `100 Ω`: `Ifault = 19.3 A` or `2.48 A` (Example 12.6, body current included), neither tripping a 32 A MCB, with `Vtouch` 191–225 V persisting — lethal until the RCD clears it in milliseconds. Same numeral `2.0 Ω`, different physical content in the two systems: in TN-S it is a metallic loop; in TT it is source + line + `RB` outside the electrode pair. Never carry the symbol across systems.""")
rep(CH12, "Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`; the TN-S contrast in step 4 instead takes 2.0 Ω as the already-combined TN-S loop equivalent of Section 12.4.3).",
    "Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`, all outside the `RE ∥ Rbody` pair; the TN-S contrast in step 4 instead takes 2.0 Ω as the metallic TN-S loop of Section 12.4.3 — same numeral, different content).")
rep(CH12, "Contrast a TN-S system (2.0 Ω as the already-combined loop equivalent above, with `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop;",
    "Contrast a TN-S system (2.0 Ω as the metallic loop equivalent — source + line + PE, Section 12.4.3): `Ifault = 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop for that brief interval;")
rep(CH12, "- **P12.11** Wheatstone bridge at balance with `Rx = P·S/R`, where `P = 100 Ω`, `S = 470 Ω`, `R = 100.4 Ω`. Find Rx. `[B]`",
    "- **P12.11** Wheatstone bridge (Section 12.3.3) at balance with `R1 = 100 Ω`, `R2 = 470 Ω`, `R3 = 200 Ω`. Find `Rx`. `[B]`")
rep(CH12, "(lumping source + line + `RB`/neutral return, Section 12.4.3)",
    "(TT loop: source + line + `RB` outside the `RE ∥ Rbody` pair, Section 12.4.3)", count=2)

# ---------------- APP A ----------------
# Virtual ground derived from finite AOL under negative feedback.
rep(APPA, "Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at inverting input).",
    "Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at the inverting input). The equality is derived, not postulated: the op-amp output obeys `vo = AOL·(v+ − v−)` with `AOL` finite but huge (10⁵–10⁶). Under negative feedback the loop drives `(v+ − v−) = vo/AOL` toward zero — e.g. `vo = 10 V` with `AOL = 10⁵` leaves only 0.1 mV across the inputs, which is virtual earth to every bench accuracy that matters. Positive feedback reverses the argument and saturates instead; that contrast is the whole stability story in one line.")
# alpha / (beta+1) reconciled in the three CE examples.
rep(APPA, "Gain: A_v = -40×10^-3 × 2200 = -88",
    "Gain: A_v = -α·g_m·R_C = -(β/(β+1)) × 40×10^-3 × 2200 ≈ -88 for β ≫ 1 (exact α-corrected value -87.1 at β = 100; this example assumes β large enough that α ≈ 1 — Examples A.7 and A.17 price the correction)")
rep(APPA, "Voltage gain: Av = −RC/re' = −4700/50 = −94",
    "Voltage gain: Av = −α·RC/re' = −(120/121) × 4700/50 = −93.22 ≈ −94 (the bare −RC/re′ form drops α; keep it only when β ≫ 1 is stated)")
rep(APPA, "4. Input resistance at base (bypassed): `Rin(base) = β·re' = 120 × 50 = 6000 Ω` (6 kΩ).",
    "4. Input resistance at base (bypassed): `Rin(base) = (β+1)·re' = 121 × 50 = 6050 Ω` (6.05 kΩ) — emitter resistance `re'` reflects to the base multiplied by `(β+1)`, not `β`, because base current is `IE/(β+1)`.")
rep(APPA, "1. Emitter fully bypassed: input resistance at base `= β·re' = 100 × 25 = 2500 Ω` (2.50 kΩ).",
    "1. Emitter fully bypassed: input resistance at base `= (β+1)·re' = 101 × 25 = 2525 Ω` (2.53 kΩ).")
rep(APPA, "2. Emitter unbypassed (RE = 470 Ω): `Rin(base) = β·(re' + RE) = 100 × 495 = 49500 Ω` (49.50 kΩ).",
    "2. Emitter unbypassed (RE = 470 Ω): `Rin(base) = (β+1)·(re' + RE) = 101 × 495 = 49995 Ω` (50.0 kΩ).")
rep(APPA, "3. Unbypassed degeneration gain: `Av = −RC/(re' + RE) = −2200/(25 + 470) = −4.4444` — the same (re' + RE) = 495 Ω term that raised Rin(base) to 49500 Ω in step 2 collapses the fully bypassed gain (−RC/re' = −2200/25 = −88) twenty-fold.",
    "3. Unbypassed degeneration gain: `Av = −α·RC/(re' + RE) = −(100/101) × 2200/495 = −4.40` — the same (re' + RE) = 495 Ω term that raised Rin(base) to 49995 Ω in step 2 collapses the fully bypassed gain (−α·RC/re' = −87.13) twenty-fold.")
rep(APPA, "4. Same degeneration resistor that collapsed gain twenty-fold (−88 → −4.4444, step 3) raises input resistance twenty-fold. Gain-bandwidth-stability trades are one resistor deep.",
    "4. Same degeneration resistor that collapsed gain twenty-fold (−87.13 → −4.40, step 3) raises input resistance twenty-fold (2525 Ω → 49995 Ω). Gain–bandwidth–stability trades are one resistor deep.")
rep(APPA, "bypassed `Rin(stage) = 8.2456 ∥ 2.50 = 1.9184 kΩ`; unbypassed `Rin(stage) = 8.2456 ∥ 49.50 = 7.0682 kΩ`. With a 10 kΩ source the delivered fraction is `1.9184/(10 + 1.9184) = 16.10 percent` bypassed and `7.0682/(10 + 7.0682) = 41.41 percent` unbypassed",
    "bypassed `Rin(stage) = 8.2456 ∥ 2.525 = 1.9331 kΩ`; unbypassed `Rin(stage) = 8.2456 ∥ 49.995 = 7.0782 kΩ`. With a 10 kΩ source the delivered fraction is `1.9331/(10 + 1.9331) = 16.20 percent` bypassed and `7.0782/(10 + 7.0782) = 41.45 percent` unbypassed")
# Ripple-factor magic number derived by conduction-angle integration.
rep(APPA, "1. `Vdc = 2Vm/π − 1.4 = 2×155.5635/π − 1.4 = 97.6348 V`. Ripple factor (drop-corrected RMS `Vrms = 108.7412 V` for the clipped waveform): `√(Vrms² − Vdc²)/Vdc = √(108.7412² − 97.6348²)/97.6348 = 47.88/97.6348 = 0.4904`.",
    "1. Conduction-angle derivation (no magic number): with total diode drop `d = 1.4 V`, bridge output is `|Vm·sinθ| − d` where conduction occurs and zero elsewhere; conduction in each half-cycle runs from `θ0 = sin⁻¹(d/Vm) = 0.00900 rad` to `π − θ0` (`Vm = 110√2 = 155.5635 V`). Averaging over a half-cycle, `Vdc = (1/π)∫[θ0→π−θ0](Vm·sinθ − d)dθ = 97.6388 V` (the shortcut `2Vm/π − d = 97.6348 V` approximates the clipped ends and lands within 4 mV). Mean-square over the same interval gives `Vrms = 108.7412 V`. Ripple factor: `√(Vrms² − Vdc²)/Vdc = √(108.7412² − 97.6388²)/97.6388 = 47.87/97.6388 = 0.4903`.")
rep(APPA, "- **PA.4** Supply 9 V, LED drop 2 V. Find series resistance for 21.2121 mA LED current. `[B]`",
    "- **PA.4** Supply 9 V, LED drop 2 V, target LED current 20 mA. Find series resistance. `[B]`")

# ---------------- APP B ----------------
# L2 redesigned: single supply, passive network, milliampere currents, no back-feed.
rep(APPB, """**Aim.** Verify Kirchhoff's current and voltage laws on a two-mesh board.
**Apparatus.** Two DC supplies, resistors, two ammeters, one voltmeter.
**Circuit.** Node A joins both supplies (via their series resistors), a load resistor to ground, and both ammeter branches; voltmeter across the load. Currents at these bench values: 12 V branch in (0.68 A), 6 V branch reversed into its supply (0.28 A, because VA = 8.80 V > 6 V), load branch out (0.40 A) — KCL with one current reversed is the lesson.
**Parts (bench values).** Supplies 6 V and 12 V via 10 Ω and 4.7 Ω series arms; load 22 Ω; ammeters 0–1 A; voltmeter 0–15 V.""",
"""**Aim.** Verify Kirchhoff's current and voltage laws on a two-mesh passive board.
**Apparatus.** One DC supply, resistors, two ammeters, one voltmeter.
**Circuit.** Single 12 V supply feeds node A through 47 Ω. Node A to ground: 100 Ω. Node A to node B through 220 Ω; node B to ground: 470 Ω. All branches passive — the supply only ever sources current.
**Parts (bench values).** Supply 12 V via 47 Ω series arm (fit 0.5 W; it dissipates 0.37 W); A–ground 100 Ω (fit 1 W; dissipates 0.61 W); A–B 220 Ω and B–ground 470 Ω, 0.25 W class; ammeters 0–200 mA; voltmeter 0–15 V. Predicted node-A voltage 7.80 V; branch currents: supply arm 89.3 mA in, 100 Ω arm 78.0 mA out, A–B arm 11.3 mA out (KCL at A: 89.3 = 78.0 + 11.3).""")
rep(APPB, """**Precautions.** Observe meter polarity. Note any reversed-current branch explicitly.
**Viva.** Which law follows from charge conservation? Which from energy?""",
"""**Precautions.** One supply only: never back-feed a bench supply from a second stiff source — standard 1-quadrant (source-only) supplies cannot sink the reversed current and will trip or crowbar. If a reversed branch is genuinely wanted, use a battery (which accepts charge) or a verified 2-quadrant source. Observe meter polarity, and state every current's reference direction before summing.
**Viva.** Which law follows from charge conservation? Which from the conservative electric field round a lumped loop (`∮E·dl ≈ 0` with no external flux — Section 1.4.2)? Why is power balance a consequence of KCL and KVL together, not of KVL alone?""")
# L4 rescaled x100 so the half-voltage load and decade box survive standard bench ratings.
rep(APPB, "**Parts (bench values).** 12 V and 6 V supplies; series 2 Ω and 1 Ω, wirewound 50 W and 10 W (at the half-voltage point they dissipate 32 W and 4 W); decade box with 0.01 Ω increments covering 0.5–5 Ω, rated at least 25 W (the half-voltage point `RL = Rth = 0.6667 Ω` dissipates 24 W; dial 0.67 Ω and trim to exactly `Vth/2` on the voltmeter); ammeter 0–2 A for slope points with `RL > 3.33 Ω` and a 0–10 A range for the half-voltage and low-`RL` points (load current 6 A at `RL = 0.6667 Ω`); voltmeter 0–20 V.",
    "**Parts (bench values).** 12 V and 6 V supplies; series arms 200 Ω and 100 Ω, 1 W class (worst dissipation at the half-voltage point: 0.32 W and 0.04 W); decade box covering 10 Ω–1 kΩ in 1 Ω steps, 0.5 W class — the half-voltage load is `RL = Rth = 66.7 Ω` dissipating only `Vth²/(4Rth) = 64/266.7 = 0.24 W` (dial 67 Ω and trim to exactly `Vth/2 = 4.00 V` on the voltmeter); ammeter 0–200 mA (bench branch currents stay at or below the 120 mA Norton value); voltmeter 0–20 V.")
rep(APPB, "predicted `Vth = 8.0000 V`, `Rth = 0.6667 Ω`, `IN = Vth/Rth = 12.0000 A`",
    "predicted `Vth = 8.00 V`, `Rth = 66.7 Ω`, `IN = Vth/Rth = 0.120 A`")
rep(APPB, "741-class op-amp, Rin 10 kΩ, RF 100 kΩ.",
    "TL071-class op-amp (LM358 acceptable; 741 only if no alternative is stocked), Rin 10 kΩ, RF 100 kΩ.")

# ---------------- APP C ----------------
rep(APPC, "Values below come from the chapter calculation scripts (sympy/cmath verified).",
    """Values below come from the chapter calculation scripts (sympy/cmath verified).
Rounding policy: mathematically exact integers (pole counts, turns, steps, teeth) are printed as integers — `6.0000 poles` is an error, full stop. Substitution steps inside solutions may show calculator digits so each arithmetic link can be re-followed; final answers must be rounded to the precision the problem data justify (Chapter 0, Section 0.1). Quoting eight digits from one-figure data (e.g. `l = 0.5 m`, `μr = 500`) is marked wrong under this book's own scheme.""")
# P0.16-0.19 answers follow the rewritten pure-mathematics stems.
rep(APPC, """- **P0.16**: tau = 0.02 s; fraction = 0.6321 (63.21%)
1. Formula: Time constant `τ = R·C`; fraction charged in one τ is `1 − e^-1`.
2. Substitution: `τ = 10000 × 2×10^-6 = 0.02 s`; fraction `1 − e^-1 = 0.6321` (63.21%)""",
"""- **P0.16**: 36.79% remains after one τ; 4.98% remains after 60 ms (3τ)
1. Formula: Remaining fraction after time `t` is `e^(−t/τ)`.
2. Substitution: `t = τ`: `e^-1 = 0.3679`; `t = 3τ`: `e^-3 = 0.0498`""")
rep(APPC, "1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0² − α²)`.",
    "1. Formula: Damped frequency `ωd = √(ω0² − α²)`; underdamped when `α < ω0`.")
rep(APPC, "2. Substitution: `α = 100/(2×0.2) = 250 /s`; `ω0 = 1/√(0.2×50×10^-6) = 316.2278 rad/s`; `ωd = 193.649 rad/s` (underdamped)",
    "2. Substitution: `ωd = √(316.2278² − 250²) = 193.65 rad/s < ω0` (underdamped)")
rep(APPC, "5.0000 Ω", "5 Ω", count=2)
rep(APPC, """- **P0.19**: R = 2 kΩ, C = 1 µF (τ = 2×10³ × 1×10⁻⁶ = 2 ms)
1. Formula: `τ = R·C` with R in ohms and C in farads.
2. Substitution: `2000 × 1×10⁻⁶ = 0.002 s = 2 ms`""",
"""- **P0.19**: s = −100 (double root); critically damped
1. Formula: Roots of `s² + 2αs + ω0² = 0` are `s = −α ± √(α² − ω0²)`; here `α = 100`, `ω0 = 100`.
2. Substitution: `s = −100 ± 0 = −100` (repeated root); `α = ω0` is the critical-damping boundary""")
# Targeted false-precision fixes (exact integers printed as integers).
rep(APPC, "- **P1.7**: 6.0000 A (4 Ω), 4.0000 A (6 Ω), 2.0000 A (12 Ω)",
    "- **P1.7**: 6 A (4 Ω), 4 A (6 Ω), 2 A (12 Ω) (exact for the round-number network)")
rep(APPC, "2. Substitution: `G = 0.25 + 0.1667 + 0.0833 = 0.5000 S`; `V = 24.0000 V`; branches `6.0000`, `4.0000`, `2.0000 A`",
    "2. Substitution: `G = 0.25 + 0.1667 + 0.0833 = 0.500 S`; `V = 24 V`; branches `6`, `4`, `2 A`")
rep(APPC, "- **P1.10**: 16.0000 V", "- **P1.10**: 16 V")
rep(APPC, "Series `Q=(1/R) √(L/C)`, `BW=f0/Q`", "Series `Q0=(1/R) √(L/C)`, `BW=f0/Q0`")
rep(APPC, "`f0 = 1/(2π√(LC)) = 100.0000 Hz`; with `R = 10 Ω`, `Q = 6.2832`, bandwidth `15.9155 Hz`.",
    "`f0 = 1/(2π√(LC)) = 100 Hz`; with `R = 10 Ω`, `Q0 = 6.2832`, bandwidth `15.9155 Hz`.")
rep(APPC, "- **P5.8**: Q = 5.0", "- **P5.8**: Q0 = 5 (exact)")
rep(APPC, "1. Formula: At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.",
    "1. Formula: At resonance `Q0 = ω0·L/R` with `ω0 = 1/√(LC)`.")
rep(APPC, "2. Substitution: `ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`",
    "2. Substitution: `ω0 = 1000 rad/s`; `Q0 = 1000 × 0.05/10 = 5`")
rep(APPC, """- **P5.11**: f0 = 159.1549 Hz, Rd = 500.0000 Ω, Qp = 10.0000
1. Formula: `f0 = 1/(2π√(LC))`; `Rd = L/(RC)`; `Qp = Rd/√(L/C)`.
2. Substitution: `f0 = 159.1549 Hz`; `Rd = 0.05/(5×20×10⁻⁶) = 500 Ω`; `Qp = 500/50 = 10`""",
"""- **P5.11**: fp = 158.36 Hz, Rd = 500 Ω (exact at fp), Qp = 10
1. Formula: `ωp = √(1/(LC) − (R/L)²)`; `Rd = L/(RC)` exact at `ωp`; `Qp = Rd/√(L/C)`.
2. Substitution: `ωp = √(10⁶ − 10⁴) = 994.99 rad/s`, `fp = 158.36 Hz`; `Rd = 0.05/(5×20×10⁻⁶) = 500 Ω`; `Qp = 500/50 = 10`""")
rep(APPC, "- **P5.13**: Q = 8.0000", "- **P5.13**: Q0 = 8 (exact)")
rep(APPC, "1. Formula: `Q = f0/BW`.", "1. Formula: `Q0 = f0/BW`.")
rep(APPC, "2. Substitution: `Q = 200/25 = 8.0`", "2. Substitution: `Q0 = 200/25 = 8`")
rep(APPC, "- **P6.14**: VNn = 46.0000∠-60° V", "- **P6.14**: VNn = 46∠−60° V")
rep(APPC, "divided by `0.25 S` gives `23.0000 − j39.8372 V = 46.0000∠−60°`",
    "divided by `0.25 S` gives `23 − j39.84 V = 46∠−60°`")
rep(APPC, "- **P7.2**: 198943.6789 A-t/Wb",
    "- **P7.2**: ℛ ≈ 2.0×10⁵ A-t/Wb (data carry 1–3 s.f.; unrounded calculator value 198944)")
rep(APPC, "- **P7.3**: Req = 120000.0000 A-t/Wb; Phi = 5.0000 mWb",
    "- **P7.3**: Req = 120000 A-t/Wb; Phi = 5 mWb (exact for the stated round numbers)")
rep(APPC, "- **P7.4**: aiding 0.1900 H; opposing 0.1100 H",
    "- **P7.4**: aiding 0.19 H; opposing 0.11 H")
rep(APPC, "- **P9.14**: Eb = 206.0000 V", "- **P9.14**: Eb = 206 V")
rep(APPC, "- **P10.5**: P = 6.0000 poles", "- **P10.5**: P = 6 poles (exact integer)")
rep(APPC, "- **P11.3**: 10.0000° per step; 36.0000 steps/rev",
    "- **P11.3**: 10° per step; 36 steps/rev (exact integers)")
rep(APPC, """- **P12.11**: Rx = 468.1275 Ω
1. Formula: `Rx = P·S/R` at balance (ratio arms).
2. Substitution: `Rx = 100×470/100.4 = 468.1275 Ω`""",
"""- **P12.11**: Rx = 940 Ω
1. Formula: `Rx = R2·R3/R1` at balance (Section 12.3.3).
2. Substitution: `Rx = 470×200/100 = 940 Ω`""")
rep(APPC, "- **P12.13**: 0.3000 kWh", "- **P12.13**: 0.3 kWh")
rep(APPC, "- **PA.4**: 330 ohm", "- **PA.4**: 350 ohm")
rep(APPC, "2. Substitution: `R = (9 − 2)/0.0212121 = 330.0 Ω`",
    "2. Substitution: `R = (9 − 2)/0.020 = 350 Ω`")

# ---------------- Regenerate App C worked-example index from the drafts ----------------
def compress(nums):
    runs, start, prev = [], None, None
    def flush(a, b):
        runs.append((a, b))
    for n in nums + [None]:
        if start is None:
            start = prev = n
        elif n is not None and n == prev + 1:
            prev = n
        else:
            flush(start, prev); start = prev = n
    out = []
    for a, b in runs:
        out.append(f"{a}–{b}" if b - a >= 2 else (f"{a}" if a == b else f"{a}, {b}"))
    return ", ".join(out)

def chapter_segment(fname, label, prefix):
    text = TEXTS.get(fname) or (ROOT / fname).read_text(encoding="utf-8")
    nums = sorted({int(m.group(1)) for m in re.finditer(r"Worked Example " + prefix + r"\.(\d+) —", text)})
    listed = ", ".join(f"{prefix}.{p}" if "–" not in p else f"{prefix}.{p.split('–')[0]}–{prefix}.{p.split('–')[1]}" for p in compress(nums).split(", "))
    return f"{label}: Worked Examples {listed} ({len(nums)})."

segments = []
for i in range(13):
    segments.append(chapter_segment(f"CH{i:02d}_" + {0:"MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",1:"FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",2:"DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",3:"ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",4:"SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",5:"AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",6:"POLYPHASE_THREE_PHASE_CIRCUITS.md",7:"MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",8:"SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",9:"ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",10:"THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",11:"SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",12:"ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"}[i], f"CH{i:02d}", str(i)))
segments.append(chapter_segment(APPA, "Appendix A", "A"))
segments.append(chapter_segment(APPB, "Appendix B", "B"))
segments.append("Appendix C: QC1–QC13 (13).")
new_index = " ".join(segments)
t = load(APPC)
new_t, n = re.subn(r"^CH00: Worked Examples.*$", new_index, t, count=1, flags=re.M)
assert n == 1, "AppC index paragraph not found"
TEXTS[APPC] = new_t
print("NEW INDEX:\n" + new_index)

for name, text in TEXTS.items():
    (ROOT / name).write_text(text, encoding="utf-8")
    print("wrote", name)
print("66 DONE")





