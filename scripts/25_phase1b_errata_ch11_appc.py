"""Phase-1B errata: Ch11 steppers/sign/Eg/kw, Ch12 earthing/meters/CT/bridge,
AppA integrator/CE/diodes/title/refs, AppB L7/L4/CRO/tables/refs, AppC markup/answers.

Every replacement value verified in /tmp/bee_p1b_verify.py (SymPy/cmath + float
recomputation of the same formulas). Idempotent via replacement-presence guards.
Narrow anchors only (single-line or tight blocks with distinctive guards).
"""
import glob

D = '05_MANUSCRIPT_DRAFTS'
def ch(n): return glob.glob(f'{D}/CH{n:02d}*.md')[0]
def app(x): return glob.glob(f'{D}/APP_{x}*.md')[0]
def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)

applied = []
def rep(path, old, new, label):
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}'); return
    assert t.count(old) == 1, f'{label}: anchor count {t.count(old)}'
    save(path, t.replace(old, new))
    applied.append(label); print(f'  applied: {label}')

def block(path, start_hdr, end_marker, new_block, label, guard):
    t = load(path)
    if guard in t:
        print(f'  skip (done): {label}'); return
    i = t.index(start_hdr); j = t.index(end_marker, i)
    save(path, t[:i] + new_block + t[j:])
    applied.append(label); print(f'  applied: {label}')

# ---------------- CH11 ----------------
p = ch(11)
rep(p, "Step angle for a hybrid design is:\n\n```\nstep angle = 360° / (rotor teeth × phases)\n```",
    "Variable-reluctance (VR) and unipolar drives energise one polarity sequence at a time:\n\n```\nVR / unipolar: step angle = 360° / (m × Nr)\n```\n\nBipolar hybrid drives energise each phase in both polarities in turn, doubling the steps per electrical cycle:\n\n```\nHybrid (bipolar): step angle = 360° / (2 × m × Nr)\n```\n\nHere `m` is the phase count and `Nr` the rotor tooth count. The standard 2-phase 50-tooth hybrid steps `360/(2×2×50) = 1.8°`; a 5-phase 50-tooth hybrid steps `360/(2×5×50) = 0.72°`.",
    '11.3.2 stepper families')
block(p, "**Worked Example 11.3 — step angle.**", "\n\n### 11.3.3 Reluctance and brushless motors",
"""**Worked Example 11.3 — step angle.**

**Problem:** Hybrid stepper: 24 rotor teeth, 3 phases, bipolar drive. Find the full-step angle and the steps per revolution.

**Solution:**

1. Hybrid (bipolar) step angle: `360/(2 × 3 × 24) = 2.5°`.

2. Steps per revolution: `360/2.5 = 144` (2 × 3 × 24 step events per revolution).

3. Open-loop pulse counting gives position without encoder feedback.

**Engineering check:** Missed steps go undetected without feedback. That is the trade-off. ✓
""", 'Ex11.3 hybrid bipolar', guard='360/(2 × 3 × 24) = 2.5°')
rep(p, "- **P11.3** A stepper has 12 rotor teeth and 2 phases. Find step angle. `[A]`",
    "- **P11.3** A variable-reluctance stepper has 12 rotor teeth and 2 phases (unipolar drive). Find the step angle and steps per revolution. `[A]`",
    'P11.3 VR wording')
rep(p, "- **P11.9** A stepper has 50 rotor teeth and 5 phases. Find step angle. `[C]`",
    "- **P11.9** A bipolar hybrid stepper has 50 rotor teeth and 5 phases. Find the full-step angle. `[C]`",
    'P11.9 hybrid wording')
rep(p, "δ (load angle) is rotor lag behind the rotating field.",
    "δ is the load angle between generated emf `Eg` and terminal voltage `V`. Generator convention (used in this chapter): `Eg` leads `V` by `+δ`, and output power follows `P ∝ sinδ`. Motor convention: `Eg` lags `V` by `−δ` (rotor lagging the rotating field), the same sine law reads negative output — power absorbed. Always state the mode before quoting a δ sign.",
    '11 load-angle sign convention')
