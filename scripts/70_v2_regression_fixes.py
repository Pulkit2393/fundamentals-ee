"""70 — V2 regression fixes: every verified new error from the second review.
1.5.1 node-at-crossing removed; 1.0/2.10.4 KVL aligned; Ex2.21 phantom 6 ohm
added to prompt; two-port open-circuit gain 0.5 -> 0.6; Laplace initial-source
polarities; Ex4.24 to locked RMS phasors; Ex5.11/5.12 omega_p vs omega_m
separated with branch currents at fp recomputed (coil Q0 x Iline, capacitor
sqrt(Q0^2-1) x Iline); Q0 residual at CH05 line429; Ex6.13 protection claim
rewritten; Ex7.19 schematic redrawn (one dot per coil, separate loops);
9.7.15 trimmed; V/f boost load wording; 11.2.3 audit numbers synced;
12.0 annex map corrected + TN-S (+RB) removed; AppA alpha double-count and
stale 0.4904 fixed; AppB L4 circuit line synced to 200/100 ohm with 100 ohm
bleeder across the 6 V supply (no net back-feed) and ExB.7 rescaled to the
89 mA L2 board. Also: 0.7.3 renumbered to 0.7.2 with a new 0.7.3 transpose/
eigenvalue primer, 0.0 claim corrected, CH01 sections renumbered 1.7->1.6
(1.6 stub was deleted in script 66), P10.14 stem specified per-phase."""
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
CH09 = "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"
CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
CH12 = "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"
APPA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
APPB = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"

# ---------------- CH00 ----------------
rep(CH00, """This chapter teaches every one of those ideas.
Nothing later in the book needs mathematics beyond this chapter.""",
"""This chapter teaches every one of those ideas, plus the notation later chapters assume without re-teaching: partial derivatives and loop integrals (Section 0.7.2), matrix transpose and 2×2 eigenvalues (Section 0.7.3), and expectation notation such as `⟨x²⟩` (Chapter 8). Nothing later needs mathematics beyond this chapter plus those named extensions, which are flagged where they first bite.""")
rep(CH00, "### 0.7.3 Notation used from Chapter 7 onward: partials, loop integrals, traveling waves",
    "### 0.7.2 Notation used from Chapter 7 onward: partials, loop integrals, traveling waves")
rep(CH00, "Dot and cross products (`A·B`, `A×B`, Section 9.1) are taken as defined there: dot gives a scalar strength, cross gives a directed perpendicular.",
    """Dot and cross products (`A·B`, `A×B`, Section 9.1) are taken as defined there: dot gives a scalar strength, cross gives a directed perpendicular.

### 0.7.3 Matrices ahead: transpose and 2×2 eigenvalues

Chapter 2 stacks nodal equations as `Gv = i`. The transpose (rows become columns) of a passive reciprocal conductance matrix equals the matrix itself; dependent sources break that symmetry (Worked Example 2.21) — checking symmetry is a free audit on any assembled `G`.
Eigenvalues of a 2×2 state matrix `A` are the roots of `det(sI − A) = 0`, a quadratic `s² − (trace A)s + det A = 0`. Negative real eigenvalues are decay rates: one state gives `s = −1/τ` (Chapter 3), two states give two rates (Worked Example 3.23). No eigenvalue machinery beyond solving that quadratic is ever needed in this book.""")

# ---------------- CH01 ----------------
rep(CH01, "Charge, current, voltage, resistance, Kirchhoff's laws, mesh and nodal analysis. Magnetic-circuit definitions bridge to Chapter 7.",
    "Charge, current, voltage, resistance, Kirchhoff's laws, mesh and nodal analysis.")
rep(CH01, """Two conservation laws govern every DC circuit.
Charge is conserved at each junction.
Energy is conserved around each closed loop.
Those two statements are Kirchhoff's current law and Kirchhoff's voltage law.""",
"""Two laws govern every DC circuit.
Charge is conserved at each junction — that is Kirchhoff's current law.
The electric field round a lumped loop is conservative (no external changing flux threads the loop), so voltages sum to zero round it — that is Kirchhoff's voltage law (Section 1.4.2). Energy conservation is the consequence when both hold together, not either law alone.""")
rep(CH01, "use nodal analysis, or add an explicit node at every crossing and pay for the extra unknowns. Supermesh bookkeeping handles shared current sources, not crossings.",
    "use nodal analysis, or fundamental-loop (tie-set) analysis on the abstract graph. Never add a node at a crossing to force planarity: a junction dot joins conductors electrically and builds a different circuit whose crossing wires are shorted together. Supermesh bookkeeping handles shared current sources, not crossings.")
