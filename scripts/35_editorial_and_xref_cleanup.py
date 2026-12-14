"""Final editorial, formula-consistency, cross-reference and typography
cleanup of Fundamentals of Electrical Engineering (canonical sources only).

Edits 05_MANUSCRIPT_DRAFTS/*.md plus the generator strings in
scripts/18_expand_appendix_c.py, scripts/31_problems_rebuild.py and
scripts/32_appc_regen.py that feed Appendix C. Build artifacts
(08_FINAL_BOOK_BUILD/*) are never edited directly; rerun scripts 13, 11,
22 and 35_build_complete_md to propagate.

Cross-reference targets in the task are PRINT numbers (after script13
renumbering). Draft text below therefore uses DRAFT-old labels whose
first occurrence maps to the required print number (e.g. draft
"Worked Example 5.11" in CH05 prints as 5.9). Three duplicate draft
labels are renamed to fresh unused labels so their print numbers become
addressable: CH03 pos14 3.7->3.14 (print 3.14), CH05 pos11 5.9->5.12
(print 5.11), CH08 pos9 8.7->8.20 (print 8.9).

Values verified in SymPy beforehand (/tmp/bee_editorial_verify.py):
two-wattmeter tanphi identity (symbolic residual 0), Ex6.12 ratio,
CH12 Rsh=50/9999=0.0050005 and Psh=0.50 W, CH07 permeance sum 8.3333e-6
<-> 120000, CH07 L=N^2/Rgap=0.0251327 H, P11.17 steps=200, P7.14=0.11 H,
P5.14 BW=31.831 Hz, P8.14/15 from P8.9 losses.

Strictly idempotent: every edit is guarded by its replacement text;
a second run applies 0 changes.
"""
import glob
import math
import re

D = '05_MANUSCRIPT_DRAFTS'


def ch(n):
    return glob.glob(f'{D}/CH{n:02d}*.md')[0]


def app(x):
    return glob.glob(f'{D}/APP_{x}*.md')[0]


def load(p):
    return open(p, encoding='utf-8').read()


def save(p, t):
    open(p, 'w', encoding='utf-8').write(t)


applied = []


def rep(path, old, new, label, expect=1):
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c == expect, f'{label}: anchor count {c} != {expect}'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


def rep_all(path, old, new, label):
    """Replace every occurrence; expect is discovered (<-> idempotent)."""
    t = load(path)
    if new in t and old not in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c >= 1, f'{label}: anchor missing'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


# ---------------- Phase 1.1: CH04 phasor convention sentence ----------------
p = ch(4)
rep(p,
    "Convention lock for this book: phasors below are RMS phasors unless a peak value is written explicitly; the reference direction (current leaving the positive terminal, cosine reference) is fixed in Section 4.0 and never changes mid-example.",
    "Convention lock for this book: phasors in Chapter 4 onward are RMS phasors unless peak Vm is explicitly declared, following the passive sign convention (current entering the positive terminal of a passive load).",
    '4.3 phasor convention')

# ---------------- Phase 1.2: CH02 test-source method (4 locations + recipe) --
p = ch(2)
rep(p,
    "Then `Rth = V_oc / I_sc` is the safe general definition.\n`I_sc` is the short-circuit current at the terminals.",
    "Here `I_sc` is the short-circuit current at the terminals. The general method is the external test source: deactivate the independent sources, leave any dependent sources active, apply a test voltage `vtest` at the terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The ratio `Rth = V_oc/I_sc` works only while independent sources remain active in the circuit.",
    '2.2.1 test-source general definition')
rep(p,
    "Step three: find `Rth` by deactivation, or by `V_oc/I_sc` when dependent sources block deactivation.",
    "Step three: find `Rth` by deactivation, or by the external test-source method (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when dependent sources block deactivation. (`V_oc/I_sc` works only while independent sources remain active.)",
    '2.2.2 recipe test-source')
rep(p,
    "| Dependent sources present | Nodal or mesh, then `V_oc/I_sc` if Thevenin needed |",
    "| Dependent sources present | Nodal or mesh, then test-source `Rth = vtest/itest` if Thevenin needed |",
    '2.9 table test-source')