block(p, "**Worked Example 11.11 — volts behind the reactance.**", "\n\n### Extended study: nowhere-slip discipline",
"""**Worked Example 11.11 — volts behind the reactance.**

**Problem:** Machine of Example 11.4: `Xs = 5 Ω` (illustrative), armature current 20 A at 0.8 pf lagging, terminal voltage 230 V. Find the reactance drop phasor and the generated emf `Eg`.

**Solution:**

1. Reactance drop magnitude: `IXs = 20 × 5 = 100 V`.

2. Current phasor at 0.8 pf lagging: `I = 20∠−36.8699° = 16 − j12 A`. The drop `jXs·I` sits 90° ahead of the current: `j5 × (16 − j12) = 60 + j80 V` (magnitude `√(60² + 80²) = 100 V`).

3. Generated emf (generator convention): `Eg = V + jXs·I = 230 + 60 + j80 = 290 + j80 V`, so `|Eg| = 300.83 V` at `tan⁻¹(80/290) = 15.42°` ahead of terminal voltage — load angle δ = 15.42°.

4. At twice Example 11.4's current the emf headroom roughly doubles: field excitation must supply terminal voltage plus this rotating-headroom drop, or the regulator ceiling limits lagging loads.

**Engineering check:** The 90°-ahead rule turns 20 A at 0.8 lagging into a 100 V drop at 53.13°, lifting Eg to 300.83 V. ✓
""", 'Ex11.11 Eg computed', guard='|Eg| = 300.83 V')
rep(p, "Armature emf follows the Chapter 8 EMF equation per phase.",
    "Armature emf follows the Chapter 8 EMF equation per phase, including the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd`. Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used.",
    '11.2.1 winding factor')

# ---------------- CH12 ----------------
p = ch(12)
rep(p, "Earthing connects exposed metalwork to the general mass of earth.\nDuring an insulation fault, fault current flows through the earth path.\nTouch voltage is the portion appearing across a person touching the equipment.\nLower earth resistance lowers touch voltage proportionally.",
    "Earthing connects exposed metalwork to the general mass of earth.\nDuring an insulation fault (a live conductor touching the metalwork) the fault loop runs source → line conductor → fault → earth path → back. A person touching the equipment bridges the same two points as the earth electrode, so body resistance `Rbody` stands in PARALLEL with earth-electrode resistance `RE` — not in series with it:\n\n```\nIfault = Vph / [Rsource + Rline + Rn + (RE ∥ Rbody)]\nVtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)\nIbody = Vtouch / Rbody\n```\n\nLow `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing.",
    '12.4.3 parallel-body model')
block(p, "**Worked Example 12.6 — touch voltage versus earth resistance.**", "\n\n### 12.4.4 Residual-current protection awareness",
"""**Worked Example 12.6 — touch voltage versus earth resistance.**

**Problem:** Supply 230 V (phase to earth). Fault-loop resistance outside the body/earth parallel pair (source + line + neutral) totals 2.0 Ω. Body resistance 1000 Ω (dry skin). Find fault current, touch voltage and body current for RE = 10 Ω and for RE = 100 Ω.

**Solution:**

1. Parallel pair: at RE = 10 Ω, `RE ∥ Rbody = 10×1000/1010 = 9.9010 Ω`; at RE = 100 Ω, `100×1000/1100 = 90.9091 Ω`.

2. RE = 10 Ω: `Ifault = 230/(2.0 + 9.9010) = 19.3261 A`; `Vtouch = 19.3261 × 9.9010 = 191.3478 V`; `Ibody = 191.3478/1000 = 191.35 mA`.

3. RE = 100 Ω: `Ifault = 230/(2.0 + 90.9091) = 2.4755 A`; `Vtouch = 2.4755 × 90.9091 = 225.0489 V`; `Ibody = 225.05 mA`.

4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but 2.48 A never trips a 32 A overcurrent device, so 225 V persists indefinitely. At 10 Ω the 19.3 A fault trips a 30 mA RCD in tens of milliseconds, cutting exposure time.

**Engineering check:** Body current follows touch voltage over body resistance (191 mA vs 225 mA here): survival depends on trip speed, and low RE guarantees a trippable fault current. ✓
""", 'Ex12.6 parallel model', guard='19.3261 A')
rep(p, "- **P12.6** Supply 230 V, body 1000 Ω, earth 20 Ω. Find touch voltage. `[C]`",
    "- **P12.6** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω. Find fault current, touch voltage and body current, and state which protective device must clear the fault. `[C]`",
    'P12.6 parallel model')
