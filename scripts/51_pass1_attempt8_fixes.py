#!/usr/bin/env python3
"""Pass-1 attempt-8 fixes: confirmed + wording findings, 4-reader review.
Idempotent. Numbers recomputed centrally:
- CH07 Ex7.19 exact solve (w=100pi): i2=-0.77731+j0.79968=1.11521<134.1872deg A;
  audit terms jwM*i1 = 20.3344+j4.2131, (10+jwL2)*i2 = -20.3344-j4.2131
- AppB L6 RC run at 30 V: XC=318.31 ohm, |Z|=321.76 ohm, I=0.0932 A, I^2R=0.409 W
- CH04 4.8.17: implied V = 3.45/0.0150 = 230 V (now stated in stem)
Overturned: AppC C.1 pointer to Worked Example 2.7 is correct (its step 5 holds
the corner-product formulas); the reader used print numbering.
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

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "### 4.8.17 Admittance arithmetic drill\n\nBranch 1 admittance:",
        "### 4.8.17 Admittance arithmetic drill\n\n230 V rms across the paralleled branches. Branch 1 admittance:", "CH04 4.8.17 stem voltage")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "The impedance values of Worked Example 5.6 convert to decibels relative to 50 Hz (50 Ω):",
        "The impedance values of Worked Example 5.6 convert to current decibels at fixed voltage, relative to 50 Hz (50 Ω):", "CH05 5.6.3 current-decibel lead")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "`i2 = −0.7773 + j0.7997 = 1.1152∠134.1907° A`",
        "`i2 = −0.7773 + j0.7997 = 1.1152∠134.1872° A`", "CH07 Ex7.19 i2 angle")
t = rep(t, "`j6.2832×i1 + (10 + j15.7079)×i2 = (20.336 + j4.213) + (−20.335 − j4.211) ≈ 0`",
        "`j6.2832×i1 + (10 + j15.7079)×i2 = (20.3344 + j4.2131) + (−20.3344 − j4.2131) = 0`", "CH07 Ex7.19 audit terms")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "Electrical input: `P_in = V I_a`.",
        "Electrical input (armature circuit): `P_in = V I_a` (for a shunt motor the overall supply input adds the field power `V·I_f`).", "CH09 9.3 Pin scope")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "5. Changeover at about 70 percent speed; open transition brief torque interruption accepted.",
        "5. Changeover at about 70 percent speed (a current relay sensing the falling starting current makes the transfer, protecting against premature delta transfer on flywheel-heavy loads); open transition brief torque interruption accepted.", "CH10 Ex10.7 current relay")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "A commonly applied design limit is 5 percent of nominal voltage for power circuits (3 percent for lighting), as used in Worked Example 1.18.",
        "A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in Worked Example 1.18 (3 percent for lighting circuits).", "CH12 12.4.1 attribution scope")
t = rep(t, "The TT loop also carries the source transformer's earth resistance `RB` in series with `RE`, lowering fault current still further and throwing more of the 230 V drop outside the protected installation — one more reason the RCD, not the MCB, carries TT protection duty.",
        "The quoted TT currents already include the source transformer's earth resistance `RB` inside the 2.0 Ω external-loop lump of Worked Example 12.6 (source + line + `RB`), so no further lowering applies beyond them; a larger `RB` would throw more of the 230 V drop outside the protected installation — one more reason the RCD, not the MCB, carries TT protection duty.", "CH12 12.4.3 RB lump scope")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "run at ≤30 V (I = 0.2849 A, resistor dissipation 3.81 W)",
        "run at ≤30 V (RL run: I = 0.2849 A, resistor dissipation 3.81 W; RC run: I = 0.0932 A, resistor dissipation 0.409 W)", "APP_B L6 RL/RC scoping")
t = rep(t, "**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, spring balance.",
        "**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, two spring balances (one per brake end).", "APP_B L10 apparatus two balances")
t = rep(t, "prony brake on shaft with spring balance read at each load step;",
        "prony brake on shaft with spring balances read at each load step;", "APP_B L10 circuit balances")
t = rep(t, "prony brake drum radius 0.15 m with spring balance 0–50 N;",
        "prony brake drum radius 0.15 m with two spring balances 0–50 N, one per end;", "APP_B L10 parts two balances")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