rep(p,
    "- **Thevenin resistance by deactivation with dependent sources.** Use `V_oc/I_sc`.",
    "- **Thevenin resistance by deactivation with dependent sources.** Use the external test source (`Rth = vtest/itest`); `V_oc/I_sc` works only while independent sources remain active.",
    '2.10.5 clinic test-source')
rep(p,
    "- Dependent sources stay alive in every theorem. Use `Rth = V_oc/I_sc` when deactivation fails.",
    "- Dependent sources stay alive in every theorem. Use the external test source (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when deactivation fails; `Rth = V_oc/I_sc` works only while independent sources remain active.",
    '2.11 summary test-source')

# ---------------- Phase 1.3: CH06 two-wattmeter sign ----------------
p = ch(6)
rep(p,
    "- Two wattmeters: sum is power; `tan φ = √3(W1-W2)/(W1+W2)`.",
    "- Two wattmeters: sum is power; `tan φ = √3(W2 - W1)/(W1 + W2)`.",
    '6.8 summary tanphi sign')
rep(p,
    "`(W1 − W2)/(W1 + W2) = 10602.255/17107.4658 = 0.6197 = tanφ`",
    "`√3·(W2 − W1)/(W1 + W2) = √3 × 6121.2148 / 17107.4658 = 0.6197 = tanφ`",
    'Ex6.12 engineering check sqrt3')
# same formula consistency in AppB / AppC formula lists
rep(app('B'),
    "`tan φ = √3(W1-W2)/(W1+W2)`",
    "`tan φ = √3(W2-W1)/(W1+W2)`",
    'AppB wattmeter tanphi')
rep(app('C'),
    "`tan(phi)=sqrt(3)(W1-W2)/(W1+W2)`",
    "`tan(phi)=sqrt(3)(W2-W1)/(W1+W2)`",
    'AppC wattmeter tanphi')

# ---------------- Phase 1.4: CH11 stepper summary ----------------
rep(ch(11),
    "- Stepper step angle: `360/(teeth × phases)`.",
    "- Stepper step angle: VR/unipolar `360°/(m·Nr)`; bipolar hybrid `360°/(2·m·Nr)`.",
    '11.5 stepper formulas')

# ---------------- Phase 1.5: CH01 summary magnetic bullets out ----------------
p = ch(1)
t = load(p)
old_bullets = ("- `F = Ni`, `Φ = F/R_m`, `B = Φ/A`, `H = Ni/l`.\n"
               "- Induced emf opposes the flux change that caused it (Lenz).\n")
if old_bullets in t:
    assert t.count(old_bullets) == 1
    save(p, t.replace(old_bullets, ""))
    applied.append('1.9 summary magnetic bullets removed')
    print('  applied: 1.9 summary magnetic bullets removed')
else:
    print('  skip (done): 1.9 summary magnetic bullets removed')

# ---------------- Phase 1.6: CH08 P8.13 Heq -> Req ----------------
rep(ch(8),
    "Find Zeq, Heq, Xeq and %Z.",
    "Find Zeq, Req, Xeq and %Z.",
    'P8.13 problem Req')
rep_all(app('C'), "Heq", "Req", 'AppC P8.13 Heq->Req (draft)')
rep_all('scripts/18_expand_appendix_c.py', "Heq", "Req",
        'script18 P8.13 Heq->Req')
for old, new, lab in [
    ("Find Zeq, Heq, Xeq and %Z.", "Find Zeq, Req, Xeq and %Z.", 'script31 P8.13 problem'),
    ("'Zeq = 4.0000 Ω, Heq = 3.2000 Ω, Xeq = 2.4000 Ω; %Z = 5.0000%'",
     "'Zeq = 4.0000 Ω, Req = 3.2000 Ω, Xeq = 2.4000 Ω; %Z = 5.0000%'", 'script31 P8.13 answer'),
    ("`Heq = Psc/Isc²`; `Xeq = √(Zeq² − Heq²)`",
     "`Req = Psc/Isc²`; `Xeq = √(Zeq² − Req²)`", 'script31 P8.13 formula'),
    ("`Heq = 80/25 = 3.2 Ω`", "`Req = 80/25 = 3.2 Ω`", 'script31 P8.13 subst'),
]:
    rep('scripts/31_problems_rebuild.py', old, new, lab)
