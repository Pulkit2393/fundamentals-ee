#!/usr/bin/env python3
"""Pass-1 attempt-7 fixes: confirmed + wording findings, 4-reader review.
Idempotent. Numbers recomputed centrally:
- CH05 Ex5.12 coil branch: |10+j62.8319|=63.6227 ohm, 100/63.6227=1.5718 A
- AppA ExA.16: IC(beta50)=1.186, IC(beta100)=1.2863, IC(beta200)=1.3432 mA ->
  deviations -7.80% / +4.42% about nominal (book's own step-2 values)
- CH11 Ex11.13 audit: P prop. to Ef at fixed delta (8280 W at Ef=316.8912 V)
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
LOG = []
EDITS = [0]

def load(name):
    p = next(D.glob(name))
    return p, p.read_text(encoding="utf-8")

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

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t, "The algebraic sum of currents entering a node is zero.",
        "The algebraic sum of currents at a node is zero, with currents entering taken as positive and currents leaving as negative.", "CH01 1.4.1 KCL sign convention")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "6 V source absorbs 5.1429 W (its terminal voltage exceeds its emf).",
        "6 V source absorbs 5.1429 W (node voltage `VA = 6.8571 V` exceeds the 6 V emf, reversing the branch current into its positive terminal).", "CH02 2.10.2 absorption reason")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "`v(t) = Re{V·e^(jωt)}` with constant complex amplitude **V**.",
        "`v(t) = Re{V·e^(jωt)}` with constant complex amplitude **V** (a peak-amplitude phasor in this derivation; the locked RMS phasor is V/√2).", "CH04 4.3 peak declaration")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "reactive power, var (positive inductive)", "reactive power, var (positive inductive; not quality factor)", "CH05 5.1 Q disambiguation")
t = rep(t, "Quality factor measures selectivity:", "Quality factor `Q` (dimensionless, not reactive power) measures selectivity:", "CH05 5.3.2 Q disambiguation")
t = rep(t, "The same tank at 100 V excitation circulates branch current `100/62.8319 = 1.5915 A` through coil and capacitor while drawing only `100/394.7841 = 0.2533 A` from the source.",
        "The same tank at 100 V excitation circulates capacitor-branch current `100/62.8319 = 1.5915 A` and coil-branch current `100/63.6227 = 1.5718 A` (the lossy coil impedance magnitude), while drawing only `100/394.7841 = 0.2533 A` from the source.", "CH05 Ex5.12 branch currents")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t, "6. Single-phase wattmeter on unbalanced loads needs the three-wattmeter method instead.",
        "6. On four-wire unbalanced loads (loaded neutral) three single-phase wattmeters referenced to neutral are required instead; on three-wire unbalanced loads two wattmeters still total power correctly (only the tanφ recovery presumes balance).", "CH06 Ex6.8 step6 wire-count qualifier")
t = rep(t, "Motor starting kVA dips bus voltage by roughly starting-kVA divided by fault-kVA fraction.",
        "Motor starting kVA dips bus voltage by roughly the fraction starting-kVA/fault-kVA (`ΔV/V ≈ S_start/S_fault`).", "CH06 6.7.16 dip fraction wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "Two parallel conductors 0.1 m apart carrying 100 A each attract with:",
        "Two parallel conductors 0.1 m apart carrying 100 A each in the same direction attract with:", "CH07 7.7.13 current direction")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "(3) Reactive control: at fixed δ (fixed mechanical load), raising Ef (field current) raises Q delivered — the vertical axis of the V-curves (Figure 11.4) — while P stays put.",
        "(3) Reactive control: at fixed mechanical load (fixed P), raising Ef (field current) reduces δ and raises Q delivered while P stays put by premise — along the V-curves (Figure 11.4), armature current first falls to the unity-pf minimum then rises leading as excitation grows.", "CH11 11.2.3 reactive control")
t = rep(t, "Solid core laminations keep eddy loss sane on AC.",
        "Laminated cores (thin insulated sheets, not solid iron) keep eddy loss sane on AC.", "CH11 11.3.1 lamination wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "**Problem:** Ratio 200. Find the secondary current for a 600 A primary.",
        "**Problem:** CT 1000/5 A, ratio 200, burden class 10 VA (as in Worked Example 12.22). Find the secondary current for a 600 A primary and the permissible secondary loop impedance.", "CH12 Ex12.24 stem CT rating")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "IC moves only ±7 percent across a 4:1 β spread while IB moves 3.5-fold",
        "IC moves only −7.8 percent to +4.4 percent across a 4:1 β spread while IB moves 3.5-fold", "APP_A ExA.16 asymmetric spread")
t = rep(t, "IC only ±7 percent under stiff bias", "IC only −7.8 to +4.4 percent under stiff bias", "APP_A ExA.16 check spread")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "**Apparatus.** DC supply, rheostat, resistor/unknown wire, voltmeter, ammeter (moving-coil).",
        "**Apparatus.** DC supply, rheostat, resistor/unknown wire, micrometer, voltmeter, ammeter (moving-coil).", "APP_B L1 micrometer")
t = rep(t, "(measure, then compute ρ = RA/l)", "(measure diameter d with the micrometer, `A = πd²/4`, then compute ρ = RA/l)", "APP_B L1 wire diameter")
t = rep(t, "voltmeter across R (resonant voltage) and across L–C pair for magnification readings;",
        "voltmeter across R (resonant voltage), across L alone for `V_L` and across C alone for `V_C` (magnification readings);", "APP_B L7 voltmeter placement")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t, "- First order: `x(t)=x_final+(x0-x_final) e^(-t/T)`.",
        "- First order: `x(t)=x_final+(x0-x_final) e^(-t/τ)`.", "APP_C C.1 first-order tau")
t = rep(t, "- RC: `T=RC`. RL: `T=L/R` (R = Thevenin resistance at the element).",
        "- RC: `τ=RC`. RL: `τ=L/R` (R = Thevenin resistance at the element).", "APP_C C.1 RC/RL tau")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
