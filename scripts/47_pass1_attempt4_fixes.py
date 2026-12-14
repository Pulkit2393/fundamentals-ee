#!/usr/bin/env python3
"""Pass-1 attempt-4 fixes: confirmed + wording findings from the 4-reader review.
Idempotent. Numbers recomputed centrally:
- AppA ExA.18 drop-clipped integration: 110 V -> Vdc 97.6388, Vrms 108.7412, ripple 0.4903
  (0.4904 on the book's Vdc); 230 V same basis -> 0.4867 (ideal 0.4834 both)
- CH05 ring vs resonance: sqrt(628.3185^2-50^2)=626.33, not 628.3185
- CH06 Ex6.15: sqrt(3)*415*28*0.85 = 17107.4658 W (stem now carries the 28 A)
- CH08 regulation: 2.40*0.8 + 4.3863*0.6 = 4.5518% (unchanged value, notation only)
"""
import pathlib, re, sys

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

def repall(text, old, new, label):
    if old not in text:
        if new in text:
            return text
        LOG.append(f"ANCHOR-MISS-ALL {label}")
        return text
    EDITS[0] += text.count(old)
    return text.replace(old, new)

# ---------------------------------------------------------------- CH00 (QD2: T/tau)
p, t = load("CH00*.md")
t = rep(t, "`T` is the time constant, measured in seconds.",
        "`τ` is the time constant, measured in seconds (not the temperature symbol `T` of Section 0.1.1).", "CH00 0.8.1 tau definition")
t = rep(t, "**Engineering check:** Time constant here is `T = L/R`. ✓",
        "**Engineering check:** Time constant here is `τ = L/R`. ✓", "CH00 tau check L/R")
t = rep(t, "Raising `e` to a power `−t/T` shrinks by the factor `e` whenever `t` grows by `T`.",
        "Raising `e` to a power `−t/τ` shrinks by the factor `e` whenever `t` grows by `τ`.", "CH00 0.10.1 tau")
t = rep(t, "1. Time constant: `T = L/R = 0.02 s`.", "1. Time constant: `τ = L/R = 0.02 s`.", "CH00 0.11.4 tau")
t = rep(t, "`T = RC` or `L/R` with positive component values is positive.",
        "`τ = RC` or `L/R` with positive component values is positive.", "CH00 0.11.6 Error5 tau")
t = rep(t, "d/dt [e^(t/T)] = (1/T) e^(t/T)", "d/dt [e^(t/τ)] = (1/τ) e^(t/τ)", "CH00 derivative tau")
t = rep(t, "∫ e^(-t/T) dt = -T e^(-t/T)", "∫ e^(-t/τ) dt = -τ e^(-t/τ)", "CH00 integral tau")
t = rep(t, "\nx(t) = x_final + (x0 - x_final) e^(-t/T)\n", "\nx(t) = x_final + (x0 - x_final) e^(-t/τ)\n", "CH00 template tau")
t = rep(t, "Capacitor voltage decays as `e^(-t/T)`.", "Capacitor voltage decays as `e^(-t/τ)`.", "CH00 decay tau")
t = rep(t, "therefore decays as `e^(-2t/T)`.", "therefore decays as `e^(-2t/τ)`.", "CH00 energy decay tau")
t = rep(t, "- First-order response: `x(t) = x_final + (x0 - x_final) e^(-t/T)`.",
        "- First-order response: `x(t) = x_final + (x0 - x_final) e^(-t/τ)`.", "CH00 summary tau")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "Wheatstone bridges with strain gauges (Appendix A sensors) convert micro-resistance changes into measurable unbalance voltages.",
        "Wheatstone bridges with strain gauges convert micro-resistance changes into measurable unbalance voltages (the generic resistive-sensor signal chain is Appendix A, Section A.5.19).", "CH02 Ex2.10 AppA pointer")
t = rep(t, "Chapter 4 recovers ordinary power balance from it.",
        "Chapter 4 presents ordinary power balance directly from the phasor product, without invoking the theorem.", "CH02 Tellegen pointer")
t = rep(t, "Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer impedance is identical in the two directions, exactly as reciprocity requires.",
        "Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer admittance `Isc/12 = 0.096774 S` is identical in the two directions, exactly as reciprocity requires (`y12 = y21`, equivalent here to `z12 = z21`).", "CH02 Ex2.8 transfer admittance")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t, "3. The negative sign means current flows opposite to the assumed discharge direction.",
        "3. The negative sign means current flows opposite to the passive reference direction in the KVL above (into the capacitor's positive plate) — physically, the capacitor is discharging.", "CH03 Ex3.6 sign label")
t = rep(t, "negative sign meaning current flows opposite to the assumed passive discharge direction.",
        "negative sign meaning current flows opposite to the passive reference direction — physically, discharge.", "CH03 Ex3.18 sign label")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "Faraday's law (Chapter 1) then induces", "Faraday's law (Chapter 7) then induces", "CH04 Faraday chapter pointer")
t = rep(t, "Plotting impedance as frequency sweeps draws a locus: resistance verticals, reactance horizontals. Series RC loci drop vertically as frequency rises; series RL loci climb.",
        "Plotting impedance as frequency sweeps draws a locus: resistance horizontal, reactance vertical. Series RL loci climb as frequency rises; series RC loci rise toward the resistance axis (their negative reactance shrinks in magnitude).", "CH04 4.8.15 locus axes")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "Chapter 3 ring frequency and Chapter 5 resonance frequency are the same `ω0`.",
        "Chapter 3 ring frequency `ωd = √(ω0² − α²)` and Chapter 5 resonance frequency `ω0 = 1/√(LC)` differ by the damping term — equal only as `α → 0` (Worked Example 3.6: `ω0 = 316.2278 rad/s` but `ωd = 300 rad/s`).", "CH05 5.6.11 ring vs resonance")
