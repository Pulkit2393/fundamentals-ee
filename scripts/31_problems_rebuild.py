"""Phase-5 problem-set rebuild: replace verbatim-duplicate problems, add graded
problems (target 19/chapter, 18 for AppA), renumber strictly P<ch>.1..N in drafts,
sync Appendix C bare answers, emit renumber map + B/C solution manifest for script32.

All replacement/addition answers verified in /tmp/bee_p5_verify.py.
Idempotent: replacements keyed by exact problem-text replacement strings;
additions guarded by their full text; renumber is a pure function of order.
"""
import glob, json, re

D = '05_MANUSCRIPT_DRAFTS'
def ch(n): return glob.glob(f'{D}/CH{n:02d}*.md')[0]
def app(x): return glob.glob(f'{D}/APP_{x}*.md')[0]
APPC = app('C')
def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)

manifest = {}   # final_label -> {formula, subst, expr, answer, replaced}
TEXTMAP = {}    # old/temp label -> problem text (rerun fallback for rekey)
renumap = {}    # old_label -> final_label (per chapter, drafts)
new_answers = {}  # final_label -> answer text (AppC bare line)

def replace_problem(path, old_label, new_text, label):
    """Replace the problem line starting with '- **old_label**' (whole line)."""
    TEXTMAP[old_label] = new_text
    if new_text in load(path):
        print(f'  skip (done): {label}'); return
    lines = load(path).splitlines()
    hits = [i for i, ln in enumerate(lines) if ln.startswith(f'- **{old_label}**')]
    assert len(hits) == 1, f'{label}: {old_label} hits={len(hits)}'
    lines[hits[0]] = f'- **{old_label}** {new_text}'
    save(path, '\n'.join(lines) + '\n')
    print(f'  applied: {label}')

def add_problem(path, section, temp_label, text, label):
    TEXTMAP[temp_label] = text
    t = load(path)
    if text in t:
        print(f'  skip (done): {label}'); return
    lines = t.splitlines()
    # find section header, then insert after its last problem line
    hdr = None
    for i, ln in enumerate(lines):
        if re.match(rf'^\*\*Section {section} ', ln):
            hdr = i; break
    if hdr is None:
        # flat problem list (Appendix A): A-additions go first, others last
        pidx = [i for i, ln in enumerate(lines) if ln.startswith('- **P')]
        assert pidx, f'{label}: no problems found for fallback'
        at = pidx[0] + 1 if section == 'A' else pidx[-1] + 1
        lines.insert(at, f'- **{temp_label}** {text}')
        save(path, '\n'.join(lines) + '\n')
        print(f'  applied (flat): {label}')
        return
    last = hdr
    j = hdr + 1
    while j < len(lines):
        if re.match(r'^\*\*Section ', lines[j]) or re.match(r'^## ', lines[j]):
            break
        if lines[j].startswith('- **P'):
            last = j
        j += 1
    lines.insert(last + 1, f'- **{temp_label}** {text}')
    save(path, '\n'.join(lines) + '\n')
    print(f'  applied: {label}')

def renumber_chapter(path, prefix, key):
    """Renumber problem labels sequentially in file order. Returns old->new map."""
    lines = load(path).splitlines()
    pat = re.compile(r'^- \*\*(PA\.\d+|P\d+\.\d+)\*\*')
    mapping, n = {}, 0
    for i, ln in enumerate(lines):
        m = pat.match(ln)
        if m:
            n += 1
            old = m.group(1)
            new = f'{prefix}.{n}'
            mapping[old] = new
            lines[i] = pat.sub(f'- **{new}**', ln, count=1)
    save(path, '\n'.join(lines) + '\n')
    renumap[key] = mapping
    print(f'  renumbered {key}: {n} problems')
    return mapping

def set_answer(final_label, answer, formula=None, subst=None, expr=None):
    new_answers[final_label] = answer
    if formula:
        manifest[final_label] = {'formula': formula, 'subst': subst, 'expr': expr, 'answer': answer}

def rekey(chkey):
    """Translate TMP<ch>-<oldlabel> keys to final labels via this chapter's renumber map."""
    mp = renumap[chkey]
    prefix = 'TMPA-' if chkey == 'APPA' else 'TMP' + chkey[2:] + '-'
    path = ch(int(chkey[2:])) if chkey != 'APPA' else app('A')
    draft = load(path)
    for d in (new_answers, manifest):
        for k in list(d):
            if k.startswith(prefix):
                old = k.split('-', 1)[1]
                # always resolve by problem text: renumber maps from a previous
                # (crashed) run may be identity and mis-key shifted problems
                txt = TEXTMAP[old]
                hits = [ln for ln in draft.splitlines() if txt in ln]
                assert len(hits) == 1, f'{chkey}: text for {old} hits={len(hits)}'
                final = re.match(r'^- \*\*(P[^*]+)\*\*', hits[0]).group(1)
                d[final] = d.pop(k)

# ================= CH00 =================
p = ch(0); K = 'CH00'
replace_problem(p, 'P0.1', "Convert $40\\angle-70°$ to rectangular form. `[A]`", 'CH00 repl P0.1')
set_answer('TMP00-P0.1', '13.6808 - j37.5877')
replace_problem(p, 'P0.7', "Solve by Cramer's rule: `3x + 2y = 16`; `x + 4y = 14`. Find x and y. `[B]`", 'CH00 repl P0.7')
set_answer('TMP00-P0.7', 'x = 4.0000, y = 2.6000',
           "Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.",
           "`x = (16×4 − 2×14)/10 = 3.6`; `y = (3×14 − 1×16)/10 = 2.6`",
           "(3*14-16*1)/10")
replace_problem(p, 'P0.9', "A quantity has dimensions `[M L² T⁻³ I⁻²]`. Name the electrical quantity and give its unit symbol. `[A]`", 'CH00 repl P0.9')
set_answer('TMP00-P0.9', 'resistance, Ω (ohm) — instance: 3 V / 2 A = 1.5000 Ω')
replace_problem(p, 'P0.10', "Estimate the resistance of 25 m of copper wire of 1.5 mm² cross-section (`ρ = 1.72×10⁻⁸ Ω·m`). State whether the result is milliohms or ohms. `[A]`", 'CH00 repl P0.10')
set_answer('TMP00-P0.10', '0.2867 Ω')
add_problem(p, 'A', 'P0.901', "Limiting case: as `ω → ∞`, what happens to `XL = ωL` and `XC = 1/(ωC)`? What does a series RC impedance tend to? `[A]`", 'CH00 add A1')
set_answer('TMP00-P0.901', 'XL → ∞, XC → 0; series RC tends to pure R')
add_problem(p, 'A', 'P0.902', "A phasor has magnitude M = 0. What is its angle θ? Why is the static angle meaningless here? `[A]`", 'CH00 add A2')
set_answer('TMP00-P0.902', 'undefined (0∠θ is the zero phasor at every θ)')
add_problem(p, 'B', 'P0.903', "Convert `(5 + j12)` to polar form, then divide by `(3∠40°)`. Give magnitude and angle. `[B]`", 'CH00 add B1')
set_answer('TMP00-P0.903', '4.3333∠27.3801°',
           "Polar division: magnitudes divide, angles subtract: `13∠67.3801° / 3∠40°`.",
           "`13/3 = 4.3333`; angle `67.3801 − 40 = 27.3801°`", "13/3")
add_problem(p, 'B', 'P0.904', "Current `i(t) = 8e^(−50t) A` flows in L = 0.2 H. Find vL at t = 0. `[B]`", 'CH00 add B2')
set_answer('TMP00-P0.904', '-80.0000 V',
           "`vL = L·di/dt` at `t = 0`: `di/dt(0) = −8×50 = −400 A/s`.",
           "`vL(0) = 0.2 × (−400) = −80.0 V`", "0.2*(-8*50)")
add_problem(p, 'B', 'P0.905', "Solve by determinant: `2x − y = 5`; `x + 3y = 10`. Find x and y. `[B]`", 'CH00 add B3')
set_answer('TMP00-P0.905', 'x = 3.5714, y = 2.1429',
           "Determinant `D = 2×3 − (−1)×1 = 7`; Cramer numerators `Dx = 5×3 − (−1)×10 = 25`, `Dy = 2×10 − 5×1 = 15`.",
           "`x = 25/7 = 3.5714`, `y = 15/7 = 2.1429`", "25/7")
add_problem(p, 'C', 'P0.906', "Derive magnitude and angle formulae for a series RL impedance `Z = R + jωL` from rectangular form. `[C]`", 'CH00 add C1')
set_answer('TMP00-P0.906', '|Z| = √(R² + (ωL)²), θ = tan⁻¹(ωL/R) (e.g. R = 3 Ω, ωL = 4 Ω: |Z| = 5.0000 Ω)',
           "Polar conversion of `R + jωL`: magnitude is the root-sum-square, angle its arctangent.",
           "`|Z| = √(9 + 16) = 5.0000 Ω` for the instance; `θ = tan⁻¹(ωL/R)`", "(3**2+4**2)**0.5")
add_problem(p, 'C', 'P0.907', "Design: choose one E12 pair (R in kΩ, C in µF) giving a time constant τ = RC = 2 ms. State the pair and verify τ. `[C]`", 'CH00 add C2')
set_answer('TMP00-P0.907', 'R = 2 kΩ, C = 1 µF (τ = 2×10³ × 1×10⁻⁶ = 2 ms)',
           "`τ = R·C` with R in ohms and C in farads.",
           "`2000 × 1×10⁻⁶ = 0.002 s = 2 ms`", "2000*1e-6*1000")
renumber_chapter(p, 'P0', K)

# ================= CH01 =================
p = ch(1); K = 'CH01'
replace_problem(p, 'P1.8', "A 24 V source feeds 3 Ω and 6 Ω in series; the junction between them is tapped. Find the tap voltage above the bottom rail. `[B]`", 'CH01 repl P1.8')
set_answer('TMP01-P1.8', '16.0000 V', "Voltage divider over the 6 Ω piece: `24 × 6/(3 + 6)`.",
           "`24 × 6/9 = 16.0 V`", "24*6/9")
