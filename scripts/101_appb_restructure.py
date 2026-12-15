#!/usr/bin/env python3
"""101: AppB Pass-2 restructure — un-nest Extended-study blocks, B.18 error/propagation, B.19 viva, concrete steps, SPICE blocks."""
import pathlib, re

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md")
t = P.read_text()

# --- extract Extended study blocks ---------------------------------------------------
blocks = []          # (title, text)
pattern = re.compile(r"(?m)^### Extended study: (.+)$")
starts = [m.start() for m in pattern.finditer(t)]
viva_start = t.index("## B.18 Viva bank")
for i, s in enumerate(starts):
    e = starts[i + 1] if i + 1 < len(starts) else viva_start
    chunk = t[s:e].rstrip()
    title = t[s:e].splitlines()[0].replace("### Extended study: ", "").strip()
    blocks.append((title, chunk))
for title, chunk in blocks:
    assert t.count(chunk) >= 1
    t = t.replace(chunk, "", 1)
t = re.sub(r"\n{3,}", "\n\n", t)

L4SPEC = """| L4 prediction | L5/LICENSE""".split("|")[0]  # placeholder guard (unused)
LAB = {  # title fragments -> lab number to fold into
    "L4 predictions": "B.4", "L5 half-life": "B.5", "semilog slope": "B.5",
    "settling-time": "B.5", "bench predictions for L5": "B.5",
    "L7 resonance bench design": "B.7", "L7 half-power": "B.7",
    "L9 wattmeter prediction": "B.9", "L9 prediction table": "B.9",
    "L3 divider verification": "B.3", "divider current audit": "B.3",
    "meter loading demonstrated": "B.14", "machine experiments care": "B.10",
    "KCL residual": "B.2",
}
GENERAL, VIVAS = [], []
for title, chunk in blocks:
    lab = next((v for k, v in LAB.items() if k.lower() in title.lower()), None)
    if lab:
        anchor = f"## {lab} Experiment"
        i = t.index(anchor)
        j = t.index("\n## ", i + 1)
        t = t[:j] + "\n\n" + chunk.replace("### Extended study: ", "### Bench prediction — ", 1) + t[j:]
    elif "viva" in title.lower():
        VIVAS.append(chunk)
    else:
        GENERAL.append(chunk)
print("folded/general/viva:", len(blocks) - len(GENERAL) - len(VIVAS), len(GENERAL), len(VIVAS))

# --- B.18 error analysis section (general blocks + propagation) before Viva -----------
PROP = """
### Uncertainty propagation (root-sum-square)

When a result combines measured quantities, uncertainties combine too. For `y = f(x1, x2, ...)`, the standard (root-sum-square) propagation is

```
δy = √[ Σ (∂y/∂x_i · δx_i)² ]
```

Two fractional rules cover most bench formulae (independent errors):

- **Quotient/product** (`R = V/I`, `P = VI`): `(δy/y)² = (δx1/x1)² + (δx2/x2)²` — relative uncertainties add in quadrature.
- **Power** (`P = I²R`): the exponent multiplies the relative uncertainty: `δP/P = √[(2·δI/I)² + (δR/R)²]`.

**Worked bench example.** `V = 5.00 ± 0.05 V` (1.00%), `I = 0.100 ± 0.002 A` (2.00%). `R = V/I = 50.0 Ω`; `δR/R = √(1.00² + 2.00²)% = 2.24%`; `δR = 1.12 Ω`. Report `R = 50.0 ± 1.1 Ω` — and note the current meter, not the voltmeter, dominates the uncertainty budget. **Common trap:** adding uncertainties linearly (1% + 2% = 3%) overstates independent errors; and quoting `R = 50.0000 Ω` from 3-figure meters invents precision the bench never had.
"""
errsec = "## Error analysis, uncertainty propagation and graph discipline\n\n" + "\n\n".join(GENERAL) + "\n" + PROP + "\n"
t = t.replace("## B.18 Viva bank (rapid revision)", errsec + "\n## Viva bank (rapid revision)")
# append viva-strategy blocks into Viva section (before its end = EOF or next ##)
for chunk in VIVAS:
    t = t.rstrip() + "\n\n" + chunk.replace("### Extended study: ", "### Viva strategy — ", 1) + "\n"

# --- concrete observation steps ----------------------------------------------------------
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)
rep("**Observations.** Table: `S.No | V (V) | I (A) | R = V/I (ohm)`.",
    "**Observations.** Table: `V set (V) | I (A) | R = V/I (ohm)` (steps: 2, 4, 6, 8, 10).")
rep("**Observations.** Table: load R | measured I | predicted I from equivalent.",
    "**Observations.** Table: load R (ohm) | measured I (A) | predicted I from equivalent (A) (steps: 33, 67, 100, 220).")
rep("**Observations.** Table: `f | I | V_L | V_C`.",
    "**Observations.** Table: `f (Hz) | I (A) | V_L (V) | V_C (V)` (steps: 0.7f0, 0.85f0, 0.95f0, f0, 1.05f0, 1.15f0, 1.3f0).")

# --- SPICE/Python cross-check blocks ---------------------------------------------------------
SPICE = {
"B.4": "**Simulation & verification cross-check (SPICE / Python).** Thevenin: build the L4 network in ngspice (`V1 ...`, resistors), `.op` for `Vth`, and a `0.5·Vth` load point for the half-voltage `Rth` check; or SymPy: solve node voltages symbolically and read `Vth = Voc`, `Rth = Vth/Isc`. Bench, sim and Ch.2 theory must agree to meter class.",
"B.5": "**Simulation & verification cross-check (SPICE / Python).** RC transient: ngspice `.tran` with the L5 values, or Python overlay `vC = V(1 − e^(−t/τ))` on the DSO capture; semilog slope of `(V − vC)` must give `−1/τ`.",
"B.7": "**Simulation & verification cross-check (SPICE / Python).** Resonance: `.ac` sweep 50–200 Hz on the L7 series loop; peak current and `f0 = 1/(2π√(LC))`, half-power points at `f0/Q0` spacing must match the bench sweep table.",
"B.8": "**Simulation & verification cross-check (SPICE / Python).** Transformer OC/SC: ngspice coupled-inductor model (`K` coupling) or the Ch.8 T-equivalent in SymPy; `Rc`, `Xm` from OC and `Req`, `Xeq` from SC must reproduce both bench tests to a few percent.",
"B.11": "**Simulation & verification cross-check (SPICE / Python).** Slip: compute `s = (ns − nr)/ns` from the bench speeds and overlay `Pg` split `s : (1−s)` (Ch.10) on measured input power; torque `T = Pm/ωr` cross-checks the brake/torque reading if fitted.",
"B.13": "**Simulation & verification cross-check (SPICE / Python).** Rectifier/CE/op-amp: ngspice `.tran` (rectifier + filter ripple), `.op` + `.tf` (CE gain), and ideal-op-amp algebra (gain `−Rf/Rin`) three-way agreement before trusting any one of them; note where the 747-class saturation/waveform clipping actually appears.",
}
for lab, txt in SPICE.items():
    i = t.index(f"## {lab} Experiment")
    j = t.index("\n## ", i + 1)
    t = t[:j] + "\n\n" + txt + t[j:]

P.write_text(t)
print("101 DONE")
