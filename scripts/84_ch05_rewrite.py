#!/usr/bin/env python3
"""84: CH05 master-rewrite edits (anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Q0 energy derivation in 5.3.2 + notation fixes -------------------------
ENERGY = """**Derivation of `Q0` from energy (why the formula is what it is).** `Q0` is defined physically as

```
Q0 = 2π × (peak energy stored in L and C at ω0) / (energy dissipated in R per cycle at ω0)
```

At series resonance the current is `i(t) = I_m·cos(ω0·t)` (peak `I_m`). The inductor's stored energy `½·L·i²` peaks at `½·L·I_m²` — and at that instant the capacitor energy is zero, having just handed all its energy to the inductor; half a cycle later the roles swap, the *total* stored energy `½·L·I_m²` remaining constant (ideal tank: energy just sloshes L ↔ C). Energy dissipated in `R` per cycle is average power times period: `(½·I_m²·R)·(2π/ω0)`. Therefore

```
Q0 = 2π · (½·L·I_m²) / (½·I_m²·R·2π/ω0) = ω0·L/R = 1/(ω0·C·R) = (1/R)·√(L/C)
```

The dual parallel-tank proof is identical with voltage peak `V_m`: peak stored `½·C·V_m²`, dissipated per cycle `(½·V_m²/Rp)·(2π/ω0)`, giving `Q_p = Rp·ω0·C = Rp/(ω0·L) = Rp/√(L/C)`. One energy ratio explains all three faces of high `Q0`: sharp frequency peaks (little energy lost per cycle, so the response builds narrowly), huge voltage/current magnification (the same sloshing energy appears as `Q0`× terminal quantities), and long ring-down (stored energy leaks away slowly when only `1/Q0` of it dies per cycle — the transient twin of the sharp peak).

"""
rep("Derivation: half power means", ENERGY + "Derivation: half power means")
rep("Quality factor `Q` (dimensionless, not reactive power) measures selectivity:",
    "Quality factor `Q0` (dimensionless, not reactive power `Q`) measures selectivity:")
rep("7. That is `Q × 10 V = 50 V`, five times supply.",
    "7. That is `Q0 × 10 V = 50 V`, five times supply.")
rep("- **Resonance voltage blindness.** Coil/capacitor voltages can reach `Q` times supply.",
    "- **Resonance voltage blindness.** Coil/capacitor voltages can reach `Q0` times supply.")
rep("Series resonance magnifies component voltages Q-fold.",
    "Series resonance magnifies component voltages Q0-fold.")
rep("Parallel resonance magnifies circulating currents Q-fold.",
    "Parallel resonance magnifies circulating currents Q0-fold.")

# --- 2. Promote practical tank into Section 5.4 with three-frequency table -----
s = t.index("### 5.6.12 Parallel Resonance Quantified")
e = t.index("### 5.6.14 Resonance hazards and ratings")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
TABLE = """A *practical* tank puts the coil loss `R` in series with `L`, in parallel with `C`. Three frequencies must then be kept apart — confusing them is the classic parallel-resonance error:

| Frequency | Definition | Meaning |
|---|---|---|
| `f0 = 1/(2π√(LC))` | lossless tank resonance | L and C reactances equal; reference only |
| `fp = (1/2π)·√(1/(LC) − (R/L)²)` | exact unity power factor | susceptance vanishes; `Z(jωp) = Rd = L/(RC)` exactly, purely resistive |
| `fm` | maximum `|Z|` (minimum line current) | sits between `fp` and `f0` |

For `Q0 ≥ 10` all three practically merge (separations are of order `1/(2Q0²)`). Below `Q0 ≈ 10` they separate measurably and the distinctions matter — protection and tuning that assume \"resonance = minimum current = unity pf\" all at one frequency go wrong.

"""
block = block.replace("### 5.6.12 Parallel Resonance Quantified\n\n", "")
block = TABLE + block
rep("**Engineering check:** Circulating current is roughly ten times the supply current at resonance. ✓",
    "**Engineering check:** Circulating current is roughly ten times the supply current at resonance. ✓\n\n" + block)

# --- 3. Rebuild Section 5.5 as the Bode section; delete old 5.6.3 drivel ----------
NBODE = """## 5.5 Frequency response and Bode plots `[Advanced Extension]`

A transfer function compresses a whole frequency sweep into one ratio of phasors: `H(jω) = Vout(jω)/Vin(jω)`. Its magnitude in decibels is `20·log10|H(jω)|` (20 because phasor ratios are voltage-like; power ratios use 10·log₁₀, and 200·log₁₀|Z|/|Zref| etc. follow the same rule), and its phase is `∠H(jω)`. A Bode plot draws both against log frequency. Asymptotic (straight-line) Bode plotting is a 60-second hand skill once the slope rules are memorised as physics, not ritual: *each real pole adds −20 dB/decade above its corner, each real zero adds +20 dB/decade; phase bends by 45° per decade near the corner, reaching ∓45° exactly at the corner for a single pole/zero.*

