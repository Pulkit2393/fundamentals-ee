"""78 — Deep-dive reduction toward 35-40% vs the pre-series HEAD baseline
(33,102 deep-dive words / 104 examples): delete 13 remaining clone drills,
compact ~38 retained deep-dive worked examples to problem+answer+check
(headings and numbers preserved so references/index stay valid), delete 11
prose-only recap subsections, trim Ex5.11, repair every dangling reference,
regenerate the draft index. Canonical first-occurrence and synthesis
examples (3.11, 4.19, 4.24, 4.25, 5.9, 9.14, 11.9) stay full."""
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
    assert t.count(old) == count, (name, old[:90], t.count(old))
    TEXTS[name] = t.replace(old, new)

def block_bounds(lines, start):
    cands = [i for i in range(start + 1, len(lines))
             if lines[i].startswith("#") or lines[i].startswith("**Worked Example")]
    return cands[0] if cands else len(lines)

def delete_example(fname, exn):
    lines = load(fname).splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(f"**Worked Example {exn} —"))
    h = max(i for i in range(start) if lines[i].startswith("#"))
    prose = " ".join(l.strip() for l in lines[h + 1:start] if l.strip())
    e = block_bounds(lines, start)
    n_ex_in_block = sum(1 for l in lines[h:e] if l.startswith("**Worked Example"))
    if len(prose) < 120 and n_ex_in_block == 1:
        del lines[h:e]
    else:
        del lines[start:e]
    TEXTS[fname] = "\n".join(lines) + "\n"
    print(f"deleted Ex{exn} in {fname[:26]}")

def delete_section(fname, heading_prefix):
    lines = load(fname).splitlines()
    s = next(i for i, l in enumerate(lines) if l.startswith(heading_prefix))
    e = block_bounds(lines, s)
    del lines[s:e]
    TEXTS[fname] = "\n".join(lines) + "\n"
    print(f"deleted section {heading_prefix} in {fname[:26]}")

def compact(fname, exn, title, problem, answer, check):
    lines = load(fname).splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(f"**Worked Example {exn} —"))
    e = block_bounds(lines, start)
    new = [f"**Worked Example {exn} — {title} (compact drill).**", "",
           f"**Problem:** {problem}", "",
           f"**Answer:** {answer}", "",
           f"**Engineering check:** {check}"]
    lines[start:e] = new
    TEXTS[fname] = "\n".join(lines) + "\n"
    print(f"compacted Ex{exn} in {fname[:26]}")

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

# ---- Deletions (13 clone drills) ----
delete_example(CH00, "0.16")
rep(CH00, "(Chapter 1, Section 1.5.1 works the basic two-mesh pattern; Worked Example 0.16 below works three unknowns)",
    "(Chapter 1, Section 1.5.1 works the basic two-mesh pattern; Section 0.5.2 works the 3×3 elimination)")
delete_example(CH01, "1.12")
delete_example(CH02, "2.10")
delete_example(CH03, "3.14")
rep(APPB, "Quote settling as 5τ (99.33 percent) by default (Worked Example 3.14; Section 3.6.12).",
    "Quote settling as 5τ (99.33 percent) by default (Worked Example 3.3; Section 3.6.12).")
rep(CH03, "(τ = 0.05 s; Worked Example 3.14 values, not an App. B bench)",
    "(τ = 0.05 s; illustrative values, not an App. B bench)")
delete_example(CH04, "4.8")
delete_example(CH05, "5.13")
rep(CH05, "(Worked Example 5.13's numbers)", "(Worked Example 5.9's numbers)")
for ex in ("8.9", "8.10", "8.22"):
    delete_example(CH08, ex)
rep(CH08, "The Example 8.10 unit at 8 percent passes about 12.5 times rated current into a bolted LV fault.",
    "An 8-percent-impedance unit passes about 12.5 times rated current into a bolted LV fault.")
