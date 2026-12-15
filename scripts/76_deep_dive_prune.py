"""76 — Top-4 prune: delete/transform 33 clone worked examples across all
chapters (Ch0 circuit-template examples superseded by Ch3 circuit workings;
Ch1 trivial heating runs; Ch2 test-source/Norton drills duplicating full
worked methods; Ch3 template variants; Ch4 branch variants; Ch5 |Z|-vs-f and
var-circulation drills; Ch6 per-phase-current inverse drill, delta-reconnect
full worked -> compact comparison, motor wattmeter variant; Ch7 duplicated
aiding/opposing and B-H believing drills; Ch8 curve-points duplicate of the
8.8.10 table; Ch9 duplicate torque/droop routes; Ch10 rotor-hertz drill and
nameplate ladder; Ch11 stepper/unity-pf/pole drills; Ch12 duplicate
energy-counting and shunt-extension drills; AppA honest-average duplicates
of A.3). All cross-references repaired; draft index regenerated."""
import re
import pathlib

ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")
TEXTS = {}

def load(name):
    if name not in TEXTS:
        TEXTS[name] = (ROOT / name).read_text(encoding="utf-8")
    return TEXTS[name]

def rep(name, old, new, count=1):
    t = load(name)
    assert t.count(old) == count, (name, old[:90], t.count(old))
    TEXTS[name] = t.replace(old, new)

def delete_example(fname, exn):
    lines = load(fname).splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(f"**Worked Example {exn} —"))
    # preceding heading
    h = max(i for i in range(start) if lines[i].startswith("#"))
    prose = " ".join(l.strip() for l in lines[h + 1:start] if l.strip())
    # next heading after example
    e = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("#")), len(lines))
    if len(prose) < 120:
        del lines[h:e]
    else:
        del lines[start:e]
    TEXTS[fname] = "\n".join(lines) + "\n"
    print(f"deleted Ex{exn} in {fname[:28]} (heading kept: {len(prose) >= 120})")

CH00 = "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"
CH01 = "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md"
CH02 = "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"
CH03 = "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"
CH04 = "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md"
CH05 = "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"
CH06 = "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
CH07 = "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"
CH08 = "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"
CH09 = "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"
CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
CH12 = "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"
APPA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
APPB = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"
APPC = "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"

# CH00: circuit-shaped template examples removed (Ch3 teaches them in circuits).
# Strengthen the standing claim where templates are introduced.
rep(CH00, "Quoting the template without writing the circuit equation is formula substitution, not analysis.",
    "Quoting the template without writing the circuit equation is formula substitution, not analysis. Every quantity in Sections 0.8–0.9 is a mathematical shape with placeholder symbols; the corresponding circuit computations, with KVL/KCL setup written first, are Worked Examples 1.22 and 3.1–3.23.")
for ex in ("0.14", "0.15", "0.17", "0.18"):
    delete_example(CH00, ex)

for ex in ("1.16", "1.18"):
    delete_example(CH01, ex)
rep(CH12, "A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in Worked Example 1.18.",
    "A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in the feeder design of Problem P1.21.")

for ex in ("2.19", "2.20"):
    delete_example(CH02, ex)
for ex in ("3.8", "3.12"):
    delete_example(CH03, ex)
for ex in ("4.21", "4.22"):
    delete_example(CH04, ex)

delete_example(CH05, "5.6")
rep(CH05, "The impedance values of Worked Example 5.6 convert to current decibels at fixed voltage, relative to 50 Hz (50 Ω): 25 Hz: `20 log10(50/36.0555) = +2.8400 dB` (lower impedance, higher current). 100 Hz: `20 log10(50/85.4400) = -4.6538 dB`. Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave. Sketch slopes before plotting points.",
    "For a series RL branch (`R = 30 Ω`, `XL = 40 Ω` at 50 Hz), |Z| reads 36.06 Ω at 25 Hz, 50 Ω at 50 Hz and 85.44 Ω at 100 Hz; at fixed voltage the current relative to 50 Hz is `20log10(50/36.06) = +2.84 dB` at 25 Hz and `20log10(50/85.44) = −4.65 dB` at 100 Hz. Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave. Sketch slopes before plotting points.")
delete_example(CH05, "5.15")
rep(CH05, "**Engineering check:** Q measurement from tank impedance peak width repeats the series bandwidth arithmetic exactly. ✓",
    "**Engineering check:** Q measurement from tank impedance peak width repeats the series bandwidth arithmetic exactly. Circulating reactive power at 230 V: coil `230 × 3.6606 ≈ 842 var` against capacitor `230 × 3.6139 ≈ 831 var` — near-equal and opposite, leaving only the 134 W loss component at the terminals. ✓")