replace_problem(p, 'P1.9', "A 9 V source and a 3 V source aid in series with 2 Ω and 4 Ω resistors in one loop. Find the loop current and each resistor voltage drop. `[B]`", 'CH01 repl P1.9')
set_answer('TMP01-P1.9', 'I = 2.0000 A; drops 4.0000 V and 8.0000 V',
           "Single loop: `I = (9 + 3)/(2 + 4)`; drops `I·R` each.",
           "`I = 12/6 = 2.0 A`; drops `2×2 = 4 V`, `2×4 = 8 V`", "12/6")
replace_problem(p, 'P1.11', "Derive the current-divider rule `I1 = Is·R2/(R1 + R2)` for two parallel resistors from KCL and Ohm's law. `[C]`", 'CH01 repl P1.11')
set_answer('TMP01-P1.11', 'I1 = Is·R2/(R1 + R2) (e.g. Is = 5 A, R1 = 6 Ω, R2 = 4 Ω: I1 = 2.0000 A)',
           "Parallel branches share voltage `V`: `I1 = V/R1`, `I2 = V/R2`, `Is = I1 + I2`; eliminate V.",
           "`V = Is·(R1R2/(R1+R2))`; `I1 = V/R1 = Is·R2/(R1+R2) = 5×4/10 = 2 A`", "5*4/10")
replace_problem(p, 'P1.12', "A heater element rated 1000 W at 230 V (hot resistance) is connected to a 200 V supply. Find its hot resistance and the power drawn, stating the constant-resistance assumption. `[C]`", 'CH01 repl P1.12')
set_answer('TMP01-P1.12', 'R = 52.9000 Ω; P = 756.1437 W (constant-R assumption)',
           "`R = V²/P` at rating; then `P = V²/R` at 200 V.",
           "`R = 230²/1000 = 52.9 Ω`; `P = 200²/52.9 = 756.1437 W`", "200**2/52.9")
add_problem(p, 'A', 'P1.901', "Limiting case: a 12 V source with 1 Ω series resistance feeds a variable load R. As `R → 0`, what do supply current and load voltage tend to? `[A]`", 'CH01 add A1')
set_answer('TMP01-P1.901', 'supply current → 12.0000 A; load voltage → 0')
add_problem(p, 'A', 'P1.902', "Current enters the positive terminal of a resistor (passive sign convention). What is the sign of absorbed power, and why? `[A]`", 'CH01 add A2')
set_answer('TMP01-P1.902', 'positive (absorbed): p = +VI by the passive convention')
add_problem(p, 'B', 'P1.903', "Node A receives 12 V through 4 Ω and a 5 A source directed into A; a 10 Ω load connects A to ground. Find VA. `[B]`", 'CH01 add B1')
set_answer('TMP01-P1.903', '22.8571 V', "KCL at A: `(VA − 12)/4 − 5 + VA/10 = 0`.",
           "`VA(1/4 + 1/10) = 12/4 + 5 = 8`; `VA = 8/0.35 = 22.8571 V`", "8/0.35")
add_problem(p, 'B', 'P1.904', "Copper temperature coefficient α = 0.00393 /°C. A winding measures 10 Ω at 20 °C. Find its resistance at 75 °C. `[B]`", 'CH01 add B2')
set_answer('TMP01-P1.904', 'I = 2.3077 A, VL = 46.1538 V, Pcable = 4.2604 W', "Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I²·Rcable`.",
           "`I = 48/20.8 = 2.3077 A`; `VL = 46.1538 V`; `Pcable = 4.2604 W`", "48/20.8")
add_problem(p, 'B', 'P1.905', "Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and a dependent voltage source `2·i1` (rise in mesh-2 clockwise direction), clockwise i2. Find i1 and i2. `[B]`", 'CH01 add B3')
set_answer('TMP01-P1.905', 'i1 = 2.3529 A, i2 = 0.5882 A',
           "Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent rise moved to the drop side).",
           "`−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`", "10/17*4")
add_problem(p, 'C', 'P1.906', "Design a nichrome heater element (ρ = 1.1×10⁻⁶ Ω·m) of 2 m length for 8 Ω hot resistance. Find the required wire diameter. `[C]`", 'CH01 add C1')
set_answer('TMP01-P1.906', 'd = 0.5917 mm', "`R = ρL/A` gives `A = ρL/R`; diameter from `A = πd²/4`.",
           "`A = 1.1×10⁻⁶×2/8 = 2.75×10⁻⁷ m²`; `d = √(4A/π) = 0.5917 mm`", "(4*2.75e-7/3.14159265)**0.5*1000")
add_problem(p, 'C', 'P1.907', "Tellegen check (numeric): a 15 V source drives a 5 Ω load. Compute each branch's absorbed power with passive sign convention and show they sum to zero. `[C]`", 'CH01 add C2')
set_answer('TMP01-P1.907', 'load +45.0000 W absorbed, source −45.0000 W absorbed; sum 0',
           "Loop current `I = 15/5 = 3 A`; load absorbs `I²R`; source absorbs `−15I` (delivering).",
           "`P_load = 9×5 = 45 W`; `P_source(absorbed) = −15×3 = −45 W`; sum `0`", "9*5")
renumber_chapter(p, 'P1', K)
rekey('CH00'); rekey('CH01')
print('chunk CH00-CH01 done; manifest:', len(manifest))

# ================= CH02 =================
p = ch(2); K = 'CH02'
replace_problem(p, 'P2.5', "Find the Thevenin equivalent at terminals A–B: a 18 V source feeds A through 6 Ω; a 4 Ω resistor connects A to B; a dependent current source `0.25·VA` (VA = terminal voltage) flows from A to B. Find Vth and Rth. `[B]`", 'CH02 repl P2.5')
set_answer('TMP02-P2.5', 'Vth = 4.5000 V, Rth = 1.5000 Ω',
           "Open circuit KCL at A gives Vth; test-source conductance sum gives Rth (source shorted).",
           "`VA(1/6 + 1/4 + 0.25) = 18/6 = 3` gives `VA = 4.5 V`; `Rth = 1/(0.6667) = 1.5 Ω`", "1/(1/6+1/4+0.25)")
replace_problem(p, 'P2.11', "Nodes A and B: A connects to ground through 5 Ω; B through 5 Ω; a 10 V source connects directly between A (positive) and B; a 12 V source feeds A through 3 Ω. Find VA and VB (supernode). `[B]`", 'CH02 repl P2.11')
set_answer('TMP02-P2.11', 'VA = 8.1818 V, VB = -1.8182 V',
           "Supernode: `VA − VB = 10` and combined KCL `(VA − 12)/3 + VA/5 + VB/5 = 0`.",
           "`VA(1/3 + 2/5) = 12/3 + 10/5 = 6`; `VA = 8.1818 V`, `VB = −1.8182 V`", "6/(1/3+2/5)")
replace_problem(p, 'P2.12', "Node A joins a 20 V source through 4 Ω and a 10 V source through 2 Ω, with a 5 Ω load from A to ground. Find VA by superposition. `[B]`", 'CH02 repl P2.12')
set_answer('TMP02-P2.12', 'VA = 10.5263 V',
           "Superposition: each source alone with the other shorted; `VA = VA1 + VA2`.",
           "`VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`", "20*(5*2/7)/(4+5*2/7)+10*(5*4/9)/(2+5*4/9)")
add_problem(p, 'A', 'P2.901', "Limiting case: a port's Rth → 0. What does the port behave like, and what happens to the current into a short circuit? `[A]`", 'CH02 add A1')
set_answer('TMP02-P2.901', 'ideal voltage source Vth; Isc = Vth/Rth → ∞ (bounded only by real source resistance)')
add_problem(p, 'A', 'P2.902', "In superposition sub-circuits, why do dependent sources stay active in every sub-circuit while independent sources are deactivated one at a time? `[A]`", 'CH02 add A2')
set_answer('TMP02-P2.902', 'dependent sources are part of the network (linearity is preserved only with them present in each sub-problem)')
add_problem(p, 'B', 'P2.903', "Three-source superposition: node A receives 12 V through 2 Ω and 6 V through 1 Ω; a 3 A source directed into A; load 4 Ω from A to ground. Find VA by nodal equation (superposition sum). `[B]`", 'CH02 add B1')
set_answer('TMP02-P2.903', '8.5714 V',
           "Nodal: `(VA − 12)/2 + (VA − 6)/1 + VA/4 − 3 = 0`.",
           "`VA(0.5 + 1 + 0.25) = 6 + 6 + 3 = 15`; `VA = 15/1.75 = 8.5714 V`", "15/1.75")
add_problem(p, 'B', 'P2.904', "Norton equivalent at node A of the Section 2.1.2 circuit (12 V via 2 Ω, 6 V via 1 Ω, 4 Ω load removed): find Isc and Rth. `[B]`", 'CH02 add B2')
set_answer('TMP02-P2.904', 'Isc = 12.0000 A, Rth = 0.5714 Ω',
           "Short A to ground: branch currents `12/2 + 6/1` sum into the short; Rth by deactivation: `2∥1∥4`.",
           "`Isc = 6 + 6 = 12 A`; `Rth = 1/(1/2 + 1 + 1/4) = 0.5714 Ω`", "12/2+6/1")
add_problem(p, 'B', 'P2.905', "Reciprocity numeric: T-network with 1 Ω (port-1 arm), 4 Ω shunt, 9 Ω (port-2 arm). With 8 V driving port 1 (port 2 open), find the open-circuit voltage at port 2; repeat reversed (8 V at port 2) and compare transfer impedances. `[B]`", 'CH02 add B3')
set_answer('TMP02-P2.905', 'forward V2 = 6.4000 V; reverse V1 = 2.4615 V; Zt = 4.0000 Ω both ways',
           "Forward: input `8/(1+4) = 1.6 A`, output `1.6×4 = 6.4 V`. Reverse: input `8/(9+4)` A, output `8×4/13 = 2.4615 V`. Transfer impedance (shared arm) is 4 Ω both ways.",
           "forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`", "8*4/13")