rep(p, "- **P12.10** Wet body resistance 500 Ω, earth 10 Ω, supply 230 V. Find fault current through the body path and touch voltage. `[C]`",
    "- **P12.10** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω. Find Ifault, Vtouch and Ibody, and compare with the dry-skin case. `[C]`",
    'P12.10 parallel model')
block(p, "**Worked Example 12.11 — shunt sizing.**", "\n\n### Extended study: energy meter constant use",
"""**Worked Example 12.11 — shunt sizing.**

**Problem:** Movement: resistance `Rm = 50 Ω`, full-scale current `Ig = 1 mA` (50 mV full-scale PMMC movement). Find the multiplying factor, the shunt resistance for a 10 A range, and the shunt dissipation at full scale.

**Solution:**

1. Target: measure 10 A full-scale. Multiplying factor `n = 10/0.001 = 10000`.

```
Shunt: Rs = Rm/(n − 1) = 50/9999 = 0.0050005 Ω (5.0005 mΩ)
```

2. At 10 A line current the movement branch takes exactly 1 mA (50 mV across the parallel pair); the shunt carries `10 − 0.001 = 9.999 A`.

3. Shunt dissipation at full scale: `P = 9.999² × 0.0050005 = 0.50 W`. Real pointer movements are millivolt devices (tens of ohms, milliamps), so a half-watt-class shunt with margin suffices; a hypothetical 1 A movement would demand a 900 W shunt, which is why such movements do not exist.

4. Temperature coefficient matching (manganin shunts) preserves ratio with heating.

5. Voltmeter multipliers obey the dual: series resistor adds range at microampere cost.

**Engineering check:** Chapter 12 burden errors (Section 12.7.5) are these calculations read backwards. ✓
""", 'Ex12.11 realistic movement', guard='5.0005 mΩ')
block(p, "**Worked Example 12.25 — watts in the Example 12.11 shunt.**", "\n\n### Extended study: disc-counting drill variant",
"""**Worked Example 12.25 — watts in the Example 12.11 shunt.**

**Problem:** Shunt `Rs = 0.0050005 Ω` carries `10 − 0.001 = 9.999 A` at full scale (Example 12.11 shunt). Find the shunt dissipation at full scale.

**Solution:**

1. Shunt dissipation: `P = 9.999² × 0.0050005 = 0.50 W` continuous at full scale for the 50 mV movement.

2. Millivolt shunts (50 mV class) dissipate proportionally less burden power but identical division physics: burden voltage at full scale is just the movement's 50 mV.

3. Rating rule: shunt wattage class must exceed worst-case continuous `I²Rs` with margin; pulse overloads (faults) ride on thermal time constants.

4. Manganin elements keep ratio stable as the shunt warms through its dissipation — temperature coefficient matching from Section 12.11 extended study.

**Engineering check:** Panel meter accuracy budgets include shunt self-heating drift at sustained full scale. Derating charts exist; BEE scope is the I²R sizing sentence. ✓
""", 'Ex12.25 shunt watts', guard='0.0050005 Ω` carries')
rep(p, "3. Burden budget (Example 12.22: 0.40 Ω at 5 A, 10 VA) rescales at 3 A operating current: permissible loop `10/9 = 1.1111 Ω` at that point, easing lead routing.",
    "3. Burden budget: 10 VA at 5 A rated secondary allows a total secondary loop impedance of only `10/5² = 0.40 Ω` (CT winding + leads + relay burden). At 3 A operating current the same 0.40 Ω loop absorbs just `3² × 0.40 = 3.6 VA`, inside rating — but the permissible loop impedance does not rise: accuracy class is guaranteed only within the rated burden at rated duty, so leads must keep the loop at or below 0.40 Ω however the load varies.",
    '12 CT burden scaling')
