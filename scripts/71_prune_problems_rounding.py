"""71 — V3 pass: bounded Deep-Dive prune (delete Ch10 Ex10.11 slip-split
drill, Ch11 Ex11.11 duplicate Ef drill, AppA ExA.13 trivial PIV drill),
AppC rounding enforcement (named 7-8 figure answers rounded; every exact
integer-valued .0000 stripped), PA.15 synced to (beta+1), P10.14 answer
rounded per-phase, two synthesis problems per chapter Ch0-Ch12 with
independently verified AppC answers, draft index regenerated."""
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

def del_span(name, start, end_keep):
    t = load(name)
    pat = re.escape(start) + r".*?" + re.escape(end_keep)
    t2, n = re.subn(pat, end_keep, t, count=1, flags=re.S)
    assert n == 1, (name, start[:60], n)
    TEXTS[name] = t2
    print("deleted span in", name, "->", end_keep[:40])

CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
APPA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
APPC = "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"

# ---- Prune duplicate drills ----
del_span(CH10, "### 10.8.15 Mid-size gap-power split", "### 10.8.16")
rep(CH10, "**Problem:** Example 10.11 results: `Pg = 15000 W`, `T = 95.493 N·m`, shaft speed 1440 rpm. Find the torque by both routes (Pg/ωs and Pm/ωr) and compare.",
    "**Problem:** A 4-pole 50 Hz drive develops `Pg = 15000 W` at slip 0.04 (`T = Pg/ωs = 95.493 N·m`, shaft speed 1440 rpm). Find the torque by both routes (Pg/ωs and Pm/ωr) and compare.")
del_span(CH11, "### 11.4.21 Synchronous reactance drop", "### 11.4.22")
del_span(APPA, "**Worked Example A.13 — peak inverse voltage in the bridge example.**", "### A.5.21")

# ---- AppC rounding: named egregious answers first ----
rep(APPC, "- **P7.11**: 994718.3943 A-t/Wb", "- **P7.11**: ℛ ≈ 9.9×10⁵ A-t/Wb")
rep(APPC, "2. Substitution: `0.3/(μ0×800×3×10⁻⁴) = 994718.3943 A-t/Wb`",
    "2. Substitution: `0.3/(μ0×800×3×10⁻⁴) = 9.95×10⁵ ≈ 9.9×10⁵ A-t/Wb`")
rep(APPC, "- **P7.12**: 71428.5714 A-t/Wb", "- **P7.12**: Req ≈ 7.14×10⁴ A-t/Wb")
rep(APPC, "2. Substitution: `Req = 1/(1/100000 + 1/250000) = 71428.5714 A-t/Wb`",
    "2. Substitution: `Req = 1/(1/100000 + 1/250000) = 71400 ≈ 7.14×10⁴ A-t/Wb`")
rep(APPC, "`ℛi = 795774.7155`, `ℛg = 994718.3943`; `L = 62500/1790493.1098 = 0.0349066 H`",
    "`ℛi = 7.96×10⁵`, `ℛg = 9.95×10⁵`; `L = 62500/1790493 ≈ 0.0349 H`")
rep(APPC, "- **P7.15**: H_gap = 795774.7155 A/m (gap dominates mmf)",
    "- **P7.15**: H_gap ≈ 7.96×10⁵ A/m (gap dominates mmf)")
rep(APPC, "2. Substitution: `H = 1/(4π×10^-7) = 795774.7155 A/m`",
    "2. Substitution: `H = 1/(4π×10^-7) = 7.96×10⁵ A/m`")