rep(CH08, "5. Three-phase counterpart currents divide by √3 (Example 8.10).",
    "5. Three-phase counterpart currents divide by √3 (Example 8.18 basis).")
rep(CH08, "**Problem:** 100 kVA unit of Example 8.10: LV full-load current 144.3376 A at 400 V, transformer impedance 8 percent.",
    "**Problem:** 100 kVA unit: LV full-load current 144.3376 A at 400 V, transformer impedance 8 percent.")
rep(CH08, "(against 1804.22 A for the transformer alone, Example 8.10 step 6 — always state whether source impedance is inside the figure)",
    "(against 1804.22 A for the transformer alone — always state whether source impedance is inside the figure)")
delete_example(CH10, "10.12")
delete_example(CH12, "12.13")
delete_example(CH12, "12.14")
delete_example(APPA, "A.8")
rep(APPA, "scaling amplifier (Example A.8 gains)", "scaling amplifier (Example A.6 gains)")

# ---- Prose-only recap sections deleted (11) ----
delete_section(CH00, "### 0.11.6")
delete_section(CH00, "### 0.11.7")
delete_section(CH03, "### 3.6.9")
delete_section(CH04, "### 4.8.17")
delete_section(CH04, "### 4.8.18")
delete_section(CH05, "### 5.6.13")
delete_section(CH06, "### 6.7.1")
delete_section(CH07, "### 7.7.15")
delete_section(CH09, "### 9.7.11")
delete_section(CH10, "### 10.8.5")
delete_section(CH10, "### 10.8.14")

# ---- Compactions (heading + problem + answer + check retained) ----
compact(CH01, "1.11", "mixed reduction",
 "A 10 Ω resistor on a 100 V supply feeds a parallel pair of 20 Ω resistors. Find total resistance, supply current and voltage across the pair.",
 "`20 ∥ 20 = 10 Ω`; total `20 Ω`; supply current `5 A`; pair voltage `50 V` (each branch 2.5 A, drops sum to 100 V).",
 "Reduction first, currents second.")
compact(CH01, "1.14", "mesh currents",
 "Two meshes share 2 Ω. Mesh 1: 4 Ω own + 2 Ω shared, 24 V. Mesh 2: 6 Ω own + 2 Ω shared, 12 V aiding same circulation. Find I1, I2.",
 "`6I1 − 2I2 = 24`, `−2I1 + 8I2 = 12` → `I1 = 4.9091 A`, `I2 = 2.7273 A`; shared current `2.1818 A`. Opposing 12 V source: `I2 = −0.5455 A` (sign = true direction reversed).",
 "Chapter 2 systematises this with matrices.")
compact(CH02, "2.12", "open-circuit tests",
 "Network measures `Z11 = 40 Ω`, `Z21 = 20 Ω` with output open, `I1 = 0.5 A`. Find V1, V2, and test reciprocity. Terminated variant: T-network 2–3–5 Ω (`Z11 = 5`, `Z21 = 3`, `Z22 = 8` Ω) in 6 Ω load at 24 V.",
 "`V1 = 20 V`, `V2 = 10 V`; reciprocity `Z12 = Z21`. Terminated: `Zin = 4.3571 Ω`, gain `0.2951` (open-circuit gain `0.6`), `I1 = 5.5082 A`, `V2 = 7.0820 V`.",
 "Loads change both input impedance and gain; quote the termination with every two-port figure.")
compact(CH03, "3.7", "inductor discharge",
 "`L = 0.5 H`, `R = 10 Ω`, initial current 3 A, source removed at t = 0. Find τ and i(t).",
 "`τ = 0.05 s`; `i(t) = 3e^(−t/0.05) A` (1.1036 A at one τ); `vL(0+) = −iR = −30 V` passive sign (inductor supplying).",
 "State the reference direction before the sign.")
