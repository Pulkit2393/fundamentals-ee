#!/usr/bin/env python3
"""90: add ASCII schematics+Plan to CH04-CH06 worked examples."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
SCH = {
"4.1": ("one sinusoid, peak Vm = 100 V (waveform only — no circuit)\nfind rms, half-cycle average, form and peak factors",
        "Plan: sine-wave factors from peak value directly."),
"4.2": ("v(t) = 100cos(314t − 90°) V across [20 Ω] to ground\nlocked form: RMS phasor 70.7∠−90° V; current in phase (resistor)",
        "Plan: divide phasor by R; waveform = √2 × rms phasor readout."),
"4.3": ("230 V rms 50 Hz source (+)---[L = 0.1 H]---+ back to (−)\ncurrent lags voltage by 90°; Q absorbed positive (inductive)",
        "Plan: XL = ωL, phasor current, reactive power VI sinφ."),
"4.4": ("230 V rms 50 Hz source (+)---[C = 100 µF]---+ back to (−)\ncurrent leads voltage by 90°; Q negative (capacitive)",
        "Plan: XC = 1/(ωC), phasor current, signed reactive power."),
"4.5": ("source 230 V rms (+)---[R = 30 Ω]---[XL = 40 Ω]---+ back to (−)\nseries RL: one current phasor through both elements",
        "Plan: Z = 30 + j40; element voltages by Ohm's law per element."),
"4.6": ("source 100∠0° V (+)---[R = 10 Ω]---[j50]---[−j30]---+ back to (−)\nseries RLC at one frequency; Z = 10 + j20 Ω",
        "Plan: add reactances with signs, then polar form and pf."),
"4.7": ("230 V source across two parallel branches to ground:\nbranch 1 [46 Ω] resistive; branch 2 pure inductor XL = 23 Ω\nline current = phasor sum of branch currents",
        "Plan: branch currents separately, add as phasors — never magnitudes."),
"4.8": ("100∠0° V source feeds node A through j10 Ω\nA to ground: [10 Ω] ∥ [(5 − j5) Ω]; find VA (AC nodal)",
        "Plan: Y-matrix at A (signed susceptances), solve for VA."),
"4.9": ("230∠0° V source feeds A through (2 + j3) Ω; A-to-neutral [j4 Ω]\nThevenin at A–neutral terminals, then load (4 − j2) Ω connected",
        "Plan: Voc = VA open-circuit; Zth by killing source (dependent-free here)."),
"4.10": ("three waves, same peak 311 V: sine / square / triangular\nRMS differs by shape: compare against 311/√2 reference",
        "Plan: shape factors — square = peak, triangle = peak/√3."),
"4.11": ("phasor addition on the complex plane: 10∠30° + 5∠−60°\nconvert to rectangular, add components, return to polar",
        "Plan: rectangular addition only; polar shortcut does not exist."),
"4.12": ("C = 10 µF directly across 230 V 50 Hz (XC = 318 Ω)\nbranch current leads by 90°; reactive power magnitude VI",
        "Plan: I = V/XC; Q = −V·I (capacitive sign)."),
"4.13": ("series [R = 10 Ω]—[L = 0.1 H]; source 230 V rms 50 Hz closes at voltage zero\ncosine-locked: v = 230√2·cos(314.16t − 90°), i(0+) = 0",
        "Plan: steady phasor response + decaying homogeneous term from i(0+)=0."),
"4.14": ("series [R = 10 Ω]—[L = 50 mH] driven by two cosine components:\n100·cos(314.16t) V (50 Hz) + 30·cos(942.48t) V (150 Hz)\nsolve per frequency with locked RMS phasors, add waveforms",
        "Plan: one impedance per frequency; never one phasor for two frequencies."),
"4.15": ("100∠0° V feeds A via (10 + j10) Ω; A to ground: [20 Ω load] ∥ dependent source 0.1·VA drawing down\ntest-source Zth with independent source killed, dependent alive",
        "Plan: Voc by nodal; Zth by test source; cross-check by direct nodal."),
"5.1": ("source 100∠0° V (+)---[Z = 30 + j40 Ω]---+ back to (−)\nfind I phasor and S = V·I* = P + jQ (passive sign)",
        "Plan: Ohm's law in phasors, then complex power."),
"5.2": ("load absorbs P = 1200 W, Q = 900 var inductive at 230 V\npower triangle: |S| hypotenuse, pf = P/|S|, I = |S|/V",
        "Plan: triangle geometry; current from apparent power."),
"5.3": ("load 5 kW at 0.8 pf lagging + parallel compensating capacitor (to be sized)\ncapacitor connected ACROSS load (parallel), at fixed 230 V",
        "Plan: vars to cancel = P·(tanφ1 − tanφ2); C from Qc = ωCV²."),
"5.4": ("series loop [R = 20 Ω]—[L = 0.1 H]—[C = 10 µF], 10 V rms drive\nat ω0 reactances cancel: voltages across L, C magnify Q0×",
        "Plan: ω0, Q0 = ω0L/R, then element voltages at resonance current."),
"5.5": ("parallel tank to ground: [L = 0.1 H] ∥ [C = 10 µF] ∥ [Rp = 1000 Ω loss]\nat f0 the tank presents Rd = Rp; branch currents circulate Q0×",
        "Plan: Qp = Rp/√(L/C); Rd from the parallel-loss model."),
"5.6": ("practical tank: branch 1 = [R = 10 Ω in series with L = 0.1 H]; branch 2 = [C = 25.3 µF]\nboth across 10 V; unity-pf fp where Im(Y) = 0, Z = L/(RC) exactly",
        "Plan: admittance zero-imaginary condition; keep fp, fm, f0 apart."),
"5.7": ("series RLC band-pass, output across R: [L]—[C]—[R=20 Ω] tapped\nH(jω) peaks 0 dB at ω0 = 1000; asymptotes meet at −20log₁₀(Q0) dB",
        "Plan: sketch asymptotes first, then exact values at three frequencies."),
"5.8": ("load of Example 5.1 (P = 120 W average): p(t) pulsates P(1+cos2ωt) + Q sin2ωt\nextrema P ± |S| over one cycle",
        "Plan: instantaneous-power extrema from P and |S|."),
"5.9": ("series branch [R = 10 Ω]—[L = 0.1 H]—[C = 25.3 µF] on 10 V at resonance (100 Hz)\nbranch currents at resonance: loop current magnified voltages",
        "Plan: resonance current = V/R; element voltages = Q0×V."),
"5.10": ("same series branch swept in frequency: |I| falls to 1/√2 at f1, f2\nΔf = f0/Q0 bandwidth between half-power points",
        "Plan: exact roots ω1,2 = ∓α + √(α²+ω0²), not arithmetic shortcut."),
"5.11": ("practical tank (Ex. 5.6) across 230 V: at fp line current in phase;\nat 100 Hz terminal voltage leads current (capacitive side)",
        "Plan: line current = V/Rd at fp; contrast Z at f0."),
"5.12": ("same tank at 230 V, fp = 98.73 Hz: coil branch [10 Ω + L] and [C] branch currents\nratios to line current = branch magnification (Q0 and √(Q0²−1))",
        "Plan: branch currents from branch impedances at fp — never at f0."),
"5.13": ("series branch (Ex. 5.9 elements) passes 100 Hz, must halve current at 130 Hz\nchoose R: at 130 Hz net reactance fixed, |Z| must double",
        "Plan: |Z(130)| = 2|Z(100)| condition on R; then Q0."),
"6.1": ("star source: R, Y, B windings from centre n; phase voltage VRN = 230 V\nline voltage VRY = VR − VY (phasor subtraction, √3∠30°)",
        "Plan: phasor difference of two 120°-apart phase voltages."),
"6.2": ("delta branches R–Y, Y–B, B–R; one branch current given as 10 A\nline current = phasor difference of two branch currents (√3×)",
        "Plan: balanced delta: IL = √3·Iph, shifted 30°."),
"6.3": ("balanced load on 400 V lines, IL = 20 A, pf 0.8 lagging\nP = √3·VL·IL·cosφ; cross-check per phase (VL/√3)",
        "Plan: line formula, then per-phase audit."),
"6.4": ("two wattmeters: W1 current coil in R line, pressure coil R–Y;\nW2 current coil in B line, pressure coil B–Y (common Y)\nuse W1 = VL·IL·cos(30°+φ), W2 = VL·IL·cos(30°−φ)",
        "Plan: readings from the balanced formulas; sum must equal Ex. 6.3 power."),
"6.5": ("balanced 230 V source phases to source neutral n; star load ZA=10, ZB=20, ZC=30 Ω\nload neutral N NOT wired to n (floating): Millman shift VNn",
        "Plan: admittance-weighted average for VNn, then per-phase voltages."),
"6.6": ("400 V line star load, Z = 16 + j12 Ω per phase to load neutral\nper-phase reduction: Vph = 400/√3, Iph = Vph/|Z|",
        "Plan: solve one phase (Chapter 4), triple the power."),
"6.7": ("balanced load, P = 6.4 kW, pf 0.8 lagging (φ: tanφ = 0.75)\nfind W1, W2 from sum and difference formulas (Section 6.4 roles)",
        "Plan: W1+W2 = P; tanφ difference splits them."),
"6.8": ("closed-delta bank 100 kVA (three units) loses one → open-delta (V–V) on two units\ncapacity falls to 57.7% at same loading; per-unit powers at 0.8 lagging",
        "Plan: open-delta total = √3 ratio; unit powers by cos(30°±φ)."),
"6.9": ("delta load Z = 15 + j20 Ω per branch across 400 V lines\nthen one branch fused open: line currents unbalance (neutral-free delta)",
        "Plan: branch currents first; open-branch case by surviving two branches."),
"6.10": ("sequence sets: Van = 230∠0°, Vbn = 230∠−120°, Vcn = 200∠120° V (sagged phase C)\ndecompose with a = e^(j120°): V0, V1, V2 formulas",
        "Plan: apply the three Fortescue formulas directly."),
"6.11": ("50 kVA transformer, Z = 8% on own base\nsame iron on 100 kVA base: pu scales inversely with base VA",
        "Plan: pu_new = 0.08 × (100/50) — only the ruler changed."),
}

def process(fname, prefix):
    p = D / fname; lines = p.read_text().splitlines()
    res = []; i = 0; done = set()
    while i < len(lines):
        res.append(lines[i])
        m = re.match(r"^\*\*Worked Example (\d+\.\d+) —", lines[i])
        if m and m.group(1) in SCH:
            i += 1
            while i < len(lines):
                res.append(lines[i])
                if lines[i].startswith("**Problem:**"):
                    break
                i += 1
            sch, plan = SCH[m.group(1)]
            res += ["", "```", sch, "```", "", plan, ""]
            done.add(m.group(1))
        i += 1
    p.write_text("\n".join(res) + "\n")
    print(fname, "inserted:", sorted(done))

process("CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md", "4.")
process("CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", "5.")
process("CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md", "6.")
print("90 DONE")