# keep the /tmp rigor manifest consistent if present (numbers unchanged)
try:
    import json
    mp = '/tmp/bee_p5_maps.json'
    maps = json.load(open(mp))
    ent = maps.get('manifest', {}).get('P8.13')
    if ent and 'Heq' in str(ent):
        for k in ent:
            if isinstance(ent[k], str):
                ent[k] = ent[k].replace('Heq', 'Req')
        json.dump(maps, open(mp, 'w'), indent=1, ensure_ascii=False)
        applied.append('P8.13 manifest Heq->Req')
        print('  applied: P8.13 manifest Heq->Req')
except FileNotFoundError:
    pass

# ---------------- Phase 1.7: CH07 permeance viewpoint ----------------
rep(ch(7),
    "Permeance `℘ = 1/ℛ` parallels-add like conductance. The parallel-pair calculation: permeances `5.0000 µH`-class units (1/200000 = 5.0000×10⁻⁶ Wb/A-t) sum to `8.3333×10⁻⁶`, inverting to the 120000 equivalent.",
    "Permeance `℘ = 1/ℛ` parallels-add like conductance. The P7.3 parallel pair (`ℛ1 = 200000`, `ℛ2 = 300000 A-t/Wb`): permeances `5.0000 µWb/A-t` (1/200000 = 5.0000×10⁻⁶ Wb/A-t) and `3.3333×10⁻⁶ Wb/A-t` (1/300000) sum to `8.3333×10⁻⁶ Wb/A-t`, inverting to the 120000 A-t/Wb equivalent.",
    '7.7.22 permeance units + P7.3 reconciliation')

# ---------------- Phase 2.1: CH04 Drill 0.2 -> Worked Drill 0.1 ----------------
rep(ch(4), "(Drill 0.2 pattern)", "(Worked Drill 0.1 pattern)",
    '4.8.13 drill 0.1')

# ---------------- Phase 2.2: CH01 section renumber 1.8/1.9/1.10 -> 1.7/1.8/1.9
p = ch(1)
rep(p, "## 1.10 Problems", "## 1.9 Problems", '1.10->1.9 problems heading')
rep(p, "## 1.9 Chapter summary", "## 1.8 Chapter summary",
    '1.9->1.8 summary heading')
for i in range(1, 12):
    rep(p, f"### 1.8.{i} ", f"### 1.7.{i} ", f'1.8.{i}->1.7.{i} heading')
rep(p, "## 1.8 Deep dives", "## 1.7 Deep dives", '1.8->1.7 deep dives heading')

# ---------------- Phase 2.3: CH01 1.7.10 wire-resistance ref ----------------
rep(ch(1),
    "Worked Example 0.18 quantified wire resistance.",
    "Worked Example 1.3 quantified wire resistance.",
    '1.7.10 wire resistance ref')
# guard: no stale Section 1.8/1.9/1.10 references anywhere in drafts
for f in sorted(glob.glob(f'{D}/*.md')):
    bad = re.findall(r'Section 1\.(?:8|9|10)\b', load(f))
    assert not bad, f'stale 1.x section ref in {f}: {bad}'

# ---------------- Phase 2.4/2.5: CH02 Ex2.13 prefix + Ex2.14 sections ----------
p = ch(2)
rep(p,
    "**Problem:** Take the Example 2.5 network: 12 V source behind 6 Ω, terminal pair across a 4 Ω resistor to ground. Thevenin values were `Vth = 4.80 V`, `Rth = 2.40 Ω`. Find the Norton equivalent at the terminals.",
    "**Problem:** 12 V source behind 6 Ω, terminal pair across a 4 Ω resistor to ground. Thevenin values are `Vth = 4.80 V`, `Rth = 2.40 Ω`. Find the Norton equivalent at the terminals.",
    'Ex2.14 direct circuit statement')
