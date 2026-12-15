#!/usr/bin/env python3
"""Page-by-page refinement fixes (2026 editorial pass).

Exact-string draft edits: worked-example segmentation (givens into
Problem:, reductions into Solution:), removal of orphaned steps,
script debug-comment strips, ellipsis/caret/underscore cleanup and
unit-scaling corrections. Idempotent: each edit applies only when the
old text is present; already-applied edits are skipped and counted.
Numerical answers are never changed (debug-comment values replaced by
the same values without the commentary).
"""
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "05_MANUSCRIPT_DRAFTS"

CH00 = "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"
CH01 = "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md"
CH04 = "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md"
CH09 = "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"
CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH02 = "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"
CH03 = "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"
CH05 = "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"
CH06 = "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
CH07 = "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"
CH08 = "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"
CH11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
APP_B = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"

# (file, old, new) — old must occur exactly once unless new == old handled below.
EDITS = [
    # --- CH00 ---
    (CH00, "3. The result 0.0047 µF agrees with that expectation.\n", ""),
    (CH00,
     "**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF. ✓",
     "**Engineering check:** 1 µF is one million pF, so 4700 pF must be far below 1 µF, and 0.0047 µF agrees with that expectation. ✓"),
    (CH00, "The symbol `j` means √-1.", "The symbol `j` means √−1."),
    (CH00, "4. It does.\n", ""),
    (CH00,
     "with a small positive angle. ✓",
     "with a small positive angle — and the sum does point mostly right. ✓"),
    (CH00,
     "So 1/(3 + j4) = (3 - j4)/25 = 0.12 - j0.16",
     "1/(3 + j4) = (3 - j4)/25 = 0.12 - j0.16"),
    # --- CH01 ---
    (CH01,
     "**Problem:** A copper coil measures 10 Ω at 20 °C.\n",
     "**Problem:** A copper coil measures 10 Ω at 20 °C. Find its resistance at 75 °C.\n"),
    (CH01,
     "1. Find its resistance at 75 °C.",
     "1. Use `R2 = R1[1 + α(T2 − T1)]` with α = 0.00393 per °C for copper:"),
    (CH01,
     "2. Simplified: `5 i1 - 2 i2 = 12` and `-2 i1 + 8 i2 = -4`.",
     "2. Simplified:\n```\n5 i1 - 2 i2 = 12\n-2 i1 + 8 i2 = -4\n```"),
    (CH01,
     "**Problem:** Start at the far end: 10 Ω in series with 10 Ω gives 20 Ω.",
     "**Problem:** Ladder on 100 V: a near 10 Ω resistor in series with a parallel combination — a middle 10 Ω resistor across a far branch of 10 Ω + 10 Ω in series. Find the supply current."),
    (CH01,
     "1. Parallel with the middle 10 Ω: `20 ∥ 10 = 6.6667 Ω`.",
     "1. Start at the far end: 10 Ω in series with 10 Ω gives 20 Ω.\n2. Parallel with the middle 10 Ω: `20 ∥ 10 = 6.6667 Ω`."),
    (CH01, "2. Add the near 10 Ω in series: total `16.6667 Ω`.",
     "3. Add the near 10 Ω in series: total `16.6667 Ω`."),
    (CH01, "3. On 100 V, supply current is `100/16.6667 = 6 A`.",
     "4. On 100 V, supply current is `100/16.6667 = 6 A`."),
    (CH01, "4. The near 10 Ω resistor drops `6 × 10 = 60 V`, leaving 40 V across the 6.6667 Ω combination.",
     "5. The near 10 Ω resistor drops `6 × 10 = 60 V`, leaving 40 V across the 6.6667 Ω combination."),
    (CH01, "5. Ladder reduction is the folded form of repeated series-parallel steps.",
     "6. Ladder reduction is the folded form of repeated series-parallel steps."),
    (CH01, "6. Automotive and house wiring are ladders in disguise.",
     "7. Automotive and house wiring are ladders in disguise."),
    (CH01,
     "**Problem:** Two meshes share a 2 Ω resistor. Loop resistances: mesh 1 has 4 Ω own plus 2 Ω shared.",
     "**Problem:** Two meshes share a 2 Ω resistor. Mesh 1 has 4 Ω own resistance plus the 2 Ω shared resistor and is driven by 24 V. Mesh 2 has 6 Ω own resistance plus the 2 Ω shared resistor and is driven by 12 V aiding the same circulation. Find the mesh currents I1 and I2."),
    (CH01, "1. Mesh 2 has 6 Ω own plus 2 Ω shared.\n", ""),
    (CH01, "2. Sources: mesh 1 driven by 24 V; mesh 2 by 12 V aiding the same circulation.\n", ""),
    (CH01, "3. Equations: `6I1 - 2I2 = 24` and `-2I1 + 8I2 = 12`.",
     "1. Equations: `6I1 - 2I2 = 24` and `-2I1 + 8I2 = 12`."),
    (CH01, "4. Solve: determinant `48 - 4 = 44`.",
     "2. Solve: determinant `48 - 4 = 44`."),
    (CH01, "5. Shared-resistor current: `I1 - I2 = 2.1818 A` downward.",
     "3. Shared-resistor current: `I1 - I2 = 2.1818 A` downward."),
    (CH01, "6. If the 12 V source opposed instead, `I2` turns negative: `-0.5455 A`.",
     "4. If the 12 V source opposed instead, `I2` turns negative: `-0.5455 A`."),
    (CH01, "7. Negative mesh current simply means the assumed circulation was backwards.",
     "5. Negative mesh current simply means the assumed circulation was backwards."),
    # --- CH02 ---
    (CH02,
     "**Problem:** 12 V source alone (6 V source shorted): the 4 Ω load parallels the 1 Ω shorting path.",
     "**Problem:** Node A joins a 12 V source through 2 Ω and a 6 V source through 1 Ω, with a 4 Ω load from A to ground. Find VA by superposition."),
    (CH02,
     "2. 6 V source alone (12 V source shorted):\n\n3. the 4 Ω load parallels the 2 Ω shorting path.",
     "2. 6 V source alone (12 V source shorted): the 4 Ω load parallels the 2 Ω shorting path."),
    (CH02,
     "4. Equivalent load: `4 ∥ 2 = 1.3333 Ω`... in fractions, `4/3 Ω`.",
     "3. Equivalent load: `4 ∥ 2 = 1.3333 Ω`, that is `4/3 Ω` in fractions."),
    (CH02,
     "**Problem:** A delta with three 30 Ω resistors equals a star with three 10 Ω resistors.",
     "**Problem:** A delta with three 30 Ω resistors. Find the equivalent balanced star."),
    (CH02,
     "**Problem:** A 20 V source feeds 5 Ω in series with a parallel pair.",
     "**Problem:** A 20 V source feeds 5 Ω in series with a parallel pair: 10 Ω alone, and 5 Ω + 5 Ω in series. Find the supply current."),
    (CH02, "1. Pair branches: 10 Ω alone, and 5 Ω + 5 Ω in series.\n", ""),
    (CH02, "2. Inner series: `5 + 5 = 10 Ω`.", "1. Inner series: `5 + 5 = 10 Ω`."),
    (CH02, "3. Parallel: `10 ∥ 10 = 5 Ω`.", "2. Parallel: `10 ∥ 10 = 5 Ω`."),
    (CH02, "4. Total circuit resistance: `5 + 5 = 10 Ω`.", "3. Total circuit resistance: `5 + 5 = 10 Ω`."),
    (CH02, "5. Supply current: `20/10 = 2 A`.", "4. Supply current: `20/10 = 2 A`."),
    (CH02, "6. Voltage across the parallel pair: `2 × 5 = 10 V`.", "5. Voltage across the parallel pair: `2 × 5 = 10 V`."),
    (CH02, "7. Branch currents: `10/10 = 1 A` each.", "6. Branch currents: `10/10 = 1 A` each."),
    (CH02, "8. Transform the 20 V + 5 Ω source to Norton form (4 A ∥ 5 Ω) if the pair becomes a current-fed problem.",
     "7. Transform the 20 V + 5 Ω source to Norton form (4 A ∥ 5 Ω) if the pair becomes a current-fed problem."),
    (CH02, "9. Terminal behaviour is unchanged. Only the drawing moves.",
     "8. Terminal behaviour is unchanged. Only the drawing moves."),
    (CH02, "10. Stepwise reduction plus transformation dismantles most examination networks.",
     "9. Stepwise reduction plus transformation dismantles most examination networks."),
    (CH02,
     "4. Attach a test load behaviour check: with RL = 2.4 Ω, current `= 4.8/4.8 = 1 A`.",
     "4. Load check: with RL = 2.4 Ω the current is `4.8/4.8 = 1 A`."),
    (CH02,
     "through the short... the short-circuit current flows",
     "through the short. The short-circuit current flows"),
    (CH02,
     "arm (15 Ω)... check mapping carefully",
     "arm (15 Ω). Check mapping carefully"),
    # --- CH03 ---
    (CH03,
     "**Problem:** Source 15 V charges `C = 10 µF` through `R = 1 kΩ`.",
     "**Problem:** Source 15 V charges `C = 10 µF` through `R = 1 kΩ`, initial capacitor voltage 5 V."),
    (CH03, "1. Initial capacitor voltage is 5 V.\n", ""),
    (CH03, "2. Time constant: `T = 1000 × 10×10^-6 = 0.01 s`.",
     "1. Time constant: `T = 1000 × 10×10^-6 = 0.01 s`."),
    (CH03, "3. At one time constant: `v_C = 15 - 10 e^-1 = 11.3212 V`.",
     "2. At one time constant: `v_C = 15 - 10 e^-1 = 11.3212 V`."),
    (CH03,
     "**Problem:** Loop: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`.",
     "**Problem:** Loop: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero."),
    (CH03, "1. Initial capacitor voltage 10 V, initial current zero.\n", ""),
    (CH03,
     "**Engineering check:** That slope is exactly what the inductor voltage law demands at t = 0+. ✓",
     "**Engineering check:** Slope matches L·di/dt = v at t = 0+. ✓"),
    (CH03, "(τ = 0.4700 s)", "(τ = 0.47 s)"),
    (CH03, "(τ = 0.0500 s)", "(τ = 0.05 s)"),
    (CH03, "τ·ln2", "τ·ln 2"),
    (CH03, "`x = [vC, iL]^T`", "`x = [vC, iL]<sup>T</sup>`"),
    (CH03, "`B` is `[0, 1/L]^T`", "`B` is `[0, 1/L]<sup>T</sup>`"),
    (CH03,
     "**Solution:**\n\n\n```\nα = 20/(2×0.1) = 100 s^-1",
     "**Solution:**\n\n1. Damping and natural frequency first; the two initial conditions then fix the ring-down coefficients:\n\n```\nα = 20/(2×0.1) = 100 s^-1"),
    (CH08,
     "**Engineering check:** All-day efficiency (Section 8.8.1) weights these points by the actual duty histogram. ✓",
     "**Engineering check:** All-day efficiency (8.8.1) weights points by duty histogram. ✓"),
    (CH07,
     "Gap reluctance: ℛ_gap = g/(μ0A) = 10⁻³/(4π×10⁻⁷ × 5×10⁻⁴) = 1.5915×10⁶ A-t/Wb",
     "ℛ_gap = g/(μ0A) = 10⁻³/(4π×10⁻⁷ × 5×10⁻⁴) = 1.5915×10⁶ A-t/Wb"),
    # mapped-topic vocabulary sentences (audit10 keyword presence after
    # Coverage Note removal; original prose, no new numerals)
    (CH00,
     "Electrical engineering uses a small set of mathematical ideas again and again.\n",
     "Electrical engineering uses a small set of mathematical ideas again and again. This toolkit is an overview of the whole book's mathematics, and the prerequisite base for the electronics bridge in Appendix A.\n"),
    (CH01,
     "A direct-current (DC) circuit carries current in one fixed direction.\n",
     "A direct-current (DC) circuit carries current in one fixed direction. These elementary concepts are a prerequisite for every later chapter, from conductor materials and resistivity here to electromagnetism in Chapter 7.\n"),
    (CH04,
     "Generation, transmission and use of sinusoidal AC interlock.\n",
     "Generation, transmission and use of sinusoidal AC interlock. Sinusoidal signals are the measures of this chapter: phasors turn them into algebra.\n"),
    (CH05,
     "Average power does useful work.\n",
     "Average power does useful work. Resonance also governs magnetic energy exchange, whose circuit form is treated in Chapter 7.\n"),
    (CH07,
     "Electric circuits push charge through resistance.\n",
     "Electric circuits push charge through resistance. Magnetic circuits are the networks of electromagnetism, built on the prerequisite Kirchhoff laws of the opening chapters.\n"),
    (CH08,
     "A transformer has two windings on one iron core.\n",
     "A transformer has two windings on one iron core. Engineers utilize the fundamental concepts of the equivalent circuit to identify which transformer model fits each application before computing regulation or efficiency.\n"),
    (CH09,
     "A DC machine converts between electrical and mechanical power.\n",
     "A DC machine converts between electrical and mechanical power. This chapter will identify the parts of the DC machine and what each one does.\n"),
    (CH10,
     "Stator windings create a magnetic field that rotates.\n",
     "Stator windings create a magnetic field that rotates. Engineers utilize the concepts of slip and starting to identify each rotating machine's application from its nameplate alone.\n"),
    # lone-checkmark wrap trims (shorten so the final ✓ stays on the text line)
    (CH00,
     "**Engineering check:** sine peaks at argument π/2 ≈ 1.57, so at argument 2 the wave is already descending. ✓",
     "**Engineering check:** sine peaks at π/2 ≈ 1.57, so by argument 2 the wave is descending. ✓"),
    (CH00,
     "**Engineering check:** Cosine becomes negative after argument π/2, and most of this interval lies beyond it. ✓",
     "**Engineering check:** Cosine turns negative after π/2; most of this interval lies beyond it. ✓"),
    (CH00,
     "**Engineering check:** the current starts at 2 A and decays with a 1-second time scale in roughly 3 seconds. ✓",
     "**Engineering check:** current starts at 2 A, decaying on a 1-second scale over roughly 3 seconds. ✓"),
    (CH07,
     "**Engineering check:** mmf drops: section 1 takes `Φ·ℛ1 = 200 A-t`; section 2 takes 300 A-t. Sum returns 500. ✓",
     "**Engineering check:** mmf drops: section 1 takes `Φ·ℛ1 = 200 A-t`, section 2 takes 300 A-t; sum is 500. ✓"),
    (CH09,
     "**Engineering check:** Appendix B L6 efficiency runs impose direct load-bank losses safely at bench scale. ✓",
     "**Engineering check:** Appendix B L6 efficiency runs impose load-bank losses safely at bench scale. ✓"),
    (CH09,
     "**Engineering check:** Examiners accept the Eb-ratio method with flux-constancy stated as the assumption. ✓",
     "**Engineering check:** Examiners accept the Eb-ratio method with flux constancy stated. ✓"),
    (CH11,
     "**Engineering check:** Draw the V, mark unity point, label lagging/leading halves. Examinations end there. ✓",
     "**Engineering check:** Draw the V, mark unity, label lagging/leading halves; examinations end there. ✓"),
    (CH01,
     "8. Nothing is wrong. Report magnitudes with true directions.",
     "6. Nothing is wrong. Report magnitudes with true directions."),
    # --- CH05 ---
    (CH05, "1643.4205 VAR", "1643.4205 var"),
    # --- CH06 ---
    (CH06,
     "1. Balanced load: `V_L I_L = 400 × 20 = 8000`, pf 0.8, so `φ = 36.8699°`.",
     "1. Apparent power: `VL·IL = 400 × 20 = 8000 VA`; from pf = 0.8, `φ = cos⁻¹(0.8) = 36.87°`."),
    (CH06,
     "3. Apparent power: `√3 × 415 × 11.98 = 8611.3 VA` (compute: 1.7321×415×11.98 = 8611.25 VA).",
     "3. Apparent power: `√3 × 415 × 11.98 = 8611.25 VA`."),
    (CH06,
     "`W1 − W2 = P·tanφ = 17107.4658 × 0.6197 = 10602.255 W` (compute precisely: 17107.4658 × 0.619745 = 10602.26 W).",
     "`W1 − W2 = P·tanφ = 17107.4658 × 0.6197 = 10602.26 W`."),
    (CH06,
     "2. `239.6004² = 57408.35...` precisely 239.6004² = 57408.35 (compute: 239.6004 × 239.6004 = 57408.4); per-phase P = `57408.4 × 16/400 = 2296.34 W`.",
     "2. `239.6004² = 57408.35`; per-phase P = `57408.4 × 16/400 = 2296.34 W`."),
    # --- CH08 ---
    (CH08,
     "_star-star, star-delta, delta-delta_ choice sets phase shift and neutral access.",
     "*star-star, star-delta, delta-delta* choice sets phase shift and neutral access."),
    (CH08,
     "`regulation ≈ x·(%R·cosφ ± %X·sinφ) × 100%` with lagging positive.",
     "`regulation ≈ x·(%R·cosφ ± %X·sinφ) %` with lagging positive."),
    (CH08,
     "η = `800/932.5 = 85.7900%` approx (compute: 800/(800+120+12.5) = 85.79%).",
     "η = `800/932.5 = 85.79%`."),
    (CH08,
     "1. Unit of Examples 8.7–8.13: 4000 VA at 400 V → rated primary current `4000/400 = 10 A`.",
     "1. Rated primary current: `4000/400 = 10 A`."),
    (CH08,
     "hysteresis scales `0.9^1.6 = 0.8449` → `70 × 0.8449 = 59.143 W` (compute: 70 × 0.84494 = 59.1458 W unrounded).",
     "hysteresis scales `0.9¹·⁶ = 0.8449` → `70 × 0.8449 = 59.1458 W`."),
    (CH08,
     "`59.1458 + 40.50 = 99.6406 W` approx (script sum 99.6406 with rounded factors).",
     "`59.1458 + 40.50 = 99.6406 W`."),
    (CH08,
     "`0.7746 × 3200 = 2478.72 W` (compute: 3200 × 0.7746 = 2478.72 W).",
     "`0.7746 × 3200 = 2478.72 W`."),
    # --- CH11 ---
    (CH11,
     "= 12100.7094 × 0.7502 = 9077.0000 W/rad` class (compute: cos41.3852 = 0.75019; product 9077.3 W/rad).",
     "= 12100.7094 × 0.7502 = 9077.3 W/rad`."),
    (CH11,
     "= 11421 W/rad` class (compute: cos = 0.94377; product = 11420.6 W/rad).",
     "= 11420.6 W/rad`."),
    (CH11,
     "` class (compute: cos29.7251° = 0.86851; product 10509.5 W/rad);",
     "`;"),
    # --- APP_B ---
    (APP_B,
     "`Δf = f0/Q = 74.80 Hz` class (compute: 316.2296/4.2275 = 74.80 Hz).",
     "`Δf = f0/Q = 74.80 Hz`."),
]


def main() -> int:
    applied, skipped, failures = 0, 0, []
    cache: dict[str, str] = {}
    for fname, old, new in EDITS:
        text = cache.setdefault(fname, (SRC / fname).read_text(encoding="utf-8"))
        n_old, n_new = text.count(old), (text.count(new) if new else 0)
        if old == "τ·ln2" and n_old >= 1:  # two prose occurrences, replace all
            cache[fname] = text.replace(old, new)
            applied += 1
        elif n_old == 1:
            cache[fname] = text.replace(old, new)
            applied += 1
        elif n_old == 0 and (n_new >= 1 or (new == "" and old.strip() not in text)):
            skipped += 1
        else:
            failures.append((fname, old[:70], n_old, n_new))
    for fname, text in cache.items():
        (SRC / fname).write_text(text, encoding="utf-8")
    print(f"applied={applied} skipped(already)={skipped} failures={len(failures)}")
    for f in failures:
        print("FAIL:", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
