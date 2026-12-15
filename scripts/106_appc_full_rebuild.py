#!/usr/bin/env python3
"""106: AppC full rebuild for Pass-2 chapters — renumbered C.2 (full multi-line entries),
C.1 validity tags, index regen, typo, special answers (P9.18/P10.21/PA.7/PA.19/PA.20), sig-fig sweeps."""
import pathlib, re, json, math, cmath
from decimal import Decimal

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
MAPS = json.load(open("/tmp/pass2_maps.json"))
SECM, EXM = MAPS["sec"], MAPS["ex"]
FILES = {"0": "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md", "7": "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
         "8": "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md", "9": "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
         "10": "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md", "11": "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
         "12": "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md", "A": "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"}

def remap_refs(text):
    def rs(m):
        f = m.group(1); return "Section " + SECM.get(f"{f.split('.')[0]}:{f}", f)
    def rex(m):
        f = m.group(1); return "Worked Example " + EXM.get(f"{f.split('.')[0]}:{f}", f)
    text = re.sub(r"Section ([0-9A-Z]+\.\d+(?:\.\d+)?)\b", rs, text)
    text = re.sub(r"Worked Example ([0-9A-Z]+\.\d+)\b", rex, text)
    return text

# --- special answers -----------------------------------------------------------------------------------
ws = 2 * math.pi * 25
Vph = 400 / math.sqrt(3); R1v, Xm, X1v = 0.4, 30.0, 0.9163
X2p = X1v; R2p = 0.4
Vth = Vph * (1j * Xm) / (R1v + 1j * (X1v + Xm))
Zth = 1j * Xm * (R1v + 1j * X1v) / (R1v + 1j * (X1v + Xm))
den = math.sqrt(Zth.real**2 + (Zth.imag + X2p)**2)
sm = R2p / den; Tmax = 3 * abs(Vth)**2 / (2 * ws * (Zth.real + den))
P1021 = (f"Req = 0.800 Ω, Xeq = 1.83 Ω; R2′ = 0.400 Ω, X1 = X2′ = 0.917 Ω; "
         f"Vth = {abs(Vth):.0f}∠{math.degrees(cmath.phase(Vth)):.1f}° V, Rth = {Zth.real:.3f} Ω, Xth = {Zth.imag:.3f} Ω; "
         f"sm = {sm:.3f}, Tmax = {Tmax:.0f} N·m")
SPECIAL = {
  ("9", "18"): "T = kΦ·Ia = 1.3369 × 40 = 53.5 N·m (constant-sign average: commutator reverses ia at dM/dθ sign changes, θ = 0, π)",
  ("10", "21"): P1021,
  ("A", "7"): "ideal −12.0 V; a non-rail-to-rail op-amp on ±12 V rails cannot deliver −12.0 V (needs 1–2 V headroom) — output saturates near −10.5 V",
  ("A", "19"): "ID = 3.13 mA, VDS = 2.63 V ≥ VGS−Vth = 2.50 V (saturation, barely); gm = 2.50 mS, Av = −7.50",
  ("A", "20"): "rd = VT/ID = 25 mV/2.00 mA = 12.5 Ω; vacross = 200 mV × 12.5/500 = 5.00 mV rms",
}

P = D / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
t = P.read_text()

def parse_block(chap, head):
    global t
    hs = t.index(head)
    e = t.index("\n### ", hs + 1) if "\n### " in t[hs + 1:] else len(t)
    block = t[hs:e]
    entries = {}
    parts = re.split(r"(?m)^(?=- \*\*P)", block)
    head_txt = parts[0]
    for part in parts[1:]:
        m = re.match(r"- \*\*P\w*\.(\d+)\*\*:? ?(.*)", part, re.S)
        if m:
            entries[m.group(1)] = m.group(2).strip()
    return hs, e, head_txt, entries

for chap, fname in FILES.items():
    lab = "PA" if chap == "A" else f"P{chap}"
    head = f"### Appendix A problems" if chap == "A" else f"### Chapter {chap} problems"
    if chap == "0":
        head = "### Chapter 0 problems"
    hs, e, head_txt, entries = parse_block(chap, head)
    order = MAPS["prob_order"][chap]
    new_lines = [head_txt.rstrip()]
    for rank, old in enumerate(order, 1):
        body = SPECIAL.get((chap, old)) or entries.get(old)
        assert body is not None, (chap, old)
        body = remap_refs(body)
        new_lines.append(f"- **{lab}.{rank}**: {body}")
    t = t[:hs] + "\n".join(new_lines) + "\n\n" + t[e:].lstrip("\n")
    print(chap, "rebuilt", len(order), "entries")