delete_example(CH06, "6.4")
# 6.7 delta reconnect: full worked example -> compact comparison under its heading.
t = load(CH06); lines = t.splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith("**Worked Example 6.7 —"))
e = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("#"))
compare = ("**Comparison — same impedances, star vs delta.** Worked Example 6.6 solved `16 + j12 Ω` per branch in star at 400 V lines: branch voltage 230.94 V, line current 11.55 A, total 6400 W. Reconnect the identical branches in delta at the same 400 V lines: branch voltage rises to 400 V (×√3), branch current to 20 A (×√3), total power triples to 19200 W and line current triples to 34.64 A. Delta-vs-star is a ×3 power decision at fixed line voltage — state the connection with every three-phase power figure (Worked Example 6.13 prices the branch/line heating split).", "")
lines[start:e] = list(compare)
TEXTS[CH06] = "\n".join(lines) + "\n"
print("transformed Ex6.7 -> compact comparison")
delete_example(CH06, "6.15")
rep(APPB, "Lamp loads at pf ≈ 1.0 split total power evenly between wattmeters (tanφ ≈ 0, Example 6.15 method).",
    "Lamp loads at pf ≈ 1.0 split total power evenly between wattmeters (tanφ ≈ 0, Example 6.5 method).")

for ex in ("7.7", "7.8"):
    delete_example(CH07, ex)
delete_example(CH08, "8.11")

delete_example(CH09, "9.8")
delete_example(CH09, "9.9")
rep(CH09, "the 2 V brush allowance in Example 9.8 droop arithmetic assumes healthy gear.",
    "a 2 V brush allowance in droop arithmetic assumes healthy gear.")
rep(CH09, "(brush drop folded into the Eb definition here; Example 9.8 generator accounting showed it explicitly on the generation side)",
    "(brush drop folded into the Eb definition here; generator-side accounting keeps brushes explicit)")

delete_example(CH10, "10.5")
rep(CH10, "**Problem:** The Worked Example 10.5 operating point (6-pole, 1000 rpm class): air-gap power `Pg = 7.5 kW` at slip 0.03.",
    "**Problem:** A 6-pole 50 Hz motor at slip 0.03: air-gap power `Pg = 7.5 kW`.")
rep(CH10, "DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Worked Example 10.5, Section 10.8.13).",
    "DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Section 10.8.13).")
rep(CH10, "Skin effect (Worked Example 10.5) concentrates standstill rotor current at bar tops where resistance is high.",
    "Skin effect concentrates standstill rotor current at bar tops where resistance is high.")
delete_example(CH10, "10.13")

for ex in ("11.5", "11.7", "11.10"):
    delete_example(CH11, ex)
delete_example(CH11, "11.8")
rep(CH11, "**Problem:** Synchronous motor of Example 11.8 (9200 W input class, 400 V three-phase) operated overexcited at pf 0.9 leading. Find the line current at pf 0.9 leading.",
    "**Problem:** Three-phase synchronous motor (9200 W input, 400 V line) operated overexcited at pf 0.9 leading. Find the line current at pf 0.9 leading.")
rep(CH11, "3. Compare unity pf (Example 11.8): 13.2791 A.",
    "3. Compare unity pf: `9200/(√3 × 400) = 13.2791 A`.")

delete_example(CH12, "12.12")
rep(CH12, "BEE scope: definitions and the kWh/kW separation drill of Example 12.12.",
    "BEE scope: definitions and the kWh/kW separation drill of Example 12.4.")
delete_example(CH12, "12.21")
delete_example(CH12, "12.26")

delete_example(APPA, "A.12")
delete_example(APPA, "A.15")

# ---- Regenerate draft index ----
def compress(nums):
    runs, start, prev = [], None, None
    for n in nums + [None]:
        if start is None:
            start = prev = n
        elif n is not None and n == prev + 1:
            prev = n
        else:
            runs.append((start, prev)); start = prev = n
    out = []
    for a, b in runs:
        if a is None: continue
        out.append(f"{a}–{b}" if b - a >= 2 else (f"{a}" if a == b else f"{a}, {b}"))
    return ", ".join(out)

def segment(fname, label, prefix):
    text = TEXTS.get(fname) or (ROOT / fname).read_text(encoding="utf-8")
    nums = sorted({int(m.group(1)) for m in re.finditer(r"Worked Example " + prefix + r"\.(\d+) —", text)})
    listed = ", ".join(f"{prefix}.{p}" if "–" not in p else f"{prefix}.{p.split('–')[0]}–{prefix}.{p.split('–')[1]}" for p in compress(nums).split(", ")) if nums else "(none)"
    return f"{label}: Worked Examples {listed} ({len(nums)})."

FILES = {0:"MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",1:"FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",2:"DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",3:"ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",4:"SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",5:"AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",6:"POLYPHASE_THREE_PHASE_CIRCUITS.md",7:"MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",8:"SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",9:"ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",10:"THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",11:"SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",12:"ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"}
segs = [segment(f"CH{i:02d}_" + FILES[i], f"CH{i:02d}", str(i)) for i in range(13)]
segs.append(segment(APPA, "Appendix A", "A"))
segs.append(segment(APPB, "Appendix B", "B"))
segs.append("Appendix C: QC1–QC13 (13).")
new_index = " ".join(segs)
t = load(APPC)
t2, n = re.subn(r"^CH00: Worked Examples.*$", new_index, t, count=1, flags=re.M)
assert n == 1
TEXTS[APPC] = t2
print("NEW INDEX:\n" + new_index)

for name, text in TEXTS.items():
    (ROOT / name).write_text(text, encoding="utf-8")
    print("wrote", name)
print("76 DONE")