# Renumber 1.7 -> 1.6, 1.8 -> 1.7, 1.9 -> 1.8 (the deleted stub left the gap).
t = load(CH01)
for old, new in [("## 1.9 Problems", "## 1.8 Problems"),
                 ("## 1.8 Chapter summary", "## 1.7 Chapter summary"),
                 ("## 1.7 Deep dives", "## 1.6 Deep dives")]:
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
t, n = re.subn(r"(?m)^### 1\.7\.", "### 1.6.", t)
assert n == 14, n
TEXTS[CH01] = t

# ---------------- CH02 ----------------
rep(CH02, "**Problem:** Nodes A, B, C (ground is reference). A 12 V source reaches A through 2 Ω; A–B 3 Ω; B–C 4 Ω; C–ground 5 Ω; A–ground 4 Ω.",
    "**Problem:** Nodes A, B, C (ground is reference). A 12 V source reaches A through 2 Ω; A–B 3 Ω; B–C 4 Ω; B–ground 6 Ω; C–ground 5 Ω; A–ground 4 Ω.")
rep(CH02, "against the open-circuit gain `Z21/Z11 = 0.5` (`I2 = 0`)",
    "against the open-circuit gain `Z21/Z11 = 3/5 = 0.6` (`I2 = 0`)")
rep(CH02, "Both laws are conservation statements: charge and energy.",
    "KCL is charge conservation at a node. KVL is not energy conservation: it is the conservative-field statement `∮E·dl ≈ 0` round a lumped loop (Section 1.4.2), and power balance follows only when both laws hold together.")

# ---------------- CH03 ----------------
rep(CH03, "and an initial capacitor voltage or inductor current becomes a series source (`vC(0)/s` in series with the capacitor impedance; `L·iL(0)` likewise in the inductor branch)",
    "and an initial capacitor voltage or inductor current becomes a series source with opposite polarities: capacitor (passive sign) `VC(s) = IC(s)/(sC) + vC(0)/s` — the initial voltage is a rise in the current direction; inductor `VL(s) = sL·IL(s) − L·iL(0)` — the initial current is a drop in the current direction. Writing both with the same sign is the standard sign trap")

# ---------------- CH04 ----------------
# Example 4.24 converted to the locked RMS phasor convention.
rep(CH04, """1. Phasors never mix frequencies (Section 5.5.1): solve each component with its own impedance.
2. 50 Hz: `Z50 = 10 + j15.71 Ω`, `I50 = 100∠0°/Z50 = 5.3703∠−57.52° A`.
3. 150 Hz: `Z150 = 10 + j47.12 Ω`, `I150 = 30∠0°/Z150 = 0.6228∠−78.02° A`.
4. Sum in the time domain only: `i(t) = 5.3703cos(314.16t − 57.52°) + 0.6228cos(942.48t − 78.02°) A`.""",
"""1. Phasors never mix frequencies (Section 5.5.1): solve each component with its own impedance. Locked RMS convention (Section 0.4.1): the 100 V and 30 V amplitudes give rms phasors `70.71∠0° V` and `21.21∠0° V`.
2. 50 Hz: `Z50 = 10 + j15.71 Ω`, `I50 = 70.71∠0°/Z50 = 3.7974∠−57.52° A` (rms).
3. 150 Hz: `Z150 = 10 + j47.12 Ω`, `I150 = 21.21∠0°/Z150 = 0.4404∠−78.02° A` (rms).
4. Sum in the time domain only (peak = √2 × rms magnitude per component): `i(t) = 5.3703cos(314.16t − 57.52°) + 0.6228cos(942.48t − 78.02°) A`.""")

# ---------------- CH05 ----------------
rep(CH05, "**Problem:** Series branch of Worked Example 5.9: `f0 = 100 Hz`, bandwidth `Δf = 15.9155 Hz`. Find the half-power frequencies f1 and f2 and the quality factor Q.",
    "**Problem:** Series branch of Worked Example 5.9: `f0 = 100 Hz`, bandwidth `Δf = 15.9155 Hz`. Find the half-power frequencies f1 and f2 and the quality factor Q0.")
