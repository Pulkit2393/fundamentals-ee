#!/usr/bin/env python3
"""110: Common Trap lines for CH07-CH09 examples."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TRAPS = {
"7.1": "linear-model B = 3.02 T exceeds saturation — the model, not the arithmetic, is wrong.",
"7.2": "mmf share equals reluctance share only at common flux (series path).",
"7.3": "load-line slope sign: Ni = H(B)·le + B·lg/μ0 — both terms positive (series aiding).",
"7.4": "L from N²/ℛ needs ℛ at the operating permeability (linear here).",
"7.5": "aiding vs opposing sign of 2M — dotted terminals in series aiding add.",
"7.8": "parallel reluctances: equivalent is the parallel formula on ℛ (conductances add).",
"7.9": "neglecting iron reluctance overestimates L — state it as a bound.",
"7.10": "energy in gap volume uses B²/(2μ0) — not ½Φ·mmf_total (iron share excluded).",
"7.11": "linear μr verdict must be checked against B, not assumed from μr alone.",
"8.1": "4.44 factor already contains √2·(2/π)·... — do not multiply by √2 again.",
"8.2": "ideal current ratio inverts the voltage ratio (I1 = I2/a).",
"8.3": "OC test on LV with HV open (never OC from HV at rated volts on a step-up misuse).",
"8.4": "SC voltage is a few percent of rated — applying rated volts on short circuit destroys the unit.",
"8.5": "linearised regulation at high X% drifts from exact phasor regulation.",
"8.6": "copper loss scales as x², core loss constant — max-efficiency load is √(Pc/Pcu,FL).",
"8.7": "autotransformer VA handled magnetically is only the transformed fraction.",
"8.8": "ratios are per-phase; line currents in delta divide by √3.",
"8.9": "mixing OC (shunt) and SC (series) splits — Req from SC watts, Rc from OC watts.",
"8.10": "exact regulation needs the load-angle phasor, not R%cosφ + X%sinφ alone at 10% Z.",
"8.11": "fault current = rated current / pu impedance (5% → 20×).",
"8.12": "percent impedances add only on a common VA base.",
"9.1": "force direction by Fleming's rule (motor) — magnitude first, direction stated.",
"9.2": "motional emf sign opposes the current that a motor would draw (generator action).",
"9.3": "P/A: wave winding A = 2 regardless of pole count.",
"9.5": "developed power Eb·Ia excludes Ra loss (input is V·Ia).",
"9.6": "standstill current V/Ra is the starter-sizing current, not running current.",
"9.7": "eigenvalues of the coupled pair are not simply −1/τe and −1/τm when kΦ couples them.",
"9.8": "efficiency denominator is input (output + all losses), never output alone.",
"9.9": "kΦ units V·s/rad = N·m/A — torque check catches unit slips.",
"9.10": "developed power = shaft power only before rotational losses.",
"9.11": "constant flux: Eb proportional to speed exactly; torque proportional to Ia.",
"9.12": "halving field current needs total Rf doubled (rheostat = original Rf).",
"7.7": "F = ½i²dL/dx at held current — sign toward increasing L (closing).",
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

for fname, prefs in [("CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md", ("7.",)),
                     ("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md", ("8.",)),
                     ("CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md", ("9.",))]:
    done = process(fname, [k for k in TRAPS if k.startswith(prefs)])
    print(fname[:12], "traps added:", len(done), done)
print("110 DONE")