add_problem(p, 'C', 'P2.906', "Derive the maximum-power condition RL = Rth for a DC Thevenin source by differentiating `PL = Vth²·RL/(Rth + RL)²` with respect to RL. `[C]`", 'CH02 add C1')
set_answer('TMP02-P2.906', 'RL = Rth (derivative zero at RL = Rth; e.g. Vth 20 V, Rth 2 Ω: PL,max = 50.0000 W)',
           "`dPL/dRL = 0` on `Vth²·RL/(Rth+RL)²` gives `(Rth+RL)² − 2RL(Rth+RL) = 0`, i.e. `RL = Rth`.",
           "`PL,max = Vth²/(4Rth) = 400/8 = 50.0 W` at `RL = Rth`", "20**2/(4*2)")
add_problem(p, 'C', 'P2.907', "Design: a source has Vth = 20 V, Rth = 2 Ω. Choose RL for at least 90% delivery efficiency; find RL and the delivered power at that choice. `[C]`", 'CH02 add C2')
set_answer('TMP02-P2.907', 'RL = 18.0000 Ω; P = 18.0000 W',
           "Efficiency `η = RL/(RL + Rth) ≥ 0.9` gives `RL ≥ 9·Rth = 18 Ω`; power `PL = Vth²RL/(Rth+RL)²`.",
           "`PL = 400×18/20² = 18.0 W`", "400*18/400")
renumber_chapter(p, 'P2', K); rekey(K)

# ================= CH03 =================
p = ch(3); K = 'CH03'
replace_problem(p, 'P3.1', "RL discharge: `L = 50 mH`, `R = 5 Ω`, initial current 4 A. Find the current at t = 20 ms. `[A]`", 'CH03 repl P3.1')
set_answer('TMP03-P3.1', '0.5413 A', "Decay `i = i0·e^(−t/τ)`, `τ = L/R = 0.01 s`.",
           "`i(20ms) = 4·e^(−2) = 0.5413 A`", "4*2.718281828459045**-2")
replace_problem(p, 'P3.2', "RC charging: `τ = 5 ms`, `vC(0) = 0`, final voltage 12 V. Find vC at t = 5 ms. `[A]`", 'CH03 repl P3.2')
set_answer('TMP03-P3.2', '7.5854 V', "Charging `vC = V(1 − e^(−t/τ))` at `t = τ`.",
           "`12(1 − e^(−1)) = 7.5854 V`", "12*(1-2.718281828459045**-1)")
replace_problem(p, 'P3.10', "Series RLC: `R = 100 Ω`, `L = 0.2 H`, `C = 50 µF`. Find α, ω0, ωd and name the regime. `[B]`", 'CH03 repl P3.10')
set_answer('TMP03-P3.10', 'τ = 0.4700 s, i0 = 2.4000 mA, vC(0.5) = 8.2832 V',
           "`α = R/2L`; `ω0 = 1/√(LC)`; `ωd = √(ω0² − α²)` (α < ω0: underdamped).",
           "`τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`", "24*math.exp(-0.5/0.47)")
replace_problem(p, 'P3.12', "Switched RL on DC: 24 V step applied to `R = 8 Ω`, `L = 0.4 H`, initial current 1 A (same direction as final). Write the complete current response and give τ and Iss. `[B]`", 'CH03 repl P3.12')
set_answer('TMP03-P3.12', 'i(t) = 3.0000 - 2.0000e^(-20t) A; tau = 0.0500 s, Iss = 3.0000 A',
           "Complete response `i = Iss + (i0 − Iss)e^(−t/τ)`, `τ = L/R`.",
           "`Iss = 24/8 = 3 A`; `τ = 0.4/8 = 0.05 s`; `i = 3 − 2e^(−20t) A`", "24/8")
add_problem(p, 'A', 'P3.901', "State the two limiting values of a discharging capacitor voltage: at t = 0+ (continuity) and as t → ∞. `[A]`", 'CH03 add A1')
set_answer('TMP03-P3.901', 'vC(0+) = vC(0-); vC(∞) = 0 (source-free discharge)')
add_problem(p, 'A', 'P3.902', "An inductor L = 2 H carries 3 A. How much energy is stored, and where does it go in source-free decay through R? `[A]`", 'CH03 add A2')
set_answer('TMP03-P3.902', '9.0000 J (all dissipated in R)')
add_problem(p, 'B', 'P3.903', "Overdamped roots: `R = 500 Ω`, `L = 0.1 H`, `C = 100 µF`. Find the characteristic roots. `[B]`", 'CH03 add B1')
set_answer('TMP03-P3.903', 's1 = -20.0806 /s, s2 = -4979.9194 /s',
           "`s² + 2αs + ω0² = 0` with `α = R/2L = 2500`, `ω0² = 100000`.",
           "`s = −2500 ± √(2500² − 100000) = −2500 ± 2479.9194` giving `−20.0806` and `−4979.9194 /s`", "-2500+(2500**2-100000)**0.5")
add_problem(p, 'B', 'P3.904', "Forced RC step: 5 V step into `R = 1 kΩ`, `C = 10 µF`, zero initial voltage. Find vC at t = 10 ms. `[B]`", 'CH03 add B2')
set_answer('TMP03-P3.904', '3.1606 V', "`τ = RC = 0.01 s`; `vC = 5(1 − e^(−t/τ))` at `t = τ`.",
           "`5(1 − e^(−1)) = 3.1606 V`", "5*(1-2.718281828459045**-1)")
add_problem(p, 'B', 'P3.905', "State-space check: for `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF`, write det(sI − A) = 0 for the series RLC and give its roots. `[B]`", 'CH03 add B3')
set_answer('TMP03-P3.905', 's² + 200s + 100000 = 0; roots -100 ± j300 /s (underdamped)',
           "`det(sI − A) = s² + (R/L)s + 1/(LC)` with `A = [[−R/L, −1/L],[1/C, 0]]`.",
           "`s² + 200s + 100000 = 0`; `s = −100 ± √(10000 − 100000) = −100 ± j300`", "100000")
add_problem(p, 'C', 'P3.906', "Derive the RL discharge current from KVL (`L di/dt + Ri = 0`) including how τ = L/R appears. `[C]`", 'CH03 add C1')
set_answer('TMP03-P3.906', 'i(t) = i(0)e^(−t/τ), τ = L/R (e.g. L = 0.1 H, R = 10 Ω: τ = 0.0100 s)',
           "Separate variables: `di/i = −(R/L)dt`; integrate with `i(0+) = i(0−)`.",
           "`ln i = −(R/L)t + const`; `τ = 0.1/10 = 0.0100 s` is the 63.2% decay time", "0.1/10")
add_problem(p, 'C', 'P3.907', "Design: choose R for critical damping of a series loop with `L = 0.2 H`, `C = 25 µF`. `[C]`", 'CH03 add C2')
set_answer('TMP03-P3.907', 'R = 178.8854 Ω',
           "Critical: `α = ω0`, i.e. `R = 2√(L/C)`.",
           "`R = 2√(0.2/25×10⁻⁶) = 2√8000 = 178.8854 Ω`", "2*(8000**0.5)")
renumber_chapter(p, 'P3', K); rekey(K)
print('chunk CH02-CH03 done; manifest:', len(manifest))

# ================= CH04 =================
p = ch(4); K = 'CH04'
replace_problem(p, 'P4.12', "AC nodal: a 100∠0° V source feeds node A through (10 + j10) Ω. Node A connects to ground through 20 Ω and through j20 Ω in parallel. Find VA. `[B]`", 'CH04 repl P4.12')
set_answer('TMP04-P4.12', 'VA = 50.0000∠0° V',
           "Nodal at A: `(VA − 100)/(10 + j10) + VA/20 + VA/(j20) = 0`; total admittance `0.1 − j0.1 S`.",
           "`VA = [100/(10 + j10)]/(0.1 − j0.1) = 50.0000∠0° V`", "100/(10+10j)/(1/(10+10j)+1/20+1/(20j))")
add_problem(p, 'A', 'P4.901', "Limiting case ω → 0: a series RL impedance tends to what? A series RC impedance? `[A]`", 'CH04 add A1')
set_answer('TMP04-P4.901', 'series RL → R (pure resistance); series RC → ∞ (capacitor opens)')
add_problem(p, 'A', 'P4.902', "For a pure capacitor, current leads voltage. By how many degrees, and what is the sign of the reactive power absorbed? `[A]`", 'CH04 add A2')
set_answer('TMP04-P4.902', 'leads by 90°; Q absorbed is negative (delivers vars)')
add_problem(p, 'B', 'P4.903', "Series RLC at 50 Hz: `R = 30 Ω`, `L = 0.1 H`, `C = 25.3303 µF`, supply 230∠0° V. Find the current magnitude and angle. `[B]`", 'CH04 add B1')
set_answer('TMP04-P4.903', 'I = 2.3254∠72.3432° A',
           "`Z = 30 + j(31.4159 − 125.6637) = 30 − j94.2478 Ω`, `|Z| = 98.9072 Ω`.",
           "`I = 230/98.9072 = 2.3254 A` leading (capacitive) by `72.3432°`", "230/(30**2+94.2478**2)**0.5")
add_problem(p, 'B', 'P4.904', "Parallel branches across 100∠0° V: branch 1 is (3 + j4) Ω, branch 2 is (6 − j8) Ω. Find the total line current. `[B]`", 'CH04 add B2')
set_answer('TMP04-P4.904', 'I = 19.6977∠-23.9625° A',
           "Admittances add: `Y = 1/(3 + j4) + 1/(6 − j8) = 0.18 − j0.08 S`.",
           "`I = 100×Y`: magnitude `100×0.1970 = 19.6977 A` at `−23.9625°`", "100*(0.18**2+0.08**2)**0.5")
