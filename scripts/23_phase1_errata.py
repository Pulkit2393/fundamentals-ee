"""Phase-1 technical errata fixes (rigor overhaul).

Every replacement value was verified symbolically/numerically in
/tmp/bee_p1_verify.py (SymPy/cmath) before being written here.
Idempotent: each edit is guarded by the presence of its replacement text.
"""
import glob, math, re, sys

D = '05_MANUSCRIPT_DRAFTS'
def ch(n): return glob.glob(f'{D}/CH{n:02d}*.md')[0]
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

def block(path, start_hdr, end_marker, new_block, label, guard=None):
    """Replace text from start_hdr (inclusive) to end_marker (exclusive)."""
    t = load(path)
    if (guard or new_block.strip()[:60]) in t:
        print(f'  skip (done): {label}'); return
    i = t.index(start_hdr)
    j = t.index(end_marker, i)
    save(path, t[:i] + new_block + t[j:])
    applied.append(label); print(f'  applied: {label}')

# ---------------- CH00 ----------------
p = ch(0)
rep(p, "| length | `l` | metre | m |",
       "| length | `l` | metre | m |\n| mass | `m` | kilogram | kg |",
       '0.1.1 mass row')
rep(p, "So voltage dimensions reduce to power divided by current.",
    "So voltage dimensions reduce to power divided by current.\n"
    "With mass `M`, length `L`, time `T` and current `I` as the fundamentals, the five working signatures are: energy `[M L² T⁻²]`; charge `[I T]`; voltage `V` = energy/charge = `[M L² T⁻³ I⁻¹]`; resistance `Ω` = V/I = `[M L² T⁻³ I⁻²]`; power `W` = energy/time = `[M L² T⁻³]`; inductance `H` (from `v = L di/dt`) = `[M L² T⁻² I⁻²]`; capacitance `F` = charge/voltage = `[M⁻¹ L⁻² T⁴ I²]`. Every formula in this book can be audited against these signatures.",
    '0.2 dimensional signatures')
rep(p, "4. Peak value 50 V rms equals `50/√2 = 35.36 V` if 50 was a peak figure.",
    "4. The 50 is a peak amplitude, not an rms value: the rms value of this wave is `50/√2 = 35.36 V`. Phasors in this example carry peak amplitudes; Chapter 4 fixes one convention for power work.",
    'Ex0.9 step4 peak/rms')
rep(p, "5. Cosine form gives `50 cos(-60°) = 25 V`.",
    "5. Instantaneous value at `t = 0`: the cosine form gives `50 cos(−60°) = 25 V`.",
    'Ex0.9 step5 t=0 label')

# ---------------- CH01 ----------------
p = ch(1)
rep(p, "Insulators such as carbon behave oppositely and resist less when hot.",
    "Carbon is a non-metallic resistive conductor with semiconductor-like behaviour: its resistance falls as temperature rises, the opposite sign to copper. True insulators (glass, mica, porcelain) sit orders of magnitude higher in resistance, so carbon belongs with resistive heating elements and NTC thermistors, not with them.",
    '1.2.3 carbon classification')
rep(p, "**Problem:** A loop contains a 12 V source and a 6 V source aiding each other. Find the loop current and check KVL around the loop.\n\n**Solution:**\n\n1. One resistor drops voltage `3 Ω × 2 A = 6 V`.\n\n2. The remaining element `Vx` must absorb the balance.\n\n3. Total rise: 18 V. Known drop: 6 V. So `Vx = 18 - 6 = 12 V`.\n\n**Engineering check:** rises 18 V equal drops 6 + 12 = 18 V. ✓",
    "**Problem:** A single loop connects a 12 V source and a 6 V source aiding each other in series with a 4 Ω resistor and a 2 Ω resistor. Find the loop current, the voltage drop across each resistor, and verify KVL around the loop.\n\n**Solution:**\n\n1. Total driving voltage: `12 + 6 = 18 V` (the sources aid, so the rises add).\n\n2. Total resistance: `4 + 2 = 6 Ω`.\n\n3. Loop current: `I = 18/6 = 3 A`, the same everywhere in the single loop.\n\n4. Resistor drops: `4 Ω × 3 A = 12 V` and `2 Ω × 3 A = 6 V`.\n\n**Engineering check:** rises `12 + 6 = 18 V` equal drops `12 + 6 = 18 V`. ✓",
    'Ex1.7 complete rewrite')

