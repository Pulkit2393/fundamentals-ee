#!/usr/bin/env python3
"""87: swap CH06 per-unit/Fortescue order; AppC C.1 validity tags, index, typo fix."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")

# --- CH06 order: Per-unit (6.7) before Fortescue (6.8) ---------------------------
P6 = D / "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
lines = P6.read_text().splitlines()
s1 = next(i for i, l in enumerate(lines) if l.startswith("## 6.7 Sequence components"))
s2 = next(i for i, l in enumerate(lines) if l.startswith("## 6.8 Per-unit"))
e2 = next(i for i, l in enumerate(lines) if l.startswith("## 6.9 Common errors clinic"))
fort, peru = lines[s1:s2], lines[s2:e2]
lines[s1:e2] = peru + fort
lines = [l.replace("## 6.8 Per-unit quantities", "## 6.7 Per-unit quantities")
         .replace("## 6.7 Sequence components (Fortescue)", "## 6.8 Sequence components (Fortescue)")
         for l in lines]
P6.write_text("\n".join(lines) + "\n")
print("CH06 swapped")

# --- AppC edits ---------------------------------------------------------------------
P = D / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

rep("`6 poles` is an error, full stop",
    "quoting that integer as a float (`6.0000 poles`) is an error")

TAGS = [
 ("- `v=iR`, `G=1/R`, `R=ρl/A`, `R2=R1[1+α(T2-T1)]`.",
  "- `v=iR`, `G=1/R`, `R=ρl/A`, `R2=R1[1+α(T2-T1)]`. (linear resistor, fixed temperature for `v=iR` and `G=1/R`; `α` form valid near the reference temperature)"),
 ("- Series `R_eq=ΣR`. Parallel `G_eq=ΣG`, two-branch `R1 R2/(R1+R2)`.",
  "- Series `R_eq=ΣR`. Parallel `G_eq=ΣG`, two-branch `R1 R2/(R1+R2)`. (linear resistors, DC or resistive AC magnitudes)"),
 ("- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`.",
  "- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`. (unloaded divider — no load current drawn from the tap; two linear branches)"),
 ("- Power forms `P=VI=I^2 R=V^2/R`. Energy `w=Pt` (steady DC).",
  "- Power forms `P=VI=I^2 R=V^2/R`. Energy `w=Pt` (steady DC, or cycle-averaged AC with rms values)."),
 ("- Superposition: independent sources one at a time; powers never superpose.",
  "- Superposition: independent sources one at a time; powers never superpose. (linear networks only; dependent sources stay in every sub-circuit)"),
 ("- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`.",
  "- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`. (linear one-port; `Rth` by test source when dependent sources make `Voc/Isc` indeterminate)"),
 ("- Max power: `RL=Rth`, `P_max=Vth^2/(4 Rth)`.",
  "- Max power: `RL=Rth`, `P_max=Vth^2/(4 Rth)`. (resistive DC Thevenin source; conjugate match `ZL=Zth*` for AC)"),
 ("- Source transform: `V` series `R` equals `V/R` parallel `R`.",
  "- Source transform: `V` series `R` equals `V/R` parallel `R`. (terminal equivalence only — internal power and efficiency change)"),
 ("- Delta to star divide by 3 (balanced). Star to delta multiply by 3.",
  "- Delta to star divide by 3 (balanced). Star to delta multiply by 3. (balanced groups only; unbalanced uses the corner-product form)"),
 ("- Continuity: `v_C` and `i_L` cannot jump.",
  "- Continuity: `v_C` and `i_L` cannot jump. (non-degenerate circuits with finite power; degenerate capacitor/inductor loops obey `q`/`λ` conservation instead)"),
 ("- RC: `τ=RC`. RL: `τ=L/R` (R = Thevenin resistance at the element).",
  "- RC: `τ=RC`. RL: `τ=L/R` (R = Thevenin resistance at the element, independent sources killed, dependent sources alive)."),
 ("- Series RLC: `α=R/(2L)`, `ω0=1/√(LC)`. Parallel RLC: `α=1/(2RC)`.",
  "- Series RLC: `α=R/(2L)`, `ω0=1/√(LC)`. Parallel RLC: `α=1/(2RC)`, `ω0=1/√(LC)`. (source-free natural response)"),
 ("- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`.",
  "- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`. (boundary `α=ω0` between ringing and creeping)"),
 ("- `Z_R=R`, `Z_L=j ω L`, `Z_C=-j/(ω C)`, `X_L=2 π f L`, `X_C=1/(2 π f C)`.",
  "- `Z_R=R`, `Z_L=j ω L`, `Z_C=-j/(ω C)`, `X_L=2 π f L`, `X_C=1/(2 π f C)`. (single-frequency sinusoidal steady state, cosine-reference RMS phasors)"),
 ("- Series `Z=R+j(X_L-X_C)`. Parallel: add admittances `Y=1/Z`.",
  "- Series `Z=R+j(X_L-X_C)`. Parallel: add admittances `Y=1/Z` with signed susceptance `Y=G+jB`, `B_C=+ωC`, `B_L=−1/(ωL)`. (one frequency at a time; never mix phasors across frequencies)"),
 ("- `pf=cos(φ)`, lagging inductive, leading capacitive.",
  "- `pf=cos(φ)`, lagging inductive, leading capacitive. (sinusoidal single-frequency; `φ` = voltage angle minus current angle)"),
 ("- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`.",
  "- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`. (sinusoidal steady state, passive sign convention; `Q` positive inductive)"),
 ("- Complex power `S=V I* = P+jQ`.",
  "- Complex power `S=V I* = P+jQ`. (RMS phasors, passive sign convention)"),
 ("- Correction: `Q_C=P(tan(φ1)-tan(φ2))`, `C=Q_C/(ω V^2)`.",
  "- Correction: `Q_C=P(tan(φ1)-tan(φ2))`, `C=Q_C/(ω V^2)`. (parallel capacitor at fixed load voltage and frequency; linear load)"),
 ("- Resonance `f0=1/(2 π √(LC))`. Series `Q0=(1/R) √(L/C)`, `BW=f0/Q0`.",
  "- Resonance `f0=1/(2 π √(LC))`. Series `Q0=(1/R) √(L/C)`, `BW=f0/Q0`. (series RLC; practical parallel tank anti-resonates exactly at `fp` with `Z=L/(RC)`)"),
 ("- Parallel `Q_p=R_p/√(L/C)`.",
  "- Parallel `Q_p=R_p/√(L/C)`. (`R_p` = equivalent parallel loss resistance across the tank)"),
 ("- Star: `V_L=√(3) V_ph`, `I_L=I_ph`. Delta: `V_L=V_ph`, `I_L=√(3) I_ph`.",
  "- Star: `V_L=√(3) V_ph`, `I_L=I_ph`. Delta: `V_L=V_ph`, `I_L=√(3) I_ph`. (balanced sinusoidal three-phase only)"),
 ("- Balanced `P=√(3) V_L I_L cos(φ)=3 V_ph I_ph cos(φ)`.",
  "- Balanced `P=√(3) V_L I_L cos(φ)=3 V_ph I_ph cos(φ)`. (balanced sinusoidal load; instantaneous total power is constant)"),
 ("- Two wattmeters: `W1+W2=P`, `tan(φ)=√(3)(W2-W1)/(W1+W2)`.",
  "- Two wattmeters: `W1+W2=P` (any 3-wire load, Blondel); `tan(φ)=√(3)(W2-W1)/(W1+W2)` (balanced sinusoidal only)."),
]
for old, new in TAGS:
    rep(old, new)

# --- Index: regenerate CH01-CH06 segments --------------------------------------------
def chap_index(fname, chap):
    nums = sorted({int(m.group(2)) for m in re.finditer(r"Worked Example (\d+)\.(\d+)", (D / fname).read_text()) if int(m.group(1)) == chap})
    assert nums == list(range(1, max(nums) + 1)), (chap, nums)
    runs = []
    a = b = nums[0]
    for n in nums[1:]:
        if n == b + 1: b = n
        else: runs.append((a, b)); a = b = n
    runs.append((a, b))
    parts = [f"{chap}.{a}–{chap}.{b}" if a != b else f"{chap}.{a}" for a, b in runs]
    return f"CH0{chap}: Worked Examples {', '.join(parts)} ({len(nums)})."

FILES = {1: "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", 2: "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
         3: "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", 4: "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
         5: "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", 6: "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"}
idx_line = next(l for l in t.splitlines() if l.startswith("CH00: Worked Examples"))
for chap in range(1, 7):
    old_seg = re.search(rf"CH0{chap}: Worked Examples [^.]+\.", idx_line).group(0)
    rep(old_seg, chap_index(FILES[chap], chap))
rep("Labels are stable within each file; numbers retired with cut duplicate drills are simply absent.",
    "Chapters 1–6 are numbered strictly sequentially in this edition; later chapters keep stable draft labels with gaps where drills were cut.")

P.write_text(t)
print("87 DONE")