rep(APPC, "- **P11.17**: 200.0 steps/rev", "- **P11.17**: 200 steps/rev (exact)")
rep(APPC, "`360/1.8 = 200.0 steps/rev`", "`360/1.8 = 200 steps/rev`")
# PA.15 synced to (beta+1) per Example A.17; P10.14 rounded per-phase.
rep(APPC, """- **PA.15**: 7068.2060 Ω (approx 7.0682 kΩ)
1. Formula: `Rin(base) = β(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2`.
2. Substitution: `Rin(base) = 100×(25 + 470) = 49500 Ω`; `49500 ∥ 8245.6140 Ω = 7068.2060 Ω`""",
"""- **PA.15**: 7078 Ω (7.08 kΩ)
1. Formula: `Rin(base) = (β+1)(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2` (Example A.17).
2. Substitution: `Rin(base) = 101×(25 + 470) = 49995 Ω`; `49995 ∥ 8245.6 Ω = 7078 Ω`""")
rep(APPC, "- **P10.14**: Zbr = 2.5000∠+32.0000° Ω (Req = 2.1201 Ω, Xeq = 1.3248 Ω)",
    "- **P10.14**: Zbr = 2.50∠32° Ω per phase (Req = 2.12 Ω, Xeq = 1.32 Ω)")
rep(APPC, "`Req = 2.5cos32° = 2.1201 Ω`, `Xeq = 2.5sin32° = 1.3248 Ω`",
    "`Req = 2.5cos32° = 2.12 Ω`, `Xeq = 2.5sin32° = 1.32 Ω`")
# Every remaining exact-integer .0000 stripped (value unchanged).
t = load(APPC)
t2, n = re.subn(r"(\d+)\.0000(?!\d)", r"\1", t)
print(f"stripped {n} exact-integer .0000 tokens in AppC")
TEXTS[APPC] = t2