# ---------------- CH02 ----------------
p = ch(2)
rep(p, "Use `Rth = V_oc/I_sc` instead. It always works for linear networks.",
    "The ratio `Rth = Voc/Isc` is valid only while at least one independent source is alive in the circuit: with no independent source present, both `Voc` and `Isc` are zero and the ratio is `0/0` — indeterminate, not a resistance. The general method is the external test source: deactivate every independent source (voltage sources shorted, current sources opened), leave the dependent sources active, apply a test voltage `vtest` at the load terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The worked test-source example in Section 2.2 applies this directly.",
    '2.10.1 Rth caveat + test source')
block(p, "**Worked Example 2.8 — reciprocity check.**", "\n\n**Tellegen's theorem.**",
"""**Worked Example 2.8 — reciprocity check.**

**Problem:** T-network: series arm 2 Ω at port 1, shunt 3 Ω, series arm 5 Ω at port 2. Find the short-circuit current in each direction and verify reciprocity.

**Solution:**

1. Forward drive: 12 V at port 1 with port 2 short-circuited. From the shunt node, the 3 Ω shunt stands in parallel with the 5 Ω arm into the short: `3×5/(3+5) = 1.875 Ω`.

2. Total current from the source: `12/(2 + 1.875) = 3.0968 A`.

3. Shunt-node voltage: `3.0968 × 1.875 = 5.8065 V`.

4. Short-circuit current through the 5 Ω arm: `Isc,f = 5.8065/5 = 1.1613 A`.

5. Reverse drive: 12 V at port 2 with port 1 short-circuited. The shunt-side parallel is now `3×2/(3+2) = 1.2 Ω`.

6. Total current: `12/(5 + 1.2) = 1.9355 A`.

7. Shunt-node voltage: `1.9355 × 1.2 = 2.3226 V`.

8. Short-circuit current: `Isc,r = 2.3226/2 = 1.1613 A`.

9. Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer impedance is identical in the two directions, exactly as reciprocity requires.

**Engineering check:** The shared 3 Ω arm is the only coupling path between the ports, which is why the two directions must agree. ✓
""", 'Ex2.8 Isc solution rewrite', guard='Isc,f = 5.8065/5')

# ---------------- CH03 ----------------
p = ch(3)
rep(p, "- **Overdamped (R = 2000 Ω):** `α = 10000`. Roots `-51.3167` and `-1948.6833 rad/s`. Slow root dominates the tail.",
    "- **Overdamped (R = 2000 Ω):** `α = 10000 s⁻¹`, `ω0² = 100000 rad²/s²`. Roots of `s² + 2αs + ω0² = 0`: `s1 = -5.0013 s⁻¹`, `s2 = -19994.9987 s⁻¹`. Slow root dominates the tail.",
    '3.6.9 roots for R=2000')

# ---------------- CH05 ----------------
p = ch(5)
block(p, "**Worked Example 5.7 — pulsation envelope.**", "\n\n### 5.6.2 Conjugate matching",
"""**Worked Example 5.7 — pulsation envelope.**

**Problem:** Load of Worked Example 5.1: average power 120 W. Find the peak and minimum instantaneous power over a cycle.

**Solution:**

1. From Worked Example 5.1: `P = 120 W`, `Q = 160 var`, so `|S| = √(120² + 160²) = 200 VA` at angle `φs = tan⁻¹(160/120) = 53.1301°`.

2. Instantaneous power regroups as `p(t) = P − |S|·cos(2ωt − φs)`: the oscillation amplitude is |S| itself (derived in Section 5.2). The average over a cycle is P.

3. Peak: `p_max = P + |S| = 120 + 200 = 320.0 W`, when the cosine equals −1.

4. Minimum: `p_min = P − |S| = 120 − 200 = −80.0 W`. For part of each cycle the load returns energy to the source.

5. Peak-to-average swing explains why rotating machines vibrate at twice supply frequency under unbalanced reactive duty.

**Engineering check:** Extrema sit symmetric about the average: `120 ± 200` gives `320.0 W` and `−80.0 W`. ✓
""", 'Ex5.7 extrema derivation', guard='p_max = P + |S|')
rep(p, "3. Branch (circulating) currents exceed line current by approximately the tank Q factor. With Q = 6.2832 (Section 5.5), a 10 V excitation drives roughly 62.8 V across the tank elements while drawing only `10/394.7841 = 25.33 mA` from the source.\n\n4. That current-versus-voltage magnification trade is the dual of series behaviour and the working principle of tuned amplifiers and RF tanks.",
    "3. The 10 V source fixes the tank voltage at 10 V: parallel elements share the line voltage. What magnifies is branch current: the circulating current is approximately `Q × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop, while the source supplies only the 25.33 mA loss component through Rd.\n\n4. With coil resistance in the inductive branch, true anti-resonance shifts slightly to `fp = (1/2π)√(1/(LC) − (R/L)²) = 98.73 Hz`, just below the ideal 100 Hz; the Rd formula above uses the ideal-frequency approximation.\n\n5. That current magnification at fixed voltage is the dual of series behaviour and the working principle of tuned amplifiers and RF tanks.",
    'Ex5.11 tank circulating current')