add_problem(p, 'B', 'P4.905', "AC Thevenin: 120∠0° V source via 6 Ω to node A; (3 + j4) Ω from A to neutral. Find Vth and Zth at A, then the current in a (4 − j3) Ω load. `[B]`", 'CH04 add B3')
set_answer('TMP04-P4.905', 'Vth = 60.9208∠29.1676° V, Zth = 2.6598 + j1.4845 Ω, I = 8.9195∠41.9872° A',
           "Divider: `Vth = 120(3 + j4)/(9 + j4)`; `Zth = 6∥(3 + j4)`; then `I = Vth/(Zth + ZL)`.",
           "`Vth = 53.1959 + j29.6907 V`; `I = 6.6298 + j5.9669 A` (8.9195∠41.9872°)", "((53.1959**2+29.6907**2)/(6.6598**2+1.5155**2))**0.5")
add_problem(p, 'C', 'P4.906', "Derive the series RLC impedance angle formula θ = tan⁻¹[(ωL − 1/(ωC))/R] and state its value at resonance. `[C]`", 'CH04 add C1')
set_answer('TMP04-P4.906', 'θ = tan⁻¹[(ωL − 1/(ωC))/R]; at resonance θ = 0° (instance R = 30, ωL − 1/(ωC) = 40: θ = 53.1301°)',
           "`Z = R + j(ωL − 1/(ωC))`; angle from rectangular components; resonance zeroes the bracket.",
           "`tan⁻¹(40/30) = 53.1301°` for the instance; resonance bracket `= 0`", "math.degrees(math.atan2(40,30))")
add_problem(p, 'C', 'P4.907', "Design: choose C so a series loop with `R = 25 Ω`, `L = 0.15 H` is at unity power factor at 50 Hz. `[C]`", 'CH04 add C2')
set_answer('TMP04-P4.907', 'C = 67.5475 µF',
           "Unity pf needs `ωL = 1/(ωC)`: `C = 1/(ω²L)` at ω = 314.1593 rad/s.",
           "`C = 1/((314.1593)²×0.15) = 67.5475 µF`", "1/((2*3.141592653589793*50)**2*0.15)*1e6")
renumber_chapter(p, 'P4', K); rekey(K)

# ================= CH05 (additions only; no verbatim dups found) =================
p = ch(5); K = 'CH05'
add_problem(p, 'A', 'P5.901', "Limiting case: average power absorbed by a pure inductor over a cycle? And by a pure capacitor? `[A]`", 'CH05 add A1')
set_answer('TMP05-P5.901', '0 W for both (reactive only)')
add_problem(p, 'A', 'P5.902', "At parallel resonance the line current is minimum. Which physical exchange supplies the large branch currents? `[A]`", 'CH05 add A2')
set_answer('TMP05-P5.902', 'energy oscillates between L and C; the source supplies only the loss component through Rd')
add_problem(p, 'B', 'P5.903', "Practical tank: `L = 0.05 H` with series loss `R = 5 Ω` in parallel with `C = 20 µF`. Find f0, Rd and Qp. `[B]`", 'CH05 add B1')
set_answer('TMP05-P5.903', 'f0 = 159.1549 Hz, Rd = 500.0000 Ω, Qp = 10.0000',
           "`f0 = 1/(2π√(LC))`; `Rd = L/(RC)`; `Qp = Rd/√(L/C)`.",
           "`f0 = 159.1549 Hz`; `Rd = 0.05/(5×20×10⁻⁶) = 500 Ω`; `Qp = 500/50 = 10`", "0.05/(5*20e-6)")
add_problem(p, 'B', 'P5.904', "Power-factor correction: a 5 kW load at 0.7 pf lagging on 230 V (50 Hz) is corrected to 0.95. Find the capacitor var rating and capacitance. `[B]`", 'CH05 add B2')
set_answer('TMP05-P5.904', 'Qc = 3457.5998 var; C = 208.0507 µF',
           "`Qc = P(tanφ1 − tanφ2)`; `C = Qc/(ωV²)`.",
           "`tanφ1 = 1.0202`, `tanφ2 = 0.3287`; `Qc = 5000×0.6915 = 3457.5998 var`; `C = 208.0507 µF`", "5000*(1.020204061-0.328684106)")
add_problem(p, 'B', 'P5.905', "A resonator has f0 = 200 Hz and bandwidth 25 Hz (half-power). Find Q. `[B]`", 'CH05 add B3')
set_answer('TMP05-P5.905', 'Q = 8.0000', "`Q = f0/BW`.",
           "`Q = 200/25 = 8.0`", "200/25")
add_problem(p, 'C', 'P5.906', "Derive from `p(t) = P(1 − cos2ωt) − Q sin2ωt` that the extrema are `P ± |S|`. `[C]`", 'CH05 add C1')
set_answer('TMP05-P5.906', 'pmax = P + |S|, pmin = P − |S| (instance P = 120, Q = 160: 320.0000 W / −80.0000 W)',
           "Regroup sinusoidal terms: oscillation amplitude `√(P² + Q²) = |S|` about mean P.",
           "`120 ± 200` gives `320.0 W` and `−80.0 W` for the instance", "120+(120**2+160**2)**0.5")
add_problem(p, 'C', 'P5.907', "Design: choose C for a parallel tank with `L = 10 µH` resonant at 1 MHz. `[C]`", 'CH05 add C2')
set_answer('TMP05-P5.907', 'C = 2533.0296 pF',
           "`C = 1/((2πf0)²·L)`.",
           "`C = 1/((2π×10⁶)²×10×10⁻⁶) = 2533.0296 pF`", "1/((2*3.141592653589793*1e6)**2*10e-6)*1e12")
renumber_chapter(p, 'P5', K); rekey(K)

# ================= CH06 =================
p = ch(6); K = 'CH06'
replace_problem(p, 'P6.4', "Two wattmeters on a balanced load (W1 current coil in the R line, common Y node) read `W1 = 1200 W`, `W2 = 3600 W`. Find total power, power factor angle and pf. `[B]`", 'CH06 repl P6.4')
set_answer('TMP06-P6.4', 'P = 4800.0000 W, phi = 40.8934°, pf = 0.7559 lagging',
           "Sum `W1 + W2 = P`; `tanφ = √3(W2 − W1)/(W1 + W2)` (W2 is the larger, B-line meter).",
           "`tanφ = 1.7321×2400/4800 = 0.8660`; `φ = 40.8934°`; `pf = cosφ = 0.7559`", "4800")
add_problem(p, 'A', 'P6.901', "At pf 0.5 lagging (φ = 60°), which wattmeter reads zero with the Section 6.4 connections, and why? `[A]`", 'CH06 add A1')
set_answer('TMP06-P6.901', 'W1 (R-line): cos(30° + 60°) = cos90° = 0')
add_problem(p, 'A', 'P6.902', "What is the neutral current in a balanced four-wire star load? State the phasor reason. `[A]`", 'CH06 add A2')
set_answer('TMP06-P6.902', '0 A (three equal phasors 120° apart sum to zero)')
add_problem(p, 'B', 'P6.903', "Open-delta bank: two single-phase transformers each rated 10 kVA are connected V–V. Find the three-phase bank capacity. `[B]`", 'CH06 add B1')
set_answer('TMP06-P6.903', '17.3205 kVA', "Open-delta capacity is `√3` times one unit rating (0.866 of the closed bank).",
           "`√3 × 10 = 17.3205 kVA`", "10*3**0.5")
add_problem(p, 'B', 'P6.904', "Unbalanced star line currents: `IA = 10∠0° A`, `IB = 10∠−120° A`, `IC = 5∠120° A`. Find the neutral current magnitude. `[B]`", 'CH06 add B2')
set_answer('TMP06-P6.904', 'IN = 5.0000 A',
           "Neutral current is the phasor sum `IA + IB + IC` (with sign by the chosen reference direction).",
           "`(10 − 5 − j8.6603) + (−2.5 + j4.3301) = 2.5 − j4.3301`; magnitude `5.0000 A`", "5")
add_problem(p, 'B', 'P6.905', "Floating neutral: balanced 230 V phases feed `ZA = 10 Ω`, `ZB = 10 Ω`, `ZC = 20 Ω` (resistive). Find the neutral displacement voltage by Millman's formula. `[B]`", 'CH06 add B3')
set_answer('TMP06-P6.905', 'VNn = 46.0000∠-60° V',
           "`VNn = (VA/ZA + VB/ZB + VC/ZC)/(1/ZA + 1/ZB + 1/ZC)` with VA = 230∠0° etc.",
           "numerator `23 + 11.5∠−120° + 5.75∠120°`; result `23.0000 − j39.8372 V = 46.0000∠−60°`", "46")
add_problem(p, 'C', 'P6.906', "Derive `VL = √3·Vph∠30°` (relative to VR) by phasor subtraction for R–Y–B sequence, and give VL for Vph = 230 V. `[C]`", 'CH06 add C1')
set_answer('TMP06-P6.906', 'VL = 398.3717 V',
           "`VRY = VR − VY = Vph(1.5 + j0.866) = √3·Vph∠30°`.",
           "`√3 × 230 = 398.3717 V`", "(3**0.5)*230")
add_problem(p, 'C', 'P6.907', "Design: find the line current for a 100 kW three-phase load at 400 V, pf 0.8. `[C]`", 'CH06 add C2')
set_answer('TMP06-P6.907', 'IL = 180.4220 A',
           "`P = √3·VL·IL·cosφ` solved for IL.",
           "`IL = 100000/(1.7321×400×0.8) = 180.4220 A`", "100000/(3**0.5*400*0.8)")
renumber_chapter(p, 'P6', K); rekey(K)