rep(p, "Estimate = quantities × schedule rates + contingency (Example 12.20: 20 points × Rs. 450 + 10 percent = Rs. 9900).",
    "Estimate = quantities × schedule rates + contingency (20 points × Rs. 450, plus 10 percent contingency: Rs. 9900).",
    '12 phantom Example 12.20 ref')
rep(p, "\n## 12.4 Domestic installations and protection",
    "\n### 12.3.3 Wheatstone bridge for resistance measurement\n\nFour arms form two dividers across a supply; a detector bridges their midpoints.\nBalance (zero detector current) occurs when the divider ratios match:\n\n```\nR1/R2 = R3/Rx   so   Rx = R2·R3/R1\n```\n\nAt balance the supply voltage and detector resistance drop out of the result, which is why null bridges measure resistance precisely with an uncalibrated detector (Figure 12.2).\n\n**Worked Example 12.5 — bridge balance.**\n\n**Problem:** Bridge arms `R1 = 100 Ω`, `R2 = 200 Ω`, `R3 = 47 Ω`, unknown `Rx` in the fourth arm. Find `Rx` at balance.\n\n**Solution:**\n\n1. Balance condition: `100/200 = 47/Rx`.\n\n2. `Rx = 200 × 47/100 = 94 Ω`.\n\n**Engineering check:** Ratios, not absolute voltages, set the null — a sagging supply moves both dividers together and leaves balance untouched. ✓\n\n## 12.4 Domestic installations and protection",
    '12.3.3 Wheatstone subsection')
# ---------------- APP A ----------------
p = app('A')
rep(p, "2. Below fc the circuit genuinely integrates; above fc it rolls off as a low-pass with −20 dB/decade.",
    "2. The ideal integrator `H(jω) = −1/(jωRC)` integrates at every frequency: its magnitude falls at −20 dB/decade everywhere, crossing unity gain at fc. With a bleed resistor `Rf` across C (step 3) the practical circuit behaves oppositely at low frequency: below the pole `fp = 1/(2πRfC)` it is a flat inverting amplifier of gain `−Rf/R`, and it integrates only above fp.",
    'A.11 integrator direction')
rep(p, "4. Source loading consequence: a 10 kΩ source driving the bypassed stage loses signal by divider action (`2.5/(10 + 2.5) = 20 percent` delivered); the unbypassed stage takes nearly all of it.",
    "4. Stage input resistance puts the bias divider `R1 ∥ R2 = 47 kΩ ∥ 10 kΩ = 8.2456 kΩ` in parallel with `Rin(base)`: bypassed `Rin(stage) = 8.2456 ∥ 2.50 = 1.9184 kΩ`; unbypassed `Rin(stage) = 8.2456 ∥ 49.50 = 7.0682 kΩ`. With a 10 kΩ source the delivered fraction is `1.9184/(10 + 1.9184) = 16.10 percent` bypassed and `7.0682/(10 + 7.0682) = 41.41 percent` unbypassed — even the unbypassed stage loses most of the signal, and the bypassed stage loses five-sixths of it.",
    'A.17 CE stage Rin')
rep(p, "2. Subtract one silicon diode drop (0.70 V) from the peak before averaging: `Vdc ≈ (325.2691 − 0.70)/π = 103.3136 V`.",
    "2. Subtract the diode-drop contribution from the ideal average: a constant drop `VD` applied over the conducting half-cycle lowers the average by `VD/2`, so `Vdc ≈ Vm/π − VD/2 = 103.5364 − 0.35 = 103.1864 V` (VD = 0.70 V silicon).",
    'A.15 HW drop VD/2')
rep(p, "**Worked Example A.20 — same gain, bigger resistors.**",
    "**Worked Example A.20 — same gain, smaller resistors.**", 'A.20 title')
rep(p, "Bridge of Example A.6 on 230 V rms: ideal average `207.0728 V` (no-load, no filter). Find the loaded DC output level allowing for diode drops.",
    "Bridge example above (half-wave versus bridge) on 230 V rms: ideal average `207.0728 V` (no-load, no filter). Find the loaded DC output level allowing for diode drops.",
    'A bridge ref 1')