rep(p, "**Engineering check:** Series resonance is a current-amplifier; parallel resonance is a voltage-amplifier. ✓",
    "**Engineering check:** Series resonance magnifies component voltage at fixed supply current; a voltage-driven parallel tank magnifies circulating branch current at fixed line voltage. ✓",
    'Ex5.5 check parallel wording')
rep(p, "Frequency doubling added about `+6 dB/decade` slope regions in simple RL/RC networks.",
    "Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave.",
    '5.6.3 Bode slope units')
# ---------------- CH06 ----------------
p = ch(6)
rep(p, "With standard connections:",
    "With the standard connections of Figure 6.2 (W1: current coil in the R line, pressure coil across R–Y; W2: current coil in the B line, pressure coil across B–Y; Y is the common potential node):",
    '6.4 connection statement')
rep(p, "W1 = V_L I_L cos(30° - φ)\nW2 = V_L I_L cos(30° + φ)\nW1 + W2 = P_total\ntan φ = √3 (W1 - W2) / (W1 + W2)",
    "W1 = V_L I_L cos(30° + φ)\nW2 = V_L I_L cos(30° - φ)\nW1 + W2 = P_total\ntan φ = √3 (W2 - W1) / (W1 + W2)",
    '6.4 formula labels')
rep(p, "The second wattmeter reverses (reads negative) when `φ > 60°`, i.e. pf below 0.5 lagging.\nReverse its connections to read magnitude, then subtract.",
    "W1 (the R-line meter) reverses (reads negative) when `φ > 60°` lagging, i.e. pf below 0.5 lagging.\nReverse its connections to read magnitude, then subtract it from W2 — or equivalently keep the signed (negative) W1 in the sum and difference formulas above.",
    '6.4 reversal wording')