# Ex 5.11: omega_p (unity pf) separated from omega_m (minimum current).
rep(CH05, "2. Supply current at anti-resonance is minimal and in phase: line current is just `V/Rd`. Quality factor `Q0 = ω0L/R = 62.8319/10 = 6.2832`, so the half-power bandwidth reads `Δf ≈ fp/Q0 ≈ 98.73/6.2832 = 15.71 Hz` (the `f0/Q0 = 15.9155 Hz` of Worked Example 5.9 is the series-tank reading of the same elements; the two differ by the `fp` shift, about 1.3 percent here).",
    "2. Supply current at anti-resonance is in phase (unity pf): line current is `V/Rd` (25.33 mA at the 10 V of the problem). It is not minimal — |Z| peaks slightly above `fp`, at `fm = 99.98 Hz` between `fp` and `f0`, where `|Z| = 399.75 Ω` and line current falls to 25.02 mA. Three frequencies must be kept apart for a lossy tank: `fp` (unity pf, `Z = Rd` real), `fm` (maximum |Z|, minimum current), and `f0` (lossless resonance, essentially coincident with `fm` at this Q0). Quality factor `Q0 = ω0L/R = 62.8319/10 = 6.2832`; half-power bandwidth `Δf ≈ fp/Q0 ≈ 98.73/6.2832 = 15.71 Hz` (the `f0/Q0 = 15.9155 Hz` of Worked Example 5.9 is the series-tank reading of the same elements; the two differ by the `fp` shift, about 1.3 percent here).")
rep(CH05, "3. The 10 V source fixes the tank voltage at 10 V: parallel elements share the line voltage. What magnifies is branch current: the circulating current is `Q0 × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop at `fp`, while the source supplies only the 25.33 mA loss component through Rd.",
    "3. The 10 V source fixes the tank voltage at 10 V: parallel branches share it. Branch currents at `fp`: coil `10/62.8319 = 159.2 mA` and capacitor `10·ωp·C = 157.1 mA` — ratios to the 25.33 mA line current are `Q0 = 6.2832` (coil, exactly, since `|Zcoil| = √(L/C)` at `ωp`) and `√(Q0² − 1) = 6.2031` (capacitor). The source supplies only the 25.33 mA loss component through Rd.")
rep(CH05, "**Engineering check:** Cross-checks: `Rd = Q·ω0L = (ω0L)²/R` ties Rd, Q and bandwidth together; compute one and verify with another. ✓",
    "**Engineering check:** Cross-checks: `Rd = Q0·ω0L = (ω0L)²/R` ties Rd, Q0 and bandwidth together; compute one and verify with another. ✓")
# Ex 5.12: minimal-current claim removed; branch currents at fp (not swapped 100 Hz values).
rep(CH05, "1. Excited at 230 V at `fp`: line current is minimal and in phase, `I = 230/394.7841 = 0.5826 A` exactly (`Z(jωp) = Rd`, Worked Example 5.11). At exactly 100 Hz the tank impedance is `394.784 − j62.832 Ω`, `|Z| = 399.75 Ω`, giving `0.5754 A` leading the voltage by 9.04° — close, but neither minimal nor in phase.",
    "1. Excited at 230 V at `fp`: line current is in phase (unity pf), `I = 230/394.7841 = 0.5826 A` exactly (`Z(jωp) = Rd`, Worked Example 5.11). It is not the minimum line current: |Z| peaks at `fm = 99.98 Hz` with `|Z|max = 399.75 Ω`, giving the true minimum `0.5754 A` (at exactly 100 Hz, `Z = 394.784 − j62.832 Ω`, `|Z| = 399.75 Ω`, current `0.5754 A` leading by 9.04° — indistinguishable from the minimum at this Q0). Unity pf (`fp`) and minimum current (`fm`) are different frequencies for a lossy tank; only the lossless ideal conflates them.")
rep(CH05, "2. The same tank at 100 V excitation circulates capacitor-branch current `100/62.8319 = 1.5915 A` and coil-branch current `100/63.6227 = 1.5718 A` (the lossy coil impedance magnitude), while drawing only `100/394.7841 = 0.2533 A` (exact at `fp`; at 100 Hz, step 1's contrast gives `100/399.75 = 0.2502 A`) from the source.",
    "2. The same tank at 100 V excitation at `fp` circulates coil-branch current `100/62.8319 = 1.5915 A` and capacitor-branch current `100·ωp·C = 1.5713 A`, while drawing only `100/394.7841 = 0.2533 A` in phase from the source. (At exactly 100 Hz the two branch currents swap roles — capacitor `1.5915 A`, coil `1.5718 A` — and line current is `0.2502 A`; quoting a branch current without its frequency invites exactly this swap.)")
