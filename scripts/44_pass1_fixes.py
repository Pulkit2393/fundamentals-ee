#!/usr/bin/env python3
"""Verification pass-1 fixes: every confirmed finding from the pass-1 review.
Idempotent. Numeric fixes SymPy-verified in-session."""
import pathlib, re, sys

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

def repall(text, old, new, label):
    n = text.count(old)
    if n == 0:
        if new in text:
            return text
        LOG.append(f"ANCHOR-MISS {label}")
        return text
    EDITS[0] += 1
    return text.replace(old, new)

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t, "Design: choose one E12 pair (R in kΩ, C in µF) giving a time constant τ = RC = 2 ms.",
        "Design: choose one E24 pair (R in kΩ, C in µF) giving a time constant τ = RC = 2 ms.", "CH00 P0.19 E24")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t, "**Engineering check:** Chapter 12 wiring sizing (Section 12.4.1) computes shorter runs the same way; this longer one shows drop, not heat, becoming the binding limit.",
        "**Engineering check:** Chapter 12 wiring sizing (Section 12.4.1) states the same voltage-drop limit rule; this longer run shows drop, not heat, becoming the binding limit.", "CH01 wiring claim")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "2. Current: `I = 230/31.831 = 7.2257 A`, leading voltage by 90°.\n\n**Engineering check:** Capacitive reactive power is quoted as negative under the inductive-positive convention. ✓",
        "2. Current: `I = 230/31.831 = 7.2257 A`, leading voltage by 90°.\n\n3. Reactive power: `Q = −230 × 7.2257 = −1661.9 var` (capacitive, inductive-positive convention).\n\n**Engineering check:** Capacitive reactive power is quoted as negative under the inductive-positive convention. ✓", "CH04 Ex4.4 Q step added")
t = rep(t, "2. Current: `I = 100/22.3607 = 4.4721 A` at angle `-63.4349°`.\n\n**Engineering check:** Inductive excess makes current lag. ✓",
        "2. Current: `I = 100/22.3607 = 4.4721 A` at angle `-63.4349°`.\n\n3. Power factor: `cosφ = 10/22.3607 = cos63.4349° = 0.4472` lagging.\n\n**Engineering check:** Inductive excess makes current lag. ✓", "CH04 Ex4.6 pf step added")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "**Problem:** `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF`. Find ω0, f0, Q and the element voltages at resonance.",
        "**Problem:** `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF`, driven by 10 V rms at resonance. Find ω0, f0, Q and the element voltages at resonance.", "CH05 Ex5.4 drive stated")
t = rep(t, "**Problem:** `R = 10 Ω`, `L = 0.1 H`, `C = 25.3303 µF`. Find ω0, f0 and the branch currents at resonance.",
        "**Problem:** `R = 10 Ω`, `L = 0.1 H`, `C = 25.3303 µF`, driven by 10 V rms at resonance. Find ω0, f0 and the branch currents at resonance.", "CH05 Ex5.9 drive stated")
t = rep(t, "8. With 10 V supply, coil and capacitor each see `62.8319 V`.",
        "8. With 10 V supply, branch current is `I = 10/10 = 1 A`; coil and capacitor each see `62.8319 V`.", "CH05 Ex5.9 branch current added")
t = rep(t, "(the Section 5.3 branch values regrouped)", "(the Worked Example 5.9 branch values regrouped)", "CH05 Ex5.11 branch cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t, "`IA = (230 − 73.1818 + j18.1078)/10 = 15.6818 + j1.8108 = 15.786∠6.5817° A`",
        "`IA = (230 − 73.1818 + j18.1078)/10 = 15.6818 + j1.8108 = 15.786∠6.5869° A`", "CH06 IA polar")
t = rep(t, "`IB = (230∠−120° − VNn)/20 = (−115 − j199.1859 − 73.1818 + j18.1078)/20 = −9.4091 − j9.0539 = 13.0537∠−136.0851° A`",
        "`IB = (230∠−120° − VNn)/20 = (−115 − j199.1859 − 73.1818 + j18.1078)/20 = −9.4091 − j9.0539 = 13.0577∠−136.1021° A`", "CH06 IB polar")
t = rep(t, "`IC = (230∠120° − VNn)/30 = (−115 + j199.1859 − 73.1818 + j18.1078)/30 = −6.2727 + j7.2431 = 9.5758∠130.8793° A`",
        "`IC = (230∠120° − VNn)/30 = (−115 + j199.1859 − 73.1818 + j18.1078)/30 = −6.2727 + j7.2431 = 9.5817∠130.8934° A`", "CH06 IC polar")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "Gap reluctance: `R_gap = 0.001/(4π×10^-7 × 10^-3) = 795774.7155 A-t/Wb`",
        "Gap reluctance: `ℛ_gap = 0.001/(4π×10^-7 × 10^-3) = 795774.7155 A-t/Wb`", "CH07 R_gap symbol")