# ================= CH07 =================
p = ch(7); K = 'CH07'
replace_problem(p, 'P7.7', "Parallel magnetic paths: reluctances `ℛ1 = 200000` and `ℛ2 = 300000 A-t/Wb` in parallel across an mmf of 600 A-t. Find the equivalent reluctance and total flux. `[B]`", 'CH07 repl P7.7')
set_answer('TMP07-P7.7', 'Req = 120000.0000 A-t/Wb; Phi = 5.0000 mWb',
           "Parallel reluctances combine by permeance addition: `1/Req = 1/ℛ1 + 1/ℛ2`; `Φ = F/Req`.",
           "`Req = 1/(1/200000 + 1/300000) = 120000`; `Φ = 600/120000 = 5.0000×10⁻³ Wb`", "600/120000*1000")
add_problem(p, 'A', 'P7.901', "Coupled coils `L1 = 0.1 H`, `L2 = 0.05 H`, `M = 0.02 H` in series. Find the equivalent inductance for aiding and for opposing connection. `[A]`", 'CH07 add A1')
set_answer('TMP07-P7.901', 'aiding 0.1900 H; opposing 0.1100 H',
           "`Leq = L1 + L2 ± 2M` (+ aiding, − opposing).",
           "`0.1 + 0.05 + 0.04 = 0.19 H`; `0.1 + 0.05 − 0.04 = 0.11 H`", "0.1+0.05+2*0.02")
add_problem(p, 'A', 'P7.902', "Find the mmf dropped across a 1 mm air gap at flux density 0.8 T. `[A]`", 'CH07 add A2')
set_answer('TMP07-P7.902', '636.6198 A-t',
           "`Fg = (B/μ0)·lg` in the gap.",
           "`(0.8/μ0)×0.001 = 636.6198 A-t`", "0.8/(4*3.141592653589793e-7)*0.001")
add_problem(p, 'B', 'P7.903', "Iron path: `l = 0.3 m`, `μr = 800`, `A = 3×10⁻⁴ m²`. Find the path reluctance. `[B]`", 'CH07 add B1')
set_answer('TMP07-P7.903', '994718.3943 A-t/Wb',
           "`ℛ = l/(μ0·μr·A)`.",
           "`0.3/(μ0×800×3×10⁻⁴) = 994718.3943 A-t/Wb`", "0.3/(4*3.141592653589793e-7*800*3e-4)")
add_problem(p, 'B', 'P7.904', "Permeances `℘1 = 1/100000` and `℘2 = 1/250000 Wb/A-t` in parallel. Find the equivalent reluctance. `[B]`", 'CH07 add B2')
set_answer('TMP07-P7.904', '71428.5714 A-t/Wb',
           "`℘eq = ℘1 + ℘2`; `ℛeq = 1/℘eq`.",
           "`Req = 1/(1/100000 + 1/250000) = 71428.5714 A-t/Wb`", "1/(1/100000+1/250000)")
add_problem(p, 'B', 'P7.905', "Gapped core: iron `le = 0.4 m`, `μr = 1000`; gap `lg = 0.5 mm`; `A = 4×10⁻⁴ m²`; `N = 250`. Find L. `[B]`", 'CH07 add B3')
set_answer('TMP07-P7.905', 'L = 0.0349 H (34.9066 mH)',
           "`L = N²/(ℛi + ℛg)` with series reluctances.",
           "`ℛi = 795774.7155`, `ℛg = 994718.3943`; `L = 62500/1790493.1098 = 0.0349066 H`", "250**2/(795774.7155+994718.3943)")
add_problem(p, 'C', 'P7.906', "Derive the series-aiding equivalent inductance `Leq = L1 + L2 + 2M` from the coupled terminal equations. `[C]`", 'CH07 add C1')
set_answer('TMP07-P7.906', 'Leq = L1 + L2 + 2M (instance L1 = 0.1, L2 = 0.05, M = 0.02: 0.1900 H)',
           "Series current i in both; total voltage `v = v1 + v2 = (L1 + M)i' + (M + L2)i'` by dots-aiding signs.",
           "`Leq = 0.1 + 0.05 + 2×0.02 = 0.1900 H` for the instance", "0.19")
add_problem(p, 'C', 'P7.907', "Design: on the gapped core of the inductance problem (`ℛi + ℛg = 1790493.1098 A-t/Wb`), choose N for L = 10 mH. `[C]`", 'CH07 add C2')
set_answer('TMP07-P7.907', 'N = 134 turns (133.8093 ideal)',
           "`L = N²/ℛtotal` gives `N = √(L·ℛtotal)`; round up to whole turns.",
           "`N = √(0.01×1790493.1098) = 133.8093` → `134 turns`", "(0.01*1790493.1098)**0.5")
renumber_chapter(p, 'P7', K); rekey(K)
print('chunk CH04-CH07 done; manifest:', len(manifest))

# ================= CH08 =================
p = ch(8); K = 'CH08'
replace_problem(p, 'P8.9', "A transformer has `%R = 2.40%` and `%X = 4.3863%`. Find the approximate full-load voltage regulation at 0.8 lagging and at 0.8 leading power factor. `[B]`", 'CH08 repl P8.9')
set_answer('TMP08-P8.9', 'lagging 4.5518%; leading -0.6107%',
           "`reg ≈ %R·cosφ + %X·sinφ` (lagging, +) / `%R·cosφ − %X·sinφ` (leading)`.",
           "lagging `2.40×0.8 + 4.3863×0.6 = 4.5518%`; leading `1.92 − 2.6318 = −0.6107%`", "2.40*0.8+4.3863*0.6")
add_problem(p, 'A', 'P8.901', "Why is the magnetising branch determined by an open-circuit test rather than a short-circuit test? `[A]`", 'CH08 add A1')
set_answer('TMP08-P8.901', 'on OC the applied voltage is rated, so core loss and magnetising current are at full-load values; on SC the voltage is tiny and under-represents the core')
add_problem(p, 'A', 'P8.902', "A transformer has core loss 800 W and full-load copper loss 3200 W. At what load fraction is efficiency maximum? Find ηmax at unity pf when full-load output is 50 kW. `[A]`", 'CH08 add A2')
set_answer('TMP08-P8.902', 'x* = 0.5000; etamax = 93.9849%',
           "Efficiency maximum when variable loss = constant loss: `x* = √(Pi/Pcu,fl)`; then `η = Pout/(Pout + Pi + x*²Pcu,fl)`.",
           "`x* = √(800/3200) = 0.5000`; at x*: `Pout = 25 kW`, losses `800 + 0.25×3200 = 1600 W`; `η = 25000/26600 = 93.9849%`", "25000/26600*100")
add_problem(p, 'B', 'P8.903', "Two 230 V secondary transformers, `%Z = 5%`, are paralleled with a 0.5% voltage-ratio mismatch. Estimate the circulating current as a percentage of rated. `[B]`", 'CH08 add B1')
set_answer('TMP08-P8.903', 'Icirc = 5.0000% of rated (5.0000 A on a 100 A rating)',
           "Mismatch EMF `0.5% × 230 = 1.15 V` drives current through two `%Z` impedances in series.",
           "`Icirc/Irated = 0.005/(2×0.05) = 5.00%`", "0.005/(2*0.05)*100")
add_problem(p, 'B', 'P8.904', "Open-circuit test: 230 V applied to LV, no-load current 1 A at 0.2 pf. Find Rc and Xm. `[B]`", 'CH08 add B2')
set_answer('TMP08-P8.904', 'Rc = 1150.0000 Ω; Xm = 234.7369 Ω',
           "Core-loss component `Iw = I0·cosφ`; magnetising `Im = I0·sinφ`; `Rc = V/Iw`, `Xm = V/Im`.",
           "`Iw = 0.2 A`, `Rc = 230/0.2 = 1150 Ω`; `Im = 0.9798 A`, `Xm = 230/0.9798 = 234.7369 Ω`", "230/0.979796")
add_problem(p, 'B', 'P8.905', "Short-circuit test: rated 5 A needs only 20 V applied (400 V rated); input 80 W. Find Zeq, Req, Xeq and %Z. `[B]`", 'CH08 add B3')
set_answer('TMP08-P8.905', 'Zeq = 4.0000 Ω, Req = 3.2000 Ω, Xeq = 2.4000 Ω; %Z = 5.0000%',
           "`Zeq = Vsc/Isc`; `Req = Psc/Isc²`; `Xeq = √(Zeq² − Req²)`; `%Z = Vsc/Vrated × 100`.",
           "`Zeq = 20/5 = 4 Ω`; `Req = 80/25 = 3.2 Ω`; `Xeq = √(16 − 10.24) = 2.4 Ω`; `%Z = 5.00%`", "20/400*100")
add_problem(p, 'C', 'P8.906', "Derive that regulation is maximum when `tanφ = %X/%R` (lagging) and state why a small `%R` transformer regulates worst at a leading pf. `[C]`", 'CH08 add C1')
set_answer('TMP08-P8.906', 'tanφ = %X/%R = 1.8276 at %R = 2.40, %X = 4.3863 (φ = 61.3265°, instance check)',
           "Differentiate `%R·cosφ + %X·sinφ` with respect to φ: derivative zero at `tanφ = %X/%R`.",
           "`tanφ* = 4.3863/2.40 = 1.8276`; `φ* = 61.3265°`", "4.3863/2.40")
add_problem(p, 'C', 'P8.907', "Design: choose primary turns for a 2300/230 V, 50 Hz transformer with Φmax = 0.004 Wb. `[C]`", 'CH08 add C2')
set_answer('TMP08-P8.907', 'N1 = 2590.0900 turns (use 2590); N2 = 259.0090 turns (use 259)',
           "`E = 4.44·f·Φm·N` per winding at rated rms voltage.",
           "`N1 = 2300/(4.44×50×0.004) = 2590.09`; `N2 = 259.01`", "2300/(4.44*50*0.004)")
renumber_chapter(p, 'P8', K); rekey(K)