rep(p,
    "Power balance verification (Section 2.6 extended study)",
    "Power balance verification (Section 2.8; Section 2.10.2)",
    'Ex2.14 power-balance sections')

# ---------------- Phase 2.6: CH03 Example 3.11( print) -> 3.14 -----------------
# duplicate draft 3.7 (energising a coil, print 3.14) renamed to fresh 3.14
p = ch(3)
rep(p, "**Worked Example 3.7 — energising a coil.**",
    "**Worked Example 3.14 — energising a coil.**",
    'CH03 dup 3.7 definition -> 3.14')
rep(p,
    "starting from the 10 A steady current under 100 V of Example 3.7:",
    "starting from the 10 A steady current under 100 V of Worked Example 3.14:",
    '3.6.13 energising-coil ref')

# ---------------- Phase 2.7/2.8: CH04 refs ----------------
p = ch(4)
rep(p, "(For the 325 V peak of Section 4.2, use 229.81 V.)",
    "(For the 325 V peak of Worked Example 0.2, use 229.81 V.)",
    'Ex4.11 325V peak ref')
rep(p, "Reactance `XC = 318.3099 Ω` (Example 4.6).",
    "Reactance `XC = 318.3099 Ω`.", 'Ex4.15 problem ref removed')
rep(p, "Series connection with resistance (Example 4.6) rotated",
    "Series connection with resistance rotated",
    'Ex4.15 check ref removed')

# ---------------- Phase 2.9-2.12: CH05 refs ----------------
p = ch(5)
rep(p, "The impedance values of Worked Example 5.8 convert to decibels",
    "The impedance values of Worked Example 5.6 convert to decibels",
    '5.6.3 impedance-values ref (print 5.6)')
rep_all(p, "Series branch of Example 5.5:", "Series branch of Worked Example 5.9:",
        'Ex5.10/5.14 series-branch ref (print 5.8)')
rep(p,
    "**Problem:** Same branch at resonance (pure 10 Ω) driven by 100 V.",
    "**Problem:** Series branch of Worked Example 5.9 at resonance (pure 10 Ω) driven by 100 V.",
    'Ex5.13 hundred-volt branch ref (print 5.8)')
# duplicate draft 5.9 (parallel tank line current, print 5.11) -> fresh 5.12
rep(p, "**Worked Example 5.9 — parallel tank line current.**",
    "**Worked Example 5.12 — parallel tank line current.**",
    'CH05 dup 5.9 definition -> 5.12')
rep(p, "**Problem:** Tank of Example 5.7: dynamic resistance",
    "**Problem:** Tank of Worked Example 5.11: dynamic resistance",
    'Ex5.11 tank ref (print 5.9)')
rep(p, "**Worked Example 5.10 — branch current in the Example 5.7 tank.**",
    "**Worked Example 5.10 — branch current in the Worked Example 5.11 tank.**",
    'Ex5.12 tank header ref (print 5.9)')
rep(p, "`230/394.7841 = 0.5826 A` (Example 5.9).",
    "`230/394.7841 = 0.5826 A` (Worked Example 5.12).",
    'Ex5.12 step2 ref (print 5.11)')
rep(p, "For the circuit of P5.5 and P5.6 taken together, find resonant bandwidth.",
    "For the circuit of P5.8, find resonant bandwidth.", 'P5.14 circuit ref')
rep(p, "Comment on the LC product versus P5.5.",
    "Comment on the LC product versus P5.3.", 'P5.16 LC-product ref')
# AppC/generator consistency for P5.14 / P5.16 (answers unchanged)
rep_all(app('C'), "using P5.5 resonant frequency and P5.6 quality factor",
        "using the P5.8 resonant frequency and quality factor",
        'AppC P5.14 formula ref')
rep_all('scripts/18_expand_appendix_c.py',
        "using P5.5 resonant frequency and P5.6 quality factor",
        "using the P5.8 resonant frequency and quality factor",
        'script18 P5.14 formula ref')
