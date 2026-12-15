#!/usr/bin/env python3
"""103a: ASCII schematics+Plan for CH00, CH07, CH08, CH09 worked examples lacking them."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
SCH = {
"0.1": ("capacitor marking 4700 pF -> microfarads\nladder: pF ->(÷1000) nF ->(÷1000) µF",
        "Plan: climb the prefix ladder pF→nF→µF, dividing by 1000 each step."),
"0.2": ("sine wave peak ±Vm, Indian mains 230 V rms\nv(t) = Vm·cos(ωt), Vm = √2 × Vrms",
        "Plan: peak is √2 times the rms quote for a sinusoid."),
"0.3": ("power P = V·I: dimensions [V]=kg·m²/(A·s³), [I]=A\nproduct: kg·m²/s³ = joule/second = watt ✓",
        "Plan: multiply standard dimension sets and compare with watt."),
"0.4": ("w_L = ½Li² and w_C = ½Cv² as dimension expressions\n[L]=kg·m²/(A²·s²), [C]=A²·s⁴/(kg·m²) -> both give kg·m²/s² = joule",
        "Plan: check each formula's dimensions separately, then numerically."),
"0.5": ("Argand sketch: 100∠30° in Quadrant I (a>0, b>0)\nrectangular: a = 100cos30°, b = 100sin30°",
        "Plan: project the polar phasor onto real/imaginary axes."),
"0.6": ("two phasors added tip-to-tail: 3∠50° + 4∠−30°\nconvert both to rectangular, add components",
        "Plan: phasors add in rectangular form only."),
"0.7": ("(2+3j) × (1−j): expand as complex arithmetic\nor convert both to polar, multiply magnitudes, add angles",
        "Plan: polar multiplication is magnitude×magnitude, angle+angle."),
"0.8": ("reciprocal of (3+j4): multiply top and bottom by conjugate (3−j4)\ndenominator becomes 3²+4² = 25 (real)",
        "Plan: rationalise with the conjugate to get a real denominator."),
"0.9": ("v(t) = 50 sin(ωt + 30°) -> cosine reference: sin(x) = cos(x − 90°)\nlocked form: 50·cos(ωt − 60°), RMS phasor 35.4∠−60° V",
        "Plan: shift sine to cosine by −90°, then read off the phasor."),
"0.10": ("two lines: 3x + 2y = 12 and x + 4y = 12\nCramer: x = Dx/D, y = Dy/D with D = 3·4 − 2·1",
        "Plan: 2×2 determinants, then divide."),
"0.12": ("v(t) = 5 sin(20t): derivative is a cosine scaled by 20\nslope at t = 0.1 s from dv/dt = 100·cos(20t)",
        "Plan: differentiate termwise; 20t = 2 rad at t = 0.1 s."),
"0.13": ("integral of 4cos(10t) from 0 to 0.5: antiderivative (4/10)sin(10t)\nevaluate sin(5) − sin(0) at the limits",
        "Plan: antiderivative first, limits second."),
"0.14": ("i(t) = 2e^(−t) A for t ≥ 0: charge = ∫₀^∞ i dt\narea under the decaying exponential",
        "Plan: integrate the exponential to infinity."),
"7.1": ("toroid core loop: N=200 turns, i=2A -> mmf Ni around iron path l=0.4m\nflux Φ = Ni/ℛ circulates in core (A = 10⁻³ m², μr = 1000)",
        "Plan: magnetic Ohm's law Φ = Ni/ℛ, then B = Φ/A, H = Ni/l."),
"7.2": ("iron path 0.4 m (μr=1000) in series with 1 mm air gap\nsame Φ, same B; mmf splits by reluctance share (71% in gap)",
        "Plan: mmf share = reluctance share at common flux."),
"7.3": ("gapped core: iron (bilinear B-H, μr=1000 to 1.0T) + 0.5mm gap in series\nload line from Ampère: Ni = H(B)·le + B·lg/μ0 meets the B-H knee",
        "Plan: intersect circuit mmf line with material B-H curve."),
"7.4": ("solenoid: N=500 turns wound on core l=0.25m, A=2×10⁻³m², μr=800\nL = N²/ℛ from flux linkage λ = NΦ at current i",
        "Plan: reluctance first, then L = N²/ℛ and w = ½Li²."),
"7.5": ("two coils L1=0.1H, L2=0.4H, k=0.8: dots marked\nM = k√(L1L2); series aiding L = L1+L2+2M, opposing L = L1+L2−2M",
        "Plan: flux aiding adds mutual term, opposing subtracts it."),
"7.8": ("mmf source 200 A-t across two parallel reluctance paths ℛ1 ∥ ℛ2\nflux divides inversely with reluctance (current divider dual)",
        "Plan: conductance division — Φ1 takes the larger share."),
"7.9": ("gapped core, iron neglected: ℛ ≈ lg/(μ0A) dominates\nL = N²/ℛ_gap; B = μ0·N·i/lg at 1 A",
        "Plan: gap-only reluctance estimate (lower bound on ℛ, upper on L)."),
"7.10": ("gap volume A·lg = 5×10⁻⁷ m³ at B = 0.2513 T (Ex 7.9 core)\nenergy two ways: B²/(2μ0)·volume and ½·Φ·mmf_gap",
        "Plan: energy density × volume must equal ½Φ·F_gap."),
"7.11": ("series iron+gap path at Φ = 1 mWb: B = Φ/A\njudge against knee (~1.2–1.5 T): linear μr or saturated?",
        "Plan: compute B first; saturation verdict decides which μr story applies."),
"8.1": ("primary N1=500 turns linking peak flux Φm=0.01 Wb at 50 Hz\nE1 = 4.44·f·N1·Φm (Faraday averaged over cycle); E2 by turns ratio",
        "Plan: EMF equation from flux peak; secondary scales by N2/N1."),
"8.2": ("ideal 2300/230 V unit (a=10) delivering 10 A at 230 V\nampere-turns balance: N1I1 = N2I2 -> I1 = I2/a",
        "Plan: ideal transformer conserves VA (and ampere-turns)."),
"8.3": ("OC test on LV side: 230 V applied LV, HV open\nwattmeter reads core loss; I0 phasor splits into Iw (in phase) + Im (lagging)",
        "Plan: Rc from P0, Xm from the quadrature current component."),
"8.4": ("SC test: LV shorted, HV raised only to 115 V for rated current\nwattmeter reads full-load copper loss; Zeq from V/I at this reduced voltage",
        "Plan: at rated current, Psc/I² = Req; Xeq by quadrature subtraction."),
"8.5": ("percent impedances R%=2.4, X%=4.39 (from Ex 8.4) at pf 0.8 lagging\nregulation ≈ R%cosφ + X%sinφ (linearised), then exact phasor check (Ex 8.10)",
        "Plan: linearised formula first; know its error domain."),
"8.6": ("core loss 80 W (constant) + copper loss 120 W at full load\noutput 5000×0.8 = 4000 W; η = Pout/(Pout + losses)",
        "Plan: efficiency from loss split at the stated load."),
"8.7": ("autotransformer 2500 VA, 2300/2000 V: common winding section\ntransformed VA = VL·(VH−VL)/VH fraction of throughput VA",
        "Plan: only the voltage-difference VA is magnetically handled."),
"8.8": ("delta HV (400 V line) -> star LV (230 V line), LV line current 20 A\nper-phase ratio from phase voltages; delta phase current = line/√3",
        "Plan: convert to per-phase first — ratios live on phases, currents on lines."),
"8.9": ("4000 VA 400/400 V unit: OC (400 V, 1.5 A, 120 W) + SC (10 A, 40 V, 200 W)\nsame vector splits as Ex 8.3/8.4 -> R%, X%",
        "Plan: two tests, two splits: shunt branch from OC, series from SC."),
"8.10": ("R%=5, X%=8.66 at pf 0.8 lagging, full load\nlinearised %Reg vs exact phasor regulation compared (Ex 8.5 check)",
        "Plan: linearise, then verify exactly — watch the gap at high %Z."),
"8.11": ("50 kVA 400/230 V single-phase, 6% impedance\nfull-load currents both sides; fault current = FL/|Zpu|",
        "Plan: %Z converts directly to fault-current multiple."),
"8.12": ("100 kVA unit: 8% transformer + 2% source impedance (common base)\nprospective fault = rated/|Ztotal|; bracing relief vs 8% alone",
        "Plan: impedances add on a common base before inverting."),
"9.1": ("conductor length l=0.5m carrying i=10A ⊥ to B=0.8T\nforce F = Bil perpendicular to both (Fleming left-hand rule)",
        "Plan: direct substitution with mutual perpendicularity."),
"9.2": ("conductor moving v=20 m/s ⊥ B=0.5T, length 0.4 m\nmotional emf e = Blv along conductor (Fleming right-hand rule)",
        "Plan: direct substitution; check power identity F·v = e·i."),
"9.3": ("4-pole wave armature: P=4 poles, A=2 parallel paths, Z=500 conductors\nΦ=0.02 Wb advancing per pole pair at N=1500 rpm -> Eg",
        "Plan: Eg = (P/A)·Φ·Z·N/60 from flux cut per second."),
"9.5": ("motor: Eb=200V, Ia=10A, 1500 rpm\ndeveloped power Pm = Eb·Ia; torque T = Pm/ωm",
        "Plan: electromechanical power first, torque second."),
"9.6": ("V=250V, Ra=1.2Ω: running Eb=244V vs standstill Eb=0\nIa,run = (V−Eb)/Ra; Ia,start = V/Ra (no back-emf yet)",
        "Plan: back-emf is the only thing limiting running current."),
"9.7": ("shunt motor state equations: La·dia/dt = V − Eb − IaRa; J·dω/dt = T − Bω − TL\nEb = kΦω, T = kΦIa; eigenvalues vs decoupled τe = La/Ra, τm = J/B",
        "Plan: write both ODEs first; compare coupled roots with L/R and J/B."),
"9.8": ("input 2500 W; losses 150 W copper + 100 W iron/mechanical\nshaft = input − losses; η = shaft/input",
        "Plan: efficiency is output over input after every loss stage."),
"9.9": ("flux cut 20% at fixed V, from 1000 rpm point\nω ≈ (V − IaRa)/(kΦ): Φ down -> speed up inversely (IaRa small)",
        "Plan: field weakening trades torque for speed at fixed voltage."),
"9.10": ("series motor two points: A(Ia=20, Φ∝1, Eb=200V) B(Ia=40, Φ∝2, Eb=190V)\nspeed ∝ Eb/Φ; torque ∝ Φ·Ia ratios",
        "Plan: flux doubling hits speed twice (Eb up less than Φ)."),
"9.11": ("shunt motor (Ex 9.7 data) at Ia=45A, ω=157.08 rad/s\nEb = kΦω; torque = kΦIa; speed ratio at same Eb",
        "Plan: constant flux — Eb tracks speed, T tracks current."),
"9.12": ("series motor saturation: Φ=1 at 20A, Φ=1.60 at 40A\ntorque ∝ Φ·Ia (not Ia² once saturated)",
        "Plan: saturated flux breaks the Ia² law — ratio from Φ·Ia directly."),
}

def process(fname, prefixes):
    p = D / fname; lines = p.read_text().splitlines()
    res = []; i = 0; done = []
    while i < len(lines):
        res.append(lines[i])
        m = re.match(r"^\*\*Worked Example (\S+) —", lines[i])
        if m and m.group(1) in SCH:
            i += 1
            while i < len(lines):
                res.append(lines[i])
                if lines[i].startswith("**Problem:**"):
                    break
                i += 1
            sch, plan = SCH[m.group(1)]
            res += ["", "```", sch, "```", "", plan, ""]
            done.append(m.group(1))
        i += 1
    p.write_text("\n".join(res) + "\n")
    print(fname, "inserted", len(done))

process("CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md", "0.")
process("CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md", "7.")
process("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md", "8.")
process("CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md", "9.")
print("103a DONE")
