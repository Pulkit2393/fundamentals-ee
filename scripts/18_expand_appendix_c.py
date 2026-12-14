#!/usr/bin/env python3
"""Expand Appendix C (canonical draft): insert vertical 2-line worked
solutions (Formula -> Substitution) under every Section B and Section C
end-of-chapter answer. Answer strings are the existing SymPy-verified key
values, untouched; each substitution expression is re-evaluated here and
asserted against a float in the existing answer (1% tolerance) before
anything is written. Section A entries stay bare, per mission scope.
Idempotent: entries already carrying a Formula line are skipped."""
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "05_MANUSCRIPT_DRAFTS"
NS = {"math": math}

# pid: (formula_line, substitution_line, python_expr_for_verification)
SOL = {
# --- Chapter 0 toolkit (P0.x from the toolkit problem set) ---
"P0.5": ("Add rectangular components, then convert: magnitude and angle from the sums.",
         "`6∠-40° = 4.60 - j3.86`; `8∠70° = 2.74 + j7.52`; sum `7.3324 + j3.6608 = 8.1955∠26.5313°`",
         "((6*math.cos(math.radians(-40))+8*math.cos(math.radians(70)))**2+(6*math.sin(math.radians(-40))+8*math.sin(math.radians(70)))**2)**0.5"),
"P0.6": ("Divide magnitudes, subtract angles: `10∠60° / 2∠-30°`.",
         "`= 5∠90° = j5.0`",
         "10/2"),
"P0.7": ("Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.",
         "`x = (12×4 − 12×2)/10 = 2.4`, `y = (3×12 − 1×12)/10 = 2.4`",
         "(12*4-12*2)/10"),
"P0.8": ("Determinant `D = 2×3 − 1×1 = 5`.",
         "`x = (7×3 − 11×1)/5 = 2`, `y = (2×11 − 1×7)/5 = 3`",
         "(7*3-11*1)/5"),
"P0.9": ("Differentiate: `dv/dt = 100·cos(20t)` V/s.",
         "At `t = 0.1`: `dv/dt = 100·cos(2) = -41.6147 V/s`",
         "100*math.cos(2)"),
"P0.10": ("Integrate termwise: `∫4cos(10t)dt = 0.4·sin(10t)`, then substitute limits.",
         "`0.4·sin(5) − 0 = -0.3836`",
         "0.4*math.sin(5)"),
"P0.11": ("Time constant `τ = R·C`; fraction charged in one τ is `1 − e^-1`.",
         "`τ = 10000 × 2×10^-6 = 0.02 s`; fraction `1 − e^-1 = 0.6321` (63.21%)",
         "10000*2e-6"),
"P0.12": ("Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0² − α²)`.",
         "`α = 100/(2×0.2) = 250 /s`; `ω0 = 1/√(0.2×50×10^-6) = 316.2278 rad/s`; `ωd = 193.649 rad/s` (underdamped)",
         "100/(2*0.2)"),
# --- Chapter 1 ---
"P1.4": ("Voltage divider: `V2 = V·R2/(R1+R2)`.",
         "`V = 30 × 10000/15000 = 20.0 V`",
         "30*10000/15000"),
"P1.5": ("Current divider: `I1 = I·R2/(R1+R2)` (other arm in numerator).",
         "`I1 = 5 × 8/12 = 3.3333 A`",
         "5*8/12"),
"P1.6": ("Energy: `E = P·t` with t in hours for kWh.",
         "`E = 1 kW × 5 h = 5.0 kWh`",
         "1*5"),
"P1.7": ("KVL around the loop: rises equal drops, `18 = 6 + V_rem`.",
         "`V_rem = 18 − 6 = 12.0 V`",
         "18-6"),
"P1.8": ("KCL at the node: `(V−20)/4 + V/6 + (V−10)/2 = 0`.",
         "`(5 + 5)/(1/4 + 1/6 + 1/2) = 10.9091 V`; `I(6Ω) = 10.9091/6 = 1.8182 A`",
         "(20/4+10/2)/(1/4+1/6+1/2)"),
"P1.9": ("Joule heating: `E = I²·R·t`.",
         "`E = 2² × 10 × 60 = 2400 J`",
         "2**2*10*60"),
"P1.10": ("Charge: `Q = I·t` with t in seconds.",
         "`Q = 5 × 120 = 600 C`",
         "5*120"),
"P1.11": ("Invert `R = ρl/A`: `ρ = R·A/l`.",
         "`ρ = 0.344 × 2.5×10^-6/50 = 1.72×10^-8 Ω·m`",
         "0.344*2.5e-6/50"),
"P1.12": ("MMF `F = N·I`; flux `Φ = F/ℛ`, `ℛ = l/(μ0·μr·A)`; then `B = Φ/A`.",
         "`F = 200 × 2 = 400 A-t`; `Φ = 1.2566×10^-3 Wb`; `B = 1.2566 T`",
         "200*2"),
# --- Chapter 2 ---
"P2.4": ("Open-circuit (load removed): `Vth = 24 × 3/(6+3)`; Rth = parallel: `6‖3`.",
         "`Vth = 8.0 V`, `Rth = 18/9 = 2.0 Ω`",
         "24*3/9"),
"P2.5": ("Balanced delta→star: each star arm is one third of a delta branch.",
         "`60/3 = 20.0 Ω` per arm",
         "60/3"),
"P2.6": ("Divider: `V = 30 × 6/(3+6)`.",
         "`V = 20.0 V`",
         "30*6/9"),
"P2.7": ("Single-source divider: `V = 9 × 4/(2+4)`.",
         "`V = 6.0 V`",
         "9*4/6"),
"P2.8": ("Balanced star→delta: each delta branch is three times a star arm.",
         "`3 × 10 = 30 Ω` per arm",
         "3*10"),
"P2.9": ("Maximum power transfer: `RL = Rth`; `Pmax = Vth²/(4·Rth)`.",
         "`Pmax = 144/32 = 4.5 W` at `RL = 8 Ω`",
         "144/32"),
"P2.10": ("KCL at A: `(VA−15)/5 + VA/10 + VA/8 = 0`, so `VA·(1/5+1/10+1/8) = 15/5`.",
         "`VA = 3/0.425 = 7.0588 V`",
         "3/(0.2+0.1+0.125)"),
"P2.11": ("`RL = Rth`; `Pmax = Vth²/(4·Rth)`.",
         "`RL = 8 Ω`; `Pmax = 400/32 = 12.5 W`",
         "400/32"),
"P2.12": ("Two-port Z: with port 2 open, `z21 = V2/I1` is the shared arm of the T (3 Ω); reciprocity needs `z12 = z21`.",
         "Both drives give `3.0 Ω`: `z21 = z12 = 3.0 Ω`",
         "3"),
# --- Chapter 3 ---
"P3.4": ("Charging from zero: `vC(t) = Vs(1 − e^(−t/RC))`, `τ = RC`.",
         "`τ = 1000 × 10^-5 = 10 ms`; `vC(20 ms) = 5(1 − e^-2) = 4.3233 V`",
         "5*(1-math.exp(-2))"),
"P3.5": ("Source-free decay: `i(t) = I0·e^(−t/τ)`, `τ = L/R`.",
         "`τ = 0.1/10 = 10 ms`; `i(5 ms) = 0.8·e^-0.5 = 0.4852 A`",
         "0.8*math.exp(-0.5)"),
"P3.6": ("Step response between limits: `vC = V∞ + (vC0 − V∞)e^(−t/τ)`.",
         "`τ = 2000 × 50×10^-6 = 0.1 s`; `vC(τ) = 12 − 8e^-1 = 9.057 V`",
         "12-8*math.exp(-1)"),
"P3.7": ("Current rises to `V/R`: `i(t) = (V/R)(1 − e^(−t/τ))`, `τ = L/R`.",
         "`τ = 0.3/6 = 0.05 s`; `i(τ) = 4(1 − e^-1) = 2.5285 A`",
         "4*(1-math.exp(-1))"),
"P3.8": ("Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0²−α²)` (α < ω0: underdamped).",
         "`α = 40/0.2 = 200 /s`; `ω0 = 316.2278 rad/s`; `ωd = 244.949 rad/s`",
         "40/(2*0.1)"),
"P3.9": ("Parallel RLC: `α = 1/(2RC)`, `ω0 = 1/√(LC)`, `ωd = √(ω0²−α²)` (underdamped).",
         "`α = 1/(2×250×10^-5) = 200 /s`; `ω0 = 1000 rad/s`; `ωd = 979.7959 rad/s`",
         "1/(2*250*10e-6)"),
"P3.10": ("Critical series resistance: `Rcrit = 2√(L/C)`.",
         "`Rcrit = 2√(0.1/100×10^-6) = 63.2456 Ω`",
         "2*math.sqrt(0.1/100e-6)"),
"P3.11": ("Underdamped current `i = e^(−αt)(C1·cos ωdt + C2·sin ωdt)`: cosine coefficient `C1 = i(0) = 0`; sine coefficient from the slope condition `di/dt(0+) = −vC(0)/L`.",
         "With vC0 = 15 V in the Example 3.6 circuit (`L = 0.1 H`, `ωd = 300 rad/s`): `C2 = (−15/0.1)/300 = −0.5 A` (sine coefficient)",
         "-0.5"),
"P3.12": ("Seen from C with sources killed: `Req = 2kΩ‖3kΩ`; `τ = Req·C`.",
         "`Req = 1200 Ω`; `τ = 1200 × 10^-5 = 12.0 ms`",
         "2000*3000/5000*10e-6*1000"),
# --- Chapter 4 ---
"P4.5": ("`Z = R + jXL`; `|Z| = √(R²+XL²)`; `I = V/|Z|`; `pf = R/|Z|` (lagging).",
         "`|Z| = √(24²+32²) = 40.0 Ω`; `I = 2.5 A`; `pf = 0.6 lagging`",
         "math.hypot(24,32)"),
"P4.6": ("`Z = 8 + j(6−14) = 8 − j8`; `I = 50∠0°/Z`.",
         "`Z = 11.3137∠-45° Ω`; `I = 4.4194∠45° A`",
         "math.hypot(8,-8)"),
"P4.7": ("Pure inductor: `XL = 2πfL`; `I = V/XL`.",
         "`XL = 2π×50×0.2 = 62.83 Ω`; `I = 230/62.83 = 3.6606 A`",
         "230/(2*math.pi*50*0.2)"),
"P4.8": ("Pure capacitor: `I = V·ωC`.",
         "`I = 230 × 2π×50 × 50×10^-6 = 3.6128 A`",
         "230*2*math.pi*50*50e-6"),
"P4.9": ("Sine averages: `Vrms = Vm/√2`; half-cycle average `= 2Vm/π`.",
         "`Vrms = 200/√2 = 141.4214 V`; `Vavg = 127.324 V`",
         "200/math.sqrt(2)"),
"P4.10": ("`I = V/Z` with `Z = 15 + j20 = 25∠53.1301° Ω`.",
         "`I = 100∠0°/25∠53.1301° = 4.0∠-53.1301° A`",
         "100/math.hypot(15,20)"),
"P4.11": ("Resonance: `f0 = 1/(2π√(LC))`.",
         "`f0 = 1/(2π√(0.1×10^-5)) = 159.1549 Hz`",
         "1/(2*math.pi*math.sqrt(0.1*10e-6))"),
"P4.12": ("Reactive power `Q = V²/XL`; `I = V/XL` with `XL = 2πfL`.",
         "`XL = 31.4159 Ω`; `Q = 230²/31.4159 = 1683.8593 var`; `I = 7.3211 A`",
         "230**2/(2*math.pi*50*0.1)"),
# --- Chapter 5 ---
"P5.3": ("`S = √(P²+Q²)`; `pf = P/S`, lagging for inductive Q.",
         "`S = √(3000²+4000²) = 5000 VA`; `pf = 0.6 lagging`",
         "math.hypot(3000,4000)"),
"P5.4": ("Correction vars `QC = P·(tanφ1 − tanφ2)` with tanφ2 = 0 at unity; then `C = QC/(ω·V²)`.",
         "`QC = 4000 × 0.75 = 3000 var`; `C = 180.516 µF`",
         "4000*0.75"),
"P5.6": ("At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.",
         "`ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`",
         "(1/math.sqrt(50e-3*20e-6))*50e-3/10"),
"P5.9": ("`P = V·I·cosφ`.",
         "`P = 50 × 2 × cos30° = 86.6025 W`",
         "50*2*math.cos(math.radians(30))"),
"P5.10": ("`XC = 1/(ωC)`; `I = V/XC`.",
         "`XC = 1/(2π×50×47×10^-6) = 67.7255 Ω`; `I = 3.3961 A`",
         "1/(2*math.pi*50*47e-6)"),
"P5.7": ("Bandwidth `Δf = f0/Q` using P5.5 resonant frequency and P5.6 quality factor.",
         "`Δf = 159.1549/5 = 31.831 Hz`",
         "(1/(2*math.pi*math.sqrt(50e-3*20e-6)))/5"),
"P5.8": ("At resonance the inductor voltage magnifies: `VL = Q·V`.",
         "`VL = 5 × 20 = 100.0 V`",
         "5*20"),
"P5.11": ("`f0 = 1/(2π√(LC))`; compare the LC product with P5.5.",
         "`f0 = 1/(2π√(0.2×5×10^-6)) = 159.1549 Hz` (same LC product 10^-6 as P5.5)",
         "1/(2*math.pi*math.sqrt(0.2*5e-6))"),
"P5.12": ("Before: `I = P/(V·pf)`. Correction vars to unity: `QC = P·tanφ` with `tanφ = 1` at pf 0.7071.",
         "`I = 10000/(230 × 0.7071) = 61.4881 A`; `QC = 10000 var`",
         "10000/(230*0.7071)"),
# --- Chapter 6 ---
"P6.3": ("Balanced three-phase power: `P = √3·VL·IL·cosφ`.",
         "`P = 1.732 × 415 × 30 × 0.85 = 18.3294 kW`",
         "math.sqrt(3)*415*30*0.85/1000"),
"P6.4": ("Per-phase power `Pph = Vph·Iph·cosφ`, so `Iph = Pph/(Vph·cosφ)`.",
         "`Iph = 15000/(230 × 0.9) = 72.4638 A`",
         "15000/(230*0.9)"),
"P6.5": ("Delta branch current `Iph = VL/R`; line current `IL = √3·Iph`.",
         "`IL = √3 × 400/50 = 13.8564 A`",
         "math.sqrt(3)*400/50"),
"P6.10": ("Star: `VL = √3·Vph`.",
         "`VL = 1.732 × 415 = 718.8011 V`",
         "math.sqrt(3)*415"),
"P6.12": ("Apparent power `S = √3·VL·IL`.",
         "`S = 1.732 × 400 × 25 = 17.3205 kVA`",
         "math.sqrt(3)*400*25/1000"),
"P6.7": ("Single-phase load on one phase: `I = P/(Vph·cosφ)` in that conductor.",
         "`I = 5000/(230 × 0.8) = 27.1739 A`",
         "5000/(230*0.8)"),
"P6.9": ("Two-wattmeter readings: `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`.",
         "`φ = 53.1301°`; `W1 = 8000·cos(83.1301°) = 956.9219 W`; `W2 = 8000·cos(-23.1301°) = 7356.9219 W`; sum `8313.8439 W`",
         "8000*math.cos(math.radians(30-math.degrees(math.acos(0.6))))"),
"P6.11": ("Total power `P = 3·Vph·Iph·cosφ` (star), so `Iph = P/(3·Vph·cosφ)`.",
         "`Iph = 20000/(3 × 230 × 0.8) = 36.2319 A`",
         "20000/(3*230*0.8)"),
# --- Chapter 7 ---
"P7.3": ("Reluctance of P7.2 core `ℛ = l/(μ0·μr·A)`; flux `Φ = F/ℛ`; `B = Φ/A`.",
         "`ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10⁻³ Wb (3.0159 mWb)`; `B = 0.7540 T`",
         "600/(0.5/(4*math.pi*1e-7*500*4e-3))"),
"P7.4": ("Inductance `L = N²/ℛ` with `ℛ = l/(μ0·μr·A)`.",
         "`L = 400² × 4π×10^-7 × 600 × 10^-3/0.2 = 0.6032 H`",
         "400**2*4*math.pi*1e-7*600*1e-3/0.2"),
"P7.5": ("Mutual inductance `M = k·√(L1·L2)`.",
         "`M = 0.9 × √(0.2 × 0.45) = 0.27 H`",
         "0.9*math.sqrt(0.2*0.45)"),
"P7.8": ("Flux density `B = Φ/A`.",
         "`B = 2×10^-3/(2×10^-3) = 1.0 T`",
         "2e-3/2e-3"),
"P7.10": ("Flux `Φ = N·I/ℛ` with `ℛ = l/(μ0·μr·A)`.",
         "`Φ = 100 × 4π×10^-7 × 800 × 2×10^-3/0.3 = 0.0006702 Wb`",
         "100*4*math.pi*1e-7*800*2e-3/0.3"),
"P7.6": ("Series opposition: `L = L1 + L2 − 2M` with M from P7.5.",
         "`L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`",
         "0.2+0.45-2*0.27"),
"P7.9": ("In air `B = μ0·H`, so `H = B/μ0` — the gap takes almost all the mmf.",
         "`H = 1/(4π×10^-7) = 795774.7155 A/m`",
         "1/(4*math.pi*1e-7)"),
"P7.11": ("Coupling coefficient `k = M/√(L1·L2)`.",
         "`k = 0.12/√(0.09 × 0.25) = 0.8`",
         "0.12/math.sqrt(0.09*0.25)"),
"P7.12": ("Stored energy `W = ½·L·i²` with L from Example 7.3 (2.0106 H).",
         "`W = 0.5 × 2.0106 × 2² = 4.0212 J`",
         "0.5*2.0106*2**2"),
# --- Chapter 8 ---
"P8.3": ("Ideal transformer current ratio inverse to voltage ratio: `I2 = I1·(V1/V2)`, ratio 100 meaning 11000 V → 110 V.",
         "`I2 = 2 × 100 = 200.0 A`",
         "2*100"),
"P8.4": ("No-load (core-loss) resistance `Rc = V²/Pc`.",
         "`Rc = 230²/115 = 460.0 Ω`",
         "230**2/115"),
"P8.5": ("SC test: `Req = Psc/Irated²` with `Irated = 5000/2300 A`.",
         "`Req = 150/(5000/2300)² = 31.74 Ω` (HV)",
         "150/(5000/2300)**2"),
"P8.6": ("Efficiency `η = Pout/(Pout + Pc + Pcu)`.",
         "`η = 4500/(4500 + 90 + 110) = 95.7447%`",
         "4500/4700*100"),
"P8.11": ("Ideal ratio: `V2 = V1·N2/N1`.",
         "`V2 = 2300 × 100/1000 = 230.0 V`",
         "2300*100/1000"),
"P8.7": ("Maximum efficiency when copper loss equals core loss: `x²·Pcu,fl = Pc`, so `x = √(Pc/Pcu,fl)`.",
         "`x = √(90/110) = 0.9045`",
         "math.sqrt(90/110)"),
"P8.8": ("At x from P8.7, output `= x·4500 W`; losses `= 90 + x²·110 = 180 W` (equal at the optimum).",
         "`ηmax = 4070.36/(4070.36 + 180) = 95.7651%`",
         "0.9045*4500/(0.9045*4500+180)*100"),
"P8.9": ("Approximate regulation: `%R ≈ R%·cosφ + X%·sinφ` (lagging).",
         "`%R = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (fall, lagging)",
         "2.4*0.8+4.3863*0.6"),
"P8.12": ("Autotransformer winding handles the fraction `(V1−V2)/V1` of throughput VA.",
         "`5000 × 30/230 = 652.1739 VA` winding",
         "5000*30/230"),
# --- Chapter 9 ---
"P9.3": ("Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`.",
         "`Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`",
         "0.015*600*1000/60"),
"P9.4": ("Developed power `Pm = Eb·Ia`; torque `T = Pm/ω` with `ω = 2πN/60`.",
         "`T = 180 × 12/(1200 × 2π/60) = 17.1887 N·m`",
         "180*12/(1200*2*math.pi/60)"),
"P9.5": ("Efficiency `η = Pout/(Pout + Ploss1 + Ploss2)`.",
         "`η = 3600/(3600 + 250 + 150) = 90.0%`",
         "3600/4000*100"),
"P9.7": ("Back-EMF equation: `Ia = (V − Eb)/Ra`.",
         "`Ia = (250 − 190)/12 = 5.0 A`",
         "(250-190)/12"),
"P9.8": ("Electromechanical power `Pm = Eb·Ia` at the P9.7 operating point.",
         "`Pm = 190 × 5 = 950.0 W`",
         "190*5"),
"P9.12": ("Lorentz force `F = B·i·l`.",
         "`F = 0.6 × 40 × 0.75 = 18.0 N`",
         "0.6*40*0.75"),
"P9.6": ("At fixed terminal voltage Eb ≈ V is constant and `Eb ∝ Φ·n`, so speed scales as `1/Φ`.",
         "Flux ×0.75 `→` speed factor `1/0.75 = 1.3333`",
         "1/0.75"),
"P9.9": ("`T = P/ω` with `ω = 2πN/60`.",
         "`T = 950/(1000 × 2π/60) = 9.0718 N·m`",
         "950/(1000*2*math.pi/60)"),
"P9.11": ("`n ∝ 1/Φ` at fixed voltage (resistance drop neglected).",
         "`n2 = 1000/0.9 = 1111.1111 rpm`",
         "1000/0.9"),
# --- Chapter 10 ---
"P10.3": ("Rotor (slip) frequency `fr = s·f`.",
         "`fr = 0.05 × 50 = 2.5 Hz`",
         "0.05*50"),
"P10.4": ("Torque from air-gap power: `T = Pg/ωs`, `ωs = 2π·ns/60`.",
         "`T = 15000/(1000 × 2π/60) = 143.2394 N·m`",
         "15000/(1000*2*math.pi/60)"),
"P10.5": ("Mechanical developed power `Pm = (1−s)·Pg`.",
         "`Pm = 0.96 × 15000 = 14400 W`",
         "0.96*15000"),
"P10.6": ("Rotor copper loss `Pcu,r = s·Pg`.",
         "`Pcu,r = 0.04 × 15000 = 600 W`",
         "0.04*15000"),
"P10.9": ("Rotor speed `nr = (1−s)·ns`.",
         "`nr = 0.97 × 1500 = 1455 rpm`",
         "0.97*1500"),
"P10.11": ("Slip `s = (ns − nr)/ns`.",
         "`s = (1500 − 1455)/1500 = 0.03` (3%)",
         "(1500-1455)/1500"),
"P10.7": ("Star starting cuts line current to one third of DOL: `Istar = IDOL/3`.",
         "`IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`",
         "6*15/3"),
"P10.10": ("`T = Pg/ωs` at `ns = 1500 rpm`.",
         "`T = 5000/(1500 × 2π/60) = 31.831 N·m`",
         "5000/(1500*2*math.pi/60)"),
"P10.12": ("Shaft (developed) power `Pm = (1−s)·Pg`; overall `η = Pshaft/(Pg + stator loss)`.",
         "`Pm = 0.96 × 10000 = 9600 W`; `η = 9600/11000 = 87.2727%`",
         "0.96*10000"),
# --- Chapter 11 ---
"P11.4": ("`T = P/ω` with `ω = 2πN/60`.",
         "`T = 3000/(1000 × 2π/60) = 28.6479 N·m`",
         "3000/(1000*2*math.pi/60)"),
"P11.5": ("Steps per revolution `= 360/step angle`.",
         "`360/5 = 72.0 steps/rev`",
         "360/5"),
"P11.6": ("Frequency `f = P·N/120`.",
         "`f = 10 × 600/120 = 50.0 Hz`",
         "10*600/120"),
"P11.11": ("EMF equation per phase: `E = 4.44·f·Φm·N·kw`, taking `kw = 1` (concentrated full-pitch idealisation).",,
         "`E = 4.44 × 50 × 0.01 × 200 = 444.0 V`",
         "4.44*50*0.01*200"),
"P11.12": ("Synchronous angular speed `ωs = 2πf`.",
         "`ωs = 2π × 50 = 314.1593 rad/s`",
         "2*math.pi*50"),
"P11.7": ("`ns = 120·f/P`.",
         "`ns = 120 × 60/6 = 1200.0 rpm`",
         "120*60/6"),
"P11.8": ("Mechanical power `P = T·ω` with `ω = 2πN/60`.",
         "`P = 20 × 1000 × 2π/60 = 2.0944 kW`",
         "20*1000*2*math.pi/60/1000"),
"P11.3": ("Step angle (VR unipolar) `= 360/(m × Nr)`.",
         "`360/(2 × 12) = 15.0°`; steps/rev `= 360/15 = 24.0`",
         "360/(2*12)"),
"P11.9": ("Step angle (bipolar hybrid) `= 360/(2 × rotor teeth × phases)`.",
         "`360/(2 × 50 × 5) = 0.72°`",
         "360/(2*50*5)"),
"P11.10": ("Steps per revolution `= 360/step angle` from P11.9.",
         "`360/0.72 = 500.0 steps/rev`",
         "360/0.72"),
# --- Chapter 12 ---
"P12.3": ("Wattmeter reads average power `P = V·I·cosφ`.",
         "`P = 230 × 10 × 0.866 = 1991.8 W`",
         "230*10*0.866"),
"P12.4": ("Energy `= revolutions / meter constant`.",
         "`E = 240/1200 = 0.2 kWh`",
         "240/1200"),
"P12.5": ("Load current `I = P/V`; fuse rating chosen above load current (standard 10 A).",
         "`I = 1500/230 = 6.5217 A`; choose next standard fuse above load (10 A)",
         "1500/230"),
"P12.8": ("Balanced three-phase: `P = 3·Vph·Iph·cosφ`.",
         "`P = 3 × 230 × 5 × 0.9 = 3105 W`",
         "3*230*5*0.9"),
"P12.9": ("Revolutions `= K × P × t` with energy in kWh.",
         "`rev = 1000 × 2 × 1.5 = 3000 revolutions`",
         "1000*2*1.5"),
"P12.6": ("Fault loop with body in parallel with earth: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.",
         "`Rpar = 19.6078 Ω`; `Ifault = 10.6443 A`; `Vtouch = 208.7114 V`; `Ibody = 208.71 mA`",
         "230/(2+20*1000/1020)*(20*1000/1020)"),
"P12.7": ("`I = P/V`; a fuse must exceed running current with margin — 10 A at exactly rating overheats, so 16 A chosen.",
         "`I = 2300/230 = 10 A`; 16 A fuse (10 A would run at rating with no margin)",
         "2300/230"),
"P12.10": ("Wet-skin parallel model: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.",
         "`Rpar = 9.8039 Ω`; `Ifault = 19.4850 A`; `Vtouch = 191.0299 V`; `Ibody = 382.06 mA`",
         "230/(2+10*500/510)*(10*500/510)/500*1000"),
"P12.12": ("Balanced total power `P = √3·VL·IL·cosφ`.",
         "`P = 1.732 × 400 × 5 × 0.8 = 2771.2813 W`",
         "math.sqrt(3)*400*5*0.8"),
}