**First-order RC sections.** Low-pass `H(jω) = 1/(1 + jω/ωc)`: flat 0 dB below `ωc`, −3.01 dB exactly at `ωc`, falling at −20 dB/decade (−6.02 dB/octave) above; phase 0° → −45° at `ωc` → −90°, approximated as a straight −45°/decade run from `0.1ωc` to `10ωc`. High-pass `H(jω) = (jω/ωc)/(1 + jω/ωc)`: mirror image — rising +20 dB/decade below `ωc`, 0 dB above, phase +90° → +45° at `ωc` → 0°. The corners meet their asymptotes at the **−3.01 dB** points, never at 0 dB: the asymptote intersection always over-reads a single pole by 3.01 dB.

**Series RLC band-pass (output across R).** `H(jω) = (R/L)·jω / (ω0² − ω² + j(R/L)ω)` peaks at exactly 0 dB at `ω0`. Its low-frequency asymptote `|H| ≈ ω/(Q0·ω0)` rises at +20 dB/decade; the high-frequency asymptote `|H| ≈ ω0/(Q0·ω)` falls at −20 dB/decade. Setting them equal, the asymptotes intersect *at `ω0` itself*, at level `1/Q0`, i.e. **`−20·log10(Q0)` dB** — not at 0 dB. For `Q0 = 10` the asymptotes cross 20 dB below the true peak. That gap is the whole lesson: sharpness (`Q0`) is literally the distance between the lazy sketch and the truth.

**Series RLC low-pass (output across C).** With `ζ = 1/(2Q0) = α/ω0`:

```
H(jω) = 1 / [1 − (ω/ω0)² + j·2ζ·(ω/ω0)]
```

Roll-off is −40 dB/decade above `ω0` (two poles). Resonant peaking — `|H| > 1` somewhere — occurs **whenever `ζ < 1/√2 ≈ 0.707`, i.e. `Q0 > 0.707`**, with peak at `ω_peak = ω0·√(1 − 2ζ²)` and peak magnitude `1/(2ζ·√(1−ζ²))`. Even a modest `Q0 = 2` filter overshoots its passband; check peaking before blaming the source.

**Worked Example 5.15 — read a band-pass Bode plot before computing.** Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 10 µF` (the Section 5.3 values: `ω0 = 1000 rad/s`, `Q0 = 5`). Sketch the asymptotes and quote exact values at `ω = 100, 1000, 10000 rad/s`.

1. Asymptotes intersect at `ω0 = 1000` at `−20·log10(5) = −13.98 dB`, rising +20 dB/decade below, falling −20 dB/decade above.
2. At `ω = 100` (one decade below): asymptote reads `−13.98 − 20 = −33.98 dB`. Exact: `|H(j100)| = (200×100)/|10⁶ − 10⁴ + j2×10⁴| = 20000/990202 = 0.0202` → `−33.9 dB` ✓ (asymptote accurate far from corners).
3. At `ω0`: exact `|H| = 1` → `0 dB`, phase `0°` — the peak towers `13.98 dB` above the asymptote crossing. Corner region is where asymptotes lie; far away they are exact.

**Engineering check:** half-power frequencies `ω0 ± Δω/2` (`Δω = ω0/Q0 = 200`) sit where `|H| = −3.01 dB` — on the exact curve near the peak, never on the asymptote corner. ✓

### 5.5.1 Different frequencies never mix phasors

Phasors assume one frequency.
A distorted source needs one phasor solution per harmonic.
Add the time-domain results afterwards.
Power adds per harmonic: total `P` is the sum of harmonic powers.
Chapter 4 (Sections 4.8.12 and 4.8.5) treats that per-harmonic analysis and its meter consequences.

"""
s = t.index("## 5.5 Frequency response")
e = t.index("## 5.6 Deep dives")
t = t[:s] + NBODE + t[e:]
# delete superseded 5.6.3 block (its Q0 confusion is eliminated by the rebuild)
s = t.index("### 5.6.3 Reading Bode magnitudes")
e = t.index("### 5.6.4 Pioneer spotlight: Steinmetz system")
t = t[:s] + t[e:]

# --- 4. Problem cuts and Bode additions ------------------------------------------
lines = t.splitlines(keepends=True)
for pid in ("5.2", "5.9"):
    idx = [i for i, l in enumerate(lines) if l.startswith(f"- **P{pid}**")]
    assert len(idx) == 1, pid
    del lines[idx[0]]
t = "".join(lines)
NEWPROBS = """- **P5.22** Bode reading: an RC low-pass `H(jω) = 1/(1 + jω/ωc)` has `fc = 1 kHz`. Find the exact magnitude (dB) and phase at `f = 10 kHz`, and the asymptotic magnitude there. `[C]`
- **P5.23** RLC low-pass peaking: series loop `R = 6.32 Ω`, `L = 10 mH`, `C = 10 µF`, output across `C`. Find `ω0`, `ζ`, `Q0`; does the magnitude peak above 0 dB? If so give `ω_peak` and the peak magnitude in dB. `[C]`"""
rep("- **P5.21**", NEWPROBS.splitlines()[0] + "\n" + NEWPROBS.splitlines()[1] + "\n- **P5.21**")

P.write_text(t)
print("84 DONE")
