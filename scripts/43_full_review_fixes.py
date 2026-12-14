#!/usr/bin/env python3
"""Full-review fixes: every verified finding from the line-by-line review of
all 16 files. Idempotent. Numeric fixes SymPy-verified in-session."""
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

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t, "the five working signatures are", "the seven working signatures are", "CH00 signatures count")
t = rep(t, "3. Cosine-reference phasor: `50∠-60°`.",
        "3. Cosine-reference RMS phasor (locked convention): `(50/√2)∠-60° = 35.3553∠-60°`.", "CH00 Ex0.9 RMS phasor")
t = rep(t,
"4. The 50 is a peak amplitude, not an rms value: the rms value of this wave is `50/√2 = 35.36 V`. Phasors in this example carry peak amplitudes; Chapter 4 fixes one convention for power work.",
"4. The 50 is a peak amplitude; the locked RMS phasor divides by √2 (Section 0.4.1), giving the rms value `50/√2 = 35.3553 V` used in step 3.", "CH00 Ex0.9 step4 lock")
t = rep(t, "Raising `e` to a power `t/T` shrinks by the factor `e` whenever `t` grows by `T`.",
        "Raising `e` to a power `−t/T` shrinks by the factor `e` whenever `t` grows by `T`.", "CH00 e-folding sign")
t = rep(t, "**Worked Example 0.19 — inductor current decay.**", "**Worked Example 0.18 — inductor current decay.**", "CH00 gap relabel")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t, "**Problem:** A 10 Ω resistor feeds a parallel pair of 20 Ω resistors.",
        "**Problem:** A 10 Ω resistor on a 100 V supply feeds a parallel pair of 20 Ω resistors.", "CH01 Ex1.11 supply stated")
t = rep(t, "fringing, Faraday's law and Fleming's rules are developed completely in Chapter 7",
        "fringing and Faraday's law are developed in Chapters 7–8; Fleming's rules are stated in Chapter 9", "CH01 deferred-topics sentence")
t = rep(t, "Chapter 12 handles heated filaments through temperature coefficients.",
        "Section 1.2.3 handles heated conductors through temperature coefficients.", "CH01 filament pointer")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "the external test-source method of Section 2.1.1.",
        "the external test-source method of Section 2.2.2.", "CH02 test-source cite")
t = rep(t, "Away from match, efficiency rises toward 100 percent for small loads while delivered power falls.",
        "Away from match, efficiency rises toward 100 percent for large loads while delivered power falls.", "CH02 efficiency direction")
t = rep(t, "Maxwell and Hay bridges (Chapter 12 references)", "Maxwell and Hay bridges", "CH02 bridge cite removed")
t = rep(t, "(Section 2.7 extended study)", "(Section 2.7)", "CH02 2.7 cite")
t = rep(t, "Find i1 and i2. `[B]`", "Find i1 and i2. `[C]`", "CH02 P2.20 tag")
t = rep(t, "**Worked Example 2.9 — current-source form.**", "**Worked Example 2.20 — current-source form.**", "CH02 dup 2.9 relabelled")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t, "Three worked source-free cases follow with the Section 3.6.9 component set",
        "Two worked source-free cases and one forced case follow with the Section 3.6.9 component set", "CH03 case count")
t = rep(t, "Measurement instruments are designed near critical damping (Chapter 12).",
        "Measurement instruments are designed near critical damping.", "CH03 damping cite deleted")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "Square-wave input to a sine-calibrated rectifier meter reads 10.7 percent low.",
        "Square-wave input to a sine-calibrated rectifier meter reads 11.07 percent high.", "CH04 square-wave meter direction")
t = rep(t, "**Worked Example 4.4 — three shapes, one peak each.**", "**Worked Example 4.20 — three shapes, one peak each.**", "CH04 dup 4.4 relabelled")
t = rep(t, "**Worked Example 4.5 — coil-resistor branch.**", "**Worked Example 4.21 — coil-resistor branch.**", "CH04 dup 4.5 relabelled")
t = rep(t, "**Worked Example 4.7 — RL branch paralleled with a capacitor (fresh numbers).**",
        "**Worked Example 4.22 — RL branch paralleled with a capacitor (fresh numbers).**", "CH04 dup 4.7 relabelled")
