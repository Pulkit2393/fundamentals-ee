#!/usr/bin/env python3
"""107: Pass-3 Phase-A source fixes — table pipe, doubled-word rewords, code-width wraps (manual art lines + auto-wrap)."""
import pathlib, re, textwrap

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")

def load(name):
    p = D / name; return p, p.read_text()
def save(p, t):
    p.write_text(t)

# --- CH05 table cell pipe in |Z| -------------------------------------------------------------
p, t = load("CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md")
old = "| `fm` | maximum `|Z|` (minimum line current) | sits between `fp` and `f0` |"
new = "| `fm` | maximum impedance magnitude (minimum line current) | sits between `fp` and `f0` |"
if t.count(old) == 0: assert t.count(new) == 1
else: t = t.replace(old, new)
save(p, t)

# --- doubled-word rewords ---------------------------------------------------------------------
p, t = load("CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md")
old = "one current source IN in parallel with one resistance RN"
new = "one current source IN, in parallel with one resistance RN"
if t.count(old) == 0: assert t.count(new) == 1
else: save(p, t.replace(old, new))
p, t = load("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md")
old = "Appendix B B.0 safety rules"
new = "Appendix B §B.0 safety rules"
if t.count(old) == 0: assert t.count(new) == 1
else: save(p, t.replace(old, new))

# --- manual art-line rewrites -------------------------------------------------------------------
MANUAL = [
 ("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
  "v ^      /  slope = R   v ^   |  v = Vs at any i    v ^ ───────  i = Is at any v",
  "v ^     / slope=R    v ^  | v=Vs (any i)"),
 ("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
  "  +---------> i             |  (vertical line)       |      (horizontal line)",
  "  +-------> i             i = Is (any v): horizontal line"),
 ("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
  " Φ(t) sinusoidal          i_m(t) peaked (same fundamental, rich in 3rd harmonic)",
  " Φ(t) sinusoidal            i_m(t) peaked (3rd-harmonic rich)"),
 ("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
  "   /     \\               / \\        /   /       \\             /   \\      /   -+---------+--       --+     +----+     +--",
  "   /     \\                 _            _\n  /       \\               / \\        /   \\"),

 ("CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",
  "Q = V_rms I_rms sin φ        reactive power, var (positive inductive; not quality factor — the dimensionless quality factor is written Q0 from Section 5.3 onward)",
  "Q = V_rms I_rms sin φ        reactive power, var (positive inductive)\n                               (quality factor is Q0 from Section 5.3 onward)"),
 ("CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",
  "V_rms² = (1/2π)·∫₀^{2π} V_m²·cos²θ dθ = (V_m²/2π)·∫₀^{2π} (1 + cos2θ)/2 dθ   (cos²θ = (1+cos2θ)/2)",
  "V_rms² = (1/2π)·∫₀^{2π} V_m²·cos²θ dθ\n       = (V_m²/2π)·∫₀^{2π} (1 + cos2θ)/2 dθ   (cos²θ = (1+cos2θ)/2)"),
 ("CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
  "F = ∂W'm/∂g |_i  (sign: force toward larger L, i.e. closing gap)  →  |F| = ½·i²N²μ0A/g² = B²A/(2μ0),  B = μ0·N·i/g",
  "F = ∂W'm/∂g |_i  (toward larger L, closing gap)\n  →  |F| = ½·i²N²μ0A/g² = B²A/(2μ0),  B = μ0·N·i/g"),
 ("CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
  "dM/dθ:   −2M0/π  |     −2M0/π  |    +2M0/π  |    +2M0/π   square wave, flips at EXTREMA of M",
  "dM/dθ:   −2M0/π  |     −2M0/π  |    +2M0/π  |    +2M0/π\n         square wave, flips at EXTREMA of M"),
 ("CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
  "i_a(θ):    +Ia  |        +Ia        |     −Ia        |    −Ia  commutated at θ = 0, π, 2π",
  "i_a(θ):    +Ia  |        +Ia        |     −Ia        |    −Ia\n         commutated at θ = 0, π, 2π"),
 ("CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",
  "        R1 + jX1          Zf (forward, slip s)        Zb (backward, slip 2-s)",
  "        R1 + jX1          Zf (forward, slip s)   Zb (slip 2-s)"),
 ("CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
  "J_e·(d²δ/dt²) + D·(dδ/dt) = T_m − T_e(δ)        (J_e = J_m·(P/2)² referred inertia; D = damping)",
  "J_e·(d²δ/dt²) + D·(dδ/dt) = T_m − T_e(δ)\n        (J_e = J_m·(P/2)² referred inertia; D = damping)"),
 ("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
  "           Ifault = Vph/(Rsource + Rline + RPE)   (neutral-earthing resistance included in Rsource)",
  "           Ifault = Vph/(Rsource + Rline + RPE)\n           (neutral-earthing resistance included in Rsource)"),
 ("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
  "  signal            signal at scope = Vsig · R2/(R1+R2) at DC (resistive divider, ×1/10)",
  "  signal            at scope: Vsig · R2/(R1+R2) at DC (÷10)"),
 ("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
  " sense+ o----------------+                      +----------------o sense-",
  " sense+ o----------------+                    +--------------o sense-"),
 ("APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md",
  "        r_pi = beta/gm                        alpha*ie dependent source C->E",
  "        r_pi = beta/gm                       alpha*ie source C->E"),
]
for fname, old, new in MANUAL:
    p, t = load(fname)
    if t.count(old) == 0:
        assert t.count(new) >= 1, (fname, old[:60]); continue
    assert t.count(old) == 1, (fname, old[:60])
    save(p, t.replace(old, new))
print("manual fixes done")

# --- auto-wrap remaining wide fence lines -------------------------------------------------------
def wrap_line(l, width=72):
    if len(l) <= width:
        return [l]
    indent = l[:len(l) - len(l.lstrip())]
    body = l.strip()
    wrapped = textwrap.wrap(body, width=width - len(indent), break_long_words=False, break_on_hyphens=False)
    if not wrapped:
        return [l]
    return [indent + w for w in wrapped]

for f in sorted(D.glob("*.md")):
    lines = f.read_text().splitlines(); out = []; inc = False; changed = False
    for l in lines:
        if l.startswith("```"):
            inc = not inc; out.append(l); continue
        if inc and len(l) > 72:
            out.extend(wrap_line(l)); changed = True
        else:
            out.append(l)
    if changed:
        f.write_text("\n".join(out) + "\n")
        print("wrapped", f.name)
print("107 DONE")
