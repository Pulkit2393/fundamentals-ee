#!/usr/bin/env python3
"""B.Tech clarity pass: explicit question in every worked-example Problem:,
plus meta-commentary removals (2026 clarity pass).

QUESTIONS maps (file short key, 1-based block ordinal in that draft) to a
"Find ..." sentence appended to the Problem line. Derived from each block's
own solution steps/check so the asked quantity matches the computed answer.
Idempotent: blocks already containing the question are skipped.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "05_MANUSCRIPT_DRAFTS"
FILES = {}
for f in SRC.glob("*.md"):
    FILES[f.name[:5].rstrip("_")] = f

QUESTIONS = {
    # CH00
    ("CH00", 2): "Find the peak voltage.",
    ("CH00", 3): "Find the dimensions of power and check that `V I` has the same dimensions.",
    ("CH00", 4): "Find the dimensions of the stored-energy expressions.",
    ("CH00", 9): "Find the cosine-reference form of the wave.",
    ("CH00", 11): "Find `dv/dt` as a function of time.",
    ("CH00", 13): "Find the total charge delivered.",
    ("CH00", 14): "Find the charging current `i(t)` and verify it by substitution.",
    ("CH00", 15): "Find α, ω0 and ωd, and state whether the response is underdamped, critically damped or overdamped.",
    ("CH00", 17): "Find the initially stored energy.",
    ("CH00", 18): "Find the voltage drop in the run.",
    ("CH00", 19): "Find the time constant and the current decay `i(t)`.",
    # CH01
    ("CH01", 1): "Find the resistor current and the power it absorbs.",
    ("CH01", 2): "Find the energy consumed in one minute.",
    ("CH01", 3): "Find the resistance of the wire.",
    ("CH01", 5): "Find the voltage across the 4 kΩ resistor.",
    ("CH01", 6): "Find the current through the 6 Ω resistor.",
    ("CH01", 7): "Find the loop current and check KVL around the loop.",
    ("CH01", 10): "Find the mmf, the field intensity H and the flux density B.",
    ("CH01", 11): "Find the total resistance, the supply current and the voltage across the parallel pair.",
    ("CH01", 13): "Find its resistance at 75 °C.",
    ("CH01", 14): "Find the equivalent resistance of the three parallel resistors.",
    ("CH01", 16): "Find the total energy consumed in 30 days, in kWh.",
    ("CH01", 18): "Find the required hot resistance of the element.",
    ("CH01", 19): "Find the one-way resistance of the run.",
    # CH02
    ("CH02", 2): "Find the Thevenin equivalent (Vth and Rth) at the load terminals.",
    ("CH02", 5): "Find the load resistance for maximum power transfer and the maximum power.",
    ("CH02", 8): "Find the short-circuit current in each direction and verify reciprocity.",
    ("CH02", 9): "Find Vth and Rth at node A with the dependent source present.",
    ("CH02", 11): "Find the Thevenin equivalent at the 4 Ω terminals and the maximum power the load can receive.",
    ("CH02", 14): "Find each source's contribution to the divider voltage.",
    ("CH02", 15): "Find the Norton equivalent at the terminals.",
    ("CH02", 17): "Find the three delta branch resistances Rab, Rbc and Rca.",
    # CH03
    ("CH03", 1): "Find the time constant and the capacitor voltage response vC(t).",
    ("CH03", 2): "Find the time constant and the discharge voltage vC(t).",
    ("CH03", 3): "Find the time constant and the charging current iL(t).",
    ("CH03", 4): "Find the time constant and the capacitor voltage response vC(t).",
    ("CH03", 5): "Find the resistance seen by the capacitor.",
    ("CH03", 6): "Find α, ω0, ωd and the ring-down current i(t).",
    ("CH03", 7): "Find the time constant and the decaying current i(t).",
    ("CH03", 8): "Find the time constant and the capacitor voltage response vC(t).",
    ("CH03", 9): "Find the stored energy and state where it goes on discharge.",
    ("CH03", 10): "Find i(t) and its values at one, three and five time constants.",
    ("CH03", 11): "Find the stored energy and the heat dissipated on discharge.",
    ("CH03", 12): "Find the time constant and the voltage at one time constant.",
    ("CH03", 13): "Find the time constant and the freewheel current decay i(t).",
    ("CH03", 14): "Find the final common voltage and the energy lost in sharing.",
    ("CH03", 15): "Find the half-life and read the discharge landmarks.",
    # CH04
    ("CH04", 1): "Find Vrms, Vavg, the form factor and the peak factor.",
    ("CH04", 2): "Find the current and the average power.",
    ("CH04", 3): "Find the reactance, the current and the reactive power.",
    ("CH04", 4): "Find the reactance, the current and the reactive power.",
    ("CH04", 5): "Find |Z|, the supply current and the resistor and inductor voltages.",
    ("CH04", 6): "Find the impedance in polar form, the current and the power factor.",
    ("CH04", 7): "Find the branch currents and the total supply current.",
    ("CH04", 8): "Find the branch currents and the total supply current.",
    ("CH04", 10): "Find the impedance and the complex power drawn from the supply.",
    ("CH04", 11): "Find the capacitive reactance, the impedance and the current.",
    ("CH04", 14): "Find the branch current and the reactive power.",
    ("CH04", 15): "Find the resistor and capacitor voltages and verify KVL.",
    ("CH04", 16): "Find the capacitor-branch current and the total supply current.",
    # CH05
    ("CH05", 1): "Find the current I and the complex power S = P + jQ.",
    ("CH05", 2): "Find |S|, the power factor and the supply current at 230 V.",
    ("CH05", 3): "Find the compensating capacitor reactive power and capacitance for unity pf.",
    ("CH05", 4): "Find ω0, f0, Q and the element voltages at resonance.",
    ("CH05", 5): "Find f0, Q and the dynamic resistance of the tank.",
    ("CH05", 6): "Find |Z| and the current as the frequency varies.",
    ("CH05", 7): "Find the peak and minimum instantaneous power over a cycle.",
    ("CH05", 8): "Find ω0, f0 and the branch currents at resonance.",
    ("CH05", 9): "Find the capacitor reactive power and capacitance to raise the pf to 0.95.",
    ("CH05", 10): "Find Rd, Q and the bandwidth of the tank.",
    ("CH05", 11): "Find the half-power frequencies f1 and f2 and the quality factor Q.",
    ("CH05", 12): "Find the line current at 230 V excitation.",
    ("CH05", 13): "Find the branch circulating current and its ratio to the line current.",
    ("CH05", 14): "Find the reactances, impedance and current at twice the resonant frequency.",
    ("CH05", 15): "Find the reactances, impedance and current at half the resonant frequency.",
    ("CH05", 18): "Find the circulating reactive power in the tank.",
    # CH06
    ("CH06", 1): "Find the line voltage.",
    ("CH06", 2): "Find the line current.",
    ("CH06", 3): "Find the total power absorbed by the load.",
    ("CH06", 4): "Find the phase current.",
    ("CH06", 6): "Find the phase voltage, the phase current and the total power.",
    ("CH06", 7): "Find the delta branch voltage, branch current, branch power and line current.",
    ("CH06", 8): "Find both wattmeter readings W1 and W2.",
    ("CH06", 9): "Find the open-delta capacity available after losing one transformer.",
    ("CH06", 10): "Find the neutral current magnitude.",
    ("CH06", 12): "Find the phase voltage, the line current and the total power.",
    ("CH06", 13): "Find the branch current and the branch power.",
    ("CH06", 14): "Find the branch current and the total absorbed power.",
    ("CH06", 15): "Find both wattmeter readings for this load.",
    ("CH06", 18): "Find the neutral heating loss.",
    # CH07
    ("CH07", 1): "Find the reluctance, the mmf, H and B.",
    ("CH07", 3): "Find the inductance of the coil.",
    ("CH07", 4): "Find the mutual inductance and the aiding and opposing totals.",
    ("CH07", 5): "Find the flux in each parallel path.",
    ("CH07", 7): "Find the coupling coefficient k.",
    ("CH07", 8): "Find H and B, and state whether the core saturates.",
    ("CH07", 9): "Find the total reluctance, the flux and the mmf drop across each section.",
    ("CH07", 11): "Find the gap field intensity and the mmf the gap demands.",
    ("CH07", 13): "Find the new gap reluctance and the new inductance.",
    ("CH07", 14): "Find the inductance with N = 300 turns.",
    ("CH07", 15): "Find the equivalent reluctance and the flux in each path.",
    ("CH07", 16): "Find the inductance and the stored energy at 2 A.",
    ("CH07", 17): "Find the flux density B and judge saturation against the knee.",
    # CH08
    ("CH08", 1): "Find E1 and, for N2 = 100, E2 and the turns ratio.",
    ("CH08", 2): "Find the primary current.",
    ("CH08", 3): "Find Rc and Xm referred to the LV side from the open-circuit test.",
    ("CH08", 4): "Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.",
    ("CH08", 5): "Find %R, %X and the full-load regulation at pf 0.8 lagging.",
    ("CH08", 6): "Find the full-load efficiency at pf 0.8.",
    ("CH08", 8): "Find %R and %X from the nameplate tests.",
    ("CH08", 9): "Find the full-load voltage regulation at pf 0.8 lagging.",
    ("CH08", 10): "Find the copper saving of the autotransformer over a two-winding unit.",
    ("CH08", 11): "Find the HV and LV full-load line currents.",
    ("CH08", 12): "Find the efficiency at quarter, three-quarter and full load.",
    ("CH08", 13): "Find the no-load power factor and the loss and magnetising components of I0.",
    ("CH08", 14): "Find the full-load efficiency at unity pf.",
    ("CH08", 16): "Find the primary and secondary full-load currents.",
    ("CH08", 17): "Find the efficiency at x = 0.60 load, pf 0.8.",
    ("CH08", 18): "Find the efficiency at x = 0.60 load, pf 1.0.",
    ("CH08", 19): "Find the prospective LV fault current at 8 percent impedance.",
    ("CH08", 20): "Find the total core loss at 0.90 of rated voltage.",
    ("CH08", 21): "Find the maximum-efficiency load fraction xmax and the peak efficiency.",
    ("CH08", 22): "Find the standing core loss as a percentage of rated VA.",
    # CH09
    ("CH09", 1): "Find the force on the conductor.",
    ("CH09", 2): "Find the motional emf.",
    ("CH09", 3): "Find the generated emf Eg.",
    ("CH09", 4): "Find the mechanical power developed and the torque.",
    ("CH09", 5): "Find the running armature current and the starting current at standstill.",
    ("CH09", 6): "Find the motor efficiency.",
    ("CH09", 7): "Find the new speed at the reduced flux.",
    ("CH09", 8): "Find the terminal voltage under load.",
    ("CH09", 9): "Find the developed power and the electromagnetic torque.",
    ("CH09", 10): "Find the overall efficiency of the generator test.",
    ("CH09", 11): "Find the speed ratio between the two operating points.",
    ("CH09", 12): "Find the new speed and the torque available at the same current.",
    ("CH09", 13): "Find Eb at 30 A and the speed ratio to ideal no-load.",
    ("CH09", 14): "Find Eb, the speed ratio and the shaft torque at 45 A.",
    ("CH09", 15): "Find the torque ratio between the two currents.",
    ("CH09", 16): "Find the terminal voltage at 80 A load.",
    # CH10
    ("CH10", 1): "Find the synchronous speed for 4, 6 and 8 poles.",
    ("CH10", 2): "Find the slip and the rotor frequency.",
    ("CH10", 3): "Find the rotor copper loss, the developed power and the torque.",
    ("CH10", 4): "Find the star starting line current and the starting torque.",
    ("CH10", 5): "Find the slip and rotor frequency at 1440 rpm.",
    ("CH10", 6): "Find the rotor copper loss and the developed power.",
    ("CH10", 7): "Find the star and DOL starting line currents.",
    ("CH10", 8): "Find the synchronous speed at 30 Hz and state the torque capability.",
    ("CH10", 9): "Find the rotor copper loss, the shaft speed and the shaft power.",
    ("CH10", 10): "Find the conventional star-delta changeover speed.",
    ("CH10", 11): "Find the rotor copper loss and the torque.",
    ("CH10", 12): "Find the torque by both routes (Pg/ωs and Pm/ωr) and compare.",
    ("CH10", 13): "Find the rotor copper loss and the developed power.",
    ("CH10", 14): "Find the synchronous speed at 40 Hz and the flux and torque there.",
    # CH11
    ("CH11", 1): "Find the generated frequency.",
    ("CH11", 2): "Find the shaft torque.",
    ("CH11", 3): "Find the step angle.",
    ("CH11", 4): "Find the generated emf phasor Eg.",
    ("CH11", 5): "Find the required synchronous speed.",
    ("CH11", 6): "Find the armature current at unity, 0.8 lagging and 0.8 leading pf.",
    ("CH11", 8): "Find the line current at unity pf.",
    ("CH11", 9): "Find the power at the given load angle and the pull-out power.",
    ("CH11", 10): "Find the microstep angle and the steps per revolution at 16 microsteps.",
    ("CH11", 11): "Find the reactance drop IXs and the generated emf Eg.",
    ("CH11", 12): "Find the margin factor at δ = 30°.",
    ("CH11", 13): "Find the generated emf phasor Eg and the load angle δ.",
    ("CH11", 14): "Find the line current at pf 0.9 leading.",
    ("CH11", 15): "Find the load angle δ for P = 8000 W.",
    ("CH11", 16): "Find the load angle δ for P = 4000 W.",
    ("CH11", 17): "Find the load angle and synchronising stiffness at each rung of the ladder.",
    ("CH11", 18): "Find the power at δ = 60° and the margin factor there.",
    ("CH11", 19): "Find the power at δ = 75° and the remaining margin.",
    # CH12
    ("CH12", 1): "Find the shunt resistance for a 10 A range.",
    ("CH12", 2): "Find the multiplier resistance for a 250 V range.",
    ("CH12", 3): "Find the wattmeter reading.",
    ("CH12", 4): "Find the energy consumed.",
    ("CH12", 6): "Find the touch voltage as a function of earth resistance.",
    ("CH12", 7): "Find the illuminance at the bench.",
    ("CH12", 8): "Find the multiplying factor and the shunt resistance for a 10 A range.",
    ("CH12", 9): "Find the average power over the 60 s observation.",
    ("CH12", 10): "Find the signed percentage error.",
    ("CH12", 12): "Find the installed lumens allowing for UF and MF.",
    ("CH12", 13): "Find the CT ratio and the secondary burden limit.",
    ("CH12", 14): "Find the fault current magnitude.",
    ("CH12", 15): "Find the lumens at the working plane and the installed lumens.",
    ("CH12", 17): "Find the multiplier resistor to read 230 V full-scale.",
    ("CH12", 18): "Find the permissible secondary loop impedance.",
    ("CH12", 20): "Find the secondary current for a 600 A primary.",
    ("CH12", 21): "Find the shunt dissipation at full scale.",
    ("CH12", 22): "Find the energy consumed and the average power.",
    ("CH12", 23): "Find the illuminance at 45° incidence.",
    # APP_A
    ("APP_A", 1): "Find the diode current.",
    ("APP_A", 2): "Find the series resistor value and check its dissipation rating.",
    ("APP_A", 3): "Find the half-wave and full-wave DC average voltages.",
    ("APP_A", 4): "Find the collector current IC (and emitter current IE).",
    ("APP_A", 5): "Find the transconductance gm and the voltage gain.",
    ("APP_A", 6): "Find the voltage gain.",
    ("APP_A", 7): "Find the bias point VB, IB and IC.",
    ("APP_A", 8): "Find the peak voltage and the DC average for half-wave and bridge rectification.",
    ("APP_A", 9): "Find the emitter resistance re' and the voltage gain.",
    ("APP_A", 10): "Find the voltage gain.",
    ("APP_A", 11): "Find the series (dropper) resistor value.",
    ("APP_A", 12): "Find the peak-to-peak ripple voltage.",
    ("APP_A", 13): "Find the integrator corner frequency.",
    ("APP_A", 14): "Find the loaded DC output level allowing for diode drops.",
    ("APP_A", 15): "Find the peak inverse voltage rating needed per diode.",
    ("APP_A", 16): "Find the voltage gain with RE left unbypassed.",
    ("APP_A", 17): "Find the honest rectified average allowing for diode drops.",
    ("APP_A", 18): "Find IB and check the divider stiffness against β spread.",
    ("APP_A", 19): "Find the input resistance at the base in both cases and the gains.",
    ("APP_A", 20): "Find the ripple factor of the unfiltered bridge output.",
    ("APP_A", 21): "Find the output voltage.",
    ("APP_A", 22): "Find the gain and compare it with Example A.8.",
    ("APP_A", 23): "Find the output voltage.",
    ("APP_A", 24): "Find the load current and the op-amp output current.",
    # APP_B
    ("APP_B", 1): "Find the signed percentage error of the reading.",
    ("APP_B", 2): "Find the loaded midpoint voltage.",
    ("APP_B", 3): "Find the mean and standard deviation of the five readings.",
    ("APP_B", 4): "Find τ from the semilog slope.",
    ("APP_B", 5): "Find the predicted resonant frequency f0.",
    ("APP_B", 6): "Find the bandwidth Δf from the trace data.",
    ("APP_B", 7): "Find the KCL residual current at the node.",
    ("APP_B", 8): "Find the predicted lower-node voltage.",
    ("APP_B", 9): "Find the standing divider current.",
}


META_FIXES = [
    # (file, old sentence, replacement) - remove test-construction meta-commentary
    ("CH00", "4. The clean value 300.00 is no accident.",
     "4. The damped frequency is 300 rad/s, close to ω0 because the damping here is light."),
    ("CH00", "5. The numbers were chosen so `ω0² - α²` is a perfect square.",
     "5. Light damping (α much smaller than ω0) leaves ωd barely below ω0, so the ring-down oscillates almost at the natural frequency."),
    ("CH08", "this illustrative unit is deliberately thirsty to make test arithmetic visible.",
     "this illustrative unit draws more magnetising current than most, which makes the percentages easy to see."),
]

HEADER_RE = re.compile(r"^\*\*Worked (Example|Drill) ")


def main() -> int:
    applied_q = skipped_q = applied_m = 0
    failures = []
    cache = {}
    for f in SRC.glob("*.md"):
        cache[f.name[:5].rstrip("_")] = f.read_text(encoding="utf-8").splitlines()
    # 1) append questions
    for (short, ordinal), question in sorted(QUESTIONS.items()):
        if short not in cache:
            failures.append((short, ordinal, "missing file"))
            continue
        lines = cache[short]
        heads = [i for i, l in enumerate(lines) if HEADER_RE.match(l.strip())]
        if ordinal > len(heads):
            failures.append((short, ordinal, "ordinal out of range"))
            continue
        i = heads[ordinal - 1]
        done = False
        for j in range(i, min(i + 6, len(lines))):
            if lines[j].strip().startswith("**Problem:**"):
                if question in lines[j]:
                    skipped_q += 1
                else:
                    lines[j] = lines[j].rstrip() + " " + question
                    applied_q += 1
                done = True
                break
        if not done:
            failures.append((short, ordinal, "no Problem line"))
    # 2) meta-commentary removals
    for short, old, new in META_FIXES:
        text = "\n".join(cache[short])
        if text.count(old) == 1:
            cache[short] = text.replace(old, new).splitlines()
            applied_m += 1
        elif new in text:
            pass
        else:
            failures.append((short, 0, f"meta fix not found: {old[:50]}"))
    for short, lines in cache.items():
        FILES[short].write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"questions applied={applied_q} skipped={skipped_q} meta applied={applied_m} failures={len(failures)}")
    for f in failures:
        print("FAIL:", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