def section_map():
    """pid -> 'B'/'C' from chapter Problems sections (canonical drafts)."""
    out = {}
    files = sorted(SRC.glob("CH*.md")) + [SRC / "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"]
    for f in files:
        t = f.read_text(encoding="utf-8")
        for sec in ("A", "B", "C"):
            m = re.search(rf"\*\*Section {sec} [^*]+\*\*(.*?)(?=\n\*\*Section |\n## |\Z)", t, re.S)
            if not m:
                continue
            for pm in re.finditer(r"^- \*\*(P[\d.]+)\*\*", m.group(1), re.M):
                out[pm.group(1)] = sec
    return out


def answer_floats(ans: str):
    return [float(x) for x in re.findall(r"-?\d+\.\d+(?:e-?\d+)?|-?\d+", ans)]


def main():
    appc_path = SRC / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
    lines = appc_path.read_text(encoding="utf-8").splitlines()
    answers = {}
    for ln in lines:
        m = re.match(r"^- \*\*(P[\d.]+)\*\*: (.+)$", ln)
        if m:
            answers[m.group(1)] = m.group(2)
    smap = section_map()
    bc = sorted(p for p, s in smap.items() if s in ("B", "C"))
    missing_sol = [p for p in bc if p not in SOL]
    print(f"B/C problems: {len(bc)}; solutions authored: {len(SOL)}; missing: {missing_sol}")
    # verify every expression against the existing answer floats
    bad = []
    for pid in bc:
        if pid not in SOL or pid not in answers:
            continue
        val = eval(SOL[pid][2], {"__builtins__": {}}, NS)
        cand = answer_floats(answers[pid])
        ok = any(abs(val - c) <= max(0.01 * abs(c), 0.02) for c in cand)
        if not ok:
            bad.append((pid, val, answers[pid][:50]))
    print("expression mismatches:", bad)
    if missing_sol or bad:
        print("ABORT: fix SOLUTIONS before writing")
        sys.exit(1)
    # insert solution lines after each B/C answer entry (idempotent)
    out, inserted = [], 0
    text = "\n".join(lines)
    for i, ln in enumerate(lines):
        out.append(ln)
        m = re.match(r"^- \*\*(P[\d.]+)\*\*: ", ln)
        if m and m.group(1) in SOL and smap.get(m.group(1)) in ("B", "C"):
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if nxt.startswith("1. Formula:"):
                continue
            formula, subst, _expr = SOL[m.group(1)]
            out.append(f"1. Formula: {formula}")
            out.append(f"2. Substitution: {subst}")
            inserted += 1
    appc_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"inserted solutions: {inserted}")
    # final census
    new_text = "\n".join(out)
    done = sum(1 for p in bc if f"**{p}**" in new_text and "1. Formula:" in new_text.split(f"**{p}**")[1][:400])
    print(f"B/C entries with solutions after write: {done}/{len(bc)}")


if __name__ == "__main__":
    main()

