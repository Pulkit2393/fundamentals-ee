#!/usr/bin/env python3
"""v3 errata pass: Priority-1 sign/algebra corrections in v2 edits, Priority-2
cross-references and figure placement, Priority-3 notation locks and Ch.2
block move, Priority-4 dedup rescales, App.B lab schematics, sig-fig trims.
Strictly idempotent. All new numbers SymPy-verified (/tmp/verify41.py)."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
LOG = []
EDITS = [0]

def load(name):
    p = next(D.glob(name))
    return p, p.read_text(encoding="utf-8")

def rep(text, old, new, label):
    if new in text:
        return text
    n = text.count(old)
    if n != 1:
        LOG.append(f"ANCHOR-FAIL({n}) {label}")
        return text
    EDITS[0] += 1
    return text.replace(old, new, 1)

def span(text, start, end, new, label):
    """Replace text[start:end] (end exclusive) with new; idempotent via full-block presence check."""
    if new.strip() in text:
        return text
    i = text.find(start); j = text.find(end, i) if i >= 0 else -1
    if i < 0 or j < 0:
        LOG.append(f"SPAN-FAIL {label}")
        return text
    EDITS[0] += 1
    return text[:i] + new + text[j:]

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t,
"""A sinusoid has the form `v(t) = V_m sin(ωt + θ)`.
Chapter 0 keeps the sine reference for waveform bookkeeping; Chapters 4 onward use cosine-reference RMS phasors `v(t) = Re{V e^(jωt)}` (Section 4.3), with `sin(ωt+θ) = cos(ωt+θ−90°)` converting between them.
Here `V_m` is the peak value.
`ω` is the angular frequency in radians per second.
`θ` is the phase angle at time zero.
The phasor of this sinusoid is `V = V_m∠θ` when the sine form is the reference.""",
"""A sinusoid has the form `v(t) = V_m cos(ωt + θ)`.
Here `V_m` is the peak value, `ω` the angular frequency in radians per second, `θ` the phase angle at time zero. This book locks one phasor convention from here on: cosine reference with RMS values, `v(t) = Re{√2·V·e^(jωt)}` where the RMS phasor is `V = (V_m/√2)∠θ`. Sine-written waves convert by `sin(ωt+θ) = cos(ωt+θ−90°)`, so a sine-form wave `V_m sin(ωt+θ)` has RMS phasor `(V_m/√2)∠(θ−90°)`.""",
"CH00 0.4.1 cosine RMS lock")
t = rep(t,
"""A cosine reference is equally common.
Since `sin(x) = cos(x - 90°)`, the same physical wave
`v(t) = 50 sin(ωt + 30°)` also equals `50 cos(ωt - 60°)`.
Its cosine-reference phasor is `50∠-60°`.
State the reference once, then never change it mid-problem.""",
"""Worked conversion: `v(t) = 50 sin(ωt + 30°)` equals `50 cos(ωt − 60°)` (since `sin(x) = cos(x − 90°)`), so its locked RMS phasor is `(50/√2)∠−60° = 35.3553∠−60°`. State the reference once, then never change it mid-problem.""",
"CH00 0.4.1 conversion paragraph")
t = rep(t,
"""Determinant `D` uses all nine coefficients.
Replace one column at a time by the constants to get `Dx`, `Dy`, `Dz`.

**Worked Example 0.16""",
"""Three unknowns: stack the equations and eliminate (Section 0.5.2), rather than expanding 3×3 determinants.

**Worked Example 0.16""",
"CH00 0.11.1 intro rewrite")
t = rep(t,
"- Cramer's rule solves simultaneous linear equations. Always check by substitution.",
"- Two unknowns: Cramer's rule by determinants. Three or more: Gaussian elimination (Section 0.5.2). Always check by substitution.",
"CH00 0.12 summary bullet")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH01
p, t = load("CH01*.md")
t = rep(t,
"an independent 5 V source (rise in the mesh-2 clockwise direction), clockwise i2.",
"an independent 5 V source opposing clockwise mesh-2 travel (a drop in the clockwise traversal), clockwise i2.", "CH01 P1.14 opposing wording")
t = rep(t,
"- **P1.15** A 50 µF capacitor is charged from 120 V through 10 kΩ. Find the final charge, the stored energy, and the time constant. `[C]`",
"- **P1.15** Ladder design: a 24 V source feeds a 2 Ω series arm, a 6 Ω shunt arm to ground, a second 2 Ω series arm, and a 6 Ω load to ground. Find the load voltage, load current and load power, the source current, and the delivery efficiency. `[C]`", "CH01 P1.15 resistive synthesis")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH02
p, t = load("CH02*.md")
t = rep(t, "## 2.1 Superposition", "## 2.1 Superposition and systematic analysis", "CH02 2.1 heading retitled")
t = rep(t,
"(b) Deactivate every independent source (voltage sources shorted, current sources opened) and drive the port with an external test current source `itest` drawn from the positive terminal: dependent sources stay active, and the port voltage that results is `V = Rth·itest`, where `Rth` is whatever resistance the deactivated interior presents — the external test-source method of Section 2.1.1.",
"(b) Deactivate every independent source (voltage sources shorted, current sources opened) and draw an external test current `itest` out of the positive terminal: dependent sources stay active. By the passive sign convention, current leaving the positive terminal means the entering current is `−itest`, so the port voltage is `V = −Rth·itest`, where `Rth` is whatever resistance the deactivated interior presents — the external test-source method of Section 2.1.1.", "CH02 Thevenin proof sign fix (b)")
t = rep(t,
"a dependent voltage source `2·i1` (rise in mesh-2 clockwise direction), clockwise i2.",
"a dependent voltage source `2·i1` opposing clockwise mesh-2 travel, clockwise i2.", "CH02 P2.20 opposing wording")
t = rep(t,
"""4. Unbalanced groups need the general formulas.

