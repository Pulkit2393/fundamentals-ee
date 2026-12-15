#!/usr/bin/env python3
"""89: fix CH06 example order labels; add ASCII schematics+Plan to CH01-CH03 examples."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")

# --- CH06: swap Worked Example 6.10 (sequence) and 6.11 (per-unit) labels ----------
P6 = D / "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
t = P6.read_text()
t = t.replace("Worked Example 6.10", "Worked Example TEMP")
t = t.replace("Worked Example 6.11", "Worked Example 6.10")
t = t.replace("Worked Example TEMP", "Worked Example 6.11")
P6.write_text(t)
# same swap in every other draft + AppC (references)
for f in sorted(D.glob("*.md")):
    if f == P6: continue
    t = f.read_text()
    if "Worked Example 6.10" in t or "Worked Example 6.11" in t:
        t = t.replace("Worked Example 6.10", "Worked Example TEMP")
        t = t.replace("Worked Example 6.11", "Worked Example 6.10")
        t = t.replace("Worked Example TEMP", "Worked Example 6.11")
        f.write_text(t)
print("CH06 labels swapped")

SCH = {
"1.1": ("[12 V source] + terminal top rail---[4 Ω]---+ back to (−)\ncurrent i leaves source +, enters resistor + end (passive sign), clockwise",
        "Plan: Ohm's law gives the one loop current; power follows from `P = V·I`."),
"1.2": ("resistor 10 Ω carrying steady i = 2 A (direction into + terminal)\nno source drawn: the element and its current are the whole problem",
        "Plan: power first (`I²R`), energy is power × time."),
"1.3": ("copper wire, length 50 m, cross-section 2.5 mm²\nmodelled as one resistor R = ρ·l/A (no circuit drawn — material problem)",
        "Plan: resistivity formula directly; mind mm² → m² conversion."),
"1.4": ("copper coil, R = 10 Ω measured at 20 °C\nmodelled as one resistor whose value drifts with temperature",
        "Plan: temperature law `R2 = R1[1+α(T2−T1)]` with copper α."),
"1.5": ("10 V source (+)---[100 Ω]---+--- nonlinear load ---+--- back to (−)\nload law v = 50i + 200i²; operating point = intersection with source line v = 10 − 100i",
        "Plan: plot source line and load curve; solve their intersection (quadratic)."),
"1.6": ("24 V source (+)---+--[2 kΩ]--+--[4 kΩ]--+--- back to (−)\ncurrent enters 2 kΩ first; find voltage across the 4 kΩ (second) resistor",
        "Plan: total resistance, loop current, then drop across 4 kΩ."),
"1.7": ("3 A source feeds node T; from T to ground: [6 Ω] and [3 Ω] in parallel\ncurrents leave T through each branch; KCL: branch currents sum to 3 A",
        "Plan: current division — the 3 Ω branch takes the larger share."),
"1.8": ("single loop clockwise: rises 12 V + 6 V (aiding), drops across [4 Ω] then [2 Ω]\nloop current i clockwise, same everywhere",
        "Plan: total rise ÷ total resistance; drops by Ohm's law."),
"1.9": ("two meshes sharing middle [2 Ω] branch\nleft mesh: 12 V source (+) up, [3 Ω] in left arm; shared branch vertical\nright mesh: [6 Ω] + 4 V source opposing clockwise travel; mesh currents i1, i2 clockwise",
        "Plan: two KVL loops sharing the middle branch current (i1 − i2)."),
"1.10": ("node V (top rail) to ground rail below\nV-to-ground [6 Ω]; V—to 20 V source (+) through [4 Ω]; V—to 10 V source (+) through [2 Ω]",
        "Plan: one unknown node voltage — KCL at V with currents leaving."),
"1.11": ("node A to ground [6 Ω load]; A fed by 9 V (+) through [3 Ω]; 3 A source arrow INTO A\nKCL at A: currents leaving sum to 3 A entering",
        "Plan: KCL at A; a negative branch result means reverse flow, not error."),
"1.13": ("two meshes share [3 Ω]; mesh1 clockwise: 10 V source + own [2 Ω]\nmesh2 clockwise: own [4 Ω], outer branch is 1 A source fixing i2 = 1 A",
        "Plan: current source dictates mesh 2; mesh 1 feels shared-branch opposition."),
"1.14": ("100 V supply (+)---[10 Ω]---+ node T; T to (−) rail: two [20 Ω] in parallel\nexpect ≈ half the supply voltage at T (10 Ω vs 10 Ω equivalent)",
        "Plan: reduce parallel pair first, then total current and pair voltage."),
"1.15": ("two meshes share [2 Ω]; mesh1: own [4 Ω] + 24 V; mesh2: own [6 Ω] + 12 V aiding\nboth mesh currents clockwise; shared branch carries (i1 − i2)",
        "Plan: two KVL equations, solve the 2×2 system."),
"2.1": ("node A to ground [4 Ω load]; A fed by 12 V (+) via [2 Ω] and by 6 V (+) via [1 Ω]\nsuperposition: (a) 12 V alone (6 V shorted), (b) 6 V alone (12 V shorted)",
        "Plan: solve each single-source sub-circuit, add node voltages."),
"2.2": ("nodes A, B, C above ground rail; C is reference-defined node network:\n12 V (+)—[2 Ω]—A; A—B [3 Ω]; B—C [4 Ω]; B—gnd [6 Ω]; C—gnd [5 Ω]; A—gnd [4 Ω]\ndependent source injects 0.05·VA into B (shown in full text)",
        "Plan: build G row by row — self-conductances on diagonal, −mutual off it."),
"2.3": ("node A fed by 12 V via [2 Ω], A-to-ground [8 Ω]; node B-to-ground [6 Ω]\n4 V source connects A (+) to B directly — A and B form one supernode",
        "Plan: supernode KCL around A+B together; the 4 V fixes VA − VB = 4."),
"2.4": ("two meshes share middle branch with 2 A source pointing DOWN\nmesh1 clockwise left: 12 V rise; mesh2 right: supermesh around the shared current source",
        "Plan: supermesh KVL around the outside of the two meshes."),
"2.5": ("running circuit of 2.1 with [4 Ω load] REMOVED: terminals A–ground open\nVth = open-circuit VA; Rth by deactivating independents (no dependent sources here)",
        "Plan: Voc first, then resistance seen from the open terminals."),
"2.6": ("same terminals as 2.5: Norton = current source IN from A to ground ∥ RN = Rth\nIN = Vth/Rth (short-circuit current)",
        "Plan: convert the Thevenin pair just found."),
"2.7": ("source transformation: [12 V source (+) in series 2 Ω] ≡ [current source 6 A into top node ∥ 2 Ω]\nterminal behaviour identical; internal power differs",
        "Plan: IN = V/R, parallel resistor unchanged."),
"2.8": ("Thevenin source Vth = 8 V, Rth = 0.667 Ω driving variable load RL to ground\nPL(RL) peaks where RL = Rth (efficiency then 50%)",
        "Plan: match condition directly; power from the divider."),
"2.9": ("node A fed by 12 V via [3 Ω]; dependent source draws 0.2·VA from A to ground\nload terminals A–ground; 6 Ω load shown dashed for the final step",
        "Plan: open-circuit VA for Vth; test source (12 V killed) for Rth."),
"2.11": ("delta: three [30 Ω] branches A–B, B–C, C–A (triangle)\n→ star: three arms from centre N to A, B, C",
        "Plan: balanced Δ→Y divides each branch by 3."),
"2.12": ("T-network: port1 (+)—[2 Ω]—node M—[5 Ω]—port2 (+); M-to-bottom-rail [3 Ω]\nreciprocity test: drive one port with 12 V, short the other, compare Isc both ways",
        "Plan: solve each directional short-circuit test; currents must match."),
"3.1": ("Vs = 10 V (+)---[R = 2 kΩ]---+ node top; C = 100 µF from top node to ground\nswitch closes at t = 0; i_C enters + plate (passive sign)",
        "Plan: τ = RC; vC rises 0 → Vs exponentially."),
"3.2": ("capacitor C = 47 µF initially at 12 V discharges through R = 1 kΩ to ground\nno source; vC(0) = 12 V decays with τ = RC",
        "Plan: source-free decay `vC(0+)·e^(−t/τ)`."),
"3.3": ("Vs = 20 V (+)---[R = 5 Ω]---[L = 0.5 H]---+ back to (−)\nswitch closes at t = 0; iL clockwise, initially zero",
        "Plan: τ = L/R; current rises 0 → Vs/R."),
"3.4": ("15 V source (+)---[1 kΩ]---+ top node; C = 10 µF to ground, vC(0−) = 5 V\ncomplete response: forced 15 V plus decaying (5 − 15) term",
        "Plan: template with x(0+) = 5 V, x(∞) = 15 V."),
"3.5": ("capacitor removed; resistance seen from its two terminals:\n[2 kΩ] to killed source 1 and [3 kΩ] to killed source 2 (topology per full text)",
        "Plan: kill independents, combine the two resistors as wired."),
"3.6": ("node A: C = 10 µF to ground; [2 kΩ] from A toward killed source\ndependent source draws 0.25×10⁻³·VA from A to ground (alive during test)",
        "Plan: test source at A gives Rseen; τ = Rseen·C."),
"3.7": ("series loop: [R = 20 Ω]—[L = 0.1 H]—[C = 100 µF]— back to start\ninitial vC = 10 V, i(0) = 0; ring-down current i clockwise",
        "Plan: α vs ω0 decides underdamped; match i(0), vC(0)."),
"3.8": ("series loop [R = 2000 Ω]—[L = 0.1 H]—[C = 100 µF], vC(0) = 10 V, i(0) = 0\nα ≫ ω0: expect overdamped creep, two real roots",
        "Plan: characteristic roots first, then coefficients from initials."),
"3.9": ("series loop [R = 63.2 Ω]—[L = 0.1 H]—[C = 100 µF], vC(0) = 10 V, i(0) = 0\nR chosen so α = ω0: critical damping boundary",
        "Plan: repeated root; response form (A + B·t)·e^(−αt)."),
"3.10": ("series loop [R = 20 Ω]—[L = 0.1 H]—[C = 100 µF]; 10 V step closes at t = 0\nzero initials; forced final vC = 10 V, underdamped (α = 100, ωd = 300)",
        "Plan: forced + natural; match vC(0+), dvC/dt(0+) from KVL."),
"3.13": ("inductor L = 0.5 H carrying 3 A, source removed at t = 0, discharges through [R = 10 Ω]\ni(t) decays from 3 A with τ = L/R; sign per passive direction",
        "Plan: source-free RL decay from the initial current."),
"3.14": ("capacitor C = 100 µF at 100 V discharges through any resistor to ground\nstored energy ½Cv² is independent of the discharge resistance value",
        "Plan: energy bookkeeping only — resistor sets rate, not total."),
"3.15": ("before: C1 = 10 µF at 100 V alone; C2 = 10 µF uncharged alone\nafter switch: plates joined — isolated plate pair conserves total charge",
        "Plan: q conserved → common voltage; energies before/after differ."),
}

def process(fname, keys):
    p = D / fname; lines = p.read_text().splitlines()
    out = []
    for i, l in enumerate(lines):
        out.append(l)
        m = re.match(r"^\*\*Worked Example (\d+\.\d+) —", l)
        if m and m.group(1) in keys:
            # find Problem line within next 6 lines (already copied if before? Problem comes after heading)
            pass
    # second pass: insert after Problem line of each keyed example
    lines = out; res = []; i = 0
    while i < len(lines):
        res.append(lines[i])
        m = re.match(r"^\*\*Worked Example (\d+\.\d+) —", lines[i])
        if m and m.group(1) in keys:
            # copy until Problem line inclusive
            i += 1
            while i < len(lines):
                res.append(lines[i])
                if lines[i].startswith("**Problem:**"):
                    break
                i += 1
            sch, plan = SCH[m.group(1)]
            res += ["", "```", sch, "```", "", plan, ""]
        i += 1
    p.write_text("\n".join(res) + "\n")

process("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", [k for k in SCH if k.startswith("1.")])
process("CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md", [k for k in SCH if k.startswith("2.")])
process("CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", [k for k in SCH if k.startswith("3.")])
print("89 DONE")