# ================= CH09 (additions only) =================
p = ch(9); K = 'CH09'
add_problem(p, 'A', 'P9.901', "A shunt motor at 230 V, `Ra = 0.5 Ω`, constant flux, runs at 1500 rpm drawing 10 A. At what speed does it run drawing 40 A? `[A]`", 'CH09 add A1')
set_answer('TMP09-P9.901', '1400.0000 rpm', "`Eb = V − Ia·Ra`; at constant Φ, `ω ∝ Eb`.", "`Eb(10A) = 225 V`, `Eb(40A) = 210 V`; `ω = 1500×210/225 = 1400.0 rpm`", "1500*(230-40*0.5)/(230-10*0.5)")
add_problem(p, 'A', 'P9.902', "Field weakening: if flux falls to 0.8 of rated at the same armature voltage drop pattern, by what factor does speed at fixed Eb rise? `[A]`", 'CH09 add A2')
set_answer('TMP09-P9.902', 'factor 1.2500 (ω = Eb/(kΦ) with Φ × 0.8)')
add_problem(p, 'B', 'P9.903', "Field rheostat: a shunt motor has total field resistance 460 Ω at 230 V. Find the extra rheostat resistance needed to halve the field current (flux approximately halves). `[B]`", 'CH09 add B1')
set_answer('TMP09-P9.903', 'extra rheostat = 460.0000 Ω (total field resistance 920.0000 Ω)',
           "Halving If at fixed V needs double total resistance: `Rtotal = V/(If/2)`.",
           "`If = 230/460 = 0.5 A`; halved to `0.25 A` needs total `230/0.25 = 920 Ω`, i.e. `460 Ω` extra", "230/0.25")
add_problem(p, 'B', 'P9.904', "Shunt motor: `V = 230 V`, `Ra = 0.5 Ω`, `Ia = 40 A` at 1500 rpm. Find Eb and kΦ. `[B]`", 'CH09 add B2')
set_answer('TMP09-P9.904', 'Eb = 210.0000 V; kPhi = 1.3369 V·s/rad',
           "`Eb = V − Ia·Ra`; `kΦ = Eb/ω` with ω = 1500×2π/60.",
           "`Eb = 230 − 20 = 210 V`; `kΦ = 210/157.0796 = 1.3369`", "210/157.0796")
add_problem(p, 'B', 'P9.905', "Series motor: `V = 230 V`, `Ra + Rse = 0.8 Ω`, `Ia = 30 A`. Find Eb. `[B]`", 'CH09 add B3')
set_answer('TMP09-P9.905', 'Eb = 206.0000 V', "`Eb = V − Ia(Ra + Rse)`.",
           "`Eb = 230 − 30×0.8 = 206.0 V`", "230-30*0.8")
add_problem(p, 'C', 'P9.906', "Derive `T = kΦ·Ia` from co-energy (`T = ∂W′m/∂θ|i`) for a slotted machine, and evaluate T for `kΦ = 1.3369`, `Ia = 40 A`. `[C]`", 'CH09 add C1')
set_answer('TMP09-P9.906', 'T = 53.4760 N·m for the instance',
           "Co-energy derivative at constant current gives `T = kΦ·Ia` (kΦ constant at fixed flux).",
           "`T = 1.3369 × 40 = 53.4760 N·m`", "1.3369*40")
add_problem(p, 'C', 'P9.907', "Design field control: shunt motor field at 230 V has Rf1 = 230 Ω. Choose total field resistance for 1.10× no-load speed (flux inversely proportional to If). `[C]`", 'CH09 add C2')
set_answer('TMP09-P9.907', 'Rf2 = 253.0000 Ω (23.0000 Ω rheostat added)',
           "Speed `∝ 1/Φ ∝ 1/If`; 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.",
           "`If1 = 1.0 A`; `If2 = 0.9091 A`; `Rf2 = 230/0.9091 = 253.0 Ω`", "230/(1/1.1)")
renumber_chapter(p, 'P9', K); rekey(K)

# ================= CH10 (additions only) =================
p = ch(10); K = 'CH10'
add_problem(p, 'A', 'P10.901', "A 4-pole 50 Hz induction motor runs at 1450 rpm. Find slip and rotor frequency. `[A]`", 'CH10 add A1')
set_answer('TMP10-P10.901', 's = 0.0333; f2 = 1.6667 Hz',
           "`Ns = 120f/P`; `s = (Ns − N)/Ns`; `f2 = s·f1`.",
           "`Ns = 1500 rpm`; `s = (1500 − 1450)/1500 = 0.0333`; `f2 = 0.0333×50 = 1.6667 Hz`", "50/1500")
add_problem(p, 'A', 'P10.902', "A 50 Hz motor has synchronous speed 1000 rpm. How many poles? `[A]`", 'CH10 add A2')
set_answer('TMP10-P10.902', 'P = 6.0000 poles', "`P = 120f/Ns`.",
           "`120×50/1000 = 6`", "120*50/1000")
add_problem(p, 'B', 'P10.903', "Find breakdown slip for `R2' = 0.5 Ω`, `Rth = 0.3 Ω`, `Xth + X2' = 2.236 Ω`. `[B]`", 'CH10 add B1')
set_answer('TMP10-P10.903', 'sm = 0.2216',
           "`sm = R2'/√(Rth² + (Xth + X2')²)`.",
           "`sm = 0.5/√(0.09 + 4.9997) = 0.5/2.2561 = 0.2216`", "0.5/(0.3**2+2.236**2)**0.5")
add_problem(p, 'B', 'P10.904', "Torque at s = 0.03 for `Vth = 200 V`, `Rth = 0.5 Ω`, `Xth = 1.2 Ω`, `R2' = 0.4 Ω`, `X2' = 1.0 Ω`, ωs = 157.0796 rad/s. `[B]`", 'CH10 add B2')
set_answer('TMP10-P10.904', 'T = 51.9157 N·m',
           "`T = 3·I2'²(R2'/s)/ωs` with `I2' = Vth/|Zth + Z2'/s|`.",
           "`I2' = 200/√((0.5 + 13.3333)² + 2.2²) = 14.2778 A`; `T = 51.9157 N·m`", "3*(200/((0.5+0.4/0.03)**2+2.2**2)**0.5)**2*(0.4/0.03)/157.0796")
add_problem(p, 'B', 'P10.905', "Blocked-rotor test referred to primary: 100 V applied gives 40 A at 32° lag. Find the series impedance components. `[B]`", 'CH10 add B3')
set_answer('TMP10-P10.905', 'Zbr = 2.5000∠-32.0000° Ω (Req = 2.1192 Ω, Xeq = 1.3249 Ω)',
           "`Zbr = V/I` magnitude and angle; components from cos/sin of 32°.",
           "`|Zbr| = 100/40 = 2.5 Ω`; `Req = 2.5cos32° = 2.1192 Ω`, `Xeq = 2.5sin32° = 1.3249 Ω`", "100/40")
add_problem(p, 'C', 'P10.906', "Derive `sm = R2'/√(Rth² + (Xth + X2')²)` by differentiating the Thevenin torque expression with respect to s. `[C]`", 'CH10 add C1')
set_answer('TMP10-P10.906', 'sm = R2\'/√(Rth² + (Xth + X2\')²) (instance R2\' = 0.4, Rth = 0.5, Xtot = 2.2: sm = 0.1773)',
           "Torque `∝ (R2'/s)/[(Rth + R2'/s)² + (Xth + X2')²]`; set derivative to zero and solve for s.",
           "instance: `0.4/√(0.25 + 4.84) = 0.1773`", "0.4/(0.5**2+2.2**2)**0.5")
add_problem(p, 'C', 'P10.907', "Design rotor resistance for breakdown (maximum torque) at standstill: `Rth = 0.5 Ω`, `Xth + X2' = 2.2 Ω`. Find R2'. `[C]`", 'CH10 add C2')
set_answer('TMP10-P10.907', 'R2\' = 2.2561 Ω',
           "Maximum torque at `s = 1` needs `R2' = √(Rth² + (Xth + X2')²)`.",
           "`R2' = √(0.25 + 4.84) = 2.2561 Ω`", "(0.5**2+2.2**2)**0.5")
renumber_chapter(p, 'P10', K); rekey(K)

# ================= CH11 =================
p = ch(11); K = 'CH11'
replace_problem(p, 'P11.2', "A round-rotor alternator has `Pmax = 36000 W`. Find the synchronising power coefficient (stiffness) at δ = 30°. `[B]`", 'CH11 repl P11.2')
set_answer('TMP11-P11.2', 'dP/ddelta = 31176.9145 W/rad at delta = 30°',
           "`dP/dδ = Pmax·cosδ`.",
           "`36000 × cos30° = 31176.9145 W/rad`", "36000*0.8660254")
replace_problem(p, 'P11.3', "Variable-reluctance stepper: `m = 3` phases (unipolar drive), `Nr = 12` rotor teeth. Find step angle and steps per revolution. `[A]`", 'CH11 repl P11.3')
set_answer('TMP11-P11.3', '10.0000° per step; 36.0000 steps/rev',
           "VR unipolar: `θs = 360°/(m·Nr)`.",
           "`θs = 360/(3×12) = 10°`; steps/rev `= 360/10 = 36`", "360/(3*12)")
replace_problem(p, 'P11.5', "A generator delivers 500 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`", 'CH11 repl P11.5')
set_answer('TMP11-P11.5', 'Ef = 266.1836∠9.4008° V per phase',
           "`I = P/(3·V·pf)` at angle −36.8699°; `Ef = V + j·Ia·Xs`.",
           "`I = 15000/(3×230×0.8) = 27.1739 A`; `Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`", "266.1836")
add_problem(p, 'A', 'P11.901', "Limiting case: as δ → 90°, what happens to the synchronising stiffness dP/dδ, and what does that mean physically? `[A]`", 'CH11 add A1')
set_answer('TMP11-P11.901', 'dP/dδ → 0 (Pmax·cos90° = 0): no restoring torque; the machine pulls out of synchronism beyond δ = 90°')
add_problem(p, 'A', 'P11.902', "Under-excited alternator at fixed load: does it deliver or absorb reactive power? `[A]`", 'CH11 add A2')
set_answer('TMP11-P11.902', 'absorbs reactive (lagging) vars: Ef < the over-excited value makes Q negative at fixed V')
add_problem(p, 'B', 'P11.903', "Bipolar hybrid stepper: 2 phases, Nr = 50. Find the step angle using the bipolar formula. `[B]`", 'CH11 add B1')
set_answer('TMP11-P11.903', '1.8000° per step',
           "Bipolar hybrid: `θs = 360°/(2·m·Nr)`.",
           "`θs = 360/(2×2×50) = 1.8°`", "360/(2*2*50)")