5. Unbalanced groups need the general formulas.""",
"""4. Unbalanced groups need the general formulas.""",
"CH02 Ex2.10 duplicate sentence deleted")
# --- move 2.3.2 and 2.5.2 blocks into 2.1 (renumbered 2.1.3 / 2.1.4)
def move_block(text, start, end, new_heading_old, new_heading_new, label):
    if new_heading_new in text:
        return text
    i = text.find(start); j = text.find(end, i) if i >= 0 else -1
    if i < 0 or j < 0:
        LOG.append(f"MOVE-FAIL {label}")
        return text
    blk = text[i:j]
    rest = text[:i] + text[j:]
    blk = blk.replace(new_heading_old, new_heading_new, 1)
    k = rest.find("## 2.2 Thevenin equivalent")
    if k < 0:
        LOG.append(f"MOVE-INSERT-FAIL {label}")
        return text
    EDITS[0] += 1
    return rest[:k] + blk + "\n" + rest[k:]
t = move_block(t, "### 2.3.2 Matrix formulation", "## 2.4 Source transformation",
               "### 2.3.2 Matrix formulation: nodal equations as Gv = i",
               "### 2.1.3 Matrix formulation: nodal equations as Gv = i", "CH02 move Gv=i")
t = move_block(t, "### 2.5.2 Supernode and supermesh analysis", "## 2.6 Dependent sources",
               "### 2.5.2 Supernode and supermesh analysis",
               "### 2.1.4 Supernode and supermesh analysis", "CH02 move supernode")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH03
p, t = load("CH03*.md")
t = rep(t,
"""**Zero-input / zero-state view.** Every complete response splits as `x(t) = ZIR + ZSR`: the zero-input response (initial stored energy alone, independent sources dead) plus the zero-state response (source drive acting from rest). The first-order template `x_final + (x(0+) − x_final)·e^(−t/T)` is exactly that sum: `x_final` is the zero-state steady term and the exponential carries the zero-input decay that enforces the initial condition. Naming the split matters: superposition (Chapter 2) is what licenses it, and second-order circuits below are read the same way.""",
"""**Zero-input / zero-state view, and how it regroups.** Every complete response splits as `x(t) = ZIR + ZSR`: the zero-input response (initial stored energy alone, independent sources dead) plus the zero-state response (source drive acting from rest). For a first-order circuit settling to `x_final` they are, explicitly: `ZIR = x(0+)·e^(−t/T)` and `ZSR = x_final·(1 − e^(−t/T))`. Their sum regroups into the forced-plus-natural form used all chapter: `x(t) = x_final + (x(0+) − x_final)·e^(−t/T)` — the exponential's amplitude is `(x(0+) − x_final)`, not `x(0+)` alone, which is the single most common slip in this chapter. Superposition (Chapter 2) licenses the split; second-order circuits below are read the same way, with the regrouping done by matching initial conditions on each part.""",
"CH03 ZIR/ZSR correction")
# extract 3.2.3 block for relocation to CH04 (performed here by saving span)
i = t.find("### 3.2.3 Switching onto AC")
j = t.find("## 3.3 Non-zero initial energy", i)
MOVED_AC = ""
if i >= 0 and j > i and "### 4.8.19 Switching onto AC" not in t:
    MOVED_AC = t[i:j]
    t = t[:i] + t[j:]
    EDITS[0] += 1
elif i < 0:
    pass  # already moved on a previous run (idempotent)
p.write_text(t, encoding="utf-8")
print(f"chunk1 done edits={EDITS[0]} log={LOG} moved_ac={len(MOVED_AC)}")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "For `v(t) = V_m sin(ωt)`:",
"""For `v(t) = V_m sin(ωt)` (waveform statistics are reference-free — any sinusoid gives the same factors; the cosine-reference RMS phasor lock of Section 0.4.1 applies from Section 4.3 onward):""",
"CH04 4.2 lock note")
t = rep(t,
"**Problem:** `R = 30 Ω`, `XL = 40 Ω` across 230 V (rms), 50 Hz. Find the impedance and the complex power drawn from the supply.",
"**Problem:** `R = 20 Ω`, `XL = 45 Ω` across 230 V (rms), 50 Hz. Find the impedance and the complex power drawn from the supply.", "CH04 Ex4.5 rescale stem")
t = rep(t, "1. `Impedance: Z = 30 + j40 = 50∠53.1301° Ω`.",
        "1. `Impedance: Z = 20 + j45 = 49.2443∠66.0375° Ω`.", "CH04 Ex4.5 step1")
t = rep(t, "2. Current: `I = 230/50 = 4.60 A`, lagging voltage by 53.1301°.",
        "2. Current: `I = 230/49.2443 = 4.6706 A`, lagging voltage by 66.0375°.", "CH04 Ex4.5 step2")
t = rep(t, "3. Power factor: `cos 53.1301° = 0.60` lagging.",
        "3. Power factor: `cos 66.0375° = 0.4061` lagging.", "CH04 Ex4.5 step3")
t = rep(t, "4. Active power: `I²R = 21.16 × 30 = 634.80 W`.",
        "4. Active power: `I²R = 21.8145 × 20 = 436.29 W`.", "CH04 Ex4.5 step4")
t = rep(t, "5. Reactive power: `I²XL = 846.40 var`.",
        "5. Reactive power: `I²XL = 21.8145 × 45 = 981.65 var`.", "CH04 Ex4.5 step5")
t = rep(t, "6. Voltage across R: `4.6 × 30 = 138 V`. Across L: `4.6 × 40 = 184 V`.",
        "6. Voltage across R: `4.6706 × 20 = 93.41 V`. Across L: `4.6706 × 45 = 210.18 V`.", "CH04 Ex4.5 step6")
t = rep(t, "7. Phasor sum: `√(138² + 184²) = 230 V`. Component voltages exceed neither law; they add in quadrature.",
        "7. Phasor sum: `√(93.41² + 210.18²) = 230.0 V`. Component voltages add in quadrature, never arithmetically.", "CH04 Ex4.5 step7")
t = rep(t, "**Engineering check:** Apparent power: `230 × 4.6 = 1058 VA`. Check: `√(634.8² + 846.4²) = 1058.0`. ✓",
        "**Engineering check:** Apparent power: `230 × 4.6706 = 1074.24 VA`. Check: `√(436.29² + 981.65²) = 1074.2 VA`. ✓", "CH04 Ex4.5 check")
t = rep(t, "3.5385∠−67.3801° A = 1.3611 − j3.2663 A", "3.5385∠−67.3801° A = 1.3609 − j3.2663 A", "CH04 Ex4.13 real part rounding")
t = rep(t, "3. Total line current: `I = I1 + I2 = 1.3611 − j1.3496 A`.",
        "3. Total line current: `I = I1 + I2 = 1.3609 − j1.3496 A`.", "CH04 Ex4.13 step3 rounding")
t = rep(t, "Magnitude: |I| = √(1.3611² + 1.3496²) = 1.9167 A. Angle: atan(−1.3496/1.3611) = −44.7603°",
        "Magnitude: |I| = √(1.3609² + 1.3496²) = 1.9167 A. Angle: atan(−1.3496/1.3609) = −44.7603°", "CH04 Ex4.13 fence rounding")
t = rep(t,
"**Engineering check:** Series connection with resistance rotated that pure lead back by 72.5594° of resistive opposition. ✓",
"**Engineering check:** Put 100 Ω in series with this capacitor: `Z = 100 − j318.3099 Ω` leads current by `atan(318.3099/100) = 72.5594°` instead of the pure 90° — resistance rotates the lead back by exactly the drop the capacitor's own angle loses. ✓", "CH04 Exorphan check defined")
# insert moved switched-AC block as 4.8.19 before summary
if "### 4.8.19 Switching onto AC" not in t and MOVED_AC:
    blk = MOVED_AC.replace("### 3.2.3 Switching onto AC: the transient term",
                           "### 4.8.19 Switching onto AC: the transient term", 1)
    t = rep(t, "## 4.9 Chapter summary", blk.rstrip() + "\n\n## 4.9 Chapter summary", "CH04 switched-AC inserted")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH05