rep_all(app('C'), "as P5.5", "as P5.3", 'AppC P5.16 LC ref')
rep_all(app('C'), "with P5.5", "with P5.3", 'AppC P5.16 formula LC ref')
rep_all('scripts/18_expand_appendix_c.py', "as P5.5", "as P5.3",
        'script18 P5.16 LC ref')
rep_all('scripts/18_expand_appendix_c.py', "with P5.5", "with P5.3",
        'script18 P5.16 formula LC ref')

# ---------------- Phase 2.13: CH06 star-load refs ----------------
p = ch(6)
rep(p,
    "4. Star reconnection of identical impedances drops total power to one-third (6400 W, Example 6.12 at 415 V scaled): connection is a power decision, not wiring taste.",
    "4. Star reconnection of identical impedances drops total power to one-third: star at 400 V yields `6400 W` (Worked Example 6.6), while star at 415 V yields `6889 W` as in Worked Example 6.16. Connection is a power decision, not wiring taste.",
    'Ex6.11 step4 star 400/415 note (print 6.7/6.13)')
rep_all(p, "Star load of Example 6.12 (415 V, per-phase 16 + j12 Ω)",
        "Star load of Worked Example 6.6 (per-phase 16 + j12 Ω) at 415 V",
        'Ex6.13 star-load ref (print 6.7)')
rep(p, "Matches Examples 6.6/6.12 line-formula results.",
    "Matches the Worked Example 6.6 line-formula result scaled to 415 V.",
    'Ex6.13 check line-formula ref')

# ---------------- Phase 2.14/2.15: CH07 ----------------
p = ch(7)
rep(p,
    "**Problem:** Series path of Examples 7.9/7.16 carries Φ = 0.001 Wb. Suppose pole area `A = 5×10⁻⁴ m²` (Example 7.6 core). Find the flux density B and judge saturation against the knee.",
    "**Problem:** Series path of Worked Example 7.6 carries Φ = 0.001 Wb. Suppose pole area `A = 5×10⁻⁴ m²` (the Worked Example 7.6 core: `N = 200` turns, 1 mm air gap). Find the flux density B and judge saturation against the knee.",
    'Ex7.13 problem ref (print 7.9, /7.16 removed)')
rep(p,
    "2. Electrical steel saturates near 1.8–2.0 T: this operating point sits at the knee. The linear inductance `L = 0.125 H` from the series-reluctance calculation overstates incremental inductance here.",
    "2. Electrical steel saturates near 1.8–2.0 T: this operating point sits at the knee. The core's linear inductance, computed explicitly as `L = N²/ℛtot = 200²/1.5915×10⁶ = 0.0251 H` (gap reluctance `ℛgap = 10⁻³/(4π×10⁻⁷ × 5×10⁻⁴) = 1.5915×10⁶ A-t/Wb`, iron path neglected as in Worked Example 7.6), overstates incremental inductance here.",
    'Ex7.13 explicit L from core data')
rep(p, "For P7.5 coils in series opposition", "For P7.4 coils in series opposition",
    'P7.14 coils ref')
rep_all(app('C'), "with M from P7.5", "with L1, L2, M from P7.4",
        'AppC P7.14 formula ref')
rep_all(app('C'), "`L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`",
        "`L = 0.1 + 0.05 − 2 × 0.02 = 0.11 H`", 'AppC P7.14 subst data')
rep_all('scripts/18_expand_appendix_c.py', "with M from P7.5",
        "with L1, L2, M from P7.4", 'script18 P7.14 formula ref')
rep_all('scripts/18_expand_appendix_c.py', "'`L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`'",
        "'`L = 0.1 + 0.05 − 2 × 0.02 = 0.11 H`'", 'script18 P7.14 subst data')
rep_all('scripts/18_expand_appendix_c.py', "'0.2+0.45-2*0.27'",
        "'0.1+0.05-2*0.02'", 'script18 P7.14 expr')

# ---------------- Phase 2.16/2.17: CH08 ----------------
p = ch(8)
rep(p, "For P8.6 losses, find load fraction", "For P8.9 losses, find load fraction",
    'P8.14 losses ref')