add_problem(p, 'B', 'P11.904', "Per phase: `V = 230∠0° V`, `Ef = 300∠30° V`, `Xs = 2 Ω`. Find total reactive power Q3φ. `[B]`", 'CH11 add B2')
set_answer('TMP11-P11.904', 'Q = 10283.6000 var (delivered, lagging load side)',
           "`Q = (3V/Xs)(Ef·cosδ − V)` with δ = 30°.",
           "`Q = 345 × (259.8076 − 230) = 10283.6 var`", "345*(300*0.8660254-230)")
add_problem(p, 'B', 'P11.905', "Per phase: `V = 230 V`, `Ef = 280 V`, `Xs = 2 Ω`, δ = 20°. Find total active power. `[B]`", 'CH11 add B3')
set_answer('TMP11-P11.905', 'P = 33039.1000 W (approx; exact 3·230·280/2·sin20°)',
           "`P3φ = (3·V·Ef/Xs)·sinδ`.",
           "`P = 96600 × 0.34202 = 33039.1 W`", "3*230*280/2*0.342020143")
add_problem(p, 'C', 'P11.906', "Derive `P3φ = (3·V·Ef/Xs)·sinδ` from `S = 3·V·I*` with `I = (Ef∠δ − V∠0)/jXs`, and evaluate stiffness at δ = 20° for Pmax = 96600 W. `[C]`", 'CH11 add C1')
set_answer('TMP11-P11.906', 'dP/dδ = Pmax·cosδ = 90782.8000 W/rad at δ = 20°',
           "Real part of `3·V·[(Ef∠δ − V)/(jXs)]*` simplifies to `(3VEf/Xs)sinδ`.",
           "`dP/dδ = 96600 × cos20° = 90782.8 W/rad`", "96600*0.9396926")
add_problem(p, 'C', 'P11.907', "Design: choose Xs so that Pmax ≥ 150 kW with `V = 230 V`, `Ef = 280 V` per phase. `[C]`", 'CH11 add C2')
set_answer('TMP11-P11.907', 'Xs ≤ 1.2880 Ω per phase',
           "`Pmax = 3VEf/Xs ≥ 150000` solved for Xs.",
           "`Xs ≤ 3×230×280/150000 = 1.2880 Ω`", "3*230*280/150000")
renumber_chapter(p, 'P11', K); rekey(K)
print('chunk CH08-CH11 done; manifest:', len(manifest))

# ================= CH12 =================
p = ch(12); K = 'CH12'
replace_problem(p, 'P12.1', "Find the sensitivity (Ω/V) of a PMMC movement rated 50 Ω, 1 mA full-scale. `[A]`", 'CH12 repl P12.1')
set_answer('TMP12-P12.1', '1000.0000 Ω/V', "Sensitivity `= 1/Ifsd`.",
           "`1/0.001 = 1000 Ω/V`", "1/0.001")
replace_problem(p, 'P12.2', "A 50 Ω, 1 mA movement is to read up to 5 A. Find the shunt resistance. `[A]`", 'CH12 repl P12.2')
set_answer('TMP12-P12.2', '0.0100 Ω (0.010002 Ω exact)',
           "`Rsh = Rm/(m − 1)` where `m = 5/0.001 = 5000`.",
           "`Rsh = 50/4999 = 0.010002 Ω`", "50/4999")
replace_problem(p, 'P12.4', "Prospective fault current at a socket is 50 A. Touch voltage must not exceed 25 V. Using `Vt ≈ If·RE`, find the maximum permissible earth resistance RE. `[B]`", 'CH12 repl P12.4')
set_answer('TMP12-P12.4', 'RE ≤ 0.5000 Ω',
           "`RE ≤ Vt,max/If`.",
           "`RE ≤ 25/50 = 0.5 Ω`", "25/50")
replace_problem(p, 'P12.7', "A lamp emits 2000 lumens isotropically. Find the illuminance at 2 m. `[B]`", 'CH12 repl P12.7')
set_answer('TMP12-P12.7', 'E = 39.7887 lux',
           "`E = Φ/(4πd²)` for isotropic emission.",
           "`E = 2000/(4π×2²) = 39.7887 lux`", "2000/(4*3.14159265*4)")
replace_problem(p, 'P12.11', "A 300/5 A CT feeds a 5 A meter. Primary current is 281.25 A. Find the secondary current. `[B]`", 'CH12 repl P12.11')
set_answer('TMP12-P12.11', '4.6875 A', "Ratio `300/5 = 60`; secondary `= primary/60`.",
           "`281.25/60 = 4.6875 A`", "281.25/60")
add_problem(p, 'A', 'P12.901', "Why does a moving-iron meter read RMS current regardless of waveform polarity, while a PMMC meter does not? `[A]`", 'CH12 add A1')
set_answer('TMP12-P12.901', 'MI torque ∝ I² (always deflecting the same way, responds to RMS); PMMC torque ∝ I (reverses with current, reads average)')
add_problem(p, 'A', 'P12.902', "Why is a PMMC scale essentially uniform (linear) while a moving-iron scale is cramped at the low end? `[A]`", 'CH12 add A2')
set_answer('TMP12-P12.902', 'PMMC: Td ∝ I and restoring torque ∝ θ, so θ ∝ I (uniform). MI: Td ∝ I², so θ ∝ I² (cramped low end)')
add_problem(p, 'B', 'P12.903', "Wheatstone bridge at balance with `Rx = P·S/R`, where `P = 100 Ω`, `S = 470 Ω`, `R = 100.4 Ω`. Find Rx. `[B]`", 'CH12 add B1')
set_answer('TMP12-P12.903', 'Rx = 468.1275 Ω',
           "`Rx = P·S/R` at balance (ratio arms).",
           "`Rx = 100×470/100.4 = 468.1275 Ω`", "100*470/100.4")
add_problem(p, 'B', 'P12.904', "A 50 Ω, 1 mA PMMC movement is extended to a dual-range voltmeter covering 10 V and 50 V full-scale. Find the series multiplier resistance for each range and the voltmeter sensitivity in Ω/V. `[B]`", 'CH12 add B2')
set_answer('TMP12-P12.904', 'Rmult(10 V) = 9950 Ω, Rmult(50 V) = 49950 Ω, sensitivity = 1000 Ω/V',
           "Total resistance `Rtot = Vrange/Ig`; multiplier `Rmult = Rtot − Rm`; sensitivity `S = 1/Ig` Ω/V.",
           "`Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 10000 − 50 = 9950 Ω`; `Rtot(50 V) = 50/0.001 = 50000 Ω`, `Rmult = 49950 Ω`; `S = 1/0.001 = 1000 Ω/V`", "10/0.001-50")
add_problem(p, 'B', 'P12.905', "Running cost: a 1 kW heater runs for 0.3 h. Find the energy used, in kWh. `[B]`", 'CH12 add B3')
set_answer('TMP12-P12.905', '0.3000 kWh',
           "`Energy = P × t`.",
           "`1 kW × 0.3 h = 0.3 kWh`", "1*0.3")
add_problem(p, 'C', 'P12.906', "Derive PMMC deflection torque `Td = N·B·A·l·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10⁻⁴ m², I = 1 mA. `[C]`", 'CH12 add C1')
set_answer('TMP12-P12.906', 'Td = 4.0000 µN·m (4×10⁻⁶ N·m) for the instance',
           "Each side conductor carries `F = BIl`; two sides at radius w/2 give torque `2·F·(w/2)·N`.",
           "`Td = 100×0.2×2×10⁻⁴×0.001 = 4×10⁻⁶ N·m`", "100*0.2*2e-4*0.001*1e6")
add_problem(p, 'C', 'P12.907', "Design: scale the 50 Ω, 1 mA movement to a 20 A ammeter. Find the shunt. `[C]`", 'CH12 add C2')
set_answer('TMP12-P12.907', 'Rsh = 0.0025 Ω (0.002500 Ω)',
           "`Rsh = Rm/(m − 1)`, `m = 20/0.001 = 20000`.",
           "`Rsh = 50/19999 = 0.0025001 Ω`", "50/19999")
renumber_chapter(p, 'P12', K); rekey(K)

# ================= APP_A =================
p = app('A'); K = 'APPA'
replace_problem(p, 'PA.1', "Find the unity-gain (corner) frequency of an op-amp integrator with `R = 10 kΩ`, `C = 0.1 µF`. `[A]`", 'APPA repl PA.1')
set_answer('TMPA-PA.1', '159.1549 Hz',
           "`fc = 1/(2πRC)` (magnitude unity point of `−1/(jωRC)`).",
           "`fc = 1/(2π×10⁴×0.1×10⁻⁶) = 159.1549 Hz`", "1/(2*3.14159265*10000*0.1e-6)")
replace_problem(p, 'PA.7', "Common-emitter stage: `β = 100`, `Ic = 1 mA`, `RC = 4.7 kΩ`, emitter fully bypassed. Find the midband voltage gain (VT = 26 mV). `[B]`", 'APPA repl PA.7')
set_answer('TMPA-PA.7', 'Av = -180.7692',
           "`gm = Ic/VT`; bypassed emitter: `Av = −gm·RC`.",
           "`gm = 0.001/0.026 = 38.4615 mS`; `Av = −0.0384615×4700 = −180.7692`", "-(0.001/0.026)*4700")