p, t = load("CH05*.md")
t = rep(t,
"The impedance values of Worked Example 5.6 convert to decibels relative to 50 Hz (50 Ω): 25 Hz: `20 log10(50/36.0555) = +2.8400 dB` (lower impedance, higher current). 100 Hz: `20 log10(50/85.4400) = -4.6538 dB`. Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave. Sketch slopes before plotting points.\nTransfer-function view: with `H(jω) = Vout/Vin`, magnitude and phase versus log frequency (Figure 5.4) replace point-by-point phasor arithmetic.",
"Transfer-function view: with `H(jω) = Vout/Vin`, magnitude and phase versus log frequency (Figure 5.4) replace point-by-point phasor arithmetic. The impedance values of Worked Example 5.6 convert to decibels relative to 50 Hz (50 Ω): 25 Hz: `20 log10(50/36.0555) = +2.8400 dB` (lower impedance, higher current). 100 Hz: `20 log10(50/85.4400) = -4.6538 dB`. Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave. Sketch slopes before plotting points.", "CH05 5.6.3 reorder guard") if False else t
t = rep(t,
"the series RLC band-pass `H(s) = sRC/(s² + (R/L)s + 1/(LC))` carries poles",
"the series RLC band-pass `H(s) = s(R/L)/(s² + (R/L)s + 1/(LC)) = 1` at resonance carries poles", "CH05 H(s) dimensional fix")
t = rep(t,
"""### 5.1.1 Power triangle

`P` and `Q` form legs of a right triangle.""",
"""### 5.1.1 Power triangle

All phasors in this chapter are the locked cosine-reference RMS phasors of Section 0.4.1 (`v(t) = Re{√2·V·e^(jωt)}`), so `S = V·I*` needs no factor of ½ anywhere below.
`P` and `Q` form legs of a right triangle.""",
"CH05 5.1.1 lock sentence")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH06
p, t = load("CH06*.md")
t = rep(t, "## 6.6 Why three phases save copper (qualitative)", "## 6.6 Why three phases save copper", "CH06 6.6 heading de-qualified")
t = rep(t,
"""Same 10 kW at pf 0.8:
- Single-phase at 230 V: `I = 10000/(230 × 0.8) = 54.3478 A` in each of two wires.
- Three-phase at 400 V line: `I_L = 10000/(√3 × 400 × 0.8) = 18.0422 A` in each of three wires.
Higher voltage and three-way sharing slash current.
Conductor heating (`I²R`) falls dramatically.
That arithmetic, repeated at transmission scale, built the grid.""",
"""Same 10 kW, same pf 0.8, same 400 V line voltage (the fixed-VL comparison Section 6.6 derives):
- Single-phase at 400 V: `I = 10000/(400 × 0.8) = 31.25 A` in each of two wires.
- Three-phase at 400 V line: `I_L = 10000/(√3 × 400 × 0.8) = 18.0422 A` in each of three wires.
Per Section 6.6, equal loss then needs half the cross-section per conductor in three-phase: total metal `3 × A/2 = 1.5A` against `2A` — three-phase carries the same load on 0.75 of the copper. (Comparing 230 V single-phase against 400 V three-phase, as careless texts do, credits the voltage change to the phase count; Section 6.6 warns against exactly that.)""", "CH06 6.7.1 fixed-voltage comparison")
t = rep(t,
"""
Three-phase phasors form a symmetric hexagon on the phasor diagram. Rotating-frame thinking (next courses) rides one phasor and freezes the hexagon. Space-vector methods in drive control are this picture algebraised.
Sequence components decompose unbalanced systems into positive, negative and zero rotating sets — each behaving like a balanced system. Negative-sequence currents heat induction rotors at double frequency effects, which is why phase-loss protection matters (Section 10.6 extended study).
Zero-sequence currents need a neutral path; their absence or presence diagnoses earthing arrangements.
BEE scope stops at naming the three sequence sets and their rotation directions.
Recognising decomposition as "balanced systems, solved separately, then added" connects Chapter 2 superposition to Chapter 6 practice in one line.
""", "", "CH06 Fortescue duplicate deleted")
t = rep(t, "**Problem:** Balanced load absorbs `P = 17107.4658 W` at pf 0.85 (415 V, delta-connected motor load). Find both wattmeter readings for this load.",
        "**Problem:** Balanced load absorbs `P = 17.11 kW` at pf 0.85 (415 V, delta-connected motor load). Find both wattmeter readings for this load.", "CH06 Ex6.15 sigfig stem")
t = rep(t, "2. `Sum: W1 + W2 = 17107.4658 W`.", "2. `Sum: W1 + W2 = 17107.5 W`.", "CH06 Ex6.15 step2 sigfig")
t = rep(t, "3. Difference: `W2 − W1 = P·tanφ/√3 = 17107.4658 × 0.6197/1.7321 = 6121.2148 W`.",
        "3. Difference: `W2 − W1 = P·tanφ/√3 = 17107.5 × 0.6197/√3 = 6121.2 W`.", "CH06 Ex6.15 step3 sigfig")
t = rep(t,
"""```
Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3403 W
W1 = 17107.4658 − 11614.3403 = 5493.1255 W
```""",
"""```
Solve: W2 = (17107.5 + 6121.2)/2 = 11614.4 W
W1 = 17107.5 − 11614.4 = 5493.1 W
```""", "CH06 Ex6.15 fence sigfig")
t = rep(t, "6. Audit: `√3·(W2 − W1)/(W1 + W2) = 1.7321 × 6121.2148/17107.4658 = 0.6197 = tanφ` — the √3 belongs in the difference, and omitting it is the classic arithmetic trap in this calculation.",
        "6. Audit: `√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2/17107.5 = 0.6197 = tanφ` — the √3 belongs in the difference, and omitting it is the classic arithmetic trap in this calculation.", "CH06 Ex6.15 step6 sigfig")
t = rep(t, "**Engineering check:** Audit by ratio: `√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2148 / 17107.4658 = 0.6197 = tanφ`. ✓",
        "**Engineering check:** Audit by ratio: `√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2 / 17107.5 = 0.6197 = tanφ`. ✓", "CH06 Ex6.15 check sigfig")
p.write_text(t, encoding="utf-8")

# CH06 Fortescue duplicate deletion (manual cut; rep() cannot delete)
p, t = load("CH06*.md")
fs = t.find("Three-phase phasors form a symmetric hexagon")
fe = t.find("### 6.7.18 Two-wattmeter at pf 0.85", fs)
if fs >= 0 and fe > fs:
    # back up to enclosing blank lines
    t = t[:fs] + t[fe:]
    EDITS[0] += 1
elif fs < 0:
    pass  # already deleted
else:
    LOG.append("CH06 Fortescue span fail")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "Dots in coupled-coil diagrams (Section 7.4) mark terminals",
        "Dots in coupled-coil diagrams (Section 7.6.1) mark terminals", "CH07 dot pointer 7.6.1")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = span(t, "**Derivation (coupled coils to T-equivalent).**", "Refer all values to one side by `a²` scaling.",
"""**Derivation (coupled coils to T-equivalent).** Refer the secondary to the primary (`a = N1/N2`, `L2' = a²L2`, `I2' = I2/a` flowing out of the positive secondary terminal, primed voltage `V2' = a·V2`). Chapter 7's coupled-coil equations become `V1 = R1I1 + jωL1I1 − jω(aM)I2'` and `V2' = jω(aM)I1 − jωL2'I2' − R2'I2'`. Name the magnetising inductance `Lm = aM` and the leakages `Ll1 = L1 − aM`, `Ll2' = L2' − aM`. With magnetising current `Im = I1 − I2'` the equations regroup exactly:
`V1 = (R1 + jωLl1)I1 + jωLm(I1 − I2')`
`V2' = jωLm(I1 − I2') − (R2' + jωLl2')I2'`
Read as a circuit: series arms `R1 + jωLl1` and `R2' + jωLl2'` with shunt branch `jωLm` between them carrying `Im` — the T-equivalent, derived rather than narrated. (Moving the shunt branch to the primary terminals, neglecting the small drop across it, gives the cantilever approximate circuit of most hand calculations.)
""", "CH08 T-equivalent algebra corrected")
bs = t.find("**Derivation (equivalent circuits from coupled coils).**")
if bs >= 0:
    be = t.find("## 8.5 Voltage regulation", bs)
    if be > bs:
        t = t[:bs] + t[be:]
        EDITS[0] += 1
    else:
        LOG.append("CH08 bottom derivation span fail")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t,