# --- C.1 validity tags -----------------------------------------------------------------------------------
TAGS = [
 ("- Complex: `M=√(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`.",
  "- Complex: `M=√(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`. (angle by the four-quadrant rule when `a<0`)"),
 ("- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`.",
  "- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`. (two unknowns only, `D≠0`; Gaussian elimination beyond 2×2)"),
 ("- First order: `x(t)=x_final+(x0-x_final) e^(-t/τ)`. Charge `q=∫ i dt`; energy `w=∫ p dt`.",
  "- First order: `x(t)=x_final+(x0-x_final) e^(-t/τ)`. Charge `q=∫ i dt`; energy `w=∫ p dt`. (linear constant-coefficient; τ derived in Ch.3, shape only here)"),
 ("- Second order: `α` vs `ω0`; `ωd=√(ω0^2-α^2)` when underdamped.",
  "- Second order: `α` vs `ω0`; `ωd=√(ω0^2-α^2)` when underdamped (`α<ω0`)."),
 ("- `B=μ H`, `μ=μ0μr`, `μ0=4π×10⁻⁷`.",
  "- `B=μ H`, `μ=μ0μr`, `μ0=4π×10⁻⁷`. (linear unsaturated material; `μr` constant)"),
 ("- `L=N^2 μ A/l`. Stored energy `(1/2) L i^2`.",
  "- `L=N^2 μ A/l`. Stored energy `(1/2) L i^2`. (closed uniform core, linear, no gap/fringing)"),
 ("- Coupling `M=k √(L1 L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.",
  "- Coupling `M=k √(L1 L2)`, `k≤1`. Aiding `L1+L2+2M`; opposing `L1+L2−2M`. (linear; signs by dot convention)"),
 ("- EMF `E=4.44 f Φ_m N`. Ratio `E1/E2=N1/N2=a`.",
  "- EMF `E=4.44 f Φ_m N`. Ratio `E1/E2=N1/N2=a`. (sinusoidal flux, same Φ in both windings)"),
 ("- OC test: `R_c=V^2/Pc`. SC test: `R_eq=Psc/Isc^2`, `Zeq=Vsc/Isc`.",
  "- OC test: `R_c=V^2/Pc`. SC test: `R_eq=Psc/Isc^2`, `Zeq=Vsc/Isc`. (OC at rated V/f; SC at rated current)"),
 ("- Regulation approx `R% cos(φ) ± X% sin(φ)`.",
  "- Regulation approx `R% cos(φ) ± X% sin(φ)`. (linearised; exact phasor check at high %Z)"),
 ("- Efficiency `η=Pout/(Pout+Pcore+x^2 Pcu_FL)`. Max at `x^2 Pcu_FL=Pcore`.",
  "- Efficiency `η=Pout/(Pout+Pcore+x^2 Pcu_FL)`. Max at `x^2 Pcu_FL=Pcore`. (`x` = load fraction; core loss constant at rated V)"),
 ("- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`.",
  "- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`. (mutually perpendicular `B`, `i`, `v`)"),
 ("- Generator `Eg=(P/A) Φ Z N/60`.",
  "- Generator `Eg=(P/A) Φ Z N/60`. (`Φ` per pole; `A` parallel paths as wound)"),
 ("- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`.",
  "- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`. (`Eb=kΦω` at constant flux)"),
 ("- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`.",
  "- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`. (running slip definition)"),
 ("- `Pcu_r=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω_s`.",
  "- `Pcu_r=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω_s`. (exact split; torque divides by synchronous speed)"),
 ("- Star start: line current and torque each 1/3 of DOL values.",
  "- Star start: line current and torque each 1/3 of DOL values. (delta-run motor)"),
 ("- `f=PN/120`, `N=120f/P`.",
  "- `f=PN/120`, `N=120f/P`. (locked synchronous speed)"),
 ("- Stepper step angle: VR `360/(m Nr)`; hybrid (unipolar or bipolar) `360/(2 m Nr)`.",
  "- Stepper: `θs = 360°/(N_states × Nr)` full-step. (count excitation states: VR `N_states=m`; hybrid bipolar/unipolar `N_states=2m` as named — datasheets vary)"),
 ("- Synchronous phasor: `Ef = V + j Ia Xs` (generator convention).",
  "- Synchronous phasor: `Ef = V + j Ia Xs` (generator convention; round rotor, saturated `Xs` at the operating point, `Ra` neglected)"),
 ("- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.",
  "- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`. (round rotor; salient adds `(3V²/2)(1/Xq−1/Xd)sin2δ`)"),
 ("- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`.",
  "- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`. (movement FSD current/voltage as rated)"),
 ("- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`.",
  "- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`. (sinusoidal; `K` in rev/kWh)"),
 ("- Protection rating: above load current, below conductor damage current.",
  "- Protection rating: above load current, below conductor damage current. (coordination inequality)"),
 ("- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`.",
  "- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`. (null balance, linear ratio arms)"),
 ("- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`.",
  "- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`. (TT-style parallel pair as drawn; TN-S metallic loop differs)"),
 ("- Diode Si drop approx 0.7 V; LED approx 2 V.",
  "- Diode Si drop approx 0.7 V; LED approx 2 V. (mA bias region; colour-dependent for LED)"),
 ("- Rectifier averages: half-wave `Vm/π`, full-wave `2Vm/π`.",
  "- Rectifier averages: half-wave `Vm/π`, full-wave `2Vm/π`. (ideal diodes, resistive load, no filter capacitor)"),
 ("- BJT `IC=βIB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`.",
  "- BJT `IC=βIB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`. (forward active, emitter bypassed, `ro` neglected)"),
 ("- Op-amp inverting gain `-Rf/Rin`.",
  "- Op-amp inverting gain `-Rf/Rin`. (negative feedback; output within rails minus headroom)"),
]
for old, new in TAGS:
    assert t.count(old) == 1, old[:70]
    t = t.replace(old, new)