t = rep(t, "**Worked Example 4.8 — add two phasors honestly.**", "**Worked Example 4.23 — add two phasors honestly.**", "CH04 dup 4.8 relabelled")
t = rep(t, "**Worked Example 3.20 — switched-AC RL transient.**", "**Worked Example 4.19 — switched-AC RL transient.**", "CH04 stray label fixed")
t = rep(t, "then add time-domain results (Chapter 5, Section 5.6).",
        "then add time-domain results (Chapter 5, Section 5.5.1).", "CH04 per-frequency cite")
t = rep(t, "`Z = 100 − j318.3099 Ω` leads current by `atan(318.3099/100) = 72.5594°`",
        "`Z = 100 − j318.3099 Ω`, so current leads voltage by `atan(318.3099/100) = 72.5594°`", "CH04 impedance-lead garble")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t, "magnitude and phase versus log frequency (Figure 5.4) replace point-by-point phasor arithmetic.",
        "magnitude and phase versus log frequency replace point-by-point phasor arithmetic.", "CH05 dangling Figure 5.4")
t = rep(t,
"""Two tuned circuits coupled at coefficient k split into two resonance peaks when coupling is tight. Critical coupling occurs near the point where the response just flattens to a single maximum. Over-coupling double-peaks; under-coupling single-peaks below maximum transfer.
Radio IF transformers exploited controlled double-tuning for bandwidth shaping.
Wireless power pads tune both sides to one frequency and accept the split-mode design space.
Reflected impedance is the analysis tool: the secondary presents resistance and reactance to the primary at each frequency.
BEE scope is recognition of the phenomena and the reflection formula.""",
"""Critical coupling occurs near the point where the response just flattens to a single maximum: over-coupling double-peaks, under-coupling single-peaks below maximum transfer. Radio IF transformers exploited controlled double-tuning for bandwidth shaping.""", "CH05 5.6.10 duplicate paragraph merged")
t = rep(t, "avoid the resonance band altogether by detuning (Sections 5.6, 5.8 extended studies).",
        "avoid the resonance band altogether by detuning (Section 5.6.14).", "CH05 detuning cite")