block(p, "### Exam Derivation — two-wattmeter proof for a balanced load", "\n\n## 6.5 Unbalanced loads: awareness",
"""### Core Derivation — two-wattmeter proof for a balanced load

Two wattmeters measure three-phase power with no neutral wire.
Figure 6.2 shows the connections used here: W1 has its current coil in the R line and its pressure coil across R–Y; W2 has its current coil in the B line and its pressure coil across B–Y.
Phase Y is the common potential node for both pressure coils.
A wattmeter reads the real part of its pressure-coil voltage phasor times the conjugate of its current-coil current phasor.

1. Take positive (R–Y–B) sequence with phase voltages `V_R = Vph∠0°`, `V_Y = Vph∠−120°`, `V_B = Vph∠+120°`, where `Vph = VL/√3`. Subtracting phasors: `V_RY = V_R − V_Y = √3·Vph∠30°` (30° ahead of `V_R`), and `V_BY = V_B − V_Y = √3·Vph∠90°` (30° behind `V_B`).

2. For a balanced lagging load each line current lags its own phase voltage by φ: `I_R = IL∠−φ`, `I_B = IL∠(120° − φ)`. W1 multiplies `V_RY` (at +30°) by the conjugate of `I_R`, so the angle between the multiplied phasors is `(30° + φ)`: `W1 = Re{V_RY·I_R*} = VL·IL·cos(30° + φ)`.

3. W2 multiplies `V_BY` (at +90°) by the conjugate of `I_B` (at `120° − φ`): the angle is `(30° − φ)`, so `W2 = Re{V_BY·I_B*} = VL·IL·cos(30° − φ)`. For lagging loads W2 reads larger; for leading loads the inequality reverses.

4. Add the readings: `W1 + W2 = VL·IL·[cos(30° + φ) + cos(30° − φ)] = VL·IL·2cos30°·cosφ = √3·VL·IL·cosφ`, which is exactly the total three-phase power `P`.

5. Subtract: `W2 − W1 = VL·IL·2sin30°·sinφ = VL·IL·sinφ`. Dividing by the sum gives `(W2 − W1)/(W1 + W2) = tanφ/√3`, hence `tanφ = √3·(W2 − W1)/(W1 + W2)`.

6. When `φ > 60°` lagging (pf below 0.5), `cos(30° + φ)` turns negative and W1 reads backwards; reverse its connections to read the magnitude, then subtract that magnitude from W2 — equivalently, keep the signed W1 in steps 4 and 5.

Labelling discipline: state which line each meter sits in and which phase is common before writing any formula. Swapping the meter labels swaps the sign of the difference.
""", '6.4 derivation rewrite (Y-common)')
rep(p, "W1 = 8000 cos(30° - 36.8699°) = 8000 cos(-6.8699°) = 7942.5626 W\n```\n\n```\nW2 = 8000 cos(30° + 36.8699°) = 8000 cos(66.8699°) = 3142.5626 W",
    "W1 = 8000 cos(30° + 36.8699°) = 8000 cos(66.8699°) = 3142.5626 W\n```\n\n```\nW2 = 8000 cos(30° - 36.8699°) = 8000 cos(-6.8699°) = 7942.5626 W",
    'Ex6.5 meter values swap')
rep(p, "Difference check: √3 × (7942.5626 - 3142.5626)/11085.1252 = 0.75",
    "Difference check: √3 × (W2 − W1)/(W1 + W2) = √3 × (7942.5626 − 3142.5626)/11085.1252 = 0.75",
    'Ex6.5 difference check')
rep(p, "**Engineering check:** `tan^-1(0.75) = 36.8699°` ✓. Both readings are positive because pf exceeds 0.5. ✓",
    "**Engineering check:** `tan^-1(0.75) = 36.8699°`; both readings are positive because pf exceeds 0.5 lagging. ✓",
    'Ex6.5 single check mark')
rep(p, "Difference: W1 - W2 = P·tanφ = 6400 × 0.75 = 4800 W",
    "Difference: W2 - W1 = P·tanφ/√3 = 6400 × 0.75/1.7321 = 2771.2813 W",
    'Ex6.8 difference')
rep(p, "Solve: W1 = (6400 + 4800)/2 = 5600 W; W2 = 800 W",
    "Solve: W2 = (6400 + 2771.2813)/2 = 4585.6406 W; W1 = 6400 − 4585.6406 = 1814.3594 W",
    'Ex6.8 readings')
rep(p, "3. At pf 0.5 exactly, `W2 = 0`. Below 0.5, `W2` reads negative; reverse leads and subtract.",
    "3. At pf 0.5 exactly (φ = 60°), `W1 = VL·IL·cos90° = 0`. Below 0.5 lagging, W1 reads negative; reverse its leads and subtract the magnitude from W2.",
    'Ex6.8 reversal meter')
rep(p, "5. The ratio `tanφ = (W1−W2)/(W1+W2)` recovers pf without any voltage measurement.",
    "5. The ratio `tanφ = √3·(W2−W1)/(W1+W2)` recovers pf without any voltage measurement.",
    'Ex6.8 tan formula')
rep(p, "3. Difference: `W1 − W2 = P·tanφ = 17107.4658 × 0.6197 = 10602.26 W`.",
    "3. Difference: `W2 − W1 = P·tanφ/√3 = 17107.4658 × 0.6197/1.7321 = 6121.2148 W`.",
    'Ex6.15 difference')
rep(p, "Solve: W1 = (17107.4658 + 10602.255)/2 = 13854.8604 W; W2 = 3252.6054 W",
    "Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3403 W; W1 = 17107.4658 − 11614.3403 = 5493.1255 W",
    'Ex6.15 readings')