compact(CH04, "4.20", "three shapes, one peak each",
 "Sine, square and triangular waves all peak at 311 V. Find RMS of each.",
 "Sine `219.91 V`; square `311 V`; triangular `179.56 V`. Form factors 1.1107 / 1.00 / 1.1547 — same peak, different heating.",
 "Meters and fuses see RMS, not peak.")
compact(CH04, "4.23", "add two phasors honestly",
 "Add `10∠30°` and `5∠−60°`.",
 "`(8.6603 + j5) + (2.50 − j4.3301) = 11.1803∠3.4349°`. Components add; angles never average.",
 "Subtraction flips the second phasor 180° first.")
compact(CH04, "4.9", "capacitor alone on mains",
 "`C = 10 µF` across 230 V, 50 Hz (`XC = 318.3099 Ω`). Find branch current and reactive power.",
 "`I = 0.7226 A` leading 90°; `P = 0`, `Q = 166.19 var` capacitive. In series with 100 Ω the lead falls to 72.5594°.",
 "Point of `(100 − j318.3099) Ω` against the pure-capacitor 90° reference.")
compact(CH05, "5.7", "pulsation envelope",
 "Load of Worked Example 5.1: average power 120 W. Find peak and minimum instantaneous power.",
 "`p(t) = P + |S|cos(2ωt − φs)` with `|S| = 200 VA`: peak `320.0 W`, minimum `−80.0 W` (energy returns to source part-cycle).",
 "Extrema sit symmetric about the average: 120 ± 200.")
compact(CH05, "5.8", "half-power frequencies locate the edges",
 "Series branch of Worked Example 5.9: `f0 = 100 Hz`, `Δf = 15.9155 Hz`. Find f1, f2 and Q0.",
 "Exact roots `ω1,2 = ∓50 + √(50² + 628.3185²)`: `f1 = 92.3584 Hz`, `f2 = 108.2739 Hz` (arithmetic shortcut errs by 0.32 Hz); `Q0 = 6.2832`.",
 "Current at f1/f2 is 0.7071 of resonant peak (App. B L7 sweeps these edges).")
compact(CH05, "5.10", "branch current in the Worked Example 5.11 tank",
 "Tank of Example 5.11 (`L = 0.1 H`, `R = 10 Ω`, `C = 25.3303 µF`) at 230 V, `fp = 98.73 Hz`. Find coil/capacitor branch currents and ratios to line current.",
 "Coil `3.6606 A` (ratio `Q0 = 6.2832`); capacitor `3.6139 A` (ratio `√(Q0² − 1) = 6.2031`); line `0.5826 A`.",
 "Size tank components by branch current, never line current.")
compact(CH05, "5.12", "parallel tank line current",
 "Tank of Worked Example 5.11 (`Rd = 394.7841 Ω`). Line current at 230 V at fp, contrasted with 100 Hz; branch currents at 100 V.",
 "At fp: `0.5826 A` in phase (unity pf, not minimum — `fm = 99.98 Hz` gives `0.5754 A`); at 100 Hz `Z = 394.784 − j62.832 Ω`. At 100 V/fp: coil `1.5915 A`, capacitor `1.5713 A`, line `0.2533 A`; circulation ratio `Q0 = 6.2832`. Vars at 230 V ≈ 842 vs 831, leaving 134 W loss.",
 "Unity pf (fp) and minimum current (fm) are different frequencies.")
compact(CH05, "5.14", "selectivity design: choosing R",
 "Pass 100 Hz but halve current at 130 Hz (series branch of Example 5.9 elements). Find largest R and resulting Q0.",
 "At 130 Hz net `X = 33.3492 Ω`; halving needs `X² = 3R²` → `Rmax = 19.2542 Ω`; `Q0 = 3.2633`, fractional bandwidth 30.6%.",
 "Audit: `|Z(130)| = 38.5084 Ω = 2R` exactly halved.")