t = rep(t, "as Section 4.6 extended study demands for reactances.",
        "as Section 4.8.10 demands for reactances.", "CH05 reactance cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t, "With the standard connections of Figure 6.2 (W1:", "With the standard connections (W1:", "CH06 Figure 6.2 ref a")
t = rep(t, "Figure 6.2 shows the connections used here: W1 has", "The connections used here are: W1 has", "CH06 Figure 6.2 ref b")
t = rep(t, "2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9618) + (−3.8333 + j6.639) = 13.4167 − j3.3228`.",
        "2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9593) + (−3.8333 + j6.6395) = 13.4167 − j3.3198`.", "CH06 intermediate arithmetic")
t = rep(t, "3. `VNn = (13.4167 − j3.3228)/0.1833 = 73.1818 − j18.1078 = 75.3888∠−13.8979° V`.",
        "3. `VNn = (13.4167 − j3.3198)/0.1833 = 73.1818 − j18.1078 = 75.3888∠−13.8979° V`.", "CH06 VNn numerator")
t = rep(t, "5. Voltage applied per branch tripled in power terms (voltage doubled-ish, current likewise).",
        "5. Voltage applied per branch rises by √3 and branch current likewise, so power triples (`400/230.9401 = √3`).", "CH06 branch-voltage factor")
t = rep(t, "utilities restrict DOL starting on feeders accordingly (Section 10.7 extended study quantities)",
        "utilities restrict DOL starting on feeders accordingly (Section 10.8.2 extended study quantities)", "CH06 starting-dip cite")
t = rep(t, "**Engineering check:** Audit by ratio: `√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2 / 17107.5 = 0.6197 = tanφ`. ✓",
        "**Engineering check:** Both readings positive (pf above 0.5, lagging) and the step-6 ratio audit recovers `tanφ = 0.6197`. ✓", "CH06 duplicated audit sentence")
t = rep(t, "**Worked Example 6.17 — feeding a delta load through line impedance.**",
        "**Worked Example 6.18 — feeding a delta load through line impedance.**", "CH06 dup 6.17 relabelled")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "R_m = l/(μ A)\nF = Φ R_m\npermeance P_m = 1/R_m",
        "ℛ = l/(μ A)\nF = Φ ℛ\npermeance ℘ = 1/ℛ", "CH07 reluctance symbols fence")
t = rep(t, "2. `R_m = 0.4/(4π×10^-7 × 1000 × 10^-3) = 318309.8862 A-t/Wb`.",
        "2. `ℛ = 0.4/(4π×10^-7 × 1000 × 10^-3) = 318309.8862 A-t/Wb`.", "CH07 R_m step")
t = rep(t, "Inductance is linkage per ampere: `L = λ/i = N²/R_m`.",
        "Inductance is linkage per ampere: `L = λ/i = N²/ℛ`.", "CH07 L-over-Rm")
t = rep(t, "- `F = Ni`, `Φ = F/R_m`, `R_m = l/(μA)`, `B = Φ/A`, `H = Ni/l`, `B = μH`.",
        "- `F = Ni`, `Φ = F/ℛ`, `ℛ = l/(μA)`, `B = Φ/A`, `H = Ni/l`, `B = μH`.", "CH07 summary symbols")
t = rep(t, "(Sections 7.2 and 7.7.20 leakage management)", "(Sections 7.2 and 7.7.6 leakage management)", "CH07 leakage cite")
t = rep(t, "(Sections 7.2 and 7.7.20 note)", "(Sections 7.2 and 7.7.19 note)", "CH07 fringing cite")
t = rep(t, "(Section 9.6 extended study companion idea)", "(Section 9.7.8 extended study companion idea)", "CH07 welding cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = rep(t, "**Worked Example 8.21 — standing loss percentage.**", "**Worked Example 8.22 — standing loss percentage.**", "CH08 dup 8.21 relabelled")
t = rep(t, "If HV is star and LV is delta (Dyn)", "If HV is delta and LV is star (Dyn)", "CH08 Dyn assignment")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "Chapter 1 introduced both rules as memory hooks.",
        "Both rules are worth memorising before the quantitative laws.", "CH09 Fleming attribution")
t = rep(t, "the field-resistance line `Ef = If·Rf` meets the saturation curve.",
        "the field-resistance line `Eg = If·Rf` meets the saturation curve.", "CH09 Ef->Eg buildup line")
t = rep(t, "- **Torque from shaft speed with electrical power.** Use developed power/synchronous-consistent speed pairs carefully.",
        "- **Torque from shaft speed with electrical power.** Use developed power `Eb·Ia` divided by the actual angular speed `ω`.", "CH09 synchronous-speed garble")
t = rep(t,
"Flux control: weakening raises speed above rated; strengthening is thermally limited. Shunt machines only (series flux follows current automatically).",
"Flux control: weakening raises speed above rated. Shunt machines use a field rheostat; series machines use diverter or tapped field windings (strengthening is thermally limited in both).", "CH09 flux-control contradiction")
t = rep(t, "compounding (Section 9.6 extended study) compensates",
        "compounding (Section 9.7.8) compensates", "CH09 compounding cite")
t = rep(t, "Find Eb, the speed ratio and the shaft torque at 45 A.",
        "Find Eb, the speed ratio and the developed torque at 45 A.", "CH09 Ex9.14 shaft->developed")
t = rep(t, "`230 = 221 + 9 + brush allowance` (brush drop folded into the Eb definition here;",
        "`230 = 221 + 9` (brush drop folded into the Eb definition here;", "CH09 brush double-count")
t = rep(t,
"Locked-rotor and running points are the same equation at s extremes (motor family Chapter 10 shares the structure).",
"Locked-rotor (ω = 0, Eb = 0) and running (Eb ≈ V) points are the same equation at its two extremes (the motor family of Chapter 10 shares the structure).", "CH09 DC slip garble")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "feed starter and dip calculations (Section 10.6 extended study).",
        "feed starter and dip calculations (Section 10.8.12).", "CH10 locked-rotor cite")
t = rep(t,
"At s = 1 the ladder ends: entire Pg becomes rotor heat and developed power vanishes. Locked-rotor tests measure starting quantities at this endpoint under reduced voltage for safety.",
"Locked-rotor tests measure starting quantities at the locked-rotor endpoint under reduced voltage for safety.", "CH10 ladder dup B")
t = rep(t,
"Protection must clear locked-rotor heating within rotor thermal time constants — seconds, not minutes.",
"", "CH10 ladder dup C deleted")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "generated emf `E = 263.0589 V`", "generated emf `Ef = 263.0589 V`", "CH11 Ex11.9 E problem")
t = rep(t, "`Power transferred: P = (V·E/Xs)·sinδ", "`Power transferred: P = (V·Ef/Xs)·sinδ", "CH11 Ex11.9 E formula")
t = rep(t, "6. Normal machines operate at modest δ (20–40°) leaving 2–3× torque margin to pull-out.",
        "6. Normal machines operate at modest δ (20–30°) leaving 2–3× torque margin to pull-out (1.6–2.9× over the wider 20–40° band).", "CH11 torque margin range")