rep(p, "6. Examination sets pair a wattmeter-feeding question with a pf-recovery question. This example is the complete template.",
    "6. Audit: `√3·(W2 − W1)/(W1 + W2) = 1.7321 × 6121.2148/17107.4658 = 0.6197 = tanφ` — the √3 belongs in the difference, and omitting it is the classic arithmetic trap in this calculation.",
    'Ex6.15 audit step')

# ---------------- CH08 ----------------
p = ch(8)
rep(p, "6. Per-unit on rating: `R% = 1.104%`, `X% = 2.0177%`, `Z% = 2.30%`.",
    "6. Per-unit on rating (rated current and rated voltage both enter): `Z% = I_rated·Z_eq/V_rated × 100 = V_sc/V_rated × 100 = 115/2300 × 100 = 5.00%`; `R% = P_sc/S_rated × 100 = 120/5000 × 100 = 2.40%`; `X% = √(Z%² − R%²) = √(25 − 5.76) = 4.3863%`.",
    'Ex8.4 percents')
rep(p, "1. `%R ≈ 1.104 × 0.8 + 2.0177 × 0.6 = 2.0938%`.",
    "1. `%R ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (lagging: plus sign).",
    'Ex8.5 regulation value')
rep(p, "2. Secondary voltage falls about 2.09 percent from no-load to full load.",
    "2. Secondary voltage falls about 4.55 percent from no-load to full load.",
    'Ex8.5 step2 percent')
rep(p, "### Exam Derivation — approximate voltage regulation %R ≈ R%cosφ ± X%sinφ",
    "### Core Derivation — approximate voltage regulation %R ≈ R%cosφ ± X%sinφ",
    '8.5 derivation rename')
rep(p, "4. Divide by V2₀ and multiply by 100, defining `R% = I2·R2/V2₀ × 100` and `X% = I2·X2/V2₀ × 100` at rated current: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading.",
    "4. Divide by the rated secondary voltage and multiply by 100, defining `R% = I_rated·R2/V_rated × 100` and `X% = I_rated·X2/V_rated × 100`: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. Rated secondary voltage equals the no-load voltage at rated primary voltage, so the rating base and the no-load base coincide; Section 8.5 defines percent regulation on the full-load voltage, and that basis is used consistently here and in Worked Examples 8.4–8.5.",
    '8.5 denominator consistency')
rep(p, "A unit has `R% = 1.104`, `X% = 2.0177`. Estimate regulation at pf 0.8 lagging.",
    "A unit has `R% = 2.40`, `X% = 4.3863`. Estimate regulation at pf 0.8 lagging.",
    'P8.9 inputs')

# ---------------- CH09 Ex9.14 + table ----------------
p = ch(9)
kPhi = 221 / 157.0796
wNL = 230 / kPhi
rows = []
for Ia in (25, 30, 45, 60):
    Eb = 230 - 0.2 * Ia
    w = wNL * Eb / 230
    rows.append(f"| {Ia} | {Eb:.0f} | {w:.4f} | {Eb/230:.4f} | {Eb*Ia:.0f} | {kPhi*Ia:.4f} | 1.4069 |")
table = ("| Ia (A) | Eb (V) | ω (rad/s) | Speed ratio | Pdev (W) | T (N·m) | kΦ (N·m/A) |\n"
         "|---|---|---|---|---|---|---|\n" + "\n".join(rows))