rep(p, "For P8.6 at pf 0.9, find maximum efficiency",
    "For P8.9 at pf 0.9, find maximum efficiency", 'P8.15 pf ref')
rep_all(app('C'), "At x from P8.7, output", "At the optimum x from P8.14, output",
        'AppC P8.15 optimum ref')
rep_all('scripts/18_expand_appendix_c.py', "At x from P8.7, output",
        "At the optimum x from P8.14, output", 'script18 P8.15 optimum ref')
# duplicate draft 8.7 (separations, print 8.9) -> fresh 8.20
rep(p, "**Worked Example 8.7 — separations from nameplate tests.**",
    "**Worked Example 8.20 — separations from nameplate tests.**",
    'CH08 dup 8.7 definition -> 8.20')
rep(p, "**Problem:** Unit of Examples 8.7-8.8: core loss 120 W constant",
    "**Problem:** Unit of Worked Examples 8.20-8.8: core loss 120 W constant",
    'Ex8.13 unit ref (print 8.9-8.10)')
rep(p, "**Problem:** Unit of Examples 8.7–8.20: core loss 120 W on a 4000 VA rating.",
    "**Problem:** Unit of Worked Examples 8.20–8.8: core loss 120 W on a 4000 VA rating.",
    'Ex8.16 unit ref (print 8.9-8.10)')

# ---------------- Phase 2.18: CH09 shunt-motor ref ----------------
rep_all(ch(9), "Example 9.13", "Worked Example 9.17",
        'Ex9.12 shunt-motor refs (print 9.6)')

# ---------------- Phase 2.19: CH10 ----------------
p = ch(10)
rep(p,
    "5. Compare Example 10.9 (20 kW, s = 0.05): rotor heating doubled by both Pg and s growth. Thermal design follows the product.",
    "5. Rotor heating grows with both Pg and s together (a 20 kW drive at s = 0.05 would dissipate `0.05 × 20000 = 1000 W` in the rotor, against 600 W here). Thermal design follows the product.",
    'Ex10.9 step5 phantom ref removed')
rep(p, "(Example 10.9 pattern)", "(Worked Example 10.3 pattern)",
    'Ex10.10 step2 pattern ref (print 10.3)')

# ---------------- Phase 2.20: CH11 P11.17 ----------------
rep(ch(11), "For P11.9, find steps per revolution.",
    "For P11.11, find steps per revolution.", 'P11.17 steps ref')
rep_all(app('C'), "500.0 steps/rev", "200.0 steps/rev", 'AppC P11.17 answer')
rep_all(app('C'), "from P11.9", "from P11.11", 'AppC P11.17 formula ref')
rep_all(app('C'), "`360/0.72 = 200.0 steps/rev`",
        "`360/1.8 = 200.0 steps/rev`", 'AppC P11.17 subst')
rep_all('scripts/18_expand_appendix_c.py', "from P11.9", "from P11.11",
        'script18 P11.17 formula ref')
rep_all('scripts/18_expand_appendix_c.py', "'`360/0.72 = 500.0 steps/rev`'",
        "'`360/1.8 = 200.0 steps/rev`'", 'script18 P11.17 subst')
rep_all('scripts/18_expand_appendix_c.py', "'360/0.72'", "'360/1.8'",
        'script18 P11.17 expr')
rep('scripts/32_appc_regen.py', "'P11.17': '500.0 steps/rev'",
    "'P11.17': '200.0 steps/rev'", 'script32 P11.17 answer fix')

# ---------------- Phase 2.21: CH12 ----------------
p = ch(12)
rep(p, "(Chapter 1, Section 12.5)", "(Chapter 1, Section 1.7.15; Section 12.4)",
    '12.7.2 feeder ref')
rep(p, "**Problem:** Movement: `I_m = 1 mA`, `R_m = 100 Ω`. Desired range: 10 A. Find the shunt resistance for a 10 A range.",
    "**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 10 A. Find the shunt resistance for a 10 A range.",
    'Ex12.1 movement 50 ohm')