# Ex5.11 trimmed: proof skeleton retained, prose steps compressed.
lines = load(CH05).splitlines()
s = next(i for i, l in enumerate(lines) if l.startswith("**Worked Example 5.11 —"))
e = block_bounds(lines, s)
lines[s:e] = [
 "**Worked Example 5.11 — dynamic resistance of a practical tank.**", "",
 "**Problem:** Coil `L = 0.1 H` with series loss `R = 10 Ω` parallels `C = 25.3303 µF`, across 10 V. Find unity-pf anti-resonance `fp`, exact `Rd` there, `Q0` and bandwidth.", "",
 """**Solution:**
1. Tank admittance `Y = 1/(R + jωL) + jωC`. `Im(Y) = 0` gives `ωp² = 1/(LC) − (R/L)²` (`fp = 98.73 Hz`). There `Re(Y) = R/(R² + ωp²L²) = RC/L` exactly (the `R²` terms cancel: `ωp²L² = L/C − R²`), so `Z(jωp) = Rd = L/(RC) = 394.7841 Ω`, purely resistive, no approximation.
2. At fp line current is `V/Rd` (25.33 mA at 10 V) in phase — not minimal: `|Z|` peaks at `fm = 99.98 Hz` (`|Z| = 399.75 Ω`, 25.02 mA). Keep `fp` (unity pf), `fm` (max |Z|) and `f0` (lossless) apart. `Q0 = ω0L/R = 6.2832`; `Δf ≈ fp/Q0 = 15.71 Hz`.
3. Branch currents at fp (10 V): coil `10/62.8319 = 159.2 mA` (`Q0 × Iline`); capacitor `10·ωp·C = 157.1 mA` (`√(Q0²−1) × Iline`).
4. At `f0 = 100 Hz`: `Z = 394.784 − j62.832 Ω` — `Re(Z) = Rd` but net capacitive (9.04° lead).""", "",
 "**Engineering check:** Cross-check `Rd = Q0·ω0L = (ω0L)²/R` ties Rd, Q0 and bandwidth together. ✓", ""]
TEXTS[CH05] = "\n".join(lines) + "\n"
print("trimmed Ex5.11")

compact(CH06, "6.6", "per-phase reduction",
 "400 V line, star load, `Z = 16 + j12 Ω` per phase. Find phase voltage, phase current, total power.",
 "`Vph = 230.9401 V`; `Iph = IL = 11.547 A`; `P = 6400 W`, `Q = 4800 var`, `S = 8000 VA` (line-formula cross-check agrees).",
 "Every balanced problem reduces to one phase, then ×3.")
compact(CH06, "6.8", "readings from power and pf",
 "Balanced load absorbs 6.4 kW at pf 0.8 lagging (tanφ = 0.75). Find W1, W2.",
 "`W1 + W2 = 6400 W`; `W2 − W1 = P·tanφ/√3 = 2771.2813 W` → `W2 = 4585.6406 W`, `W1 = 1814.3594 W`. At pf 0.5, W1 = 0; below 0.5 lagging W1 reads negative (reverse leads, subtract magnitude). `tanφ = √3(W2−W1)/(W1+W2)` recovers pf with no voltage measurement.",
 "Four-wire unbalanced loads need three wattmeters; two-wattmeter sums still total three-wire unbalanced power.")
compact(CH06, "6.9", "two transformers carry three-phase load",
 "Closed-delta 100 kVA bank loses one transformer. Open-delta capacity and per-unit real powers at 0.8 lagging pf.",
 "Capacity `100/√3 = 57.735 kVA`. Each surviving unit (33.3333 kVA) delivers `33.3333·cos(30° ± φ)`: at φ = 36.87°, `13.09 kW` and `33.09 kW`, total `46.19 kW`.",
 "State the 0.577 factor and emergency-duty limitation together.")