t = rep(t, "(~11 percent more heating at same watts)", "(~11 percent more current, ~23 percent more I²R heating at same watts)", "CH11 heating percent")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t, "Bench procedures live in Appendix B. Nothing here is repeated there.",
        "Bench procedures are staged in Appendix B (L12, L14–L16).", "CH12 bench claim")
t = rep(t, "with an uncalibrated detector (Figure 12.2).", "with an uncalibrated detector.", "CH12 dangling Figure 12.2")
t = rep(t, "**Worked Example 12.5 — fuse choice.**", "**Worked Example 12.28 — fuse choice.**", "CH12 dup 12.5 relabelled")
t = rep(t, "Section 12.2 deflection principles descend from his instruments.",
        "Section 12.1.1 deflection principles descend from his instruments.", "CH12 deflection cite")
t = rep(t, "Earth-fault loops (Worked Example 12.7) fail safely only while insulation coordination holds.",
        "Earth-fault loops (Worked Example 12.6) fail safely only while insulation coordination holds.", "CH12 fault-loop ref")
t = rep(t, "**Problem:** CT of Example 12.16: secondary rated 5 A, burden class 10 VA.",
        "**Problem:** CT: secondary rated 5 A, burden class 10 VA.", "CH12 nonexistent Ex12.16 ref")
t = rep(t, "- Touch voltage falls with earth resistance. Maintain earthing; add RCCB protection.",
        "- Touch voltage rises with earth resistance. Maintain earthing; add RCCB protection.", "CH12 touch-voltage direction")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "**Worked Example A.6 — half-wave versus bridge.**", "**Worked Example A.24 — half-wave versus bridge.**", "APP_A dup A.6 relabelled")
t = rep(t, "The inverting-amplifier clipping cases (Section A.3) demanding −15.0000 V violate headroom on both polarities' peaks.",
        "The PA.7 case demanding −12.0 V violates headroom on ±12 V rails.", "APP_A clipping case invented-value fix")
t = rep(t, "Forward voltage falls about 2 mV/°C. A 25°C rise shifts a silicon diode drop by roughly −50 mV.",
        "A 25°C rise shifts a silicon diode drop by roughly −50 mV.", "APP_A duplicated drift sentence")
