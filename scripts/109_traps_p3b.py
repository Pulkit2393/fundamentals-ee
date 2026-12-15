#!/usr/bin/env python3
"""109: Common Trap lines for CH04-CH06 examples."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TRAPS = {
"4.1": "mixing peak, average and rms factors for different wave shapes.",
"4.2": "dividing peak volts by R and calling the result rms current (√2 missing).",
"4.3": "sign of Q: inductive absorption is positive var; delivered var is negative absorbed.",
"4.4": "capacitor current leads voltage — a −90° current phasor here is the error to catch.",
"4.5": "adding element voltage magnitudes (138 + 184) instead of phasor magnitudes (230).",
"4.6": "reactance subtraction sign: XL − XC with signs kept, never |XL| + |XC|.",
"4.7": "adding branch current magnitudes (5 + 10) instead of phasors (11.2 total).",
"4.8": "susceptance sign in Y: inductive branch contributes −jB with signed B.",
"4.9": "using Voc measured with the dependent source killed — it stays alive (none here, but habit matters).",
"4.10": "applying sine form/peak factors to square/triangle waves.",
"4.11": "adding polar magnitudes and angles directly (8.66 + j5.00 components must add).",
"4.12": "sign of capacitor Q (negative absorbed) and peak-vs-rms current.",
"5.1": "conjugate forgotten: S = V·I* not V·I (sign of Q flips).",
"5.2": "pf angle beyond 90° handling — cosφ = P/|S| with φ from the triangle, not arcsin alone.",
"5.3": "sizing C from Qc = ωCV² with V the load voltage (parallel), not the source short-circuit value.",
"5.4": "voltage magnification is Q0× source voltage only at resonance, only across L or C alone.",
"5.5": "Rd is the parallel-equivalent loss resistance, not the series coil R (orders apart).",
"5.6": "evaluating the practical tank at f0 instead of fp and apologising for the mismatch.",
"5.7": "asymptotes meeting at 0 dB instead of −20log₁₀(Q0) dB.",
"5.9": "resonance current is V/R only at exact resonance (reactances cancel).",
"5.10": "arithmetic-mean half-power frequencies instead of exact roots ∓α + √(α²+ω0²).",
"5.11": "calling unity-pf current minimum — min-current frequency fm sits between fp and f0.",
"5.12": "branch currents evaluated at 100 Hz numbers while quoting the fp ratio.",
"5.13": "solving for R from the 130 Hz condition, not from resonance at 100 Hz.",
"6.1": "VRY magnitude √3·Vph with +30° shift — forgetting the angle loses the next chapter.",
"6.2": "delta line current = √3 × branch current (balanced only).",
"6.3": "mixing VL with Iph in √3·VL·IL — pairs must match (line-line or phase-phase).",
"6.4": "swapping W1/W2 roles flips the sign of tanφ.",
"6.5": "assuming VNn = 0 (solid neutral) for the floating-neutral load.",
"6.6": "solving one phase with VL instead of Vph = VL/√3.",
"6.7": "using tanφ formula on unbalanced readings (valid only balanced).",
"6.8": "open-delta unit loading at non-unity pf: cos(30° ± φ) per unit, not cos30° flat.",
"6.9": "after a delta branch opens, the common line current does not rise by √3 — it stays balanced-valued.",
"6.10": "sequence operator a vs a² swapped between V1 and V2 formulas.",
"4.13": "peak asymmetric current occurs before the steady-state crest (transient already decaying).",
"4.14": "adding phasors of different frequencies — solve per frequency, add waveforms.",
"4.15": "test-source numerator/denominator scaling (use 100 V test consistently) and dependent source alive.",
}

def clinic_of(fname):
    m = re.search(r"(?m)^## (\S+) Common errors clinic", (D / fname).read_text())
    return m.group(1) if m else "?"

def process(fname, keys):
    p = D / fname; lines = p.read_text().splitlines()
    clinic = clinic_of(fname)
    out = []; i = 0; done = []
    while i < len(lines):
        m = re.match(r"^\*\*Worked Example (\S+) —", lines[i])
        if m and m.group(1) in keys:
            exid = m.group(1)
            seg_end = i + 1
            while seg_end < len(lines) and not re.match(r"^\*\*Worked Example ", lines[seg_end]) and not lines[seg_end].startswith("## "):
                seg_end += 1
            seg = "\n".join(lines[i:seg_end])
            out.extend(lines[i:seg_end])
            if "trap" not in seg.lower() and "clinic" not in seg.lower():
                while out and out[-1].strip() == "":
                    out.pop()
                out += ["", f"**Common trap:** {TRAPS[exid]} (See also the Common Errors Clinic, Section {clinic}.)", ""]
                done.append(exid)
            i = seg_end
        else:
            out.append(lines[i]); i += 1
    p.write_text("\n".join(out) + "\n")
    return done

for fname, pref in [("CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md", "4."),
                    ("CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", "5."),
                    ("CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md", "6.")]:
    done = process(fname, [k for k in TRAPS if k.startswith(pref)])
    print(fname[:12], "traps added:", len(done))
print("109 DONE")