block(p, "| Ia (A) | Eb (V) | Speed ratio | Pdev (W) | T (N·m) | kΦ (N·m/A) |",
      "\n\n### Extended study: commutator maintenance signals",
table + """

Reading the ladder: torque is exactly proportional to armature current — `T = kΦ·Ia` with `kΦ = 1.4069 N·m/A` constant at every row — because the speed at each row is the sagging speed `ω(Ia) = ωNL·Eb(Ia)/V`, not a fixed 157.0796 rad/s. Dividing `Eb·Ia` by one constant speed would invent a shrinking `kΦ` that the physics does not contain: as current rises, back EMF falls, speed falls in the same proportion (159.9227 rad/s at 25 A down to 154.9484 rad/s at 60 A), and the two falls cancel in `T = Eb·Ia/ω`. Torque ratios therefore equal current ratios exactly (`42.2079/35.1732 = 1.20`, `63.3118/42.2079 = 1.50`, `84.4158/63.3118 = 1.3333`). One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load, which lowers `Eb` a little and lets the speed sit slightly above the pure `IaRa` droop line — a small correction, not the structure of the table.
Voltage balance audits every row in one line — `V = Eb + IaRa` — which is how the table was built: state flux constancy, compute `Eb` and the sagging `ω`, then power and torque in that order.
Heating does not follow the same kindness: armature copper loss `Ia²Ra` grows quadratically along the ladder — `125 W` at 25 A, `180 W` at 30 A, `405 W` at 45 A and `720 W` at 60 A — so efficiency peaks mid-ladder and thermal limits, not torque linearity, bound overloads in practice. Series motors bend the same table the other way: doubled current gave torque ratio 3.20 under saturation (Example 9.15), the family contrast in one comparison. Near-linear through origin: shunt; bending quadratic over: series; saturated flattening: series at work or compound compromise.

Method summary for ladder questions: first declare the flux assumption (constant for a shunt machine at fixed field), then the back EMF from the voltage balance at the stated current, then the sagging speed from `ω ∝ Eb`, and only then developed power and torque from the energy identity. Reversing that order — torque before back EMF, or torque at a fixed speed — smuggles in a constant-speed assumption that the sagging back EMF contradicts. The copper-loss column climbs quadratically behind the torque column (`125 W` at 25 A to `720 W` at 60 A, from `Ia²Ra` with `Ra = 0.2 Ω`), so efficiency peaks somewhere mid-ladder where copper loss and the roughly fixed stray losses cross — the staged-losses audit in numbers. Continuous ratings sit near that efficiency peak, not at the thermal edge, and service-factor overloads spend the thermal margin the ladder's top rung has already priced.
""", 'Ex9.14 table + ladder prose')
rep(p, "2. Developed power: `221 × 45 = 9945 W`. Developed torque: `T = 9945/157.0796 = 63.3118 N·m`.\n\n3. Torque-constant reading: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A` — near the 25 A reading of 1.4324 in the table below, the small fall being flux trim from armature reaction at working load.",
    "2. Developed power: `221 × 45 = 9945 W`. This operating point sits in the 1500 rpm class (`ω = 157.0796 rad/s` at 45 A), so developed torque is `T = 9945/157.0796 = 63.3118 N·m`.\n\n3. Torque constant: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A`. At any other current the speed sags with back EMF (`ω = ωNL·Eb/V`, with ideal no-load speed `ωNL = 163.4765 rad/s`), so `kΦ` remains exactly 1.4069 N·m/A at every row of the table below — the constant-flux machine has one torque constant, not a falling sequence.",
    'Ex9.14 steps 2-3')

# ---------------- Appendix C generator (script18) ----------------
p18 = 'scripts/18_expand_appendix_c.py'
rep(p18, '"Two-wattmeter readings: `W1 = VL·IL·cos(30°−φ)`, `W2 = VL·IL·cos(30°+φ)` with `cosφ = 0.6`."',
          '"Two-wattmeter readings: `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`."',
          'AppC P6.9 formula labels')
rep(p18, '"`φ = 53.1301°`; `W1 = 8000·cos(-23.1301°) = 7356.9219 W`; `W2 = 956.9219 W`; sum `8313.8439 W`"',
          '"`φ = 53.1301°`; `W1 = 8000·cos(83.1301°) = 956.9219 W`; `W2 = 8000·cos(-23.1301°) = 7356.9219 W`; sum `8313.8439 W`"',
          'AppC P6.9 readings')
rep(p18, '"`%R = 1.104 × 0.8 + 2.0177 × 0.6 = 2.0938%` (fall, lagging)"',
          '"`%R = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (fall, lagging)"',
          'AppC P8.9 regulation only-if-present') if False else None
t18 = load(p18)
if '1.104' in t18:
    t18 = t18.replace('1.104 × 0.8 + 2.0177 × 0.6 = 2.0938%', '2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%')
    t18 = t18.replace('1.104*0.8+2.0177*0.6', '2.4*0.8+4.3863*0.6')
    save(p18, t18); applied.append('AppC P8.9 numbers'); print('  applied: AppC P8.9 numbers')
else:
    print('  skip (done): AppC P8.9 numbers')

print(f'\nPHASE1 applied {len(applied)} edits')
for a in applied: print(' -', a)
if len(applied) < 20:
    print('NOTE: fewer than 20 edits applied (expected on idempotent reruns)')

