#!/usr/bin/env python3
"""104b: ASCII schematics+Plan for CH10, CH11, CH12, APP_A worked examples lacking them."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
SCH = {
"10.1": ("50 Hz supply: ns = 120f/P for P = 4, 6, 8 poles\nsynchronous speed from pole count alone",
        "Plan: ns = 120·50/P rpm for each pole count."),
"10.2": ("4-pole 50Hz: ns=1500, nr=1440 rpm\nslip s = (ns−nr)/ns; rotor frequency = s·f",
        "Plan: slip is relative speed over synchronous speed."),
"10.3": ("Pg = 10 kW at s = 0.04, ns = 1500 rpm\nsplit Pg by s : (1−s); torque = Pg/ωs",
        "Plan: gap-power split ratio, torque via synchronous speed."),
"10.4": ("no-load (400V: 6A, 900W) + blocked-rotor (120V: 30A, 2400W) tests\nRc/Xm from no-load phasor split; R2'/Xeq from blocked-rotor per phase",
        "Plan: subtract stator copper first; split leakage evenly."),
"10.5": ("20 A full-load (delta run): DOL inrush 6× = 120 A\nstar start: line current ÷3, torque ÷3 vs DOL",
        "Plan: star/delta starting scales current and torque by 1/3."),
"10.7": ("6-pole, s=0.03, Pg=7.5kW; stator loss 1kW, rot. loss 275W\nrotor Cu = sPg; shaft = (1−s)Pg − rot.loss; η from input",
        "Plan: follow power stage by stage from input to shaft."),
"10.8": ("24 A delta FL, DOL ≈ 6× = 144 A at 400 V\ncompare DOL vs star: line current, kVA, torque ratios",
        "Plan: star start divides both current and torque by three."),
"10.9": ("4-pole drive at 40 Hz, s = 0.04, V/f held (below base)\nns from f; flux ∝ V/f constant; boost IR1 at low f",
        "Plan: synchronous speed tracks frequency; flux tracks V/f."),
"11.1": ("6-pole alternator at 1000 rpm shaft\nf = P·N/120",
        "Plan: frequency from poles × speed."),
"11.2": ("synchronous motor shaft 5 kW at locked 1500 rpm\nωm = 157.08 rad/s; T = P/ωm (no slip ambiguity)",
        "Plan: locked speed means shaft power converts directly."),
"11.3": ("hybrid stepper: Nr=24 rotor teeth, 3 phases, bipolar (N_states=6)\nθs = 360/(N_states·Nr); steps/rev = N_states·Nr",
        "Plan: count excitation states, not phase labels."),
"11.4": ("generator: V=230∠0°, Ia=10∠−36.87°A (0.8 lag), Xs=5Ω\nEf = V + jXs·Ia (generator convention, Ia out of machine)",
        "Plan: add the synchronous-reactance drop phasor to terminal V."),
"11.5": ("230 V, 5000 W input at pf 1 / 0.8 lag / 0.8 lead (single-phase equiv.)\nIa = P/(V·pf); angle from pf; compare excitation implication",
        "Plan: same watts, different currents — V-curves in embryo."),
"11.6": ("BLDC 24V six-step: ke=0.080 V·s/rad, R=0.8Ω path, ωm=250 rad/s\nE = ke·ωm; I = (V−E)/R; T from power balance P = E·I → T = P/ωm",
        "Plan: back-emf first; torque by energy conservation (ke = kt)."),
"11.7": ("single-phase skeleton: V=230V, Ef=263.06V, Xs=5Ω (Ra neglected)\nP = V·Ef/Xs · sinδ at operating angle",
        "Plan: sine law with the given δ from the operating point."),
"11.8": ("pull-out 12100.7 W at δ=90°; operating 6050.4 W at δ=30°\nmargin factor = Pmax/Poperating",
        "Plan: margin is a ratio — how much headroom to pull-out."),
"11.9": ("V=230∠0°, I=15∠+36.87°A (0.8 leading), Xs=8Ω\nEf = V + jXs·Ia (generator ref) — leading current rotates drop the other way",
        "Plan: same formula, opposite sign of angle — contrast magnitude/δ."),
"11.10": ("3-phase motor 9200 W, 400 V, pf 0.9 leading\nIL = P/(√3·VL·pf); absorbed Q = −P·tanφ (leading => negative)",
        "Plan: leading pf absorbs negative vars; unity comparison scales I."),
"12.1": ("movement 1mA/50Ω (50 mV FSD) shunted for 10 A range\nshunt Rs across movement: Rs = Im·Rm/(I−Im)",
        "Plan: shunt carries almost all current; millivolt drop shared."),
"12.2": ("movement 1mA/50Ω multiplied for 250 V range in series\nmultiplier Rm' = V/Im − Rm",
        "Plan: series resistor drops the excess voltage at FSD current."),
"12.3": ("wattmeter on 230 V × 20 A load, pf 0.8\nreading = V·I·cosφ (pressure coil across supply, current coil in line)",
        "Plan: wattmeter reads average power, not VA."),
"12.4": ("energy meter K=1200 rev/kWh, disc 60 rev\nenergy = rev/K kWh",
        "Plan: revolutions divided by meter constant."),
"12.5": ("Wheatstone diamond: R1=100, R2=200, R3=47, Rx unknown (fourth arm)\nbalance (detector zero): R1/R2 = R3/Rx (ratio arms)",
        "Plan: at balance the bridge ratio gives Rx directly."),
"12.6": ("2000 W heater on 230 V supply\nrunning current I = P/V (resistive, pf≈1)",
        "Plan: current from power; fuse/MCB sized above it."),
"12.7": ("TT fault loop: source -> line -> fault -> RE∥Rbody -> source earth RB\ntouch voltage = Ifault × (RE∥Rbody) — body sees only its share",
        "Plan: current divider at the earth pair sets touch voltage."),
"12.8": ("Ayrton ring: Rm=50Ω, Ig=1mA, ranges 10A/100A via tapped shunt sections\neach range: parallel combo across movement = Ig·Rm/(range−Ig)",
        "Plan: ring sections from successive parallel combinations."),
"12.9": ("CT 5 A secondary, 10 VA burden class\npermissible loop Z = VA/I²",
        "Plan: burden VA at rated secondary current caps loop impedance."),
"12.10": ("CT 1000/5 (200:1): primary 600 A -> secondary current = 600/200\nloop Z limit from 10 VA at 5 A",
        "Plan: ratio scales current; VA/I² scales impedance."),
"12.11": ("point source 400 cd at 4 m, normal incidence on bench\nE = I/d² (inverse square, lux)",
        "Plan: illuminance falls with square of distance."),
"12.12": ("target 200 lux × 20 m² with UF=0.6, MF=0.8\ninstalled lumens = E·A/(UF·MF)",
        "Plan: utilisation and maintenance factors inflate lamp lumens."),
"12.13": ("400 cd source, point 4 m away at 45° to normal\nE = I·cos45°/d² (cosine law)",
        "Plan: slant distance plus cosine projection."),
"A.1": ("12 V source -> 560Ω -> silicon diode -> return\nQ-point: load line vs diode curve (VD≈0.7V conducting)",
        "Plan: assume conducting (0.7 V), solve, verify current positive."),
"A.2": ("diode biased ID=1.00mA; AC 100mV via 475Ω\nsmall-signal: rd=VT/ID=25Ω in AC divider (DC bias separate)",
        "Plan: tangent resistance at the bias point prices the AC increment."),
"A.3": ("5 V supply -> series R -> LED (2.0 V drop) -> return\nR = (5−2)/20mA; rating check P = I²R needs 2× margin",
        "Plan: resistor absorbs the leftover voltage at target current."),
"A.4": ("secondary peak 100 V: half-wave avg = Vm/π; full-wave = 2Vm/π\n(ideal diodes, no load filtering)",
        "Plan: averages from the rectified sine areas."),
"A.5": ("5 V -> 1kΩ -> diode: load line ID=(5−VD)/1k vs exponential curve\nQ-point at VD=0.70V operating region",
        "Plan: intersect load line with diode characteristic graphically."),
"A.6": ("BJT bias: β=100, IB=20µA\nIC = β·IB; IE = IC + IB = (β+1)·IB",
        "Plan: gain definitions directly; IE exceeds IC by IB."),
"A.7": ("CE stage: gm=IC/VT at IC=1mA, RC=2.2kΩ, emitter bypassed\nAv = −gm·RC (hybrid-pi readout)",
        "Plan: transconductance times collector load, sign = inversion."),
"A.8": ("op-amp inverting stage: Rin=10kΩ to virtual earth, Rf=100kΩ feedback\nAv = −Rf/Rin (virtual-earth derivation, Ch. A.3)",
        "Plan: input current through Rin flows entirely in Rf."),
"A.9": ("MOSFET: Vth=2V, k=2mA/V², VDD=10V, RD=2kΩ\n(a) VGS=10V switch: rDS(on)=1/[k(VGS−Vth)] triode\n(b) VGS=3V: saturation ID=(k/2)(VGS−Vth)², gm, Av=−gmRD",
        "Plan: (a) on-resistance; (b) assume saturation then verify inequality."),
"A.10": ("divider bias: 12V via 47k/10k, RE=1kΩ, β=100, VBE=0.7V\nThevenin at base: VB,th, Rth -> IB -> IC (loaded divider)",
        "Plan: Thevenin the divider, then base loop with VBE drop."),
"A.11": ("bypassed CE: IE=0.5mA, VT=25mV, β=120, RC=4.7kΩ\nre'=VT/IE; Av=−RC/re' (α≈1); Rin(base)=(β+1)·re'",
        "Plan: T-model readout — emitter resistance sets gain and Rin."),
"A.12": ("full-wave rectifier + reservoir: Iload=100mA, C=470µF, ripple 100Hz\nΔV ≈ I/(2fC) discharge between peaks",
        "Plan: charge lost per half-cycle divided by capacitance."),
"A.13": ("β=100, re'=25Ω, RC=2.2kΩ, divider 47k/10k, source 10kΩ, RE=470Ω\nbypassed vs not: Rin(base)=(β+1)(re'+RE) collapses when RE bypassed",
        "Plan: emitter resistance reflected ×(β+1); compare stage input fractions."),
"A.14": ("bridge rectifier, no filter: 110V rms − 1.4V diode drop\nVdc=(2Vm/π)−drop correction; ripple factor from conduction-angle integral",
        "Plan: average of rectified sine with drop-corrected peak."),
"A.15": ("summing amp: RF=10kΩ; V1=1V via 10kΩ, V2=2V via 20kΩ to virtual earth\nVout = −RF(V1/R1 + V2/R2)",
        "Plan: currents sum at the virtual-earth node into Rf."),
"A.17": ("voltage follower (gain +1) driving RL=1kΩ from Vin=3.30V\nop-amp output current = load current (feedback holds Vout=Vin)",
        "Plan: follower supplies the load current itself — buffer action."),
}

def process(fname):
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
    print(fname, "inserted", len(done), done)

process("CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md")
process("CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md")
process("CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md")
process("APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md")
print("104b DONE")