compact(CH06, "6.13", "branch versus line heating",
 "Delta `Z = 15 + j20 Ω`/branch at 400 V lines. Branch/line currents and powers; then one branch fused open.",
 "Balanced: branch `16 A`, `3840 W`/branch, total `11520 W`, line `27.713 A`. One branch open: total `7680 W`; common line stays `27.713 A`, other lines `16 A` (balance-based protection from total power reads only 13.86 A). Star reconnect: one-third power.",
 "Cables heat by line current, windings by branch current.")
compact(CH07, "7.6", "air gap dominates",
 "`N = 200`, core area `5×10⁻⁴ m²`, 1 mm gap. Estimate L and B at 1 A (iron neglected).",
 "`ℛgap = 1.5915×10⁶ A-t/Wb`; `L = N²/ℛ = 0.0251 H`; `Φ = 1.2566×10⁻⁴ Wb`; `B = 0.2513 T` (below saturation — linear estimate holds).",
 "Gaps linearise cores and park the stored energy (flyback).")
compact(CH07, "7.10", "gap energy two ways",
 "Gapped core of Example 7.6 (`B = 0.2513 T`, gap volume `5×10⁻⁷ m³`). Gap stored energy two ways.",
 "`B²/(2μ0) = 25132 J/m³` → `0.0126 J`; circuit route `½LI² = 0.0126 J` ✓.",
 "Energy-storage inductors are gap-volume designs.")
compact(CH07, "7.17", "when linear L lies",
 "Series path `Φ = 0.001 Wb`, `A = 5×10⁻⁴ m²`, `N = 200`, 1 mm gap. Find B and judge saturation.",
 "`B = 2 T` — at the electrical-steel knee (1.8–2.0 T); linear `L = 0.0251 H` overstates incremental inductance. Remedies: larger area, wider gap share, less NI.",
 "Always close magnetic designs with the B-versus-knee comparison.")
compact(CH08, "8.20", "separations from nameplate tests",
 "4000 VA, 400/400 V. OC at 400 V: `I0 = 1.50 A`, `P0 = 120 W`. SC at 10 A: `Vsc = 40 V`, `Psc = 200 W`. Find R% and X%.",
 "`Rc = 1333.33 Ω`; vector split `Iw = 0.3 A`, `Im = 1.4697 A` → `Xm = 272.17 Ω` (crude V/I0 understates 2%). SC: `Zeq = 4 Ω`, `Req = 2 Ω`, `Xeq = 3.4641 Ω` → `%Z = 10`, `R% = 5`, `X% = 8.6603`.",
 "Quote the vector-subtraction Xm, not V/I0.")
compact(CH08, "8.15", "fifty kilovolt-amperes, one phase",
 "50 kVA, 400/230 V single-phase, 6% impedance. Full-load currents and prospective short-circuit current.",
 "`I1 = 125 A`, `I2 = 217.3913 A`; prospective SC `217.3913/0.06 = 3623.1883 A`. Ratio check `217.3913/125 = 400/230` ✓.",
 "State phase count before quoting any rating current.")
compact(CH08, "8.18", "eight percent impedance unit",
 "100 kVA, 144.3376 A LV full-load at 400 V, 8% transformer impedance plus 2% source impedance (common base). Prospective fault current and bracing relief.",
 "Total 10% → `1443.38 A` (1804.22 A transformer alone). Force `∝ I²`: relief `1 − (1443.38/1804.22)² = 36.0%`.",
 "Quote the impedance basis with every fault figure.")
compact(CH09, "9.11", "why series speed collapses under load",
 "Unsaturated series motor: A: Ia = 20 A, Φ ∝ 1, Eb = 200 V. B: Ia = 40 A, Φ ∝ 2, Eb = 190 V. Speed and torque ratios.",
 "`N ∝ Eb/Φ`: ratio `95/200 = 0.475` (doubling current roughly halves speed); `T ∝ Φ·Ia` ratio `4` unsaturated. Saturation softens both; never run series motors unloaded.",
 "State `T ∝ Ia²` and `N ∝ Eb/Φ` before numbers.")