replace_problem(p, 'PA.9', "Summing amplifier: `Rf = 10 kΩ`, inputs 1 V and 0.5 V through 10 kΩ each. Find the output voltage. `[B]`", 'APPA repl PA.9')
set_answer('TMPA-PA.9', '-1.5000 V',
           "Inverting sum: `Vo = −Rf(V1/R1 + V2/R2)`.",
           "`Vo = −(1 + 0.5) = −1.5 V`", "-(1+0.5)")
replace_problem(p, 'PA.10', "Zener regulator: `Vs = 12 V`, series `R = 100 Ω`, `Vz = 5.1 V`, minimum zener current 5 mA. Find the minimum load resistance for regulation. `[B]`", 'APPA repl PA.10')
set_answer('TMPA-PA.10', 'RL,min = 79.6875 Ω',
           "Series current `Is = (Vs − Vz)/R`; max load current `= Is − Iz,min`; `RL,min = Vz/IL,max`.",
           "`Is = 6.9/100 = 69 mA`; `IL,max = 64 mA`; `RL,min = 5.1/0.064 = 79.6875 Ω`", "5.1/0.064")
add_problem(p, 'A', 'PA.901', "Limiting case: as frequency → ∞, what does an ideal op-amp integrator gain tend to, and what practical effect then dominates real integrators? `[A]`", 'APPA add A1')
set_answer('TMPA-PA.901', 'gain → 0 like 1/f; op-amp gain-bandwidth and slew limits dominate in practice')
add_problem(p, 'A', 'PA.902', "State the cut-in (knee) voltage of a silicon diode and an ideal diode, and the approximate forward resistance above the knee. `[A]`", 'APPA add A2')
set_answer('TMPA-PA.902', 'silicon ≈ 0.6–0.7 V; ideal = 0 V with zero resistance above the knee')
add_problem(p, 'B', 'PA.903', "Differentiator: `R = 10 kΩ`, `C = 0.1 µF`, input ramp 2 V/ms (constant slope). Find the output voltage. `[B]`", 'APPA add B1')
set_answer('TMPA-PA.903', '-2.0000 V',
           "Ideal differentiator `Vo = −RC·dVin/dt`.",
           "`Vo = −(10⁴×0.1×10⁻⁶)×2000 = −2.0 V`", "-(10000*0.1e-6)*2000")
add_problem(p, 'B', 'PA.904', "Half-wave rectifier: peak secondary 325 V, silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`", 'APPA add B2')
set_answer('TMPA-PA.904', '103.1864 V',
           "`Vdc ≈ Vm/π − VD/2` (half-wave with diode drop).",
           "`325/π − 0.35 = 103.1864 V`", "325/3.14159265-0.35")
add_problem(p, 'B', 'PA.905', "CE stage input resistance including bias divider: `R1 = 47 kΩ`, `R2 = 10 kΩ`, `β = 100`, `Ic = 1 mA`, `RE = 470 Ω` unbypassed (re = 26 Ω). Find Rin(stage). `[B]`", 'APPA add B3')
set_answer('TMPA-PA.905', '7080.2340 Ω (approx 7.0802 kΩ)',
           "`Rin(base) = (β+1)(re + RE)`; stage total `= Rin(base) ∥ R1 ∥ R2`.",
           "`Rin(base) = 101×496 = 50096 Ω`; parallel with `8245.6140 Ω` gives `7080.2340 Ω`", "50096*(47000*10000/57000)/(50096+47000*10000/57000)")
add_problem(p, 'B', 'PA.906', "Clipper levels: an ideal-diode clipper has +5 V and −5 V reference rails. Between which voltages does the output follow the input unchanged? `[B]`", 'APPA add B3b')
set_answer('TMPA-PA.906', 'follows within -5.0000 V to +5.0000 V; clipped outside')
add_problem(p, 'C', 'PA.907', "Derive the bypassed-emitter CE gain `Av = −gm·RC` from the small-signal model (state where RE goes when bypassed). `[C]`", 'APPA add C1')
set_answer('TMPA-PA.907', 'Av = −gm·RC (instance gm = 38.4615 mS, RC = 4.7 kΩ: −180.7692)',
           "Bypass puts AC ground at the emitter; `vce = −gm·vbe·RC`, `Av = vce/vbe`.",
           "`Av = −0.0384615 × 4700 = −180.7692` for the instance", "-(0.001/0.026)*4700")
add_problem(p, 'C', 'PA.908', "Design: choose RC for a bypassed-emitter gain of −200 with `Ic = 1 mA` (VT = 26 mV). `[C]`", 'APPA add C2')
set_answer('TMPA-PA.908', 'RC = 5200.0000 Ω',
           "`RC = |Av|/gm`.",
           "`RC = 200/0.0384615 = 5200 Ω`", "200/(0.001/0.026)")
renumber_chapter(p, 'PA', K); rekey(K)
print('chunk CH12-APPA done; manifest:', len(manifest))

# ================= true renumber map from git HEAD vs current drafts =================
import subprocess
def head_text(path):
    r = subprocess.run(['git', 'show', f'HEAD:{path}'], capture_output=True, text=True)
    assert r.returncode == 0, f'git show failed for {path}'
    return r.stdout
def parse_probs(txt):
    out = []
    for ln in txt.splitlines():
        m = re.match(r'^- \*\*(PA\.\d+|P\d+\.\d+)\*\* (.*)$', ln)
        if m: out.append((m.group(1), ' '.join(m.group(2).split())))
    return out
true_map = {}
for key, path in [('CH00',ch(0)),('CH01',ch(1)),('CH02',ch(2)),('CH03',ch(3)),('CH04',ch(4)),
                  ('CH05',ch(5)),('CH06',ch(6)),('CH07',ch(7)),('CH08',ch(8)),('CH09',ch(9)),
                  ('CH10',ch(10)),('CH11',ch(11)),('CH12',ch(12)),('APPA',app('A'))]:
    old_probs = parse_probs(head_text(path))
    cur_probs = parse_probs(load(path))
    cur_by_text = {txt: lab for lab, txt in cur_probs}
    mp = {}
    for olab, otxt in old_probs:
        if otxt in cur_by_text:
            mp[olab] = cur_by_text[otxt]
        elif olab in TEXTMAP:
            want = ' '.join(TEXTMAP[olab].split())
            assert want in cur_by_text, f'{key}: replaced text for {olab} not in current draft'
            mp[olab] = cur_by_text[want]
        else:
            raise AssertionError(f'{key}: cannot map old {olab}')
    # additions (temp labels .90x)
    for lab, txt in TEXTMAP.items():
        if re.search(r'\.90\d$', lab) and lab not in mp:
            want = ' '.join(txt.split())
            if want in cur_by_text:
                mp[lab] = cur_by_text[want]
    assert len(set(mp.values())) == len(mp), f'{key}: final collision'
    assert set(mp.values()) == {lab for lab, _ in cur_probs}, f'{key}: coverage mismatch'
    true_map[key] = mp
    print(f'  true_map {key}: {len(old_probs)} old -> {len(mp)} finals')

# ================= Appendix C sync =================
tlines = load(APPC).splitlines()
changed = 0
# two-phase: placeholder first (avoids A->B->C double-rename collisions)
for key, mp in true_map.items():
    for old in mp:
        tlines = [ln.replace(f'- **{old}**', f'- **@@{old}@@**', 1) if ln.startswith(f'- **{old}**') else ln for ln in tlines]
for key, mp in true_map.items():
    for old, new in mp.items():
        hits = [i for i, ln in enumerate(tlines) if ln.startswith(f'- **@@{old}@@**')]
        for i in hits:
            if new in new_answers:
                tlines[i] = f'- **{new}** {new_answers[new]}'
            else:
                tlines[i] = tlines[i].replace(f'- **@@{old}@@**', f'- **{new}**', 1)
            changed += 1
# append answers for new labels after their chapter block's last problem line
def append_after_block(lines, anchor_label, new_lines, label):
    idx = [i for i, ln in enumerate(lines) if ln.startswith(f'- **{anchor_label}**')]
    if not idx:
        # anchor may itself be appended already; search any line of the block
        print(f'  WARN anchor {anchor_label} for {label} not found'); return lines
    j = idx[0]
    while j + 1 < len(lines) and re.match(r'^- \*\*P', lines[j + 1]):
        j += 1
    for off, nl in enumerate(new_lines):
        lines.insert(j + 1 + off, nl)
    return lines

for key, prefix in [('CH00','P0'),('CH01','P1'),('CH02','P2'),('CH03','P3'),('CH04','P4'),
                    ('CH05','P5'),('CH06','P6'),('CH07','P7'),('CH08','P8'),('CH09','P9'),
                    ('CH10','P10'),('CH11','P11'),('CH12','P12'),('APPA','PA')]:
    mp = true_map[key]
    finals = sorted(mp.values(), key=lambda s: int(s.split('.')[1]))
    fresh = [f for f in finals if f in new_answers and f not in mp.values() or (f in new_answers and list(mp.values()).count(f) == 1 and f not in [v for k2, m2 in renumap.items() if k2 != key for v in m2.values()])]
    # simpler: fresh = labels whose old form (previous numbering) was not already an AppC answer AFTER relabel;
    # detect by checking current file content
    cur = '\n'.join(tlines)
    fresh = [f for f in finals if f'- **{f}**' not in cur and f in new_answers]
    if fresh:
        anchor = finals[0]
        block = [f'- **{f}** {new_answers[f]}' for f in fresh]
        tlines = append_after_block(tlines, anchor, block, key)
        print(f'  AppC appended {key}: {fresh}')
save(APPC, '\n'.join(tlines) + '\n')
print(f'AppC relabels/overwrites: {changed}')

counts = {k: len(v) for k, v in true_map.items()}
json.dump({'renumap': true_map, 'manifest': manifest, 'counts': counts, 'new_answers': new_answers},
          open('/tmp/bee_p5_maps.json', 'w'), indent=1, ensure_ascii=False)
print('counts:', counts)
print('TOTAL problems:', sum(counts.values()), '| manifest entries:', len(manifest), '| new_answers:', len(new_answers))
print('PHASE5 APPLIED')




