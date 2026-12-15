#!/usr/bin/env python3
"""108: Common Trap lines for CH00-CH03 examples lacking trap/clinic mention."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TRAPS = {
"0.1": "dividing by 1000 the wrong number of times between pF, nF and µF.",
"0.2": "quoting Vm when the supply rating is rms (or the reverse).",
"0.3": "dropping the second (watt's) dimension check — units here are a proof, not decoration.",
"0.4": "forgetting the ½ in ½Li² and ½Cv² when checking the numeric energy.",
"0.5": "reading the angle from tan⁻¹(b/a) without the four-quadrant check.",
"0.6": "adding polar angles of phasors that must first be added rectangularly.",
"0.7": "multiplying rectangular components term-by-term instead of converting to polar.",
"0.8": "forgetting the conjugate: 1/(3+j4) needs (3−j4)/25, not division by components.",
"0.9": "shifting sin to cos the wrong way (+90° instead of −90°), flipping the phasor quadrant.",
"0.10": "swapping Dx and Dy numerators — x uses the y-column replaced, y the x-column.",
"0.12": "evaluating cos(20t) at t in milliseconds without converting to seconds/radians.",
"0.13": "sign error from the antiderivative limits (sin(5) is negative — that is correct, not a mistake).",
"0.14": "integrating e^(−t) as 2[e^(−t)] instead of [2e^(−t)]₀^∞ with the minus sign.",
"1.1": "using P = V²/R with the wrong V (source voltage instead of resistor voltage when in series).",
"1.2": "reporting energy in joules when the question (or bill) needs kWh — factor 3.6×10⁶.",
"1.3": "leaving area in mm² while ρ is per metre — the 10⁻⁶ conversion is the whole problem.",
"1.4": "using α at the wrong reference temperature (20 °C here, not 0 °C).",
"1.5": "accepting the negative quadratic root as a physical current in a passive load.",
"1.6": "applying the divider to total resistance instead of the 4 kΩ branch alone.",
"1.7": "splitting current proportionally to resistance instead of conductance (inverse).",
"1.8": "summing rises and drops with mixed signs — draw the loop arrow first.",
"1.9": "double-counting the shared branch: its current is (i1 − i2), not i1 + i2, for same-direction meshes.",
"1.10": "forgetting that the 20 V source branch also carries its own current in the KCL sum.",
"1.11": "treating a negative branch current as an arithmetic error instead of reversed flow.",
"1.13": "using the current source as a voltage rise in mesh 1 — it fixes mesh 2 only.",
"1.14": "reducing the parallel pair after computing total current (order matters).",
"1.15": "sign of the shared-resistance terms in mesh equations (always −R_shared off-diagonal).",
"2.1": "superposing powers of the sub-circuits — only voltages/currents superpose.",
"2.2": "letting the dependent source break matrix symmetry without noticing the asymmetric entry.",
"2.3": "writing two KCL equations for a supernode instead of one combined equation plus VA−VB = 4.",
"2.4": "treating the shared current source as two independent mesh currents.",
"2.5": "computing Rth with the load still attached.",
"2.6": "reversing Norton arrow direction (IN flows from A to ground through the parallel RN).",
"2.7": "equating internal dissipation of source-transformed equivalents (terminal-only equivalence).",
"2.8": "choosing RL = Rth for maximum *efficiency* — that condition gives 50% efficiency (max power).",
"2.9": "killing the dependent source when finding Rth — only independents are deactivated.",
"2.11": "dividing star→delta by 3 (it multiplies); direction of conversion matters.",
"2.12": "comparing short-circuit currents from different test voltages without normalising.",
"2.13": "quoting Z21/Z11 = 0.6 as the loaded gain — gain is meaningless without the termination.",
"3.1": "jump conditions: vC(0+) = vC(0−) = 0 here; do not restart the clock with a fresh τ mid-flight.",
"3.2": "sign of discharge current vs passive sign (i leaving + plate is negative absorbed).",
"3.3": "using τ = L/R with R including the source's internal resistance.",
"3.4": "x(0+) is 5 V, not zero — the template needs the actual initial state.",
"3.5": "Rseen must be seen from the capacitor terminals with sources killed, not the main-loop R.",
"3.6": "forgetting the dependent source changes Rseen (here from 2 kΩ to 1.33 kΩ).",
"3.7": "sign of dvC/dt(0+) from KCL — the discharging current enters the KVL with a minus.",
"3.8": "order of roots: s1 is the slow root (−5), s2 the fast (−19995) — coefficients follow initials.",
"3.9": "critical damping is α = ω0 exactly; rounding R breaks the repeated-root form.",
"3.10": "forced response at t=0+ must still satisfy vC(0+)=0 and i(0+)=0 — coefficients absorb both.",
"3.13": "current direction after source removal reverses vs the charging direction.",
"3.14": "energy depends on Cf and v² only — changing R changes rate, not total joules.",
"3.15": "conserving energy instead of charge in the two-capacitor connection (charge is conserved; energy is not).",
}

def clinic_of(fname):
    m = re.search(r"(?m)^## (\S+) Common errors clinic", (D / fname).read_text())
    return m.group(1) if m else "?"

def process(fname, keys):
    p = D / fname; lines = p.read_text().splitlines()
    clinic = clinic_of(fname)
    out = []; i = 0; done = []
    while i < len(lines):
        if re.match(r"^\*\*Worked Example (\S+) —", lines[i]) and re.match(r"^\*\*Worked Example (\S+) —", lines[i]).group(1) in keys:
            exid = re.match(r"^\*\*Worked Example (\S+) —", lines[i]).group(1)
            # copy segment until next example/##
            seg_end = i + 1
            while seg_end < len(lines) and not re.match(r"^\*\*Worked Example ", lines[seg_end]) and not lines[seg_end].startswith("## "):
                seg_end += 1
            out.extend(lines[i:seg_end])
            trap = TRAPS[exid]
            while out and out[-1].strip() == "":
                out.pop()
            out += ["", f"**Common trap:** {trap} (See also the Common Errors Clinic, Section {clinic}.)", ""]
            done.append(exid); i = seg_end
        else:
            out.append(lines[i]); i += 1
    p.write_text("\n".join(out) + "\n")
    return done

for fname, pref in [("CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md", "0."),
                    ("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", "1."),
                    ("CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md", "2."),
                    ("CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", "3.")]:
    done = process(fname, [k for k in TRAPS if k.startswith(pref)])
    print(fname[:12], "traps added:", len(done))
print("108 DONE")