t = rep(t, "**Engineering check:** Chapter 12 power supplies inherit this arithmetic at every bench. ✓",
        "**Engineering check:** Appendix B L13 bench supplies inherit this arithmetic at every bench. ✓", "APP_A supply cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
# merge duplicated generic Observations lines (specific line kept, generic deleted)
pat = re.compile(r"(\*\*Observations\.\*\* (?!Table: `S\.No)[^\n]*)\n\*\*Observations\.\*\* Table: `S\.No \| Quantity \| Predicted \| Measured \| % Error`\.")
t2, n_obs = pat.subn(r"\1", t)
if n_obs:
    EDITS[0] += n_obs
    t = t2
elif pat.search(t):
    LOG.append("APP_B observations merge found 0")
t = rep(t, "OC test: LV side open, variac raises HV to rated volts, wattmeter + ammeter + voltmeter on the energised side.",
        "OC test: HV side open, variac raises LV to rated volts, wattmeter + ammeter + voltmeter on the energised (LV) side.", "APP_B L8 OC side")
t = rep(t, "Warning: LV terminals barricaded during OC test.", "Warning: HV terminals barricaded during OC test.", "APP_B L8 barricade side")
t = rep(t, "Section B.18 rapid bank drills the recurring twenty questions.",
        "Section B.18 rapid bank drills the recurring ten questions.", "APP_B B.18 count")
t = rep(t, "rounded to the uncertainty digit as `4.79 ± 0.02 V` style per Section B.17.2.",
        "rounded to the uncertainty digit as `4.79 ± 0.02 V` style (uncertainty statements extended study).", "APP_B uncertainty cite")
t = rep(t, "mirror the Chapter 2 Norton worked example (Worked Example 2.13): predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = Vth/Rth = 2.0000 A` at the chosen component values, before wiring anything.",
        "mirror the Chapter 2 Norton worked example (Worked Example 2.20): predicted `Vth = 8.0000 V`, `Rth = 0.6667 Ω`, `IN = Vth/Rth = 12.0000 A` at the L4 bench values, before wiring anything.", "APP_B L4 prediction values")
t = rep(t, "Deviation hunts follow the checklist in Section B.17.4 (pre-lab): continuity first, component second, theory last.",
        "Deviation hunts follow the pre-lab preparation checklist extended study: continuity first, component second, theory last.", "APP_B pre-lab cite")
t = rep(t, "Component tolerance shifts (Section B.17.6) move f1/f2 together",
        "Component tolerance shifts (Worked Example B.5) move f1/f2 together", "APP_B tolerance cite")
t = rep(t, "removes offset contributions (Section B.17.2 zero error).",
        "removes offset contributions (Worked Example B.1 zero-error step).", "APP_B zero-error cite")
t = rep(t, "Prediction tables (Section B.17.16) carry both sessions.",
        "Prediction tables (report prediction columns extended study) carry both sessions.", "APP_B prediction cite")
t = rep(t, "Stiff-divider checks for transistor bias (Example A.16: divider 0.2105 mA versus base 0.0139 mA class)",
        "Stiff-divider checks for transistor bias (Example A.16: divider 0.2105 mA versus base 0.0129 mA class)", "APP_B divider current value")
t = rep(t, "or the B.17.15 bench set R = 47 Ω, L = 100 mH, C = 2.533 µF giving f0 = 316.2 Hz, Q = 4.23",
        "or the Worked Example B.5 bench set R = 47 Ω, L = 100 mH, C = 2.533 µF giving f0 = 316.2 Hz, Q = 4.23", "APP_B L7 bench-set cite")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t, "- **P8.16**: lagging 4.5518%; leading -0.6107%", "- **P8.16**: lagging 4.5518%; leading -0.7118%", "APP_C P8.16 leading value")
n_phi = t.count("61.3265°")
if n_phi:
    t = t.replace("61.3265°", "61.3144°")
    EDITS[0] += 1
t = rep(t, "- Do generated equal absorbed power in my solution? (Chapter 2)",
        "- Does generated power equal absorbed power in my solution? (Chapter 2)", "APP_C garbled checklist line")
t = rep(t, "- Appendix B experiments predicted before wiring (B.1 extended study).",
        "- Appendix B experiments predicted before wiring (Appendix B bench-predictions and report-prediction-columns extended studies).", "APP_C prediction pointer")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)} phi_tokens={n_phi}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