rep(p, "**Worked Example A.13 — peak inverse voltage in the Example A.6 bridge.**",
    "**Worked Example A.13 — peak inverse voltage in the bridge example.**", 'A bridge ref 2')
rep(p, "1. Ideal half-wave average (Example A.6): `Vm/π = 103.5364 V`.",
    "1. Ideal half-wave average: `Vm/π = 103.5364 V`.", 'A HW ref')
rep(p, "Vdc = 207.0728 V, Vrms = 230 V (Example A.6). Find the ripple factor of the unfiltered bridge output.",
    "Vdc = 207.0728 V, Vrms = 230 V (bridge example above). Find the ripple factor of the unfiltered bridge output.",
    'A bridge ref 3')
rep(p, "2. Half-wave counterpart: 1.2114 (Example A.6). Full-wave ripple is 2.5× cleaner before any filtering.",
    "2. Half-wave counterpart: 1.2114. Full-wave ripple is 2.5× cleaner before any filtering.", 'A HW ripple ref')
rep(p, "the stage clips at the rail (Section A.19 extended study clipping awareness).",
    "the stage clips at the rail (see the clipping-awareness extended study in the deep dives).", 'A.19 ref')
rep(p, "**Problem:** Voltage follower (Section A.20 extended study buffer): input `Vin = 3.30 V` DC. Find the output voltage.",
    "**Problem:** Voltage follower (extended-study buffer below): input `Vin = 3.30 V` DC. Find the output voltage.", 'A.20 ref')
rep(p, "(e.g. CSVTU BEEE Units IV-V; AICTE Basic Electronics companion course)",
    "(the electronics units of a combined BEEE syllabus)", 'AppA opener CSVTU')
rep(p, "CSVTU teaches BEEE: three electrical units, then diode and transistor units.",
    "Combined BEEE courses teach three electrical units first, then diode and transistor units.", 'AppA line11 CSVTU')
for _tag, _lab in [("(CSVTU Unit-IV)", 'AppA A.1.2 tag'), ("(CSVTU Unit-V)", 'AppA A.2.1 tag')]:
    t = load(p)
    if _tag in t:
        save(p, t.replace(' ' + _tag, ''))
        applied.append(_lab); print(f'  applied: {_lab}')
    else:
        print(f'  skip (done): {_lab}')

# ---------------- APP B ----------------
p = app('B')
rep(p, "Plot current against frequency. Read peak (`f0`) and half-current points.",
    "Plot current against frequency. Read peak (`f0`) and the half-power points (`I = Ipeak/√2 = 0.7071·Ipeak`) on either side.", 'B L7 half-power')
rep(p, "Short the terminals through the ammeter. Measure `I_sc`.\nCompute `R_th = V_th/I_sc`. Reconnect varied loads and compare currents.",
    "Connect a variable load. Adjust it until terminal voltage falls to `V_th/2`: at that half-voltage point `R_th = R_L`. Record two further (V, I) load points and cross-check by slope, `R_th = −ΔV/ΔI`.\nReconnect varied loads and compare currents with the equivalent prediction. Never dead-short a live network to measure a short-circuit current.", 'B L4 safe Rth')
rep(p, "**Precautions.** Short-circuit only through the ammeter. Never short a voltage source.",
    "**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all.", 'B L4 precautions')
rep(p, "DC supplies, resistors, voltmeter, ammeter, shorting link.",
    "DC supplies, resistors, voltmeter, ammeter, variable decade load.", 'B L4 apparatus')
t = load(p)
if 'CRO' in t:
    save(p, t.replace('CRO', 'DSO'))
    applied.append('B CRO->DSO global'); print('  applied: B CRO->DSO global')
rep(p, "- Earth all exposed metalwork. Check earth continuity first.",
    "- Earth all exposed metalwork. Check earth continuity first.\n- Oscilloscope earth-ground clip: the DSO probe ground is bonded to mains earth. Clip it only to the circuit earth / 0 V rail — clipping it to a live node short-circuits the supply through the safety earth and risks shock.", 'B.0 scope clip warning')