compact(CH09, "9.15", "flux stops doubling",
 "Series motor: Φ = 1 at 20 A, Φ = 1.60 at 40 A (saturated). Torque ratio.",
 "`T2/T1 = (1.60 × 40)/(1 × 20) = 3.20` (square law promised 4; saturation trims it).",
 "State the saturation assumption explicitly in every such answer.")
compact(CH10, "10.6", "where gap power goes",
 "6-pole 50 Hz, slip 0.03, `Pg = 7.5 kW`; stator loss 1000 W, friction/windage 275 W. Rotor Cu, developed/shaft power, η, torque.",
 "Rotor Cu `225 W`; `Pm = 7275 W`; `T = Pg/ωs = 71.6197 N·m`; shaft `7000 W` from `8500 W` in → `η = 82.35%`.",
 "Price each chain deduction from the data; never net in advance.")
compact(CH10, "10.7", "starter arithmetic",
 "FL line current 24 A (delta), DOL ≈ 6× = 144 A on 400 V. DOL vs star line currents, kVA, torque.",
 "Star line `48 A` (2× FL); kVA: DOL `99.77`, star `33.26`; starting torque `1/3` of DOL. Changeover ≈70% speed.",
 "State 1/3 ratios with both current and torque.")
compact(CH10, "10.14", "V/f scaling below base",
 "4-pole drive at 40 Hz, slip 0.04. Synchronous/shaft speed, rotor frequency, flux/torque; low-frequency boost and above-base behaviour.",
 "`Ns = 1200 rpm`, shaft `1152 rpm`, rotor `1.60 Hz`; flux held by V/f (fan power ×0.512). Stator IR drop does not scale with f — boost `≈ I·R1` under heavy load at low f (fixed boost over-fluxes at small current). Above base: flux `∝ 1/f`, breakdown torque `∝ (V/f)²` (constant-power region).",
 "V/f is a below-base-speed law only.")
compact(CH11, "11.6", "fixed 5 kW shaft load, varying excitation",
 "230 V single-phase equivalent, 5000 W input. Armature current at unity, 0.8 lagging, 0.8 leading pf.",
 "Unity `21.7391 A` (minimum); 0.8 lagging `27.1739 A`, Q = +3750 var absorbed; 0.8 leading `27.1739 A`, Qabs = −3750 var (supplies lagging var to bus).",
 "Current vs field current traces the V (Section 11.4.7).")
compact(CH11, "11.12", "margin at thirty degrees",
 "Pull-out `12100.7094 W` at δ = 90°; operating point δ = 30° at `6050.3547 W`. Margin factor.",
 "`12100.7094/6050.3547 = 2` — doubling load from this point reaches pull-out exactly; excitation boost raises pull-out with Ef.",
 "Steady margin 2× is the healthy selection zone.")
compact(CH11, "11.13", "eight ohms of synchronous reactance",
 "`V = 230∠0° V`, `I = 15∠+36.8699° A` (0.8 leading), `Xs = 8 Ω`. Ef and δ; contrast lagging.",
 "`Ef = 158 + j96 = 184.88∠31.28° V` (< V, underexcited); check `P = 2760 W`/phase. Lagging inflates Ef above V instead.",
 "Leading pf deflates Ef below terminal voltage.")
compact(CH11, "11.14", "pf 0.9 leading duty",
 "Three-phase motor, 9200 W, 400 V line, pf 0.9 leading. Line current and absorbed Q; unity-pf comparison.",
 "`I = 14.7545 A`; `Qabs = −4455.76 var` (supplies 4.46 kvar lagging to bus). Unity pf: `13.2791 A` — var support costs +11% current, +23% I²R heating.",
 "V-curve right arm: fixed kW, excitation past unity minimum.")
