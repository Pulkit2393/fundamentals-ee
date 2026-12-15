#!/usr/bin/env python3
"""95: CH08 Pass-2 edits — saturation harmonics, inrush derivation, T vs cantilever check, vector groups."""
import pathlib, cmath, math

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- cantilever check numbers (running 5 kVA unit, HV-referred) -----------------------
Rc, Xm = 66125.0, 24531.7876
Req, Xeq = 25.392, 46.4075
R1 = X1 = 0.0
R1, X1 = Req/2, Xeq/2; R2p, X2p = Req/2, Xeq/2
ZL = 1058 * (0.8 + 0.6j)
V = 2300 + 0j
Zsh = 1/(1/Rc + 1/(1j*Xm))
Zseries = R2p + 1j*X2p + ZL
I_exact = V / (R1 + 1j*X1 + 1/(1/Zsh + 1/Zseries))
I_cant_shunt = V * (1/Rc + 1/(1j*Xm))
I_cant_series = V / (R1 + R2p + 1j*(X1+X2p) + ZL)
I_cant = I_cant_shunt + I_cant_series
diff = abs(I_cant - I_exact) / abs(I_exact) * 100
print(f"exact I={I_exact:.4f} |I|={abs(I_exact):.4f}; cantilever |I|={abs(I_cant):.4f}; diff={diff:.3f}%")
assert diff < 0.5

# --- 1. Saturation / third-harmonic magnetising current in 8.3 -------------------------
SAT = """

**Why the magnetising current is peaked (saturation harmonics).** The supply voltage fixes the flux: by Faraday's law (`v1 ≈ N1·dΦ/dt`, winding drop small at no load), sinusoidal voltage forces sinusoidal flux `Φ(t)`. But `i_m` is not proportional to `Φ` — it is read off the saturating `B-H` curve. Near the flux peaks the curve flattens, so a disproportionate current spike is needed to push `B` through the knee:

```
 Φ(t) sinusoidal          i_m(t) peaked (same fundamental, rich in 3rd harmonic)
    _-Φm-                 _          _
   /     \               / \        / \
  /       \             /   \      /   \
-+---------+--       --+     +----+     +--
  \       /             \   /      \   /
   ‾-Φm-                 ‾ ‾        ‾ ‾
```

The peaked wave contains odd harmonics, dominated by the 3rd. Two consequences: (1) the phasor-circuit branch `Xm` represents **only the fundamental component** of `i_m` — harmonic distortion is invisible to the linear model and appears only in measurements (sound, neutral currents in three-phase banks). (2) A delta winding traps the third-harmonic mmf in its mesh (Section 8.7), which is one reason delta connections keep flux (and voltage) clean. At rated flux the distortion is a few percent; push flux 10% over rating and `i_m` distortion explodes — the same knee the inrush derivation below slams into."""
rep("Core loss `Pc` is hysteresis plus eddy loss at rated flux.",
    "Core loss `Pc` is hysteresis plus eddy loss at rated flux." + SAT)