rep(p, "1. `R_sh = 0.001 × 100/(10 - 0.001) = 0.010001 Ω`.",
    "1. `R_sh = 0.001 × 50/(10 - 0.001) = 0.0050005 Ω` (= 50/9999 Ω).",
    'Ex12.1 shunt value')
rep(p, "2. About ten milliohms carries 9.999 A of the 10 A.",
    "2. About five milliohms carries 9.999 A of the 10 A (shunt dissipation `9.999² × 0.0050005 ≈ 0.50 W` at full scale).",
    'Ex12.1 milliohms + dissipation')

# ---------------- Phase 3.1: split side-by-side fenced equations ----------------
FENCE_SPLITS = [
    (0, "a = M cos θ        b = M sin θ",
     ["a = M cos θ", "b = M sin θ"]),
    (0, "x = (c1 b2 - c2 b1) / D        y = (a1 c2 - a2 c1) / D",
     ["x = (c1 b2 - c2 b1) / D", "y = (a1 c2 - a2 c1) / D"]),
    (1, "i = dq/dt        q = ∫ i dt",
     ["i = dq/dt", "q = ∫ i dt"]),
    (1, "G_eq = G1 + G2 + G3 + ...        1/R_eq = 1/R1 + 1/R2 + ...",
     ["G_eq = G1 + G2 + G3 + ...", "1/R_eq = 1/R1 + 1/R2 + ..."]),
    (3, "v_C(t) = Vs (1 - e^(-t/T))        i_C(t) = (Vs/R) e^(-t/T)",
     ["v_C(t) = Vs (1 - e^(-t/T))", "i_C(t) = (Vs/R) e^(-t/T)"]),
    (3, "v_C(t) = V0 e^(-t/T)        T = RC",
     ["v_C(t) = V0 e^(-t/T)", "T = RC"]),
    (3, "α = R/(2L)        ω0 = 1/√(LC)        ωd = √(ω0² - α²)  when α < ω0",
     ["α = R/(2L)", "ω0 = 1/√(LC)", "ωd = √(ω0² - α²)  when α < ω0"]),
    (4, "inductor     Z = jωL = jX_L          X_L = ωL = 2πfL",
     ["inductor     Z = jωL = jX_L", "X_L = ωL = 2πfL"]),
    (4, "capacitor    Z = 1/(jωC) = -jX_C     X_C = 1/(ωC) = 1/(2πfC)",
     ["capacitor    Z = 1/(jωC) = -jX_C", "X_C = 1/(ωC) = 1/(2πfC)"]),
    (4, "Z = R + j(X_L - X_C)        |Z| = √(R² + (X_L - X_C)²)        φ = tan^-1((X_L - X_C)/R)",
     ["Z = R + j(X_L - X_C)", "|Z| = √(R² + (X_L - X_C)²)", "φ = tan^-1((X_L - X_C)/R)"]),
    (5, "ω0 = 1/√(LC)        f0 = 1/(2π√(LC))",
     ["ω0 = 1/√(LC)", "f0 = 1/(2π√(LC))"]),
    (5, "BW = f0 / Q = R/(2πL)        in hertz",
     ["BW = f0 / Q = R/(2πL)", "in hertz"]),
    (6, "V_line = √3 × V_phase        I_line = I_phase",
     ["V_line = √3 × V_phase", "I_line = I_phase"]),
    (6, "V_line = V_phase        I_line = √3 × I_phase",
     ["V_line = V_phase", "I_line = √3 × I_phase"]),
    (6, "Q = √3 V_L I_L sin φ        S = √3 V_L I_L",
     ["Q = √3 V_L I_L sin φ", "S = √3 V_L I_L"]),
    (6, "Solve: W2 = (6400 + 2771.2813)/2 = 4585.6406 W; W1 = 6400 − 4585.6406 = 1814.3594 W",
     ["Solve: W2 = (6400 + 2771.2813)/2 = 4585.6406 W", "W1 = 6400 − 4585.6406 = 1814.3594 W"]),
    (6, "Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3403 W; W1 = 17107.4658 − 11614.3403 = 5493.1255 W",
     ["Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3403 W", "W1 = 17107.4658 − 11614.3403 = 5493.1255 W"]),
    (7, "B = μ H        μ = μ0 μr        μ0 = 4π × 10^-7 H/m",
     ["B = μ H", "μ = μ0 μr", "μ0 = 4π × 10^-7 H/m"]),
    (7, "R_m = l/(μ A)        F = Φ R_m        permeance P_m = 1/R_m",
     ["R_m = l/(μ A)", "F = Φ R_m", "permeance P_m = 1/R_m"]),
    (8, "I0² = Im² + Iw²        Pc = V × Iw",
     ["I0² = Im² + Iw²", "Pc = V × Iw"]),
    (8, "η = P_out / (P_out + P_core + P_cu)        P_cu(x) = x² × P_cu_full-load",
     ["η = P_out / (P_out + P_core + P_cu)", "P_cu(x) = x² × P_cu_full-load"]),
    (8, "x² P_cu,FL = P_core        x = √(P_core / P_cu,FL)",
     ["x² P_cu,FL = P_core", "x = √(P_core / P_cu,FL)"]),
    (9, "V = E_b + I_a R_a        I_a = (V - E_b)/R_a",
     ["V = E_b + I_a R_a", "I_a = (V - E_b)/R_a"]),
    (10, "s = (n_s - n_r)/n_s        f_r = s × f",
     ["s = (n_s - n_r)/n_s", "f_r = s × f"]),
    (11, "f = P N / 120        alternatively N = 120 f / P",
     ["f = P N / 120", "alternatively N = 120 f / P"]),
    (12, "R1/R2 = R3/Rx   so   Rx = R2·R3/R1",
     ["R1/R2 = R3/Rx", "so Rx = R2·R3/R1"]),
]
for cn, old, newlines in FENCE_SPLITS:
    rep(ch(cn), old, "\n".join(newlines), f'CH{cn:02d} fence split: {old[:40]}...')