compact(CH12, "12.11", "Ayrton multi-range shunt",
 "`Rm = 50 Ω`, `Ig = 1 mA`. Two-range Ayrton shunt 10 A / 100 A: sections and worst dissipations.",
 "`r1 + r2 = 0.0050005 Ω`, `r1 = 0.00050005 Ω`, `r2 = 0.00450045 Ω`. Worst: r1 `5.0004 W` on 100 A range (10 W class); r2 `0.45 W` on 10 A range.",
 "Each range sends exactly 1 part in 10⁴ (10 A) / 10⁵ (100 A) to the movement.")
compact(CH12, "12.22", "burden budget",
 "CT secondary rated 5 A, burden class 10 VA. Permissible secondary loop impedance.",
 "`Zloop = 10/5² = 0.40 Ω` covering meter + both lead runs + joints; long thin leads are the usual culprit.",
 "Never open-circuit a CT in service (Section 12.5.1 clinic).")
compact(CH12, "12.24", "reading a 200:1 CT",
 "CT 1000/5 (ratio 200), 10 VA class. Secondary current at 600 A primary; permissible loop impedance.",
 "`600/200 = 3 A`; loop budget `10/25 = 0.40 Ω` (absorbs only 3.6 VA at 3 A, but permissible impedance does not rise).",
 "Protection cores serve 10–20× multiples; metering cores serve load currents.")
compact(CH12, "12.15", "installed lumens from target lux",
 "Target 200 lux on 20 m², UF 0.6, MF 0.8. Installed lumens.",
 "Plane lumens `4000`; installed `4000/(0.6×0.8) = 8333.33 lm` (eight 1100-lm lamps = 8800 lm with margin).",
 "Lighting design is photometry plus ergonomics, not bulb shopping.")
compact(CH12, "12.27", "cosine law at four metres",
 "Source 400 cd, bench point at 4 m, 45° off normal. Illuminance.",
 "Normal `400/16 = 25 lux`; oblique `25cos45° = 17.6777 lux` (photometric files encode distance + cosine per direction).",
 "Uniformity fails first at edges where cosine and distance compound.")
compact(APPA, "A.23", "divider bias point",
 "12 V, divider 47k/10k, `RE = 1 kΩ`, β = 100, VBE = 0.7 V. Loaded VB, IB, IC.",
 "`VB,th = 2.1053 V` behind `Rth = 8.2456 kΩ`; `IB = 12.8633 µA`, `IC = 1.2863 mA`, `IE = 1.2992 mA`; `VB = 1.9992 V` (5% droop). Standing divider current 210.5 µA ≈ 16×IB — stiff.",
 "Divider stiffness is the design lesson.")
compact(APPA, "A.10", "ripple sizing",
 "Full-wave, load 100 mA, reservoir 470 µF (ripple at 100 Hz). Peak-to-peak ripple.",
 "`Vr(pp) = I/(2fC) = 2.1277 V`; DC ≈ peak − Vr/2. Halve ripple by doubling C or halving I; capacitor ripple-current rating often binds first.",
 "Capacitor size is set by load current and allowable ripple, in that order.")
compact(APPA, "A.16", "bias stiffness check",
 "Divider bias of Example A.23 (`VB,th = 2.1053 V`, `Rth = 8.2456 kΩ`, `RE = 1 kΩ`), β = 50/100/200. IB, IC, VB each; judge stiffness.",
 "IC = 1.186 / 1.2863 / 1.3432 mA (−7.8% / +4.4% across 4:1 β spread) while IB moves 23.72 / 12.86 / 6.72 µA (3.5-fold); VB = 1.9097 / 1.9992 / 2.0499 V.",
 "Stiff divider absorbs β variation into the base loop — the design intent.")