"More speed lowers the effective critical resistance in proportion (the OCC stretches vertically with speed while the `Rf` line does not), which is why a machine that builds up at rated speed may fail to build up when cranked slowly.",
"Higher speed raises the critical resistance in proportion: the OCC stretches vertically with speed at fixed field current, so its initial slope `dE/dIf` steepens and `Rcrit` (that slope) grows with speed — buildup gets easier, not harder, as speed rises, which is why a machine that fails to build up when cranked slowly succeeds at rated speed.", "CH09 Rcrit speed direction")
t = rep(t,
"**Engineering check:** Armature copper loss running: `5² × 1.2 = 30 W` — 0.024 percent of terminal volts dropped in the winding, the realistic scale a `12 Ω` armature (60 V drop at 5 A) would have destroyed. ✓",
"**Engineering check:** Armature copper loss running: `5² × 1.2 = 30 W` — a 6 V drop on 250 V, i.e. 2.4 percent of terminal volts in the winding, the realistic scale a `12 Ω` armature (60 V drop at 5 A) would have destroyed. ✓", "CH09 Ex9.5 percent fix")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t,
"**Problem:** Four-pole motor, 50 Hz supply. Find the slip and rotor frequency at 1440 rpm.",
"**Problem:** Six-pole motor, 50 Hz supply. Find the slip and rotor frequency at 970 rpm.", "CH10 Ex10.5 rescale stem")
t = rep(t, "1. Synchronous speed `Ns = 120×50/4 = 1500 rpm`.",
        "1. Synchronous speed `Ns = 120×50/6 = 1000 rpm`.", "CH10 Ex10.5 step1")
t = rep(t, "2. Measured shaft speed `Nr = 1440 rpm`.",
        "2. Measured shaft speed `Nr = 970 rpm`.", "CH10 Ex10.5 step2")
t = rep(t, "3. Slip: `s = (1500 − 1440)/1500 = 0.04` (4.00 percent).",
        "3. Slip: `s = (1000 − 970)/1000 = 0.03` (3.00 percent).", "CH10 Ex10.5 step3")
t = rep(t, "4. Rotor frequency: `f2 = s·f1 = 0.04 × 50 = 2 Hz`.",
        "4. Rotor frequency: `f2 = s·f1 = 0.03 × 50 = 1.5 Hz`.", "CH10 Ex10.5 step4")
t = rep(t, "5. Rotor currents alternate at 2 Hz: slow enough to image thermally.",
        "5. Rotor currents alternate at 1.5 Hz: slow enough to image thermally.", "CH10 Ex10.5 step5")
t = rep(t, "7. Rotor reactance at standstill is therefore 25 times its running value — starting torque physics in one line.",
        "7. Rotor reactance at standstill is therefore about 33 times its running value (50/1.5) — starting torque physics in one line.", "CH10 Ex10.5 step7")
t = rep(t, "8. Deep-bar rotors exploit that scaling: current crowds to bar tops at 50 Hz (high resistance, high starting torque), spreads evenly at 2 Hz (low resistance, efficient running).",
        "8. Deep-bar rotors exploit that scaling: current crowds to bar tops at 50 Hz (high resistance, high starting torque), spreads evenly at 1.5 Hz (low resistance, efficient running).", "CH10 Ex10.5 step8")
t = rep(t,
"**Problem:** Air-gap power `Pg = 10 kW` at slip 0.04 (the Example 10.5 operating point, heavier load). Find the rotor copper loss and the developed power.",
"**Problem:** Air-gap power `Pg = 7.5 kW` at slip 0.03 (the Worked Example 10.5 operating point on a 6-pole, 1000 rpm machine). Find the rotor copper loss, the developed power and the torque.", "CH10 Ex10.6 rescale stem")
t = rep(t, "1. Rotor copper loss: `s·Pg = 0.04 × 10000 = 400 W`.",
        "1. Rotor copper loss: `s·Pg = 0.03 × 7500 = 225 W`.", "CH10 Ex10.6 step1")
t = rep(t, "2. Mechanical developed power: `Pm = (1 − s)·Pg = 9600 W`.",
        "2. Mechanical developed power: `Pm = (1 − s)·Pg = 0.97 × 7500 = 7275 W`.", "CH10 Ex10.6 step2")
t = rep(t, "Torque check: T = Pg/ωs = 10000/157.0796 = 63.662 N·m",
        "Torque check: T = Pg/ωs = 7500/104.7198 = 71.6197 N·m", "CH10 Ex10.6 torque fence")
t = rep(t,
"**Problem:** Motor full-load line current 20 A (delta running). DOL starting line current ≈ 6 × 20 = 120 A. Find the star and DOL starting line currents.",
"**Problem:** Motor full-load line current 24 A (delta running) on a 400 V supply. DOL starting line current ≈ 6 × 24 = 144 A. Find the DOL and star starting line currents and input kVA in each case.", "CH10 Ex10.7 rescale stem")
t = rep(t, "1. Star start: line current `= 120/3 = 40 A` (2× FL instead of 6×).",
        "1. Star start: line current `= 144/3 = 48 A` (2× FL instead of 6×). Input kVA: DOL `√3 × 400 × 144 = 99.77 kVA`; star `√3 × 400 × 48 = 33.26 kVA` — the supply dip scales with these.", "CH10 Ex10.7 step1")
t = rep(t, "ZIR-style starting torque is zero", "net starting torque is zero", "CH10 10.6 typo")
t = rep(t,
"- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque falls by more than the current ratio suggests. `[C]`",
"- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque and starting line current both fall to one-third of their DOL values. `[C]`", "CH10 P10.15(c) corrected")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t,
"generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. In this chapter **Ef** (field excitation emf) and **Eg** (generated emf) denote the same internal phase emf; both symbols appear below. Generator convention:",
"generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention:", "CH11 Ef/Eg apology removed")
t = rep(t,
"so per phase `Xs = Ef/(√3·Isc,ph)` in star terms `Xs = Ef,ph/Isc` (armature resistance Ra,",
"so for a star-connected stator `Xs = Voc,ph/Isc,ph = Voc,L/(√3·Isc,L)` per phase (armature resistance Ra,", "CH11 Xs formula corrected")
t = rep(t, "12P → 500.0000 rpm (`120 × 50/12`)", "12P → 500 rpm (`120 × 50/12`)", "CH11 500 rpm sigfig")
# Eg -> Ef sweep (word-boundary, all remaining occurrences)
n_eg = len(re.findall(r"\bEg\b", t))
if n_eg:
    t = re.sub(r"\bEg\b", "Ef", t)
    EDITS[0] += 1