# Ex 5.10 retargeted to fp excitation with coil/capacitor currents unswapped.
rep(CH05, "**Problem:** Tank elements `L = 0.1 H` (XL = 62.8319 Ω at 100 Hz) and `C = 25.3303 µF` (XC = 62.8319 Ω), excited at 230 V. Find the branch circulating current and its ratio to the line current.",
    "**Problem:** Tank of Example 5.11 (`L = 0.1 H` coil with `R = 10 Ω` series loss, `C = 25.3303 µF`) excited at 230 V at anti-resonance `fp = 98.73 Hz`. Find the coil-branch and capacitor-branch currents and their ratios to the line current.")
rep(CH05, "1. Branch circulating current (capacitor branch; the lossy coil branch carries `230/63.623 = 3.6151 A`): `Ibranch = 230/62.8319 = 3.6606 A`.",
    "1. Coil branch: `|Zcoil| = √(R² + ωp²L²) = √(L/C) = 62.8319 Ω` at `fp`, so `Icoil = 230/62.8319 = 3.6606 A`. Capacitor branch: `Icap = 230·ωp·C = 3.6139 A`.")
rep(CH05, "3. Branch-to-line ratio at `fp` is exactly Q0 = 6.2832, as duality demands; at exactly 100 Hz the ratio differs slightly (Worked Example 5.12 step 1).",
    "3. Ratios at `fp`: coil-to-line `= 3.6606/0.5826 = Q0 = 6.2832` exactly; capacitor-to-line `= 3.6139/0.5826 = √(Q0² − 1) = 6.2031` — the circulating currents differ slightly because the lossy coil branch is not purely reactive (Worked Example 5.12 step 1).")

# ---------------- CH06 ----------------
rep(CH06, "Protection set on balanced assumptions under-reads the loaded line by √3.",
    "Balance-based protection that estimates line current from total power (7680 W at 0.8 pf implies 13.86 A balanced) under-reads the hottest line (27.713 A) by a factor of two — the hazard is unbalance hiding behind reduced total power, not an increased common-line current (it stays at its balanced 27.713 A).")

# ---------------- CH07 ----------------
rep(CH07, """Schematic (dots at the top terminals of both coils; `i2` mesh circulates counter-clockwise so its current enters the dotted terminal of L2 on its way through the load):

```
source(+) ── 5Ω ── •L1• ──┬── •L2• ── 10Ω ──┐
                          (M)               │
source(−) ────────────────┴─────────────────┘
```""",
"""Schematic (one dot per coil, at its top terminal; primary and secondary are galvanically separate loops coupled only by mutual flux `M`; `i2` circulates counter-clockwise in the secondary loop so it enters the dotted terminal of L2 on its way through the load):

```
Primary mesh (i1 clockwise):              Secondary mesh (i2 counter-clockwise):
  source -> 5 ohm -> dot-L1 -> top rail       dot-L2 -> 10 ohm load -> bottom rail
  bottom rail back to source                  bottom rail back to dot-L2
  (dot at top of L1)      <--- M --->         (dot at top of L2)
```""")

# ---------------- CH09 (9.7.15 trim) ----------------
rep(CH09, "3. Torque constant: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A`. At any other current the speed sags with back EMF (`ω = ωNL·Eb/V`, with ideal no-load speed `ωNL = 163.4765 rad/s`), so `kΦ` remains exactly 1.4069 N·m/A at every row of the table below — the constant-flux machine has one torque constant, not a falling sequence.",
    "3. Torque constant: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A`, constant at every row (speed sags as `ω ∝ Eb`, so `T = Eb·Ia/ω` keeps `kΦ` fixed; dividing by one fixed speed would invent a falling `kΦ`).")