# ---------------- Phase 3.2: strip literal ** inside backticks/fences ---------
def strip_backtick_bold(text):
    out, inf, changed = [], False, 0
    for ln in text.splitlines():
        if ln.lstrip().startswith('```'):
            inf = not inf
            out.append(ln)
            continue
        if inf:
            if '**' in ln:
                changed += ln.count('**')
                ln = ln.replace('**', '')
            out.append(ln)
            continue
        def _sub(m):
            return '`' + m.group(1).replace('**', '') + '`'
        nl = re.sub(r'`([^`]*)`', _sub, ln)
        changed += (ln.count('**') - nl.count('**'))
        out.append(nl)
    return out, changed


for f in sorted(glob.glob(f'{D}/*.md')):
    t = load(f)
    lines, cnt = strip_backtick_bold(t)
    if cnt:
        save(f, "\n".join(lines) + "\n")
        applied.append(f'{f.split("/")[-1]} ** stripped x{cnt}')
        print(f'  applied: {f.split("/")[-1]} literal ** stripped (x{cnt})')

# ---------------- Phase 3.3: capitalization ----------------
rep(ch(5),
    "series-compensated transmission lines cancel line reactance",
    "Series-compensated transmission lines cancel line reactance",
    '5.6.18 Series-compensated capitalization')

# ---------------- final guards ----------------
for f in sorted(glob.glob(f'{D}/*.md')):
    t = load(f)
    for m in re.finditer(r'`([^`\n]*)`', t):
        assert '**' not in m.group(1), f'literal ** in backticks remains: {f}'
    assert 'Heq' not in t, f'Heq remains in {f}'
assert 'Heq' not in load('scripts/18_expand_appendix_c.py')
assert 'Heq' not in load('scripts/31_problems_rebuild.py')
assert math.isclose(50 / 9999, 0.0050005, abs_tol=1e-9)

print(f'\nEDITORIAL CLEANUP applied {len(applied)} edits')
for a in applied:
    print(' -', a)
if len(applied) < 20:
    print('NOTE: fewer than 20 edits applied (expected on idempotent reruns)')