# remove now-redundant parentheticals about Eg identity
t = t.replace(" (the Ef of Section 11.2.3 — same internal emf)", "")
t = t.replace(" (same internal emf as Ef, Section 11.2.3)", "")
t = t.replace(" (the Ef of Section 11.2.3)", "")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
t = rep(t,
"""```
Ifault = Vph / [Rsource + Rline + Rn + (RE ∥ Rbody)]
Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)
Ibody = Vtouch / Rbody
```""",
"""```
Ifault (TN-S) = Vph / [Rsource + Rline + Rn + (RE ∥ Rbody)]
Ifault (TT) = Vph / [Rsource + Rline + RB + (RE ∥ Rbody)]
Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)
Ibody = Vtouch / Rbody
```""", "CH12 TN-S/TT fault loop split")
t = rep(t,
"Fault-loop resistance outside the body/earth parallel pair (source + line + neutral) totals 2.0 Ω.",
"Fault-loop resistance outside the body/earth parallel pair (source + line + return path — neutral/PE conductor in TN-S, source-transformer earth `RB` in TT, lumped here as 2.0 Ω) totals 2.0 Ω.", "CH12 Ex12.7 RB lump stated")
t = rep(t,
"- **P12.14** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω.",
"- **P12.14** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω (lumping source + line + `RB`/neutral return, Section 12.4.3).", "CH12 P12.14 RB stated")
t = rep(t,
"- **P12.16** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω.",
"- **P12.16** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω (lumping source + line + `RB`/neutral return, Section 12.4.3).", "CH12 P12.16 RB stated")
t = rep(t, "Power-factor clauses (Section 4.4 extended study) penalise lagging var carriage.",
        "Power-factor clauses (Section 4.8.13; Chapter 5) penalise lagging var carriage.", "CH12 12.7.14 pf pointer")
t = rep(t, "Analog movements (Sections 12.4–12.5) survive in laboratories",
        "Analog movements (Section 12.1) survive in laboratories", "CH12 12.7.21 analog pointer")
t = rep(t,
"the electrodynamometer wattmeter develops mean torque proportional to `V·I·cosφ` (hence reads average power directly, Section 12.5's relative), and the induction energy meter's aluminium disc torque follows the same average-power law through eddy currents — both are Chapter 7 co-energy derivatives wearing instrument dress, now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.",
"the electrodynamometer wattmeter develops mean torque `i1·i2·dM/dθ` (Chapter 7 co-energy), hence reads average power directly (Section 12.3.1); the induction energy meter is a different machine — its aluminium disc is driven by eddy-current Lorentz forces (`J×B`) between two phase-shifted fluxes and braked by speed-proportional eddy-current drag, the balance settling disc speed proportional to average power. Both are now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.", "CH12 wattmeter vs energy-meter physics")
t = rep(t,
"**Problem:** Movement: `Rm = 100 Ω`, full-scale `Ig = 1 mA` (0.001 A). Find the multiplier resistor to read 230 V full-scale.",
"**Problem:** Movement: `Rm = 100 Ω`, full-scale `Ig = 0.5 mA`. Extend it to a dual-range voltmeter: 10 V and 50 V full-scale. Find both multiplier resistors and the sensitivity.", "CH12 12.21 dual-range stem")
t = rep(t, "1. Full-scale movement voltage: `Vg = 0.001 × 100 = 0.10 V`.",
        "1. Full-scale movement voltage: `Vg = 0.0005 × 100 = 0.05 V`.", "CH12 12.21 step1")
t = rep(t,
"""2. Target range: 230 V. Multiplier resistor in series:

```
Rseries = (Vrange/Ig) − Rm = (230/0.001) − 100 = 229900 Ω
```""",
"""2. Multiplier resistors in series, one per range:

```
R(10 V) = (10/0.0005) − 100 = 19900 Ω
R(50 V) = (50/0.0005) − 100 = 99900 Ω
```""", "CH12 12.21 step2 dual range")
t = rep(t, "3. Multiplier power rating: `I²R = (0.001)² × 229900 = 0.2299 W` — choose 0.5 W class.",
        "3. Worst-case multiplier dissipation (50 V range): `I²R = (0.0005)² × 99900 = 0.025 W` — any standard 0.25 W part suffices.", "CH12 12.21 step3")
t = rep(t, "4. Sensitivity of the resulting voltmeter: S = 1/Ig = 1000 Ω/V for the movement; on the 230 V range the total resistance is `229900 + 100 = 230000 Ω`, and `230000/230 = 1000 Ω/V` confirms it.",
        "4. Sensitivity: `S = 1/Ig = 2000 Ω/V` on both ranges — check: total `20000 Ω / 10 V = 2000 Ω/V`; `100000 Ω / 50 V = 2000 Ω/V` ✓. Sensitivity is a movement property, range-independent.", "CH12 12.21 step4")
t = rep(t, "**Engineering check:** at 230 V the series chain current is exactly 1 mA; movement drops 0.10 V, multiplier drops 229.90 V. ✓",
        "**Engineering check:** at 50 V full-scale the chain current is exactly 0.5 mA; movement drops 0.05 V, multiplier drops 49.95 V. ✓", "CH12 12.21 check")
t = rep(t,
"**Problem:** Meter constant 1200 rev/kWh (Example 12.12 family). Observation: 240 revolutions in 120 s. Find the energy consumed and the average power.",
"**Problem:** Meter constant 1800 rev/kWh. Observation: 150 revolutions in 90 s. Find the energy consumed and the average power.", "CH12 12.26 rescale stem")
t = rep(t, "1. Energy: `240/1200 = 0.20 kWh`. Elapsed: `120/3600 = 0.0333 h` (1/30 h).",
        "1. Energy: `150/1800 = 0.0833 kWh`. Elapsed: `90/3600 = 0.025 h`.", "CH12 12.26 step1")
t = rep(t, "2. Counting error analysis: ±1 revolution counting uncertainty is ±0.42 percent here; longer windows shrink it. Stopwatch reaction (±0.2 s class) adds comparably.",
        "2. Counting error analysis: ±1 revolution counting uncertainty is ±0.67 percent here; longer windows shrink it. Stopwatch reaction (±0.2 s class) adds comparably.", "CH12 12.26 step2")
t = rep(t, "**Engineering check:** Average power: `0.20/(1/30) = 6 kW`. ✓ (Same 6 kW class as Example 12.12 — longer window, same load.). ✓",
        "**Engineering check:** Average power: `0.0833/0.025 = 3.33 kW` — a lighter load than Example 12.12's 6 kW, on a different meter constant; the longer window buys counting accuracy, not the same answer. ✓", "CH12 12.26 check")
t = rep(t, "1. A 2000 W heater on 230 V draws `2000/230 = 8.695652 A`.",
        "1. A 2000 W heater on 230 V draws `2000/230 = 8.70 A`.", "CH12 fuse sigfig")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t,