rep(p, "Record raw readings first. Calculate afterwards. Never adjust a reading to fit theory.",
    "Record raw readings first. Calculate afterwards. Never adjust a reading to fit theory.\nReport discipline: every observation table carries Predicted and Measured columns side by side with a % Error column, and the aim is stated in one sentence before wiring.", 'B.0 report discipline')
rep(p, "Use DSO ground correctly.", "DSO ground clip to the 0 V rail only (Section B.0 warning): the clip is mains-earthed.", 'B L5 clip precaution')
rep(p, "L6s DC machine runs demand field-circuit continuity checks",
    "L10's DC machine runs demand field-circuit continuity checks", 'B L6s ref')
rep(p, "bench networks mirror Example 2.5: predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = 2.0000 A` at the chosen component values, before wiring anything.",
    "bench networks mirror the Chapter 2 source-transformation worked example: predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = 2.0000 A` at the chosen component values, before wiring anything.", 'B Ex2.5 ref')
t = load(p)
if "(Section B.1 extended study report discipline)" in t:
    assert t.count("(Section B.1 extended study report discipline)") == 2
    save(p, t.replace("(Section B.1 extended study report discipline)", "(Section B.0 report discipline)"))
    applied.append('B B.1 ref x2'); print('  applied: B B.1 ref x2')
else:
    print('  skip (done): B B.1 ref x2')
rep(p, "photograph final wiring (Section B.1 guidance) before energising.",
    "photograph final wiring (Section B.0 guidance) before energising.", 'B B.1 guidance ref')
rep(p, "Prediction columns per Section B.8 extended study: lamp-only (pf ≈ 1: equal wattmeters), lamp-plus-inductor (difference law, Example 6.15 scaled to bench), reversed-lead checks.",
    "Prediction columns per the report discipline of Section B.0: lamp-only (pf ≈ 1: equal wattmeters), lamp-plus-inductor (difference law, Chapter 6 two-wattmeter example scaled to bench), reversed-lead checks.", 'B B.8 ref')
for old, new, lab in [
 ("**Observations.** Tables: node currents in/out; loop rises vs drops.",
  "**Observations.** Tables: node currents in/out; loop rises vs drops — Predicted, Measured, % Error columns for each quantity.", 'B obs L2'),
 ("**Observations.** Tables for both configurations.",
  "**Observations.** Tables for both configurations — Predicted, Measured, % Error columns (loaded and unloaded divider).", 'B obs L3'),
 ("**Observations.** Tables: `V, V_R, V_X, I` and wattmeter reading.",
  "**Observations.** Tables: `V, V_R, V_X, I` and wattmeter reading — Predicted, Measured, % Error columns.", 'B obs L6'),
 ("**Observations.** Test tables with instrument ranges noted.",
  "**Observations.** Test tables with instrument ranges noted — Predicted, Measured, % Error columns.", 'B obs L8'),
 ("**Observations.** Waveform sketches/tables per sub-experiment.",
  "**Observations.** Waveform sketches/tables per sub-experiment — Predicted, Measured, % Error columns for each measured quantity.", 'B obs L13'),
 ("**Observations.** Tables per instrument with range and reading.",
  "**Observations.** Tables per instrument with range and reading — Predicted, Measured, % Error columns where a reference value exists.", 'B obs L15'),
]:
    rep(p, old, new, lab)

# ---------------- APP C draft + script18 ----------------
p = app('C')
rep(p, "- Complex: `M=sqrt(a^2+b^2)`, `a=M cos t`, `b=M sin t`, `M angle t = M(cos t + j sin t)`.",
    "- Complex: `M=sqrt(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`.", 'C cos/sin theta')
rep(p, "Phi = 0.003e-3 Wb approx (3.0159 mWb), B = 0.754 T",
    "Phi = 3.0159 × 10⁻³ Wb (3.0159 mWb), B = 0.7540 T", 'C P7.3 flux')
