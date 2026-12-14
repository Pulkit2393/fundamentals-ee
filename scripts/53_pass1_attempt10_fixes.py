#!/usr/bin/env python3
"""Pass-1 attempt-10 fixes: confirmed + wording findings, 4-reader review.
Idempotent. Numbers recomputed centrally (exact fractions where needed):
- CH06 Ex6.18: |Ztot|^2 = 330.27778 -> I^2 = 161.48024, P = 4844.4071 W (final stands)
- CH06 Ex6.16: 3*(415^2/3)*16/400 = 6889.0000 W exact
- CH11 Ex11.9: 12100.7094*sin(8.7462deg) = 1840.0077 W (given-angle power now evaluated)
- CH07 Ex7.3: B at 1.5 A = mu0*800*500*1.5/0.25 = 3.0159 T (linear-model caveat added)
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

def repall(text, old, new, label):
    if old not in text:
        if new in text:
            return text
        LOG.append(f"ANCHOR-MISS-ALL {label}")
        return text
    EDITS[0] += text.count(old)
    return text.replace(old, new)

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t, "5. A capacitor stores `w_C = (1/2) C v^2`.",
        "5. A capacitor stores `w_C = (1/2) C v^2`; capacitance has units farad = coulomb per volt, so `C v^2` has units (C/V) × V² = C·V = J, matching the inductor chain.", "CH00 Ex0.4 capacitor dimensions")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03 (tau unification)
p, t = load("CH03*.md")
t = repall(t, "e^(-t/T)", "e^(-t/τ)", "CH03 exponent tau (ascii)")
t = repall(t, "−t/T", "−t/τ", "CH03 exponent tau (unicode)")
t = repall(t, "`T = ", "`τ = ", "CH03 backtick T= tau")
t = repall(t, "`T`", "`τ`", "CH03 standalone T tau")
t = rep(t, "With C = 10 µF: T = 1200 × 10×10^-6 = 0.012 s",
        "With C = 10 µF: τ = 1200 × 10×10^-6 = 0.012 s", "CH03 Ex3.5 tau bare")
t = rep(t, "v_C(t) = V0 e^(-t/τ)\nT = RC\n", "v_C(t) = V0 e^(-t/τ)\nτ = RC\n", "CH03 fence bare T=RC")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "Reactive power is the amplitude of that shuttle.",
        "The shuttle amplitude is `|S| = √(P²+Q²)` (Worked Example 5.7); Q is the amplitude of its quadrature component alone.", "CH05 5.6.1 shuttle amplitude")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep_any(t, ["(6889.0022 with unrounded intermediates)", "(6889.0000 with unrounded intermediates)"],
        "(exactly 6889 W with unrounded intermediates)", "CH06 Ex6.16 exact total")
t = rep(t, "`P = 3 × I² × 10 = 3 × 161.4806 × 10 = 4844.4071 W`",
        "`P = 3 × I² × 10 = 3 × 161.4802 × 10 = 4844.4071 W`", "CH06 Ex6.18 displayed I^2")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "Chapter 9 converts it into `T = Φ·Ia` proportionality.",
        "Chapter 9 converts it into `T = kΦ·Ia` proportionality.", "CH07 7.7.13 torque constant")
_dup7 = "\n\n6. Linear-model values: at 1.5 A, `B = μ0μrNi/l = 3.02 T` — past the Section 7.4 knee (1.5–2 T), so a real core saturates and stores less; the numbers above hold for the stated linear `μr = 800` model only."
while _dup7 + _dup7 in t:
    t = t.replace(_dup7 + _dup7, _dup7)
    EDITS[0] += 1
t = rep_any(t, ["5. Double current, quadruple energy."],
        "5. Double current, quadruple energy." + _dup7, "CH07 Ex7.3 linear-model caveat")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "Unload the machine toward zero current and flux vanishes with it — speed races toward destruction (Section 9.7.3 clinic).",
        "Unload the machine toward zero current and flux vanishes with it — speed races toward destruction (Section 9.7.7).", "CH09 Ex9.11 step6 pointer")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "Appendix B L11 reads plates before running machines.",
        "Appendix B L11 measures slip and starting currents, and its extended-study care points verify rotation sequence before first run.", "CH10 10.8.5 L11 claim")
t = rep(t, "Appendix B L11 covers nameplate reading and direction verification.\nProtection settings start from full-load current plus the factors tabulated there.",
        "Appendix B L11 covers slip and starting-current measurement, with rotation-sequence verification in its extended-study care points.\nProtection settings start from full-load current scaled by the starter factors of Section 10.5 and the fuse/MCB sizing of Chapter 12.", "CH10 10.8.12 L11 claims")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
_dup11 = " At the given load angle δ = 8.7462° (Worked Example 11.4): `P = 12100.7094 × sin(8.7462°) = 1840.0 W` (check: `V·I·pf = 230 × 10 × 0.8 = 1840 W`)."
while _dup11 + _dup11 in t:
    t = t.replace(_dup11 + _dup11, _dup11)
    EDITS[0] += 1
t = rep_any(t, ["1. `Power transferred: P = (V·Ef/Xs)·sinδ = (230 × 263.0589/5)·sinδ = 12100.7094·sinδ W`."],
        "1. `Power transferred: P = (V·Ef/Xs)·sinδ = (230 × 263.0589/5)·sinδ = 12100.7094·sinδ W`." + _dup11, "CH11 Ex11.9 given-angle power")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "crest factor (Chapter 4) and bandwidth, not form factor, set their accuracy",
        "peak (crest) factor (Chapter 4) and bandwidth, not form factor, set their accuracy", "CH12 12.7.21 peak factor term")
t = rep(t, "as used in Worked Example 1.18 (3 percent for lighting circuits).",
        "as used in Worked Example 1.18 (the companion customary limit for lighting circuits is 3 percent).", "CH12 12.4.1 lighting attribution")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`. Find the transconductance gm and the voltage gain.",
        "**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`, emitter fully bypassed. Find the transconductance gm and the voltage gain.", "APP_A ExA.5 stem bypassed emitter")
t = rep(t, "Find the loaded DC output level allowing for diode drops.",
        "Find the loaded DC output level allowing for diode drops (silicon, 0.7 V each).", "APP_A ExA.12 stem diode drop")
t = rep(t, "**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the honest rectified average allowing for diode drops.",
        "**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the honest rectified average allowing for diode drops (silicon diode drop `VD = 0.7 V`).", "APP_A ExA.15 stem diode drop")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "Report discipline: every observation table carries Predicted and Measured columns side by side with a % Error column, and the aim is stated in one sentence before wiring.",
        "Report discipline: observation tables carry Predicted and Measured columns side by side where predictions are made, with % Error added in Calculations; raw-reading tables (timed samples, sweep points) record measured values first. The aim is stated in one sentence before wiring.", "APP_B B.0 table discipline")
t = rep(t, "Every observation table in Appendix B carries predicted and measured columns side by side (Section B.0 report discipline).",
        "Observation tables in Appendix B carry predicted and measured columns side by side wherever predictions are made (Section B.0 report discipline).", "APP_B extended-study table claim")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
