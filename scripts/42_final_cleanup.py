#!/usr/bin/env python3
"""Targeted final cleanup: ONLY the exact edits specified. Idempotent rep()
(no substring-prefix skip: acts whenever the old anchor is present)."""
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

# 1. CH02 duplicate sentence (step-5 leading repeat only)
p, t = load("CH02*.md")
t = rep(t, "5. Unbalanced groups need the general formulas. With delta branch impedances",
        "5. With delta branch impedances", "CH02 Ex2.10 dup sentence")
p.write_text(t, encoding="utf-8")

# 2. CH04 leftover parenthetical in moved switched-AC example
p, t = load("CH04*.md")
t = rep(t, " (The phasor shortcut used in step 1 is formalised in Chapter 4; here it is borrowed arithmetic, flagged as such.)",
        "", "CH04 4.8.19 parenthetical deleted")
p.write_text(t, encoding="utf-8")

# 3. CH05 H(s) suffix
p, t = load("CH05*.md")
t = rep(t, "`H(s) = s(R/L)/(s² + (R/L)s + 1/(LC)) = 1` at resonance carries poles",
        "`H(s) = s(R/L)/(s² + (R/L)s + 1/(LC))` (which evaluates to `1` at resonance `s = jω0`) carries poles", "CH05 H(s) suffix")
p.write_text(t, encoding="utf-8")

# 4. CH06 heading
p, t = load("CH06*.md")
t = rep(t, "## 6.6 Why three phases save copper (qualitative)", "## 6.6 Why three phases save copper", "CH06 6.6 heading")
p.write_text(t, encoding="utf-8")

# 5. CH10 stale Example 10.5 references -> Example 10.2 (four specified spots)
p, t = load("CH10*.md")
t = rep(t, "Nameplate slip (Example 10.5: 4.0000 percent at full load)",
        "Nameplate slip (Example 10.2: 4.0000 percent at full load)", "CH10 10.8.5 ref a")
t = rep(t, "minus synchronous speed (1500) yields rated slip instantly (Example 10.5).",
        "minus synchronous speed (1500) yields rated slip instantly (Example 10.2).", "CH10 10.8.5 ref b")
t = rep(t, "`Pg = 15 kW` at slip 0.04 (Example 10.5 operating slip)",
        "`Pg = 15 kW` at slip 0.04 (Example 10.2 operating slip)", "CH10 Ex10.11 problem ref")
t = rep(t, "4. Shaft speed 1440 rpm (Example 10.5).",
        "4. Shaft speed 1440 rpm (Example 10.2).", "CH10 Ex10.11 step4 ref")
t = rep(t, "(the nameplate class of Example 10.5)",
        "(the nameplate class of Example 10.2)", "CH10 nameplate-class ref")
t = rep(t, "(Worked Example 10.5, Section 10.8.7, 25× running reactance)",
        "(Worked Example 10.2, 25× running reactance)", "CH10 10.8.17 final-paragraph ref")
p.write_text(t, encoding="utf-8")

# 6. CH11 E_g -> Ef in Ex11.4 step 2 (chapter convention is plain Ef)
p, t = load("CH11*.md")
t = rep(t, "Generated emf: `E_g = V + I_a Z_s`.", "Generated emf: `Ef = V + I_a Z_s`.", "CH11 E_g step2a")
t = rep(t, "E_g = 260 + j40 = 263.0589∠8.7462° V", "Ef = 260 + j40 = 263.0589∠8.7462° V", "CH11 E_g step2b")
p.write_text(t, encoding="utf-8")

# 7. APP_A divider header relabel (unique label so print ref maps to A.8) + A.16 pointer
p, t = load("APP_A*.md")
t = rep(t, "**Worked Example A.5 — divider bias point.**", "**Worked Example A.23 — divider bias point.**", "APP_A divider header unique label")
t = rep(t, "**Problem:** Divider bias of Worked Example A.5 (", "**Problem:** Divider bias of Worked Example A.23 (", "APP_A A.16 pointer")
p.write_text(t, encoding="utf-8")

# 8. APP_B L4 safety + form pointer; L5/L7 bench values
p, t = load("APP_B*.md")
t = rep(t, "Worked Example 2.3 form", "Section 2.1.2 / Worked Example 2.4 form", "APP_B L4 form pointer")
t = rep(t, "and Isc (node shorted through ammeter)",
        "and determine Rth by the half-voltage load or V–I slope method (never dead-short the terminals)", "APP_B L4 safety fix")
t = rep(t, "C = 100 µF electrolytic (τ = 1.0 s class", "C = 47 µF electrolytic (τ = 0.47 s class", "APP_B L5 bench alignment")
t = rep(t, "— the Chapter 5 bench network); ammeter 0–200 mA.",
        "— the Chapter 5 bench network; or the B.17.15 bench set R = 47 Ω, L = 100 mH, C = 2.533 µF giving f0 = 316.2 Hz, Q = 4.23); ammeter 0–200 mA.", "APP_B L7 bench note")
p.write_text(t, encoding="utf-8")

# 9. APP_C items
p, t = load("APP_C*.md")
t = rep(t, "(Chapter 2, Worked Example 2.10)", "(Chapter 2, Worked Example 2.7)", "APP_C C.1 pointer draft label")
t = rep(t, "Generator `Ef=(P/A) Φ Z N/60`", "Generator `Eg=(P/A) Φ Z N/60`", "APP_C Ch9 handbook Eg restored")
t = rep(t, "Generator EMF: `Ef = (Φ·Z·N/60)·(P/A)`", "Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`", "APP_C P9.6 formula Eg restored")
t = rep(t, "`Ef = (0.015 × 600 × 1000/60) × 1 = 150.0 V`", "`Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`", "APP_C P9.6 subst Eg restored")
t = rep(t, "CH01: Worked Examples 1.1–1.18 (16)", "CH01: Worked Examples 1.1–1.16 (16)", "APP_C index CH01 end label (draft keeps count end; script13 maps by count)")
t = rep(t, "CH10: Worked Examples 10.1–10.14 (12)", "CH10: Worked Examples 10.1–10.12 (12)", "APP_C index CH10 end label (draft keeps count end; script13 maps by count)")
t = rep(t, "(mesh-2 source is a rise in the clockwise direction)", "(mesh-2 source opposes clockwise travel — a drop)", "APP_C P1.14 wording")
t = rep(t, "(dependent rise moved to the drop side)", "(dependent source opposes clockwise mesh-2 travel — a drop)", "APP_C P2.20 wording")
p.write_text(t, encoding="utf-8")

# script13: Figure 2.2 placement (after print block 4 = Ex2.4) + en-dash range joins
sp13 = ROOT / "scripts" / "13_clean_manuscript_for_print.py"
s13 = sp13.read_text(encoding="utf-8")
s13 = rep(s13, '"fig17_bjt_ce_circuit": 6}', '"fig17_bjt_ce_circuit": 6, "fig29_thevenin_equivalent": 4}', "script13 fig29 placement")
s13 = rep(s13, 'out += f"-{new2}"', 'out += f"–{new2}"', "script13 en-dash ranges")
sp13.write_text(s13, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
