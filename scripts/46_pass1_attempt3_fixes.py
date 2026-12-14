#!/usr/bin/env python3
"""Pass-1 attempt-3 fixes: confirmed findings from the rotated 4-reader review.
Idempotent. Every number recomputed centrally before fixing:
- CH04 switching: sin(17.6568deg)=0.3033 (transient 2.99 A at voltage peak, not near peak)
- 325/sqrt2 = 229.8097 but Ex0.2 peak is 325.27 V -> rms 230 V
- CH05 cosine p(t): at wt=0 p=240 W, wt=30 p=318.56 W (sine form gives 0 / -78.56)
- Tank at exactly 100 Hz: Z=394.784-j62.832, |Z|=399.753, I=0.5754 A; coil |Z|=63.623
- AppB L4 half-voltage: 2ohm arm 32 W, 1ohm arm 4 W, load 24 W; Iload<2 A iff RL>3.33 ohm
- Ex9.17 roots differ from decoupled rates by 37%/27%, ratio 2.67
- AppC P2.6: true Vth=24 V, Rth=6 ohm (key's 8 V/2 ohm fails its own stem: 1.6 vs 2.6667 A)
Overturned: CH10 Figs 10.2/10.3 are placed by script13 in print (verified);
example-number gaps are retired duplicate labels (stable IDs) - AppC index now
lists the true sets instead of false continuous ranges.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
LOG = []
EDITS = [0]

def load(name):
    p = next(D.glob(name))
    return p, p.read_text(encoding="utf-8")

def rep_any(text, olds, new, label):
    if new in text:
        return text
    for old in olds:
        if old in text:
            EDITS[0] += 1
            return text.replace(old, new, 1)
    LOG.append(f"ANCHOR-MISS-ANY {label}")
    return text

def rep(text, old, new, label):
    if old not in text:
        if new == "" or new in text:
            return text
        LOG.append(f"ANCHOR-MISS {label}")
        return text
    n = text.count(old)
    if n != 1:
        LOG.append(f"ANCHOR-COUNT({n}) {label}")
        return text
    EDITS[0] += 1
    return text.replace(old, new, 1)

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t, "**Problem:** An inductor stores energy `w_L = (1/2) L i^2`. Find the dimensions of the stored-energy expressions.",
        "**Problem:** An inductor stores energy `w_L = (1/2) L i^2` (take `L = 0.5 H`, `i = 2 A` for the numeric check) and a capacitor stores `w_C = (1/2) C v^2` (take `C = 100 µF`, `v = 100 V`). Find the dimensions of the stored-energy expressions and their values at these points.", "CH00 Ex0.4 stem inputs")
t = rep(t, "**Problem:** Let `v(t) = 5 sin(20t)` volts, with `t` in seconds. Find `dv/dt` as a function of time.",
        "**Problem:** Let `v(t) = 5 sin(20t)` volts, with `t` in seconds. Find `dv/dt` as a function of time and its value at `t = 0.1 s`.", "CH00 Ex0.11 stem evaluation instant")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t, "Find the one-way resistance of the run.",
        "Find the one-way resistance of the run, and the voltage drop and heating when it carries 16 A on a 230 V supply.", "CH01 Ex1.18 stem 16A/230V")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "is valid only while at least one independent source is alive in the circuit: with no independent source present, both `Voc` and `Isc` are zero and the ratio is `0/0` — indeterminate, not a resistance.",
        "is valid only when `Isc ≠ 0`: with no independent source present both `Voc` and `Isc` are zero, and a balanced port can give `Voc = Isc = 0` even with live sources, so the ratio can be `0/0` — indeterminate, not a resistance.", "CH02 Voc/Isc criterion")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t, "**Problem:** From a capacitor's terminals, 2 kΩ and 3 kΩ both lead to killed sources. Find the resistance seen by the capacitor.",
        "**Problem:** From a capacitor's terminals, 2 kΩ and 3 kΩ both lead to killed sources. Find the resistance seen by the capacitor and the time constant with `C = 10 µF`.", "CH03 Ex3.5 stem C")
t = rep(t, "100 → 50 → 25 → 12.5 percent steps", "100% → 50% → 25% → 12.5% of the initial voltage steps", "CH03 Ex3.12 percent wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "The switching instant decides how large the transient is: switching at the voltage peak starts the steady-state current near its own peak in opposition, minimising the transient; switching at voltage zero maximises it.",
        "The switching instant decides how large the transient is: the decaying term starts by cancelling the steady-state current at the switching instant, so its initial size is `|Im·sin(ωt_switch − φ)|` — zero when switching at `ωt_switch = φ` (steady-state current itself zero) and largest at `ωt_switch = φ ± 90°`. Switching at the voltage zero in Worked Example 4.19 is near that worst case only because φ = 72.3432° is close to 90°.", "CH04 switching instant statement")
t = rep(t, "(For the 325 V peak of Worked Example 0.2, use 229.81 V.)",
        "(Worked Example 0.2 peaks at 325.27 V for 230 V rms.)", "CH04 Ex4.20 325V parenthetical")
t = rep(t, "Chapter 0 (Section 0.4.1) generates amplitude phasors from time functions. Divide by √2 to restate in RMS, or multiply RMS phasors by √2 to restate in amplitude.",
        "Section 0.4.1 generates the locked RMS phasor directly from a time function (peak divided by √2). To draw the waveform itself, multiply the RMS phasor by √2 to restate it in amplitude form inside `v(t) = Re{√2·V·e^(jωt)}`.", "CH04 4.8.11 Ch0 phasor output")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "Let `v(t) = Vm·sin(ωt)` and a lagging load draw `i(t) = Im·sin(ωt − φ)`. Multiplying:",
        "Let `v(t) = Vm·cos(ωt)` and a lagging load draw `i(t) = Im·cos(ωt − φ)` (the locked cosine reference). Multiplying:", "CH05 5.1.1 cosine derivation")
t = rep(t, "`p(t) = v·i = (Vm·Im/2)·[cos φ − cos(2ωt − φ)]`",
        "`p(t) = v·i = (Vm·Im/2)·[cos φ + cos(2ωt − φ)]`", "CH05 derivation product form")
t = rep(t, "`p(t) = P·(1 − cos 2ωt) − Q·sin 2ωt`",
        "`p(t) = P·(1 + cos 2ωt) + Q·sin 2ωt`", "CH05 derivation expanded form")
t = rep(t, "For `v = V_m sin(ωt)` and lagging current, instantaneous power swings between positive and negative values.",
        "For `v = V_m cos(ωt)` and lagging current, instantaneous power swings between positive and negative values.", "CH05 5.6.1 cosine reference")
t = rep(t, "Instantaneous power regroups as `p(t) = P − |S|·cos(2ωt − φs)`: the oscillation amplitude is |S| itself (derived in Section 5.1.1). The average over a cycle is P.",
        "Instantaneous power regroups as `p(t) = P + |S|·cos(2ωt − φs)`: the oscillation amplitude is |S| itself (derived in Section 5.1.1). The average over a cycle is P.", "CH05 Ex5.7 regrouped form")
t = rep(t, "3. Peak: `p_max = P + |S| = 120 + 200 = 320.0 W`, when the cosine equals −1.",
        "3. Peak: `p_max = P + |S| = 120 + 200 = 320.0 W`, when the cosine equals +1.", "CH05 Ex5.7 peak condition")
t = rep(t, "- **P5.18** Derive from `p(t) = P(1 − cos2ωt) − Q sin2ωt` that the extrema are `P ± |S|`. `[C]`",
        "- **P5.18** Derive from `p(t) = P(1 + cos2ωt) + Q sin2ωt` that the extrema are `P ± |S|`. `[C]`", "CH05 P5.18 cosine form")
t = rep(t, "parallels a lossless capacitor `C = 25.3303 µF` (the Worked Example 5.9 branch values regrouped). Resonance remains near `f0 = 100 Hz`. Find Rd, Q and the bandwidth of the tank.",
        "parallels a lossless capacitor `C = 25.3303 µF` (the Worked Example 5.9 branch values regrouped), across a 10 V source. Resonance remains near `f0 = 100 Hz`. Find Rd, Q and the bandwidth of the tank.", "CH05 Ex5.11 stem 10V")
_dup = " Quality factor `Q = ω0L/R = 62.8319/10 = 6.2832`, so the bandwidth (ideal-frequency convention) is `Δf = f0/Q = 100/6.2832 = 15.9155 Hz`."
while _dup + _dup in t:
    t = t.replace(_dup + _dup, _dup)
    EDITS[0] += 1
t = rep_any(t, ["2. Supply current at resonance is minimal: line current is just `V/Rd`."],
        "2. Supply current at resonance is minimal: line current is just `V/Rd`." + _dup, "CH05 Ex5.11 bandwidth stated")
t = rep(t, "1. Excited at 230 V: line current is minimal, `I = 230/394.7841 = 0.5826 A`.",
        "1. Excited at 230 V: line current is minimal, `I = 230/394.7841 = 0.5826 A` (ideal-frequency value; at exactly 100 Hz the tank impedance is `394.784 − j62.832 Ω`, `|Z| = 399.75 Ω`, giving `0.5754 A` — Worked Example 5.11 step 4).", "CH05 Ex5.12 exact-100Hz note")
t = rep(t, "1. Branch circulating current: `Ibranch = 230/62.8319 = 3.6606 A`.",
        "1. Branch circulating current (capacitor branch; the lossy coil branch carries `230/63.623 = 3.6151 A`): `Ibranch = 230/62.8319 = 3.6606 A`.", "CH05 Ex5.10 branch qualifier")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t, "Each phase delivers `pR(t) = Vph·Iph·[cosφ − cos(2ωt − φ)]` pulsation at twice line frequency (the Section 5.1.1 form)",
        "Each phase delivers `pR(t) = Vph·Iph·[cosφ + cos(2ωt − φ)]` pulsation at twice line frequency (the Section 5.1.1 form)", "CH06 pR cosine sign")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "(Sections 7.2 and 7.7.6 leakage management)", "(Section 7.2; see Section 7.7.10 on leakage inductance)", "CH07 7.7.6 self-citation")
t = rep(t, "(Sections 7.2 and 7.7.19 note)", "(Section 7.2)", "CH07 7.7.19 self-citation")
t = rep(t, "per Sections 7.4 and 7.7.20 saturation discipline", "per Section 7.4 saturation discipline", "CH07 7.7.20 self-citation")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "**Problem:** Flux reduced by 20 percent at fixed armature voltage. Find the new speed at the reduced flux.",
        "**Problem:** Flux reduced by 20 percent at fixed armature voltage, starting from a 1000 rpm operating point. Find the new speed at the reduced flux.", "CH09 Ex9.7 stem base speed")
t = rep(t, "If the same shaft power is delivered at 900 rpm instead", "If the same developed power is delivered at 900 rpm instead", "CH09 P9.16 developed power")
t = rep(t, "The electrical transient is five times faster than the mechanical one, so the decoupled `τm` formula is legitimate here (`τe` much less than `τm`).",
        "The electrical transient is five times faster than the mechanical one (`τe = 0.01 s` against `τm = 0.0504 s`), so the decoupled `τm` formula gives the right order of magnitude — the Engineering check shows it is only rough.", "CH09 Ex9.17 separation wording 1")
t = rep(t, "the slow root sits near the decoupled mechanical rate `1/τm = 19.84 /s` and the fast root near the electrical rate `1/τe = 100 /s`, confirming time-scale separation.",
        "the slow root (−27.25 /s) lies within about 37% of the decoupled mechanical rate `1/τm = 19.84 /s` and the fast root (−72.79 /s) within about 27% of the electrical rate `1/τe = 100 /s`: the separation is real (roots a factor 2.7 apart) but approximate.", "CH09 Ex9.17 separation wording 2")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "Torque peaks between rated slip and standstill.\nThat peak (breakdown torque) caps overload capability.",
        "Torque peaks between rated slip and standstill. With deep-bar or double-cage rotors the curve can sag between standstill and breakdown (the pull-up minimum, or crawl saddle): a load demanding more torque there stalls mid-acceleration, so starter selection must clear the saddle (Section 10.8.18).\nThat peak (breakdown torque) caps overload capability.", "CH10 10.8.1 crawl sentence")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "Motor convention: `Ef` lags `V` by `−δ` (rotor lagging the rotating field), the same sine law reads negative output — power absorbed.",
        "Motor convention: `Ef` lags `V` by `δ` (generator-convention angle `−δ`; rotor lagging the rotating field), so the same sine law reads negative output — power absorbed.", "CH11 11.4.8 motor convention")
t = rep(t, "- **P11.9** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns. Find generated emf per phase. `[B]`",
        "- **P11.9** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns, winding factor `kw = 1`. Find generated emf per phase. `[B]`", "CH11 P11.9 stem kw")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "at the price of a square-law scale (`θ ∝ i²` for shaped vanes) and the `dL/dθ` shaping that vanes provide.",
        "at the price of a square-law scale (`θ ∝ i²` when `dL/dθ` is constant; shaped vanes vary `dL/dθ` with deflection to approach `θ ∝ i`) and the `dL/dθ` shaping that vanes provide.", "CH12 12.1.2 shaped vanes")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "Capacitor-input coupling networks (Section A.5.22 divider stiffness family) face the identical trade.",
        "Divider stiffness (Section A.5.22) faces the identical trade in bias networks.", "APP_A ExA.17 step6 pointer")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "**Parts (bench values).** 12 V and 6 V supplies; series 2 Ω and 1 Ω (2 W); decade box with 0.1 Ω increments covering ≤1 Ω (the half-voltage point needs RL = Rth = 0.6667 Ω); ammeter 0–2 A for the slope points and a 0–10 A range for the half-voltage point (6 A); voltmeter 0–20 V.",
        "**Parts (bench values).** 12 V and 6 V supplies; series 2 Ω and 1 Ω, wirewound 50 W and 10 W (at the half-voltage point they dissipate 32 W and 4 W); decade box with 0.1 Ω increments covering 0.5–5 Ω, rated at least 25 W (the half-voltage point `RL = Rth = 0.6667 Ω` dissipates 24 W); ammeter 0–2 A for slope points with `RL > 3.33 Ω` and a 0–10 A range for the half-voltage and low-`RL` points (load current 6 A at `RL = 0.6667 Ω`); voltmeter 0–20 V.", "APP_B L4 parts ratings")
t = rep(t, "(a) bridge rectifier 12 V AC → 1N4007 bridge → RC load;",
        "(a) bridge rectifier 12 V AC → 1N4007 bridge → 220 Ω resistive load (470 µF reservoir switched out for the average run, reconnected afterwards);", "APP_B L13 circuit resistive run")
t = rep(t, "load 220 Ω + 470 µF; BC547-class BJT", "load 220 Ω + 470 µF reservoir (switched out for run (a)'s average reading); BC547-class BJT", "APP_B L13 parts capacitor")
t = rep(t, "(a) Rectifier with resistive load: record average output.",
        "(a) Rectifier with resistive load only (capacitor disconnected): record average output. Then reconnect the capacitor and record the peak-held output.", "APP_B L13 procedure capacitor")
t = rep(t, "**Calculations.** Rectifier averages vs `V_m/π`, `2V_m/π`. Gains vs formulas.",
        "**Calculations.** Bridge (full-wave) resistive average vs `2V_m/π`; `V_m/π` is the half-wave figure, for comparison only. Gains vs formulas.", "APP_B L13 calculations half-wave")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t, "- **P2.6**: Vth = 8.0 V, Rth = 2.0 ohm\n1. Formula: Open-circuit (load removed): `Vth = 24 × 3/(6+3)`; Rth = parallel: `6‖3`.\n2. Substitution: `Vth = 8.0 V`, `Rth = 18/9 = 2.0 Ω`",
        "- **P2.6**: Vth = 24.0 V, Rth = 6.0 Ω\n1. Formula: Open-circuit (removable 3 Ω load removed): `Vth = 24 V` (no current in the 6 Ω feed, so no drop); `Rth = 6 Ω` (source shorted, load removed).\n2. Substitution: `Vth = 24.0 V`, `Rth = 6.0 Ω` (check: load current `24/(6+3) = 2.6667 A`)", "APP_C P2.6 correct Thevenin")
for old, new in [
    ("CH01: Worked Examples 1.1–1.16 (16).", "CH01: Worked Examples 1.1–1.9, 1.11, 1.12, 1.14, 1.16, 1.18, 1.20, 1.21 (16)."),
    ("CH02: Worked Examples 2.1–2.15 (15).", "CH02: Worked Examples 2.1–2.10, 2.12, 2.17–2.20 (15)."),
    ("CH03: Worked Examples 3.1–3.16 (16).", "CH03: Worked Examples 3.1–3.9, 3.11, 3.12, 3.14, 3.17–3.19, 3.21 (16)."),
    ("CH04: Worked Examples 4.1–4.16 (16).", "CH04: Worked Examples 4.1–4.9, 4.17–4.23 (16)."),
    ("CH06: Worked Examples 6.1–6.14 (14).", "CH06: Worked Examples 6.1–6.9, 6.13, 6.15–6.18 (14)."),
    ("CH07: Worked Examples 7.1–7.13 (13).", "CH07: Worked Examples 7.1–7.8, 7.10, 7.17–7.20 (13)."),
    ("CH08: Worked Examples 8.1–8.16 (16).", "CH08: Worked Examples 8.1–8.11, 8.15, 8.18, 8.20–8.22 (16)."),
    ("CH09: Worked Examples 9.1–9.13 (13).", "CH09: Worked Examples 9.1–9.9, 9.11, 9.14, 9.15, 9.17 (13)."),
    ("CH10: Worked Examples 10.1–10.12 (12).", "CH10: Worked Examples 10.1–10.7, 10.11–10.15 (12)."),
    ("CH12: Worked Examples 12.1–12.18 (18).", "CH12: Worked Examples 12.1–12.6, 12.10–12.15, 12.21, 12.22, 12.24, 12.26–12.28 (18)."),
    ("Appendix A: Worked Examples A.1–A.20 (20).", "Appendix A: Worked Examples A.1–A.8, A.10, A.12, A.13, A.15–A.19, A.21–A.24 (20)."),
    ("Numbering is continuous within each file; use find-on-page in the PDF for any value.",
     "Labels are stable within each file; numbers retired with cut duplicate drills are simply absent. Use find-on-page in the PDF for any value."),
]:
    t = rep(t, old, new, f"APP_C index {old[:28]}")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