# --- 2. Flux-doubling inrush derivation (8.8.6) -----------------------------------------
INRUSH = """Energising a transformer can saturate the core transiently. Magnetising inrush peaks many times rated current for cycles. Protection must ride through inrush without tripping on genuine faults. Harmonic restraint in relays distinguishes the two. BEE scope needs awareness, not relay settings.

**Flux-doubling derivation (why inrush happens).** Switch the primary onto `v(t) = V_m·sin(ωt)` at `t = 0`. Faraday: `N1·dΦ/dt = V_m·sin(ωt)`. Integrate:

```
Φ(t) = Φ_rem + (V_m/(N1·ω))·(1 − cos ωt) = Φ_rem + Φ_m·(1 − cos ωt)
```

At `ωt = π` (half a cycle later): `Φ = Φ_rem + 2Φ_m` — up to **twice rated peak flux**, deep past the saturation knee. Inductance collapses there, so magnetising current spikes to **6–10× rated current**, decaying over cycles as losses damp the offset (`Φ_rem` is remanent flux left from previous energisation; worst case it aids the doubling). Contrast switching at voltage peak (`v = V_m·cos(ωt)`): `Φ(t) = Φ_rem + Φ_m·sin(ωt)` — peak flux `Φ_rem + Φ_m`, no doubling. **Common trap:** inrush is a flux-offset problem, not a load problem — it occurs at no load too, and its first peak arrives half a cycle after energisation, before any relay can mistake it for a fault discriminatorily without harmonic restraint."""
rep("Energising a transformer can saturate the core transiently. Magnetising inrush peaks many times rated current for cycles. Protection must ride through inrush without tripping on genuine faults. Harmonic restraint in relays distinguishes the two. BEE scope needs awareness, not relay settings.",
    INRUSH)

# --- 3. T-circuit ratio remark + cantilever check in 8.4 --------------------------------
NOTE = f"""

**Exact T vs cantilever approximation (checked on the 5 kVA running unit).** Moving the shunt branch (`Rc ∥ Xm`) to the supply terminals (cantilever model) drops the voltage drop across `R1 + jX1` acting on the magnetising current — a second-order error. On the Section 8.3/8.4 unit at full load, 0.8 pf lagging: exact T-circuit supply current `|I| = {abs(I_exact):.3f} A`; cantilever model gives `{abs(I_cant):.3f} A` — a difference of **{diff:.2f}%**, far below nameplate tolerance. Use the cantilever for hand work; use the exact T when magnetising current is a large fraction of load current (small units, overload). *Remark on ratios:* the T-equivalent derived from coupled coils uses the physical turns ratio `a = N1/N2`, which guarantees both leakage inductances positive. An arbitrary mathematical referral ratio (e.g. matching rated voltages of dissimilar units) can split total leakage so one side goes negative — algebraically equivalent at the terminals, non-physical inside. Negative leakage in a model is a referral choice, not a discovery."""
rep("## 8.5 Voltage regulation", NOTE + "\n\n## 8.5 Voltage regulation")

# --- 4. Vector groups explained (8.8.11) --------------------------------------------------
VG = """**Vector groups and the clock convention.** The group number is the clock-face position of the LV line-voltage phasor when the HV line-voltage phasor is drawn at 12 o'clock; each hour is 30°. `11` therefore means LV leads HV by `12 − 11 = 1 hour = +30°`; `1` means lag by 30°. Where does the 30° come from? Line voltage is a *difference* of phase voltages:

```
star HV:   V_RY = V_R − V_Y = √3·Vph∠+30° (Section 6.1: line leads phase by 30°)
delta LV:  LV line voltage = LV phase voltage directly (no √3∠30° rotation)
→ Δ–Y (Dyn) shifts line voltages by −30° class; Y–Δ (Yd) shifts by +30° class.
Yy0 / Yy12: both sides star — no line/phase conversion difference, 0° shift (Yy0).
```

`Dyn11` = HV delta, LV star WITH neutral brought out, LV leading HV by 30° (11 o'clock). `Yy0` = both star, neutral-to-neutral (0°). `Yd1` = HV star, LV delta, lagging 30° (1 o'clock). **Why groups must match in parallel:** connect two units whose LV phasors differ by 30° and the mismatch voltage is `2·V·sin(15°) ≈ 0.52·V` driving a circulating current through only leakage impedances (a few percent) — a dead short by transformer standards, tripping or burning the bank before any load flows. Identical group *number* (same displacement, including 0 vs 12) is mandatory."""
rep("BEE scope: read connection symbols (Dyn11, Yy0) and state why groups must match.\nFull vector-group theory belongs to power-systems courses.\nNameplate reading skill, however, is tested everywhere.",
    VG)

P.write_text(t)
print("95 DONE")
