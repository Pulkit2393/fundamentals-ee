#!/usr/bin/env python3
"""Pass-1 retry fixes: every confirmed finding from verification pass 1 attempt 2.
Idempotent. Numeric fixes verified in-session (SymPy/python)."""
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

def rep_any(text, olds, new, label):
    if new in text:
        return text
    for old in olds:
        if old in text:
            EDITS[0] += 1
            return text.replace(old, new, 1)
    LOG.append(f"ANCHOR-MISS-ANY {label}")
    return text

def repall(text, old, new, label):
    if old not in text:
        if new in text:
            return text
        LOG.append(f"ANCHOR-MISS-ALL {label}")
        return text
    EDITS[0] += text.count(old)
    return text.replace(old, new)

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t, "Chapter 12 wiring sizing (Section 12.4.1) computes shorter runs the same way;",
        "Chapter 12 wiring sizing (Section 12.4.1) states the same voltage-drop limit rule;", "CH01 wiring claim")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "**Engineering check:** Appendix A returns to that case. ✓",
        "**Engineering check:** §2.10.3 contrasts match with efficient operation. ✓", "CH02 false AppA cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t, "series inductors aiding (fluxes add) give `Leq = L1 + L2`, and aiding flux sign flips for opposing connection (`Leq = L1 + L2 − 2M` with mutual term M, Chapter 7).",
        "series inductors aiding give `Leq = L1 + L2 + 2M` when coupled (`L1 + L2` if uncoupled), opposing `Leq = L1 + L2 − 2M` (mutual term M, Chapter 7).", "CH03 series-aiding formula")
t = rep(t, "| Bench capacitor voltage from 100 V (τ = 0.47 s) | 36.7879 V | 13.5335 V | 4.9787 V | 0.6738 V |",
        "| Illustrative capacitor voltage from 100 V (τ = 0.47 s; App. B L5 bench supply is 10 V) | 36.7879 V | 13.5335 V | 4.9787 V | 0.6738 V |", "CH03 bench cap row relabel")
t = rep(t, "| Bench inductor current from 10 A (τ = 0.05 s) | 3.6788 A | 1.3534 A | 0.4979 A | 0.0674 A |",
        "| Illustrative inductor current from 10 A (τ = 0.05 s; Worked Example 3.14 values, not an App. B bench) | 3.6788 A | 1.3534 A | 0.4979 A | 0.0674 A |", "CH03 bench ind row relabel")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "Chapter 9 uses that pole idea for alternators.", "Chapter 11 uses that pole idea for alternators.", "CH04 alternator chapter")
t = rep_any(t, ["= 26.1922 + j8.1851 = 27.4416∠17.3549° A`.", "= 26.1922 + j8.1851 = 27.4413∠17.3540° A`."], "= 26.1922 + j8.1851 = 27.4413∠17.354° A`.", "CH04 Ex4.18 polar")
t = rep(t, "6. Load power: `P = |I|² × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4416 A).",
        "6. Load power: `P = |I|² × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4413 A).", "CH04 Ex4.18 |I| reuse")
t = rep(t, "Chapter 0 drills (Worked Drill 0.1 pattern) generate amplitude phasors from time functions.",
        "Chapter 0 (Section 0.4.1) generates amplitude phasors from time functions.", "CH04 phasor-generation cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep_any(t, ["```\nQ_p = 1000/100 = 10\n```"],
        "```\nQ_p = 1000/100 = 10\n```\n\n3. Dynamic resistance at resonance: `Rd = Rp = 1000 Ω` (the parallel loss resistor across the tank).", "CH05 Ex5.5 Rd step")
t = rep(t, "3. Dynamic resistance at resonance: `Rd = Rp = 1000 Ω` (the parallel loss resistor across the tank).\n\n3. Dynamic resistance at resonance: `Rd = Rp = 1000 Ω` (the parallel loss resistor across the tank).",
        "3. Dynamic resistance at resonance: `Rd = Rp = 1000 Ω` (the parallel loss resistor across the tank).", "CH05 Ex5.5 Rd dedup")
t = rep(t, "**Problem:** Series RL: `R = 30 Ω`, `L` giving `X_L = 40 Ω` at 50 Hz. Find |Z| and the current as the frequency varies.",
        "**Problem:** Series RL: `R = 30 Ω`, `L` giving `X_L = 40 Ω` at 50 Hz. Find |Z| at 25 Hz, 50 Hz and 100 Hz.", "CH05 Ex5.6 stem frequencies")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "3. `Without a gap, Φ = 400/318309.8862 = 1.2566×10^-3 Wb`.\n\n**Engineering check:** `B = 1.2566 T`. ✓",
        "3. `Without a gap, Φ = 400/318309.8862 = 1.2566×10^-3 Wb`.\n\n4. Field intensity: `H = Ni/l = 400/0.4 = 1000 A/m`.\n\n**Engineering check:** `B = μH = 1.2566 T` (also `Φ/A`). ✓", "CH07 Ex7.1 H step")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = rep(t, "**Problem:** Short the LV side. Raise HV voltage until rated HV current flows. Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.",
        "**Problem:** Short the LV side. Raise HV voltage until rated HV current flows. Readings at rated current: `V_sc = 115 V`, `P_sc = 120 W`. Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.", "CH08 Ex8.4 readings in stem")