rep(CH09, """Reading the ladder: torque is exactly proportional to armature current — `T = kΦ·Ia` with `kΦ = 1.4069 N·m/A` constant at every row — because the speed at each row is the sagging speed `ω(Ia) = ωNL·Eb(Ia)/V`, not a fixed 157.0796 rad/s. Dividing `Eb·Ia` by one constant speed would invent a shrinking `kΦ` that the physics does not contain: as current rises, back EMF falls, speed falls in the same proportion (159.9227 rad/s at 25 A down to 154.9473 rad/s at 60 A), and the two falls cancel in `T = Eb·Ia/ω`. Torque ratios therefore equal current ratios exactly (`42.2079/35.1732 = 1.20`, `63.3118/42.2079 = 1.50`, `84.4158/63.3118 = 1.3333`). One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load. At fixed `Ia` the back EMF is still fixed by KVL through `Eb = V − Ia·Ra`; the weakened flux then raises the speed directly through `ω = Eb/(kΦ)` with a smaller `kΦ`, letting the speed sit slightly above the pure droop line — a small correction, not the structure of the table.
Voltage balance audits every row in one line — `V = Eb + IaRa` — which is how the table was built: state flux constancy, compute `Eb` and the sagging `ω`, then power and torque in that order.
Heating does not follow the same kindness: armature copper loss `Ia²Ra` grows quadratically along the ladder — `125 W` at 25 A, `180 W` at 30 A, `405 W` at 45 A and `720 W` at 60 A — so efficiency peaks mid-ladder and thermal limits, not torque linearity, bound overloads in practice. Series motors bend the same table the other way: doubled current gave torque ratio 3.20 under saturation (Example 9.15), the family contrast in one comparison. Near-linear through origin: shunt; bending quadratic over: series; saturated flattening: series at work or compound compromise.

Method summary for ladder questions: first declare the flux assumption (constant for a shunt machine at fixed field), then the back EMF from the voltage balance at the stated current, then the sagging speed from `ω ∝ Eb`, and only then developed power and torque from the energy identity. Reversing that order — torque before back EMF, or torque at a fixed speed — smuggles in a constant-speed assumption that the sagging back EMF contradicts. The copper-loss column climbs quadratically behind the torque column (`125 W` at 25 A to `720 W` at 60 A, from `Ia²Ra` with `Ra = 0.2 Ω`), so efficiency peaks somewhere mid-ladder where copper loss and the roughly fixed stray losses cross — the staged-losses audit in numbers. Continuous ratings sit near that efficiency peak, not at the thermal edge, and service-factor overloads spend the thermal margin the ladder's top rung has already priced.""",
"""Reading the ladder: torque is exactly proportional to current (`T = kΦ·Ia`; ratios 1.20 and 1.50 across the table) because `ω ∝ Eb` sags with the same fall that cuts `Eb`. Copper loss climbs against it — `Ia²Ra` = 125 W at 25 A to 720 W at 60 A — so efficiency peaks mid-ladder and thermal limits bound overloads. Method: declare flux constant, back EMF from `V − IaRa`, sagging speed from `ω ∝ Eb`, then power and torque. Armature reaction (flux weakening at heavy load) bends the top rows slightly off this line (Section 9.7.16).""")

# ---------------- CH10 ----------------
rep(CH10, "at light load; the boost is current-dependent in good drives, a fixed offset in cheap ones (over-fluxing at no load is the tell-tale).",
    "under heavy load at low frequency, scaled with current: the drop it cancels exists only when current flows, so a fixed boost over-fluxes the motor at light load and no load — good drives make boost current-dependent, cheap ones use a fixed offset and accept the light-load over-fluxing tell-tale.")
rep(CH10, "- **P10.14** Blocked-rotor test referred to primary: 100 V applied gives 40 A at 32° lag. Find the series impedance components. `[B]`",
    "- **P10.14** Blocked-rotor test referred to primary: 100 V per phase applied gives 40 A per phase at 32° lag. Find the series impedance components per phase. `[B]`")

# ---------------- CH11 ----------------
rep(CH11, "Numeric audit on Example 11.13: `Ef = 316.8912 V`, `δ = 17.6345°`, Xs = 8 Ω gives `P = (3×230×316.8912/8)·sin(17.6345°) = 8280 W`, matching `3·V·Re(Ia*) = 3 × 230 × 12` directly.",
    "Numeric audit on Example 11.13 (leading-pf duty): `Ef = 184.88 V`, `δ = 31.28°`, Xs = 8 Ω gives `P = (3×230×184.88/8)·sin(31.28°) = 8280 W`, matching `3·V·Re(Ia*) = 3 × 230 × 12` directly (leading current: `Re(Ia*)` still 12 A per phase).")