compact(APPA, "A.17", "base input resistance, bypassed versus not",
 "β = 100, `re' = 25 Ω`, RC = 2.2 kΩ, divider 47k/10k, source 10 kΩ, RE = 470 Ω. Rin(base) and gain bypassed vs unbypassed; stage Rin and delivered fractions.",
 "Bypassed: `Rin(base) = (β+1)re' = 2525 Ω`, `Av = −87.13`. Unbypassed: `49995 Ω`, `Av = −4.40`. Stage (divider ∥ base): `1.9331 kΩ` / `7.0782 kΩ`; delivered from 10 kΩ source: 16.20% / 41.45%.",
 "Rin(base) and Av share the `(re' + RE)` term — spot it and algebra halves.")
compact(APPA, "A.18", "ripple quality numbers",
 "Bridge (no filter) on 110 V rms, 1.4 V total diode drop. Vdc and ripple factor (conduction-angle integral).",
 "`θ0 = sin⁻¹(1.4/155.5635) = 0.00900 rad`; `Vdc = 97.6388 V`, `Vrms = 108.7412 V`, ripple factor `0.4903` (half-wave 1.2114; ideal-diode 0.4834 — fixed drops coarsen the ratio at lower voltage).",
 "State the ripple-factor definition with every quoted figure.")
compact(APPA, "A.19", "two inputs, one output",
 "Summer: `RF = 10 kΩ`; V1 = 1 V via 10 kΩ, V2 = 2 V via 20 kΩ. Output voltage.",
 "`Vout = −(10/10)(1) − (10/20)(2) = −2 V` by superposition at the virtual earth; rails ±12 V class clip at ~6× these inputs.",
 "Scaling summers weight channels by resistor ratios.")
compact(APPA, "A.22", "buffer delivering load current",
 "Follower (`Vin = 3.30 V`) loaded with `RL = 1 kΩ`. Load current and op-amp output current.",
 "`Iload = 3.30 mA` from the op-amp output (input side still supplies only leakage-class currents); output dissipation ≈0.0287 W on ±12 V rails.",
 "The buffer's purpose, quantified: current from the output stage, not the sensor.")

# ---- Regenerate draft index ----
def compress(nums):
    runs, start, prev = [], None, None
    for n in nums + [None]:
        if start is None:
            start = prev = n
        elif n is not None and n == prev + 1:
            prev = n
        else:
            runs.append((start, prev)); start = prev = n
    out = []
    for a, b in runs:
        if a is None: continue
        out.append(f"{a}–{b}" if b - a >= 2 else (f"{a}" if a == b else f"{a}, {b}"))
    return ", ".join(out)

def segment(fname, label, prefix):
    text = TEXTS.get(fname) or (ROOT / fname).read_text(encoding="utf-8")
    nums = sorted({int(m.group(1)) for m in re.finditer(r"Worked Example " + prefix + r"\.(\d+) —", text)})
    listed = ", ".join(f"{prefix}.{p}" if "–" not in p else f"{prefix}.{p.split('–')[0]}–{prefix}.{p.split('–')[1]}" for p in compress(nums).split(", ")) if nums else "(none)"
    return f"{label}: Worked Examples {listed} ({len(nums)})."

FILES = {0:"MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",1:"FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",2:"DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",3:"ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",4:"SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",5:"AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",6:"POLYPHASE_THREE_PHASE_CIRCUITS.md",7:"MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",8:"SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",9:"ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",10:"THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",11:"SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",12:"ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"}
segs = [segment(f"CH{i:02d}_" + FILES[i], f"CH{i:02d}", str(i)) for i in range(13)]
segs.append(segment(APPA, "Appendix A", "A"))
segs.append(segment(APPB, "Appendix B", "B"))
segs.append("Appendix C: QC1–QC13 (13).")
new_index = " ".join(segs)
t = load(APPC)
t2, n = re.subn(r"^CH00: Worked Examples.*$", new_index, t, count=1, flags=re.M)
assert n == 1
TEXTS[APPC] = t2
print("NEW INDEX:\n" + new_index)

for name, text in TEXTS.items():
    (ROOT / name).write_text(text, encoding="utf-8")
    print("wrote", name)
print("78 DONE")


