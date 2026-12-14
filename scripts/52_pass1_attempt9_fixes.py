#!/usr/bin/env python3
"""Pass-1 attempt-9 fixes: confirmed + wording findings, 4-reader review.
Idempotent. Values recomputed centrally:
- AppB ExB.4: slope -2.1277 1/s -> tau = 1/2.1277 = 0.4700 s (RC bench 10k x 47u)
- CH08 Ex8.4: rated current 5000/2300 = 2.1739 A (unit now cited in stem)
- CH10 Ex10.2: s = 60/1500 = 0.04, f_r = 0.04*50 = 2 Hz (50 Hz/4-pole now in stem)
- CH02 P2.20 with aiding polarity: 5i1-3i2=10, -i1+4i2=0 -> 2.3529/0.5882 A (key unchanged)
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

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "Mesh 1: 10 V source, own 2 Ω, clockwise i1.",
        "Mesh 1: 10 V source (rise aiding clockwise travel), own 2 Ω, clockwise i1.", "CH02 P2.20 stem polarity")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = rep(t, "**Problem:** Short the LV side. Raise HV voltage until rated HV current flows.",
        "**Problem:** 5 kVA, 2300/230 V unit of Worked Example 8.3. Short the LV side. Raise HV voltage until rated HV current flows.", "CH08 Ex8.4 stem rating")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "**Problem:** `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.",
        "**Problem:** 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.", "CH10 Ex10.2 stem frequency")
t = rep(t, "Rotor speed `n_r` is always below `n_s` under load.",
        "Rotor speed `n_r` is below `n_s` in motoring operation under load (a prime-moved induction generator runs above `n_s`, with negative slip).", "CH10 10.2 motoring scope")
t = rep(t, "It cannot be started differently from the stator side.",
        "Starting can be varied only from the stator side; no external rotor resistance is possible.", "CH10 10.4 stator-side wording")
t = rep(t, "each a magnetising branch in parallel with its slip-scaled rotor branch — `R2'/s` forward, `R2'/(2−s)` backward",
        "each directional branch a halved magnetising reactance `jXm/2` in parallel with its halved slip-scaled rotor branch — `R2'/(2s) + jX2'/2` forward, `R2'/(2(2−s)) + jX2'/2` backward, the halves matching the F/2 split", "CH10 10.6 halved branches")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "Every source ends at the same place: a turbine or engine turning an alternator (Chapter 11).\nOnly the prime mover and fuel differ.",
        "Most sources end at the same place: a turbine or engine turning an alternator (Chapter 11), with only the prime mover and fuel differing. Solar photovoltaic and fuel cells are the exceptions: they generate DC directly, with power electronics interfacing them to AC grids.", "CH12 12.6 direct-conversion scope")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "**Problem:** Discharge trace plotted as ln(v) versus t is straight with slope `−1/τ` (Section 3.6.12 discharge landmarks). Find τ from the semilog slope.",
        "**Problem:** Discharge trace plotted as ln(v) versus t is straight with measured slope `−2.1277 s⁻¹` (Section 3.6.12 discharge landmarks; bench network R = 10 kΩ, C = 47 µF). Find τ from the semilog slope.", "APP_B ExB.4 stem measured slope")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