"**Problem:** 12 V supply. Divider: R1 = 47 kohm (to +12 V), R2 = 10 kohm (to ground). Find the bias point VB, IB and IC.",
"**Problem:** 12 V supply. Divider: R1 = 47 kohm (to +12 V), R2 = 10 kohm (to ground). Emitter resistor RE = 1 kohm to ground, β = 100, VBE = 0.7 V. Find the loaded bias point VB, IB and IC.", "APP_A divider inputs stated")
t = span(t, "1. Base voltage:", "**Engineering check:** That stiffness rule",
"""1. Unloaded divider (Thevenin source for the base loop): `VB,th = 12 × 10/57 = 2.1053 V` behind `Rth = 47∥10 = 8.2456 kΩ`.
2. Loaded base current (β stated): `IB = (VB,th − VBE)/(Rth + (β+1)·RE) = (2.1053 − 0.7)/(8245.6 + 101000) = 1.4053/109.246 kΩ = 12.8633 µA`.
3. Collector and emitter currents: `IC = β·IB = 1.2863 mA`; `IE = (β+1)·IB = 1.2992 mA`. Actual base voltage: `VB = VBE + IE·RE = 0.7 + 1.2992 = 1.9992 V` — a 5 percent droop from the unloaded 2.1053 V, quantified rather than assumed away.
4. Stiff-divider check: divider standing current `12/57000 = 210.5 µA` is about sixteen times `IB`, which is why the droop stays near 5 percent instead of collapsing the bias point.
""", "APP_A divider loaded Q-point")
t = rep(t,
"**Problem:** Emitter current IE = 1 mA. Thermal voltage 25 mV. Find the emitter resistance re' and the voltage gain.",
"**Problem:** Emitter current IE = 0.5 mA. Thermal voltage 25 mV, β = 120. Find re', the voltage gain with RC = 4.7 kΩ (emitter fully bypassed), and Rin(base).", "APP_A A.7 rescale stem")
t = rep(t, "1. Emitter resistance: `re' = 25/IE = 25 Ω` (with IE in mA).",
        "1. Emitter resistance: `re' = 25/IE = 25/0.5 = 50 Ω` (with IE in mA).", "APP_A A.7 step1")
t = rep(t, "2. Collector resistor RC = 2.2 kΩ, unbypassed emitter degeneration none.",
        "2. Collector resistor RC = 4.7 kΩ, emitter fully bypassed (RE_ac = 0).", "APP_A A.7 step2")
t = rep(t, "Voltage gain: Av = −RC/re' = −2200/25 = −88",
        "Voltage gain: Av = −RC/re' = −4700/50 = −94", "APP_A A.7 fence")
t = rep(t, "4. Input resistance at base: `β·(re' + RE_ac)` — tens of kilohms typically.",
        "4. Input resistance at base (bypassed): `Rin(base) = β·re' = 120 × 50 = 6000 Ω` (6 kΩ).", "APP_A A.7 step4")
t = span(t, "**Problem:** Divider bias of Section A.5.1:", "**Engineering check:** Beta spread",
"""**Problem:** Divider bias of Worked Example A.5 (`VB,th = 2.1053 V`, `Rth = 8.2456 kΩ`, `RE = 1 kΩ`, `VBE = 0.7 V`), but β varies device to device: β = 50, 100, 200. Find IB, IC and VB for each, and judge the stiffness.

**Solution:**

1. Loaded loop each time: `IB = (VB,th − VBE)/(Rth + (β+1)·RE) = 1.4053/(8.2456 + (β+1)) kΩ`.
2. β = 50: `IB = 23.7193 µA`, `IC = 1.186 mA`, `VB = 0.7 + 51×0.0237193 = 1.9097 V`. β = 100: `IB = 12.8633 µA`, `IC = 1.2863 mA`, `VB = 1.9992 V`. β = 200: `IB = 6.7159 µA`, `IC = 1.3432 mA`, `VB = 2.0499 V`.
3. Divider standing current is 210.5 µA throughout. IC moves only ±7 percent across a 4:1 β spread while IB moves 3.5-fold — the stiff divider absorbs β variation into the base loop, which is exactly the design intent.

""", "APP_A A.16 beta sensitivity")
t = rep(t, "**Engineering check:** Beta spread (50–200 across devices) moves IB two-fold while VB barely shifts under stiff bias. That insensitivity is the design intent. ✓",
        "**Engineering check:** β spread (50–200) moves IB 3.5-fold but IC only ±7 percent under stiff bias — that insensitivity is the design intent, now with numbers. ✓", "APP_A A.16 check")
t = rep(t, "**Problem:** CE stage of Examples A.7/A.14: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Find the input resistance at the base in both cases and the gains.",
        "**Problem:** CE stage: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Find the input resistance at the base in both cases (emitter bypassed and unbypassed, RE = 470 Ω) and the gains.", "APP_A A.17 self-contained stem")
t = rep(t,
"Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers: gain × bandwidth ≈ fixed. The Example A.8 inverting gain of −10.0000 therefore carries five times the closed-loop bandwidth of a −50 design on the same device.",
"Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers, but an inverting stage's bandwidth scales with its noise gain `1 + |Av|`, not with `|Av|` itself: gain −10 has noise gain 11 and gain −50 has noise gain 51, so the −10 stage carries `51/11 ≈ 4.64` times the bandwidth — close to five, and the difference is exactly why noise gain, not signal gain, is the design variable.", "APP_A A.5.3 noise-gain bandwidth")
t = rep(t,
"**Problem:** Bridge output (no filter) on 230 V rms: Vdc = 207.0728 V, Vrms = 230 V (bridge example above). Find the ripple factor of the unfiltered bridge output.",
"**Problem:** Bridge output (no filter) on 110 V rms, two diode drops of 0.7 V each, ideal-diode RMS output 110 V. Find Vdc and the ripple factor.", "APP_A A.18 rescale stem")
t = rep(t, "1. `Ripple factor: √(Vrms² − Vdc²)/Vdc = √(52900 − 42879.11)/207.0728 = 100.105/207.0728 = 0.4834`.",
        "1. `Vdc = 2Vm/π − 1.4 = 2×155.5635/π − 1.4 = 97.6348 V`. Ripple factor: `√(Vrms² − Vdc²)/Vdc = √(12100 − 9532.55)/97.6348 = 50.67/97.6348 = 0.519`.", "APP_A A.18 step1")
t = rep(t, "2. Half-wave counterpart: 1.2114. Full-wave ripple is 2.5× cleaner before any filtering.",
        "2. Half-wave counterpart: 1.2114. For ideal diodes the ripple factor is voltage-scale-free; the fixed 1.4 V of diode drops is what coarsens the ratio at the lower voltage here (0.519 against 0.4834 at 230 V).", "APP_A A.18 step2")
t = rep(t, "- **PA.14** Half-wave rectifier: peak secondary 325 V, silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`",
        "- **PA.14** Half-wave rectifier: peak secondary 325.2691 V (230 V rms), silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`", "APP_A PA.14 input matched")