t = rep(t, "**Problem:** Unit: 4000 VA, 400/400 V isolation (a = 1 for arithmetic clarity; referral identical). Find %R and %X from the nameplate tests.",
        "**Problem:** Unit: 4000 VA, 400/400 V isolation (a = 1 for arithmetic clarity; referral identical). OC test at 400 V: `I0 = 1.50 A`, `P0 = 120 W`. SC test at rated 10 A: `Vsc = 40 V`, `Psc = 200 W`. Find %R and %X from the nameplate tests.", "CH08 Ex8.20 inputs in stem")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.1421·(50 + 0.02·ω) + 1.4069·ω = 7.1065 + 1.4097·ω`.",
        "2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.14216·(50 + 0.02·ω) + 1.4069·ω = 7.1078 + 1.4097·ω`.", "CH09 coupled constant")
t = rep(t, "3. `ω = (230 − 7.1065)/1.4097 = 158.1084 rad/s` (1509.9 rpm).",
        "3. `ω = (230 − 7.1078)/1.40974 = 158.1084 rad/s` (1509.9 rpm).", "CH09 coupled omega numerator")
t = rep(t, "**Problem:** Electrical input 2500 W. Find the motor efficiency.",
        "**Problem:** Electrical input 2500 W, armature copper loss 150 W, iron plus mechanical loss 100 W. Find the motor efficiency.", "CH09 Ex9.6 losses in stem")
t = rep(t, "**Problem:** Generated emf 250 V (flux and speed fixed). Load 100 A. Find the terminal voltage under load.",
        "**Problem:** Generated emf 250 V (flux and speed fixed), armature resistance 0.1 Ω, brush drop 2 V, load 100 A. Find the terminal voltage under load.", "CH09 Ex9.8 inputs in stem")
t = rep(t, "**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Find the speed ratio between the two operating points.",
        "**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Point B: `Ia = 40 A`, flux proportional to 2 units, `Eb = 190 V`. Find the speed ratio between the two operating points.", "CH09 Ex9.11 Point B in stem")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "**Problem:** Terminal voltage held at 230 V. Output power 5000 W. Find the armature current at unity, 0.8 lagging and 0.8 leading pf.",
        "**Problem:** Terminal voltage held at 230 V (single-phase equivalent, losses neglected; 5000 W electrical input). Find the armature current at unity, 0.8 lagging and 0.8 leading pf.", "CH11 Ex11.6 connection stated")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "**Problem:** Meter constant: 1200 revolutions per kWh. Find the average power over the 60 s observation.",
        "**Problem:** Meter constant: 1200 revolutions per kWh. The disc makes 120 revolutions in the 60 s observation. Find the average power.", "CH12 Ex12.12 revolutions in stem")
t = rep(t, "**Problem:** Target 200 lux on 20 m²: lumens needed at plane `= 4000 lm`. Find the installed lumens allowing for UF and MF.",
        "**Problem:** Target 200 lux on 20 m²: lumens needed at plane `= 4000 lm`. With UF 0.6 and MF 0.8, find the installed lumens allowing for UF and MF.", "CH12 Ex12.15 UF/MF in stem")
t = rep(t, "### 12.7.19 Two-minute energy count worked", "### 12.7.19 Ninety-second energy count worked", "CH12 12.7.19 heading duration")
t = rep(t, "**Worked Example 12.26 — two minutes of revolutions.**", "**Worked Example 12.26 — ninety seconds of revolutions.**", "CH12 Ex12.26 title duration")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "**Problem:** CE stage: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Find the input resistance at the base in both cases (emitter bypassed and unbypassed, RE = 470 Ω) and the gains.",
        "**Problem:** CE stage: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Bias divider R1 = 47 kΩ, R2 = 10 kΩ; source resistance 10 kΩ. Find the input resistance at the base in both cases (emitter bypassed and unbypassed, RE = 470 Ω) and the gains.", "APP_A ExA.17 divider/source in stem")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "**Circuit.** Node A joins both supplies (via their series resistors), a load resistor to ground, and both ammeter branches; voltmeter across the load. Currents: supply branches in, load branch out.",
        "**Circuit.** Node A joins both supplies (via their series resistors), a load resistor to ground, and both ammeter branches; voltmeter across the load. Currents at these bench values: 12 V branch in (0.68 A), 6 V branch reversed into its supply (0.28 A, because VA = 8.80 V > 6 V), load branch out (0.40 A) — KCL with one current reversed is the lesson.", "APP_B L2 reversed branch")
t = rep(t, "Polarity (AC method): join one primary terminal to one secondary terminal; apply small AC; compare voltage across the joined pair sum/difference to identify dotted terminals.",
        "Polarity (AC method): join one primary terminal to one secondary terminal; apply small AC; compare voltage across the unjoined pair sum/difference to identify dotted terminals.", "APP_B L17 unjoined pair")
t = repall(t, "(Section 3.6 extended study)", "(Section 3.6.12 discharge landmarks)", "APP_B semilog cites")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t, "- Power-angle: `P3ph = (3 Vph Eph/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.",
        "- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.", "APP_C Eph->Ef handbook")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