rep(p, "- Stepper step angle `360/(rotor teeth x phases)`.",
    "- Stepper step angle: VR/unipolar `360/(m Nr)`; bipolar hybrid `360/(2 m Nr)`.\n- Synchronous phasor: `Eg = V + j Ia Xs` (generator convention).\n- Power-angle: `P3ph = (3 Vph Eph/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.", 'C Ch11 handbook')

p18 = 'scripts/18_expand_appendix_c.py'
rep(p18, '"Underdamped current `i = e^(−αt)(A·cos ωdt + B·sin ωdt)`; the cosine coefficient A is the initial inductor current magnitude with sign from the passive convention.",\n         "With vC0 = 15 V in the Example 3.6 circuit, `A = -0.5 A`"',
    '"Underdamped current `i = e^(−αt)(C1·cos ωdt + C2·sin ωdt)`: cosine coefficient `C1 = i(0) = 0`; sine coefficient from the slope condition `di/dt(0+) = −vC(0)/L`.",\n         "With vC0 = 15 V in the Example 3.6 circuit (`L = 0.1 H`, `ωd = 300 rad/s`): `C2 = (−15/0.1)/300 = −0.5 A` (sine coefficient)"',
    'script18 P3.11 coefficients')
rep(p18, '"`ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10^-3 Wb`; `B = 0.754 T`"',
    '"`ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10⁻³ Wb (3.0159 mWb)`; `B = 0.7540 T`"', 'script18 P7.3 values')
rep(p18, '"EMF equation per phase: `E = 4.44·f·Φm·N`."',
    '"EMF equation per phase: `E = 4.44·f·Φm·N·kw`, taking `kw = 1` (concentrated full-pitch idealisation).",', 'script18 P11.11 kw')
rep(p18, '"Step angle `= 360/(rotor teeth × phases)`.\",\n         \"`360/(50 × 5) = 1.44°`\",\n         \"360/(50*5)\"',
    '"Step angle (bipolar hybrid) `= 360/(2 × rotor teeth × phases)`.\",\n         \"`360/(2 × 50 × 5) = 0.72°`\",\n         \"360/(2*50*5)\"', 'script18 P11.9 hybrid')
rep(p18, '"`360/1.44 = 250.0 steps/rev`\",\n         \"360/1.44\"',
    '"`360/0.72 = 500.0 steps/rev`\",\n         \"360/0.72\"', 'script18 P11.10 steps')
rep(p18, '"P11.9": (', '"P11.3": ("Step angle (VR unipolar) `= 360/(m × Nr)`.",\n         "`360/(2 × 12) = 15.0°`; steps/rev `= 360/15 = 24.0`",\n         "360/(2*12)"),\n"P11.9": (', 'script18 P11.3 entry')
rep(p18, '"Touch voltage by divider: current through body+earth series path, `Vt = V·Rearth/(Rbody + Rearth)`.\",\n         \"`Vt = 230 × 20/1020 = 4.5098 V`\",\n         \"230*20/1020\"',
    '"Fault loop with body in parallel with earth: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.\",\n         \"`Rpar = 19.6078 Ω`; `Ifault = 10.6443 A`; `Vtouch = 208.7114 V`; `Ibody = 208.71 mA`\",\n         \"230/(2+20*1000/1020)*(20*1000/1020)\"', 'script18 P12.6 parallel')
rep(p18, '"Fault current `I = V/(Rbody + Rearth)`; touch voltage `= I·Rearth`.\",\n         \"`I = 230/510 = 0.45098 A`; `Vtouch = 0.45098 × 10 = 4.5098 V`\",\n         \"230/510\"',
    '"Wet-skin parallel model: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.\",\n         \"`Rpar = 9.8039 Ω`; `Ifault = 19.4850 A`; `Vtouch = 191.0299 V`; `Ibody = 382.06 mA`\",\n         \"230/(2+10*500/510)*(10*500/510)/500*1000\"', 'script18 P12.10 parallel')

print(f'\nPHASE1B applied {len(applied)} edits')
for a in applied: print(' -', a)
if len(applied) < 25:
    print('NOTE: fewer than 25 applied (expected only on full idempotent rerun)')