# ---- Synthesis problems: (file, next AppC heading, [(pid, stem, head, formula, subst)]) ----
PROBLEMS = {
0: ("CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md", "### Chapter 1 problems", [
 ("P0.20", "For `A = [[0, 1], [−2, −3]]`: write the transpose, `det(A)`, and the eigenvalues from `det(sI − A) = 0`. `[C]`",
  "transpose [[0, −2], [1, −3]]; det = 2; eigenvalues −1, −2",
  "Formula: `det(sI − A) = s² − (trace A)s + det A`.",
  "Substitution: trace `= −3`, det `= 0×(−3) − 1×(−2) = 2`; `s² + 3s + 2 = 0` gives `s = −1, −2`"),
 ("P0.21", "A load factor `x` is 0.2 for half the day and 0.8 for the other half. Compute `⟨x⟩`, `⟨x⟩²` and `⟨x²⟩`, and state which enters average `I²R` copper loss. `[C]`",
  "⟨x⟩ = 0.50, ⟨x⟩² = 0.25, ⟨x²⟩ = 0.34 (36% above ⟨x⟩²); ⟨x²⟩ enters I²R loss",
  "Formula: `⟨x²⟩ = (x1² + x2²)/2` for equal halves; Jensen: `⟨x²⟩ ≥ ⟨x⟩²`.",
  "Substitution: `⟨x⟩ = 0.5`; `⟨x²⟩ = (0.04 + 0.64)/2 = 0.34`; loss uses `⟨x²⟩` (Chapter 8)")]),
1: ("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", "### Chapter 2 problems", [
 ("P1.20", "A 12 V source with 47 Ω series resistance feeds a nonlinear load `v = 30i + 500i²` (v volts, i amperes). Find the operating current and load voltage from the load-line intersection. `[C]`",
  "i = 96 mA, v_load = 7.49 V",
  "Formula: Intersection of `v = 12 − 47i` with `v = 30i + 500i²`.",
  "Substitution: `500i² + 77i − 12 = 0`; `i = (−77 + 173)/1000 = 0.096 A`; `v = 12 − 47(0.096) = 7.488 V`"),
 ("P1.21", "Design a copper feeder: 15 m one-way, 8 A, 230 V, voltage drop at most 1 percent. Choose from 1.5, 2.5, 4 mm² (ρ = 1.72×10⁻⁸ Ω·m); state loop resistance, drop percent and heating for the choice. `[C]`",
  "2.5 mm²: R_loop = 0.206 Ω, drop 0.72%, heating 13.2 W (1.5 mm² fails drop at 1.20%)",
  "Formula: `R_loop = ρ·(2L)/A`; drop `= I·R_loop/230`.",
  "Substitution: 1.5 mm²: `0.344 Ω`, drop `2.75 V = 1.20%` (fails); 2.5 mm²: `0.206 Ω`, drop `1.65 V = 0.72%`, heating `64×0.206 = 13.2 W`")]),
2: ("CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md", "### Chapter 3 problems", [
 ("P2.20", "Terminals at node A: 10 V reaches A through 4 Ω; a dependent current source draws `0.2·VA` from A to ground. Find Vth and Rth (test-source method), and the current in a 5 Ω load. `[C]`",
  "Vth = 5.56 V, Rth = 2.22 Ω, I_load = 0.769 A",
  "Formula: `Yth = 1/4 + 0.2` S (test source, independent killed).",
  "Substitution: `Vth = (10/4)/0.45 = 5.556 V`; `Rth = 1/0.45 = 2.222 Ω`; `I = 5.556/7.222 = 0.769 A`"),
 ("P2.21", "T two-port (series 1 Ω, shunt 2 Ω, series 2 Ω) terminated in 4 Ω, driven at port 1 by 12 V. Find loaded input impedance, voltage gain V2/V1, V2 and I1. `[C]`",
  "Zin = 2.50 Ω, gain = 0.400, V2 = 4.80 V, I1 = 4.80 A",
  "Formula: `Zin = Z11 − Z12²/(Z22 + RL)`; `V2/V1 = Z21·RL/[Z11(Z22+RL) − Z12·Z21]` with `Z11 = 3`, `Z12 = Z21 = 2`, `Z22 = 4` Ω.",
  "Substitution: `Zin = 3 − 4/8 = 2.5 Ω`; gain `= 8/(24 − 4) = 0.4`; `V2 = 4.8 V`, `I1 = 12/2.5 = 4.8 A`")]),
3: ("CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", "### Chapter 4 problems", [
 ("P3.20", "Capacitor `C = 10 µF` at node A to ground. The arm feeding A contains 2 kΩ in series with a dependent voltage source that raises the source end by `0.3·VA` (opposing the arm drop). Find Rseen by test source and τ. `[C]`",
  "Rseen = 2857 Ω, τ = 28.6 ms",
  "Formula: `Rseen = Vtest/Itest` with independent source killed, dependent alive.",
  "Substitution: `Itest = (Vtest − 0.3·Vtest)/2000 = 0.35×10⁻³·Vtest`; `Rseen = 2857 Ω`; `τ = 2857×10×10⁻⁶ = 28.6 ms`"),
 ("P3.21", "Inductor `L1 = 0.1 H` carries 2 A; uncharged `L2 = 0.05 H` is connected in parallel by an ideal switch (no resistance). With flux-linkage conservation, find the common current after, and the energy lost. `[C]`",
  "i = 1.333 A each; lost 0.0667 J of 0.200 J",
  "Formula: `λ(0+) = λ(0−)`: `(L1 + L2)·i = L1·2`.",
  "Substitution: `i = 0.2/0.15 = 1.333 A`; `E0 = 0.5×0.1×4 = 0.200 J`, `Ef = 0.5×0.15×1.333² = 0.133 J`")]),
4: ("CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md", "### Chapter 5 problems", [
 ("P4.20", "Source (rms components) 100 V at 50 Hz plus 40 V at 100 Hz drives series `R = 8 Ω`, `L = 0.1 H`. Find average power at each frequency and the total. `[C]`",
  "P50 = 76.1 W, P100 = 3.19 W, total 79.3 W",
  "Formula: Per frequency `P = |I_rms|²R`; powers add, phasors do not.",
  "Substitution: 50 Hz `|Z| = 32.42 Ω`, `I = 3.085 A`, `P = 76.1 W`; 100 Hz `|Z| = 63.34 Ω`, `I = 0.632 A`, `P = 3.19 W`"),
 ("P4.21", "Series `R = 20 Ω`, `L = 0.2 H` switched onto 230 V rms 50 Hz at the voltage zero, zero initial current. Find the peak asymmetric current and its instant. `[C]`",
  "peak 6.88 A at 8.6 ms (steady peak 4.93 A)",
  "Formula: `i(t) = Im·sin(ωt − φ) + K·e^(−Rt/L)`, `K = Im·sinφ`, maximise numerically.",
  "Substitution: `Im = 4.933 A`, `φ = 72.34°`, `K = 4.701 A`; first crest `6.88 A` at `t = 8.61 ms`")]),
5: ("CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", "### Chapter 6 problems", [
 ("P5.20", "Design: coil `L = 47 mH` with series loss `R = 2 Ω` must unity-pf anti-resonate at `fp = 1 kHz` with a parallel capacitor. Choose C, and find Rd there. `[C]`",
  "C = 0.539 µF, Rd = 43.6 kΩ",
  "Formula: `ωp² = 1/(LC) − (R/L)²`; `Rd = L/(RC)` exact at `ωp`.",
  "Substitution: `1/(LC) = (2π×1000)² + (2/0.047)² = 3.948×10⁷`; `C = 1/(0.047×3.948×10⁷) = 0.539 µF`; `Rd = 0.047/(2×0.539×10⁻⁶) = 43.6 kΩ`"),
 ("P5.21", "Series RLC band-pass across R has `Q0 = 8`. Find the Bode asymptote intersection level, and the exact |H| in dB at `f0/10` (compare the asymptote there). `[C]`",
  "asymptotes meet at −18.06 dB; exact |H(f0/10)| = −37.98 dB (asymptote −38.06 dB)",
  "Formula: Asymptotes `ω/(Q0ω0)` and `ω0/(Q0ω)` meet at `1/Q0`; exact `H(jω)`.",
  "Substitution: `−20log10(8) = −18.06 dB`; at `f0/10` exact `−37.98 dB` against asymptote `−20 − 18.06 = −38.06 dB`")]),
6: ("CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md", "### Chapter 7 problems", [
 ("P6.20", "Open-delta bank: two 20 kVA units supply a 0.8 pf lagging load. Find each unit's real power, total real power and bank kVA capacity. `[C]`",
  "7.86 kW and 19.86 kW; total 27.71 kW; bank 34.64 kVA",
  "Formula: Unit powers `S·cos(30° ± φ)`, `φ = 36.87°`.",
  "Substitution: `20cos66.87° = 7.86 kW`; `20cos(−6.87°) = 19.86 kW`; total `27.71 kW = 34.64×0.8`"),
 ("P6.21", "Floating-neutral star load (no neutral conductor): `Za = Zb = 20 + j15 Ω`, `Zc = 40 + j30 Ω` on 230 V phase voltages. Find VNn, the three phase currents and total power (Millman). `[C]`",
  "VNn = 46∠−60° V; Ia = Ib = 8.43 A, Ic = 5.52 A; P = 4.06 kW",
  "Formula: `VNn = (Van/Za + Vbn/Zb + Vcn/Zc)/(1/Za + 1/Zb + 1/Zc)`.",
  "Substitution: `VNn = 23 − j39.84 V`; `|Ia| = |Ib| = 8.43 A`, `|Ic| = 5.52 A`; `P = Σ|Vph|²R/|Z|² = 4063 W`")]),
7: ("CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md", "### Chapter 8 problems", [
 ("P7.20", "Coils `L1 = 0.1 H`, `L2 = 0.4 H`. A measurement claims `M = 0.25 H`. Prove it impossible by evaluating stored energy at the minimising current pair. `[C]`",
  "Mmax = 0.200 H; M = 0.25 H gives Wmin = −0.1125 J < 0: impossible",
  "Formula: `Wmin = ½L1i1²(1 − M²/(L1L2))` at `i2 = −M·i1/L2` (opposing).",
  "Substitution: `M ≤ √(0.1×0.4) = 0.2 H`; `i1 = 2 A`, `i2 = −1.25 A`: `W = 0.2 + 0.3125 − 0.625 = −0.1125 J`"),
 ("P7.21", "Repeat the two-mesh coupled-coil example of Section 7.6.1 with the secondary coil reversed (dots opposing), same mesh references. Find mesh currents and load voltage, and comment on magnitude versus the aiding case. `[C]`",
  "|Vout| = 11.15 V (unchanged magnitude, reversed polarity); i2 = 1.1152∠−45.8° A",
  "Formula: Mutual terms change sign: `−jωM` off-diagonals.",
  "Substitution: `i1 = 3.3051∠−78.3° A` (unchanged); `i2 = 0.7773 − j0.7997 A` = −(aiding i2); `|Vout| = 11.15 V`, phase reversed 180°")]),
8: ("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md", "### Chapter 9 problems", [
 ("P8.20", "Transformer `R% = 4`, `X% = 11` at pf 0.8. Compute regulation lagging and leading by the linear formula and exactly by phasors; state which pf exposes the approximation. `[C]`",
  "lagging: approx 9.80%, exact 9.99%; leading: approx −3.40%, exact −2.75%",
  "Formula: Exact `V20 = V2 + I2(R2 + jX2)`, `%Reg = (|V20|/|V2| − 1)×100`.",
  "Substitution: lagging `Δ = 0.098 + j0.0392 pu` → `9.986%`; leading `Δ = −0.0034 + j0.0532 pu` → `−2.753%`"),
 ("P8.21", "All-day duty: core 100 W, full-load copper 300 W, full-load output 8000 W at pf 0.8. Schedule: 6 h at x = 1.0, 10 h at x = 0.5, 8 h at x = 0.1. Compute all-day efficiency by energy integration, and the naive `⟨x⟩²` copper error. `[C]`",
  "η_day = 95.0% (Eout 94.4, Ecore 2.40, ECu 2.574 kWh); naive copper 72.5 W vs true 107 W",
  "Formula: Energies `∝ ⟨x⟩`, `⟨x²⟩` over 24 h; `η = Eout/(Eout+Ecore+ECu)`.",
  "Substitution: `⟨x⟩ = 0.4917`, `⟨x²⟩ = 0.3575`; `ECu = 300×0.3575×24/1000 = 2.574 kWh`; `η = 94.4/99.37 = 95.0%`")]),
9: ("CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md", "### Chapter 10 problems", [
 ("P9.20", "Coupled shunt motor: `V = 200 V`, `Ra = 0.5 Ω`, `La = 0.01 H`, `kΦ = 0.8`, `J = 0.2`, `B = 0.05`, `TL = 20 N·m` (constant). Find steady ω and Ia, and both coupled eigenvalues. `[C]`",
  "ω = 225.6 rad/s, Ia = 39.1 A; eigenvalues −7.84, −42.4 /s",
  "Formula: Steady pair from model; roots of `(La·s + Ra)(J·s + B) + kΦ² = 0`.",
  "Substitution: `200 = 0.5Ia + 0.8ω`, `0.8Ia = 20 + 0.05ω` → `ω = 225.6`, `Ia = 39.1`; `0.002s² + 0.1005s + 0.665 = 0`"),
 ("P9.21", "Design: shunt motor 230 V, field resistance 230 Ω gives `kΦ = 1.2` at If = 1 A. Choose added rheostat for 1.25× no-load speed (flux ∝ If), and state the torque penalty at Ia = 30 A. `[C]`",
  "add 57.5 Ω (total 287.5 Ω); kΦ falls to 0.96; T at 30 A falls 36.0 → 28.8 N·m",
  "Formula: Speed `∝ 1/If`; `T = kΦ·Ia`.",
  "Substitution: `If = 1/1.25 = 0.8 A`; `Rtot = 230/0.8 = 287.5 Ω`; `kΦ = 1.2×0.8 = 0.96`")]),
10: ("CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md", "### Chapter 11 problems", [
 ("P10.20", "400 V/50 Hz motor, stator resistance 0.8 Ω/phase, drawing 20 A/phase at 25 Hz full torque. Find the V/f voltage per phase and the IR boost needed; then flux and breakdown-torque pu at 75 Hz (voltage capped). `[C]`",
  "131.5 V/phase (227.7 V line) at 25 Hz incl. boost; 75 Hz: flux 0.667 pu, breakdown ×0.444",
  "Formula: `V/f` scaling plus `Vboost ≈ I·R1`; above base `Φ ∝ 1/f`.",
  "Substitution: ideal `230.9/2 = 115.5 V`; boost `20×0.8 = 16 V` → `131.5 V/phase`; 75 Hz `Φ = 50/75 = 0.667 pu`, `Tbr ∝ Φ² = 0.444`"),
 ("P10.21", "Blocked-rotor test (per phase): 80 V gives 50 A, 2 kW per phase at standstill. With referred `R2′ = 0.5 Ω`, `X2′ = 1.2 Ω`, Thevenin `Xth = 0.3 Ω`, `Vth = 230 V`, 4-pole 50 Hz: find Req, Xeq, breakdown slip and breakdown torque. `[C]`",
  "Req = 0.80 Ω, Xeq = 1.39 Ω; sm = 0.333, Tmax = 336.8 N·m",
  "Formula: `Req = P/I²`; `sm = R2′/√(Rth² + (Xth + X2′)²)`; torque formula Section 10.3.",
  "Substitution: `Req = 2000/2500 = 0.8 Ω`; `Xeq = √(1.6² − 0.8²) = 1.386 Ω`; `sm = 0.5/1.5 = 0.333`; `Tmax = 336.8 N·m`")]),
11: ("CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md", "### Chapter 12 problems", [
 ("P11.20", "Per-phase synchronous motor: `V = 230∠0° V`, `Xs = 8 Ω`, draws 3000 W at 0.8 pf. Find |Ef| (motor convention `V = Ef + jXs·Ia`) at 0.8 lagging and at 0.8 leading, same watts. `[C]`",
  "lagging |Ef| = 184.2 V; leading |Ef| = 325.4 V",
  "Formula: `Ia = P/(V·pf)` lagging at -36.87 deg, leading at +36.87 deg; `Ef = V − jXs·Ia`.",
  "Substitution: `|Ia| = 16.30 A`; lagging `Ef = 151.7 − j104.3 V` → `184.2 V`; leading `Ef = 308.3 − j104.3 V` → `325.4 V`"),
 ("P11.21", "BLDC drive: 36 V, `ke = kt = 0.12` (SI), winding 1.2 Ω. At what speed does it deliver 0.6 N·m, and what are E, I and converted power there? `[C]`",
  "ω = 250 rad/s; E = 30 V, I = 5.0 A, P = 150 W",
  "Formula: `I = T/kt`; `E = V − I·R`; `ω = E/ke`.",
  "Substitution: `I = 0.6/0.12 = 5 A`; `E = 36 − 6 = 30 V`; `ω = 30/0.12 = 250 rad/s`; `P = close 150 W`".replace("close", "E·I ="))]),
12: ("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md", "### Appendix A problems", [
 ("P12.20", "TT system: 230 V, external loop (source + line + RB) 3 Ω, body 1000 Ω. Find Ifault, Vtouch and Ibody for RE = 20 Ω and RE = 5 Ω; does a 32 A MCB clear either? `[C]`",
  "RE=20: 10.17 A, 199 V, 199 mA; RE=5: 28.8 A, 143 V, 144 mA; neither trips 32 A — RCD required",
  "Formula: `If = V/(Rext + RE∥Rbody)`; `Vt = If·(RE∥Rbody)`.",
  "Substitution: RE=20: `par = 19.61 Ω`, `If = 10.17 A`, `Vt = 199.5 V`; RE=5: `28.84 A`, `143.5 V`"),
 ("P12.21", "Voltmeter loading: 20 V across equal 100 kΩ divider resistors; 1 MΩ voltmeter across the lower resistor. Find the reading, the error, and the corrected value using source resistance 50 kΩ. `[C]`",
  "reads 9.52 V (−4.76%); corrected 10.00 V",
  "Formula: Loaded lower arm `100k ∥ 1M`; correction `×(1 + Rs/Rv)`.",
  "Substitution: `90.91 kΩ`; `Vmeas = 20×90.91/190.91 = 9.524 V`; `×(1 + 50/1000) = 10.00 V`")]),
}

ANCHOR = "Answers to all problems are in Appendix C."
for chap, (fname, next_head, probs) in PROBLEMS.items():
    stems = "\n".join(f"- **{pid}** {stem}" for pid, stem, *_ in probs)
    rep(fname, ANCHOR, stems + "\n" + ANCHOR)
    answers = "\n".join(f"- **{pid}**: {head}\n1. {formula}\n2. {subst}" for pid, _, head, formula, subst in probs)
    rep(APPC, "\n" + next_head, "\n" + answers + "\n" + next_head)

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
segs.append(segment("APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md", "Appendix B", "B"))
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
print("71 DONE")