# Vth rename scoped to A.4.3 quantitative paragraph
seg_s = t.find("Quantitative device equations")
seg_e = t.find("## A.5 Deep dives", seg_s)
if seg_s >= 0 and seg_e > seg_s and "VGS − VT" in t[seg_s:seg_e]:
    seg = t[seg_s:seg_e].replace("VT", "Vth")
    t = t[:seg_s] + seg + t[seg_e:]
    EDITS[0] += 1
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t,
"brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings at brake radius `r` (weigh both hangings with the brake unloaded and loaded).",
"brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings in newtons at brake radius `r` in metres (if the balance reads kilograms, `T = (m1 − m2)·g·r`). Weigh both hangings with the brake unloaded and loaded.", "APP_B L10 torque units")
t = rep(t, "Transformer tests (L17) respect open-circuit test voltages: rated voltage on the test winding only, never improvised higher.",
        "Transformer tests (L8) respect open-circuit test voltages: rated voltage on the test winding only, never improvised higher.", "APP_B B.17.7 lab number")
t = rep(t, "4. Half-power points near 279 Hz and 354 Hz (74.8 Hz apart, centred log-symmetrically) confirm Q from the trace.",
        "4. Half-power points near 281.0 Hz and 355.8 Hz (74.8 Hz apart, geometrically centred: product `= f0²`) confirm Q from the trace — the exact roots of Worked Example B.6, not the arithmetic-symmetric shortcut.", "APP_B ExB.5 half-power match")
t = rep(t, "1. Standing current: `I = 12/9000 = 0.0013 A` (1.3333 mA).",
        "1. Standing current: `I = 12/9000 = 1.33 mA`.", "APP_B ExB.9 sigfig step1")
t = rep(t, "2. Measured node current balance (Example B.7 KCL method) must reproduce 1.3333 mA through both arms at balance of readings.",
        "2. Measured node current balance (Example B.7 KCL method) must reproduce 1.33 mA through both arms at balance of readings.", "APP_B ExB.9 sigfig step2")
LAB_CIRCUITS = [
("**Apparatus.** DC supply, rheostat, resistor/unknown wire, voltmeter, ammeter (moving-coil).",
 """**Circuit.** Supply → rheostat → ammeter → unknown resistor R → back to supply; voltmeter directly across R only (never across the rheostat).
**Parts (bench values).** DC supply 0–12 V; rheostat 100 Ω/2 A; unknown wire sample on a 1 m rule, nominal ≈56 Ω (measure, then compute ρ = RA/l); moving-coil meters 0–1 A / 0–5 V."""),
("**Apparatus.** Two DC supplies, resistors, two ammeters, one voltmeter.",
 """**Circuit.** Node A joins both supplies (via their series resistors), a load resistor to ground, and both ammeter branches; voltmeter across the load. Currents: supply branches in, load branch out.
**Parts (bench values).** Supplies 6 V and 12 V via 10 Ω and 4.7 Ω series arms; load 22 Ω; ammeters 0–300 mA; voltmeter 0–15 V."""),
("**Apparatus.** DC supply, resistor sets, voltmeter, ammeter.",
 """**Circuit.** (a) Series chain R1+R2 across the supply, voltmeter across R1 alone, then across R2 alone. (b) Parallel pair R1∥R2 with ammeter in each branch.
**Parts (bench values).** Supply 12 V; R1 = 47 Ω, R2 = 100 Ω (series run), same pair paralleled for the current-division run; meters 0–500 mA / 0–15 V."""),
("**Apparatus.** DC supplies, resistors, voltmeter, ammeter, variable decade load.",
 """**Circuit.** Two-source network of Worked Example 2.3 form: source1 → 2 Ω → node A; source2 → 1 Ω → node A; load decade box node A → ground. Measure Vth (load removed) and Isc (node shorted through ammeter).
**Parts (bench values).** 12 V and 6 V supplies; series 2 Ω and 1 Ω (2 W); decade box 0–999 Ω set to 10 Ω increments; meters 0–2 A / 0–20 V."""),
("**Apparatus.** DC supply, switch, resistor, capacitor, DSO or data logger, stopwatch.",
 """**Circuit.** Supply → switch → R → C → ground; DSO across C. Close switch to charge (record rise), open to discharge through R (record fall).
**Parts (bench values).** Supply 10 V DC; R = 10 kΩ; C = 100 µF electrolytic (τ = 1.0 s class — time with stopwatch as cross-check); DSO 1 MΩ input ≫ R."""),
("**Apparatus.** AC supply (isolated, fused), resistor, coil/capacitor, voltmeters, ammeter, wattmeter.",
 """**Circuit.** Isolated AC source → ammeter → series R–L (power-factor run) or R–C; voltmeters across the series pair and across the reactive element; wattmeter across the whole pair.
**Parts (bench values).** Isolation transformer 230/110 V fused; R = 47 Ω/5 W; choke L ≈ 0.3 H (XL ≈ 94 Ω at 50 Hz) or C = 10 µF/450 V; meters true-rms 0–1 A / 0–30 V."""),
("**Apparatus.** Variable-frequency AC source, R, L, C, ammeter, voltmeters.",
 """**Circuit.** Function generator → ammeter → series R-L-C loop; voltmeter across R (resonant voltage) and across L–C pair for magnification readings; sweep frequency through resonance.
**Parts (bench values).** Generator 0.2–20 kHz sine; R = 10 Ω; L = 0.1 H; C = 25.33 µF film (f0 ≈ 100 Hz class, Q ≈ 6.3 — the Chapter 5 bench network); ammeter 0–200 mA."""),
("**Apparatus.** Single-phase transformer, variac, voltmeters, ammeters, wattmeters.",
 """**Circuit.** OC test: LV side open, variac raises HV to rated volts, wattmeter + ammeter + voltmeter on the energised side. SC test: LV shorted through ammeter, variac raised until rated current flows (start near 5% rated voltage).
**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac 0–260 V/5 A isolated; wattmeter 0–300 V/5 A; meters as listed. Warning: LV terminals barricaded during OC test."""),
("**Apparatus.** Three-phase supply (isolated), balanced load, two wattmeters.",
 """**Circuit.** Three-phase supply → two wattmeters (common line to both current coils, pressure coils to the third line) → balanced resistive/inductive load. Swap one pressure-coil connection to verify sign discipline.
**Parts (bench values).** Isolated 415 V three-phase via variac pair or transformer; lamp/resistive bank ≈1–3 kW per phase plus inductive ballast for pf ≈0.8 run; wattmeters 0–5 A/500 V."""),
("**Apparatus.** Cage induction motor, brake load, tachometer, ammeter, star-delta starter.",
 """**Circuit.** Supply → isolator → star-delta starter → motor stator; brake load on shaft; tachometer on shaft end; clamp meter (peak-hold/inrush mode) on one line for starting-current capture.
**Parts (bench values).** Cage motor 1–3 kW, 400 V delta, 1440 rpm class; prony/generator brake; optical tachometer; true-rms clamp meter with inrush hold."""),
]
for app_line, block in LAB_CIRCUITS:
    t = rep(t, app_line, app_line + "\n" + block, f"APP_B lab circuit: {app_line[13:40]}")