# --- typo phrasing -------------------------------------------------------------------------------------
m = re.search(r"quoting that integer as a float \(`6\.0000 poles`\) is an error[^\n]*", t)
assert m, "typo line not found"
t = t.replace(m.group(0), "quoting an exact integer as a decimal (e.g., `6.0000 poles`) is an error, full stop")

# --- worked-example index regen (whole book) ----------------------------------------------------------
def chap_seg(fname, label):
    txt = (D / fname).read_text()
    nums = sorted({int(m.group(2)) for m in re.finditer(r"Worked Example (\S+)\.(\d+)", txt)})
    assert nums == list(range(1, max(nums) + 1)), (label, nums)
    runs = []; a = b = nums[0]
    for n in nums[1:]:
        if n == b + 1: b = n
        else: runs.append((a, b)); a = b = n
    runs.append((a, b))
    parts = [f"{label}.{a}–{label}.{b}" if a != b else f"{label}.{a}" for a, b in runs]
    return f"{label}: Worked Examples {', '.join(parts)} ({len(nums)})."

ALLF = [("0", "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"), ("1", "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md"),
        ("2", "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"), ("3", "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"),
        ("4", "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md"), ("5", "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"),
        ("6", "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"), ("7", "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"),
        ("8", "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"), ("9", "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"),
        ("10", "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"), ("11", "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"),
        ("12", "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"),
        ("A", "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"), ("B", "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md")]
segs = []
for lab, fn in ALLF:
    pre = "CH0" + lab if lab.isdigit() and len(lab) == 1 else ("CH" + lab if lab.isdigit() else lab)
    segs.append(chap_seg(fn, pre))
segs.append("Appendix C: QC1–QC13 (13).")
idx_new = " ".join(segs)
m = re.search(r"(?m)^CH00: Worked Examples .*\(13\)\.\n", t)
assert m
t = t[:m.start()] + idx_new + "\n" + t[m.end():]

P.write_text(t)
print("106a DONE")

# --- significant-figure sweeps (protected regression anchors retained as guard digits) --------------------
PROTECTED = {"90774.3072", "79.6875", "103.1864", "12100.7094", "63.3118", "12.7324", "84.4158"}
def wl(v):
    for k in range(1, 2001):
        if abs(v - k * math.pi) < 6e-5 or abs(v - k * math.sqrt(2)) < 6e-5:
            return True
    r = v / (math.pi / math.sqrt(2))
    if abs(r - round(r)) < 2e-3 and round(r) >= 1:
        return True
    rp = v * math.pi
    return abs(rp - round(rp)) < 0.02 and round(rp) >= 1
def fmt3(v):
    return format(Decimal(format(v, ".3g")), "f")
def sweep(text, min_sig):
    def rep(m):
        tok = m.group(1)
        if tok in PROTECTED:
            return tok
        v = float(tok)
        if wl(v):
            return tok
        sig = len(tok.replace(".", "").lstrip("0"))
        return fmt3(v) if sig >= min_sig else tok
    return re.sub(r"(?<![\d.])(\d+\.\d+)(?![\d])", rep, text)

for lab, fn in ALLF:
    p = D / fn
    p.write_text(sweep(p.read_text(), 6))
t = P.read_text()
lines = t.splitlines()
out = []
for l in lines:
    out.append(sweep(l, 5) if re.match(r"^- \*\*P\w+\.\d+\*\*", l) else sweep(l, 6))
P.write_text("\n".join(out) + "\n")
print("106 DONE (sweeps applied)")