# ---------------- CH12 ----------------
rep(CH12, "Chapter map: Sections 12.0–12.4 (instruments, metering, protection, earthing) are core. Sections 12.5 onward (illumination photometry, tariffs, contractor estimating, power-plant survey) form the installations annex: examinable where a syllabus lists them, skippable without loss of the measurement thread — each annex section says so at its head.",
    "Chapter map: Sections 12.0–12.4 (instruments, metering, protection, earthing) are core. The installations annex is Sections 12.5–12.6 plus the illumination, tariff and estimating subsections of Section 12.7 (12.7.1, 12.7.2, 12.7.4, 12.7.11, 12.7.12, 12.7.14, 12.7.20): examinable where a syllabus lists them, skippable without loss of the measurement thread. The remaining Section 12.7 subsections — Ayrton shunt, accuracy class, multiplier, CT burden, DSO/ADC physics, protection — are core deep dives and are not annex material.")
rep(CH12, "Ifault = Vph/(Rsource + Rline + RPE (+ RB))",
    "Ifault = Vph/(Rsource + Rline + RPE)   (neutral-earthing resistance included in Rsource)")

# ---------------- APP A ----------------
rep(APPA, "Gain: A_v = -α·g_m·R_C = -(β/(β+1)) × 40×10^-3 × 2200 ≈ -88 for β ≫ 1 (exact α-corrected value -87.1 at β = 100; this example assumes β large enough that α ≈ 1 — Examples A.7 and A.17 price the correction)",
    "Gain: A_v = -g_m·R_C = -40×10^-3 × 2200 = -88 (equivalently -α·R_C/r_e' with r_e' = 25 mV/I_E: g_m already carries I_C, so no α factor multiplies g_m again — Examples A.7 and A.17 price the α correction on the r_e' form)")
rep(APPA, "(0.4904 against 0.4867 at 230 V on the same drop-inclusive basis)",
    "(0.4903 against 0.4867 at 230 V on the same drop-inclusive basis)")

# ---------------- APP B ----------------
rep(APPB, "**Circuit.** Two-source network of Section 2.1.2 / Worked Example 2.2 form: source1 → 2 Ω → node A; source2 → 1 Ω → node A; load decade box node A → ground. Measure Vth (load removed) and determine Rth by the half-voltage load or V–I slope method (never dead-short the terminals).",
    "**Circuit.** Two-source network of Section 2.1.2 / Worked Example 2.2 form: 12 V source → 200 Ω → node A; 6 V source → 100 Ω → node A, with a 100 Ω bleeder resistor wired directly across the 6 V supply terminals (see Parts); load decade box node A → ground. Measure Vth (load removed) and determine Rth by the half-voltage load or V–I slope method (never dead-short the terminals).")
rep(APPB, "ammeter 0–200 mA (bench branch currents stay at or below the 120 mA Norton value); voltmeter 0–20 V.",
    "ammeter 0–200 mA (bench branch currents stay at or below the 120 mA Norton value); voltmeter 0–20 V; bleeder 100 Ω/1 W across the 6 V terminals (draws 60 mA at all times, so the 6 V supply stays net-sourcing: worst back-feed demand with load removed is (8−6)/100 = 20 mA into its arm, against 60 mA bleeder draw — a 1-quadrant supply is never asked to sink current).")
rep(APPB, "**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all.",
    "**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all. Verify the bleeder is wired before energising: without it, open-circuit measurement back-feeds about 20 mA into the 6 V supply (the L2 precaution).")
rep(APPB, "**Problem:** L2 node currents measured: entering 1.20 A and 0.85 A; leaving 2.04 A. Find the KCL residual current at the node.",
    "**Problem:** L2 node A currents measured (redesigned milliampere board): supply arm entering 89.1 mA; 100 Ω arm leaving 77.9 mA; A–B arm leaving 11.0 mA. Find the KCL residual current at node A.")
rep(APPB, "1. KCL residual: `(1.20 + 0.85) − 2.04 = 0.01 A`.",
    "1. KCL residual: `89.1 − 77.9 − 11.0 = 0.2 mA`.")
rep(APPB, "2. Relative residual: `0.01/2.04 × 100 = 0.4902%`.",
    "2. Relative residual: `0.2/89.1 × 100 = 0.22%`.")

for name, text in TEXTS.items():
    (ROOT / name).write_text(text, encoding="utf-8")
    print("wrote", name)
print("70 DONE")