t = rep(t, "saturation absorbs the excess mmf at 13× the incremental cost",
        "saturation absorbs the excess mmf at about 9.4× the incremental cost", "CH07 saturation ratio")
t = rep(t, "`R1 = 100000`, `R2 = 300000 A-t/Wb`", "`ℛ1 = 100000`, `ℛ2 = 300000 A-t/Wb`", "CH07 Ex7.5 problem symbols")
t = rep(t, "total permeance `1/R1 + 1/R2`", "total permeance `1/ℛ1 + 1/ℛ2`", "CH07 Ex7.5 step1 symbols")
t = rep(t, "Welding transformers design leakage as the drooping characteristic itself (Section 9.7.8 extended study companion idea).",
        "Welding transformers design leakage as the drooping characteristic itself.", "CH07 welding cite deleted")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Find the speed ratio between the two operating points.",
        "**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Point B: `Ia = 40 A`, flux proportional to 2 units, `Eb = 190 V`. Find the speed ratio between the two operating points.", "CH09 Ex9.11 Point B in stem")
n_eg = len(re.findall(r"\bE_g\b", t))
if n_eg:
    t = re.sub(r"\bE_g\b", "Eg", t)
    EDITS[0] += 1
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "`Xm = 230.9401/5.8712 = 39.3346 Ω` (slightly understated because friction inflates the `Ic` share — the declared approximation of step 1).",
        "`Xm = 230.9401/5.8712 = 39.3346 Ω` (slightly overstated because friction inflates the `Ic` share, understating `Imag` — the declared approximation of step 1).", "CH10 Xm direction")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "Overexcitation supplies lagging vars (overcompensated operation).",
        "Overexcitation supplies leading (capacitive) vars (overcompensated operation).", "CH11 overexcitation vars")
t = rep(t, "Power transferred across synchronous reactance (simplified): `P ∝ (V·E/Xs)·sin δ`.",
        "Power transferred across synchronous reactance (simplified): `P ∝ (V·Ef/Xs)·sin δ`.", "CH11 bare E in 11.4.8")
t = rep(t, "**Engineering check:** Excitation boost raises E and therefore the whole sine curve (Example 11.9 formula)",
        "**Engineering check:** Excitation boost raises Ef and therefore the whole sine curve (Example 11.9 formula)", "CH11 bare E in check")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "Wet-body contact lowers body resistance sharply.\nWet skin drops `Rbody` sharply, so",
        "Wet skin drops `Rbody` sharply, so", "CH12 duplicated wet-body sentence")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "**Problem:** Bias current `I_C = 1 mA`. Find the transconductance gm and the voltage gain.",
        "**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`. Find the transconductance gm and the voltage gain.", "APP_A ExA.5 RC in stem")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "ammeters 0–300 mA; voltmeter 0–15 V.", "ammeters 0–1 A; voltmeter 0–15 V.", "APP_B L2 meter range")
t = rep(t, "Two-source network of Section 2.1.2 / Worked Example 2.4 form:",
        "Two-source network of Section 2.1.2 / Worked Example 2.2 form:", "APP_B L4 form cite")
t = rep(t, "decade box 0–999 Ω set to 10 Ω increments; meters 0–2 A / 0–20 V.",
        "decade box with 0.1 Ω increments covering ≤1 Ω (the half-voltage point needs RL = Rth = 0.6667 Ω); ammeter 0–2 A for the slope points and a 0–10 A range for the half-voltage point (6 A); voltmeter 0–20 V.", "APP_B L4 ranges")
t = rep(t, "or C = 10 µF/450 V; meters true-rms 0–1 A / 0–30 V.",
        "or C = 10 µF/450 V; variac 0–110 V on the secondary, run at ≤30 V (I = 0.2849 A, resistor dissipation 3.82 W); meters true-rms 0–1 A / 0–30 V.", "APP_B L6 variac levels")
t = rep(t, "Generator 0.2–20 kHz sine;", "Generator 0.02–20 kHz sine (20 Hz–20 kHz);", "APP_B L7 generator range")
t = rep(t, "wattmeters 0–5 A/500 V", "wattmeters 0–20 A/500 V", "APP_B L9 wattmeter range")
t = rep(t, "mirror the Chapter 2 Norton worked example (Worked Example 2.20): predicted `Vth = 8.0000 V`",
        "mirror the Chapter 2 Norton worked example (Worked Example 2.3): predicted `Vth = 8.0000 V`", "APP_B L4 Norton cite")
t = repall(t, "(Section 3.6 extended study)", "(Section 3.6.12 discharge landmarks)", "APP_B semilog cites")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = repall(t, "234.7369 Ω", "234.7428 Ω", "APP_C P8.12 Xm value (header+subst)")
t = rep(t, "leading `1.92 − 2.6318 = −0.6107%`", "leading `1.92 − 2.6318 = −0.7118%`", "APP_C P8.16 subst value")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)} eg_tokens={n_eg}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