t = rep(t, "**Answer:** Minimum (loss component only, ideal tank).",
        "**Answer:** Minimum (loss component only; zero for a lossless ideal tank).", "CH05 5.6.7 Q3 wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep_any(t, ["**Problem:** Balanced load absorbs `P = 17.11 kW` at pf 0.85 (415 V, delta-connected motor load). Find both wattmeter readings for this load.",
        "**Problem:** Balanced load absorbs `P = √3 × 415 × 28 × 0.85 = 17.1075 kW` at pf 0.85 (415 V, 28 A line current, delta-connected motor load). Find both wattmeter readings for this load."],
        "**Problem:** Balanced load on 415 V draws 28 A at pf 0.85 (delta-connected motor load); absorbed power is 17.1075 kW. Find both wattmeter readings for this load.", "CH06 Ex6.15 stem 28A")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08 (QB1: %R notation)
p, t = load("CH08*.md")
_n = len(re.findall(r"%R(?!eg)", t))
t = re.sub(r"%R(?!eg)", "R%", t)
EDITS[0] += _n
if _n == 0 and "R%" not in t:
    LOG.append("ANCHOR-MISS-ALL CH08 percent-R sweep")
t = repall(t, "%X", "X%", "CH08 percent-X sweep")
t = rep(t, "R% ≈ R% cos φ ± X% sin φ      (+ lagging, − leading)",
        "%Reg ≈ R% cos φ ± X% sin φ      (+ lagging, − leading)", "CH08 8.5 regulation symbol")
t = rep(t, "Find R%, X% and the full-load regulation at pf 0.8 lagging.",
        "Find R%, X% and the full-load regulation %Reg at pf 0.8 lagging.", "CH08 Ex8.5 problem regulation symbol")
t = rep(t, "`R% ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%`",
        "`%Reg ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%`", "CH08 Ex8.5 step1 regulation symbol")
t = rep(t, "approximate voltage regulation R% ≈ R%cosφ ± X%sinφ",
        "approximate voltage regulation %Reg ≈ R%cosφ ± X%sinφ", "CH08 core derivation heading regulation symbol")
t = rep(t, "on the rated (full-load) base of Section 8.5: `R% ≈ R%·cosφ ± X%·sinφ`, plus for lagging",
        "on the rated (full-load) base of Section 8.5: `%Reg ≈ R%·cosφ ± X%·sinφ`, plus for lagging", "CH08 core derivation step4 regulation symbol")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11 (QC1: stepper grouping)
p, t = load("CH11*.md")
t = rep(t, "Variable-reluctance (VR) and unipolar drives energise one polarity sequence at a time:\n\n```\nVR / unipolar: step angle = 360° / (m × Nr)\n```\n\nBipolar hybrid drives energise each phase in both polarities in turn, doubling the steps per electrical cycle:\n\n```\nHybrid (bipolar): step angle = 360° / (2 × m × Nr)\n```",
        "Variable-reluctance (VR) steppers energise one phase polarity sequence at a time:\n\n```\nVR: step angle = 360° / (m × Nr)\n```\n\nHybrid steppers (unipolar or bipolar drive) energise each phase in both polarities in turn, doubling the steps per electrical cycle:\n\n```\nHybrid (unipolar or bipolar): step angle = 360° / (2 × m × Nr)\n```", "CH11 11.3.2 stepper grouping")
t = rep(t, "- Stepper step angle: VR/unipolar `360°/(m·Nr)`; bipolar hybrid `360°/(2·m·Nr)`.",
        "- Stepper step angle: VR `360°/(m·Nr)`; hybrid (unipolar or bipolar) `360°/(2·m·Nr)`.", "CH11 summary stepper grouping")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12 (QC2: multiplier wording)
p, t = load("CH12*.md")
t = rep(t, "2. Multiplier resistors in series, one per range:",
        "2. Total multiplier resistance for each range (in a tapped cumulative string the added 50 V section is 80000 Ω):", "CH12 Ex12.21 multiplier wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A (QD1: ripple conventions)
p, t = load("APP_A*.md")
t = rep(t, "Ripple factor: `√(Vrms² − Vdc²)/Vdc = √(12100 − 9532.55)/97.6348 = 50.67/97.6348 = 0.519`.",
        "Ripple factor (drop-corrected RMS `Vrms = 108.7412 V` for the clipped waveform): `√(Vrms² − Vdc²)/Vdc = √(108.7412² − 97.6348²)/97.6348 = 47.88/97.6348 = 0.4904`.", "APP_A ExA.18 drop-corrected Vrms")
t = rep(t, "(0.519 against 0.4834 at 230 V)", "(0.4904 against 0.4867 at 230 V on the same drop-inclusive basis)", "APP_A ExA.18 consistent comparison")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C (QB1 percent sweep)
p, t = load("APP_C*.md")
t = repall(t, "%R", "R%", "APP_C percent-R sweep")
t = repall(t, "%X", "X%", "APP_C percent-X sweep")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
