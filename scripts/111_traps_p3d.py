#!/usr/bin/env python3
"""111: Common Trap lines for CH10-CH12, APP_A examples."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TRAPS = {
"10.1": "ns = 120f/P with f in Hz, N in rpm — mixing rad/s here costs 2π.",
"10.2": "slip uses synchronous speed in the denominator, not rotor speed.",
"10.3": "torque = Pg/ωs (synchronous), never Pg/ωr.",
"10.4": "blocked-rotor watts include stator copper — subtract I²R1 before R2′.",
"10.5": "star-start torque is 1/3 DOL torque (current division hits flux too).",
"10.7": "shaft power subtracts rotational loss after the (1−s)Pg split — order stages correctly.",
"10.8": "DOL inrush ≈ 6× FL is a nameplate rule of thumb, not a measurement.",
"10.9": "above base speed flux falls as 1/f at capped voltage (weakening), below base V/f holds flux.",
"11.1": "f = PN/120 needs N in rpm (120 = 2×60 conversion).",
"11.2": "locked speed: ωm is shaft speed; electrical ωs = (P/2)ωm — torque uses ωm.",
"11.3": "VR stepper states = phases m (one at a time), hybrid bipolar states = 2m.",
"11.4": "generator convention Ef = V + jXsIa with Ia leaving the machine — motor sign flips it.",
"11.5": "same watts at lower pf means larger current and larger vars — excitation follows Q.",
"11.6": "ke = kt only in SI units (V·s/rad = N·m/A); peak vs line-neutral constants differ by wiring.",
"11.7": "P(θ) uses per-phase V, Ef, Xs consistently (×3 at the end for three-phase).",
"11.8": "pull-out margin is Pmax/P at the operating point, not δ alone.",
"11.9": "leading current rotates jXsIa the other way — Ef deflates below V (underexcited).",
"11.10": "leading pf absorbs negative Q; current magnitude uses |pf| but vars carry the sign.",
"12.1": "shunt formula uses (I − Im) in the denominator (movement takes its own share).",
"12.2": "multiplier must subtract Rm — net series addition is V/Im − Rm.",
"12.3": "wattmeter reads VIcosφ; VA alone (2300) is not the reading.",
"12.4": "meter constant is rev/kWh — revolutions divided gives kWh directly.",
"12.5": "bridge balance ratio: R1/R2 = R3/Rx with arms as drawn (label before algebra).",
"12.6": "fuse rating above running current with margin, below conductor damage — both bounds.",
"12.7": "touch voltage is the body-share of fault voltage (parallel pair), not the full loop drop.",
"12.8": "Ayrton ring: each range uses its tapped section pair — do not reuse the 10 A shunt for 100 A.",
"12.9": "never open-circuit a CT secondary in service (lethal voltage) — burden VA caps loop Z.",
"12.10": "CT secondary current scales by turns ratio (600/200 = 3 A), burden check at 5 A rating.",
"12.11": "inverse square: E at 4 m from 400 cd is 25 lux (400/16).",
"12.12": "installed lumens divide by UF×MF (>1× target lumens).",
"12.13": "cosine law uses the angle at the surface normal (cos45° here).",
"A.1": "0.7 V is the conducting drop at mA bias — verify ID > 0 after solving.",
"A.2": "rd prices increments only; DC drop stays ≈0.7 V (not ID·rd).",
"A.3": "resistor dissipation needs margin (≥2×) at target current.",
"A.4": "half-wave average Vm/π vs full-wave 2Vm/π — count the humps.",
"A.5": "load-line intersection, not V=IR through the diode curve origin.",
"A.6": "IE = IC + IB = (β+1)IB — the +1 is the whole emitter-current point.",
"A.7": "Av = −gmRC (gm already carries IC; no extra α factor).",
"A.8": "inverting gain sign comes from virtual-earth current direction, not from the formula alone.",
"A.9": "verify saturation inequality after assuming it; triode gain is not −gmRD.",
"A.10": "loaded divider: Thevenin resistance (47k∥10k) feeds the base loop.",
"A.11": "Rin(base) = (β+1)(re′ + RE) — RE reflected, not added raw.",
"A.12": "ripple ΔV ≈ I/(2fC) for full-wave (100 Hz discharge rate on 50 Hz mains).",
"A.13": "bypassing RE collapses Rin(base) by RE/(re′) — compare both cases.",
"A.14": "diode drops subtract from peak before averaging (two diodes in bridge).",
"A.15": "summing amp: currents through Rin/Rf sum at virtual earth (sign negative).",
"A.17": "follower output current is supplied by the op-amp, not the source.",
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

for fname, prefs in [("CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md", ("10.",)),
                     ("CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md", ("11.",)),
                     ("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md", ("12.",)),
                     ("APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md", ("A.",))]:
    done = process(fname, [k for k in TRAPS if k.startswith(prefs)])
    print(fname[:12], "traps added:", len(done))
print("111 DONE")
