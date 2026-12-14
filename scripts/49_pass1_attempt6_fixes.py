#!/usr/bin/env python3
"""Pass-1 attempt-6 fixes: confirmed + wording findings, 4-reader review.
Idempotent. Values recomputed centrally:
- CH02 Ex2.18 with stated polarity (source + at top, left arm): i2=8/6=1.3333 A,
  i1=3.3333 A, Vm=5.3333 V (unchanged solution)
- CH07 Ex7.3: L = 500^2*(4pi*1e-7*800)*2.0e-3/0.25 = 2.0106 H (energies unchanged steps)
- CH11 saliency: dP/dd at 90deg = -3V^2(1/Xq-1/Xd) < 0 for Xd>Xq, peak below 90deg (Sec 11.2.3)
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

def repall(text, old, new, label):
    if old not in text:
        if new in text:
            return text
        LOG.append(f"ANCHOR-MISS-ALL {label}")
        return text
    EDITS[0] += text.count(old)
    return text.replace(old, new)

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "Mesh 1 (left) contains a 12 V source and a 2 Ω resistor in its top arm.",
        "Mesh 1 (left) contains a 12 V source in its left arm, positive terminal at the top (a rise for clockwise mesh-1 travel), and a 2 Ω resistor in its top arm.", "CH02 Ex2.18 stem polarity")
t = rep(t, "The ratio `Rth = V_oc/I_sc` works only while independent sources remain active in the circuit.",
        "The ratio `Rth = V_oc/I_sc` works only when `Isc ≠ 0`.", "CH02 2.2.1 Voc/Isc condition")
t = repall(t, "works only while independent sources remain active", "works only when `Isc ≠ 0`", "CH02 Voc/Isc condition repeats")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "**Problem:** Coil: `N = 500`, `l = 0.25 m`, `A = 2.0×10^-3 m²`, `μr = 800`. Find the inductance of the coil.",
        "**Problem:** Coil: `N = 500`, `l = 0.25 m`, `A = 2.0×10^-3 m²`, `μr = 800`. Find the inductance of the coil and the stored energy at `i = 1.5 A` and `i = 2 A`.", "CH07 Ex7.3 stem currents")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "tachometer slip benchmarks the diagnostics subsection that follows",
        "tachometer slip benchmarks the diagnostics subsection (Section 10.8.5)", "CH10 10.8.17 diagnostics pointer")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "Resistance, saliency (two-reactance model) and saturation refine the skeleton in machines courses. The sine shape and its 90° ceiling survive every refinement.",
        "Resistance and saturation refine the skeleton in machines courses, and the sine shape with its 90° ceiling survives those refinements. Saliency (two-reactance model) is different: the reluctance term shifts the pull-out peak below 90°, toward 45° as it grows (Section 11.2.3).", "CH11 Ex11.9 step8 saliency ceiling")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "BEE scope: definitions and the kWh/kVA separation drill of Example 12.12.",
        "BEE scope: definitions and the kWh/kW separation drill of Example 12.12.", "CH12 12.7.14 drill wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "VCEO/VCE rounding in datasheets bounds safe operation.",
        "VCEO/VCE ratings in datasheets bound safe operation.", "APP_A A.5.6 ratings wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "Three-phase supply → two wattmeters (common line to both current coils, pressure coils to the third line) → balanced resistive/inductive load.",
        "Three-phase supply → two wattmeters (current coils in the R and B lines respectively, both pressure coils referenced to the common Y line) → balanced resistive/inductive load.", "APP_B L9 wattmeter connections")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