LAB_CIRCUITS_2 = [
("**Apparatus.** Induction energy meter, known resistive load, wattmeter, stopwatch.",
 """**Circuit.** Supply → energy meter → calibrated resistive load (heaters); wattmeter in parallel at the load for independent power reading; disc revolutions counted over a timed window.
**Parts (bench values).** Single-phase induction meter, constant 1200 rev/kWh class (read nameplate); heater load 1–2 kW at 230 V; stopwatch ±0.1 s; wattmeter cross-check."""),
("**Apparatus.** Low-voltage AC source, diodes, resistors, BJT, op-amp, DSO, multimeter.",
 """**Circuit.** Three bench sub-circuits on one board: (a) bridge rectifier 12 V AC → 1N4007 bridge → RC load; (b) CE stage 12 V divider-biased with bypassed emitter; (c) op-amp inverting stage ±12 V with RF/Rin = 10.
**Parts (bench values).** Transformer 230/12 V; bridge 1N4007 ×4, load 220 Ω + 470 µF; BC547-class BJT, divider 47 kΩ/10 kΩ, RE 1 kΩ, RC 2.2 kΩ; 741-class op-amp, Rin 10 kΩ, RF 100 kΩ."""),
("**Apparatus.** PMMC movement, shunt stock, multiplier resistors, supplies, reference meters.",
 """**Circuit.** Movement (50 Ω, 1 mA class) with interchangeable parallel shunts for current ranges and series multipliers for voltage ranges; reference meter in series for calibration runs.
**Parts (bench values).** PMMC 1 mA/50 Ω (voltmeter sensitivity 1000 Ω/V); manganin shunts 0.005 Ω–5 Ω decade set; multiplier stock 1 kΩ–230 kΩ; reference DMM class 0.5."""),
("**Apparatus.** Digital multimeter, function generator, DSO, regulated DC supply, decade box samples.",
 """**Circuit.** DMM and DSO measure the same nodes in turn (loading comparison): decade-box resistor chain DC 0–10 V, then function-generator sine 1 kHz–1 MHz into decade loads.
**Parts (bench values).** DMM (10 MΩ input class); DSO 1 MΩ∥15 pF, ×1 and ×10 probes; decade box 1 Ω–1 MΩ; generator 2 MHz class."""),
("**Apparatus.** Training board with service-main terminals (isolated supply), energy meter, distribution board with MCBs/fuse, lamps, two-way and three-way switches, earth electrode/pit model, earth tester.",
 """**Circuit.** Isolated service-main → energy meter → distribution board (main switch, MCBs per circuit) → lighting circuits with two-way (staircase) and three-way switching; earth electrode model with tester leads to board earth bar. No live mains work — all switching observed dead or on the isolated training supply.
**Parts (bench values).** Training board with 230 V isolated incomer; MCBs 6 A/16 A Type B; earth pit model with adjustable electrode resistance 0.5–100 Ω; two-way switches ×2, three-way ×3 for the staircase sub-circuit."""),
("**Apparatus.** Single-phase transformer, variac (isolated), voltmeters, DC battery with centre-zero galvanometer or AC polarity kit.",
 """**Circuit.** Ratio: variac raises primary to a measured voltage, secondary open-circuit volts recorded. Polarity: battery pulse (or AC kick) on primary, centre-zero galvanometer on secondary — kick direction gives dot correspondence.
**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac isolated; DC supply 6 V pulse with push-switch; centre-zero galvanometer 0–50 µA class or LED polarity kit."""),
]
for app_line, block in LAB_CIRCUITS_2:
    t = rep(t, app_line, app_line + "\n" + block, f"APP_B lab circuit 2: {app_line[13:40]}")
t = rep(t,
"**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, spring balance.",
"""**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, spring balance.
**Circuit.** DC supply → starter rheostat → armature (field directly across supply for shunt connection); prony brake on shaft with spring balance read at each load step; record V, Ia, N and brake force.
**Parts (bench values).** Shunt motor 220 V, ≈0.5–1 kW, 1500 rpm class, Ra ≈ 2 Ω; starter rheostat 100 Ω; prony brake drum radius 0.15 m with spring balance 0–50 N; tachometer 0–3000 rpm.""", "APP_B L10 circuit block")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t,
"""- **P1.15**: 6.0000 mC; 0.3600 J; 0.5000 s
1. Formula: Final charge `Q = C·V`; stored energy `W = (1/2)CV²`; charging time constant `τ = RC`.
2. Substitution: `Q = 50×10⁻⁶ × 120 = 6.0000 mC`; `W = 0.5 × 50×10⁻⁶ × 120² = 0.3600 J`; `τ = 10×10³ × 50×10⁻⁶ = 0.5000 s`""",
"""- **P1.15**: VL = 11.3684 V; IL = 1.8947 A; PL = 21.5402 W; η = 20.3008%
1. Formula: Ladder reduction from the load end: `Rdown = 2 + 6 = 8 Ω`; parallel `8∥6 = 3.4286 Ω`; source current `Itot = 24/(2 + 3.4286)`.
2. Substitution: `Itot = 24/5.4286 = 4.4211 A`; shunt voltage `24 − 2×4.4211 = 15.1579 V`; `IL = 15.1579/8 = 1.8947 A`; `VL = 11.3684 V`; `PL = VL·IL = 21.5402 W`; `η = 21.5402/(24 × 4.4211) = 20.3008%` (the 6 Ω shunt and both 2 Ω arms take the rest).""", "APP_C P1.15 ladder replaced")
t = rep(t,
"1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase²` falls to 1/9 of DOL torque while current falls only to 1/3 — torque falls faster than current.",
"1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase²` falls to `(1/√3)² = 1/3` of DOL torque — torque and line current both scale by exactly one-third (Chapter 10, Section 10.5).", "APP_C P10.15 torque 1/3 fix")
t = rep(t, "- **P12.8**: I = 6.521739 A;", "- **P12.8**: I = 6.5217 A;", "APP_C P12.8 sigfig")
t = rep(t, "- **P12.17**: 2771.281292 W", "- **P12.17**: 2771.3 W", "APP_C P12.17 sigfig")
t = rep(t, "`tanφ = 1.7321×2400/4800 = 0.8660`", "`tanφ = √3×2400/4800 = 0.8660`", "APP_C P6.8 sqrt3 symbol")
t = rep(t, "`IL = 100000/(1.7321×400×0.8) = 180.4220 A`", "`IL = 100000/(√3×400×0.8) = 180.4220 A`", "APP_C P6.19 sqrt3 symbol")
t = rep(t, "CH03: Worked Examples 3.1–3.17 (17). CH04: Worked Examples 4.1–4.15 (15).",
        "CH03: Worked Examples 3.1–3.16 (16). CH04: Worked Examples 4.1–4.16 (16).", "APP_C index CH03/CH04 after move")
n_eg_c = len(re.findall(r"\bEg\b", t))
if n_eg_c:
    t = re.sub(r"\bEg\b", "Ef", t)
    EDITS[0] += 1
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- script13 figure placement
sp13 = ROOT / "scripts" / "13_clean_manuscript_for_print.py"
s13 = sp13.read_text(encoding="utf-8")
s13 = rep(s13,
'"fig20_synchronous_vcurve": 17}',
'"fig20_synchronous_vcurve": 17, "fig27_bridge_rectifier": 3, "fig18_opamp_inverting": 7, "fig17_bjt_ce_circuit": 6}',
"script13 AppA figure placement overrides")
sp13.write_text(s13, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
