#!/usr/bin/env python3
"""Pass-1 attempt-5 fixes: confirmed + defensible wording findings, 4-reader review.
Idempotent. Numbers recomputed centrally:
- AppB L6: XL=94.2478, |Z|=105.3169, I=0.28485 A, P=I^2R=3.8137 W -> 3.81 W (was 3.82)
- CH08 Ex8.7: transformed VA = 2500*(1-2000/2300) = 326.087 VA (saving is 2173.913 VA)
- CH11 Ex11.4 with Xs=5 in stem: Ef = 260+j40 = 263.0589<8.7462deg V (unchanged solution)
- CH10 Ex10.14 with s=0.04 in stem: Ns=1200 rpm, shaft 1152 rpm, rotor freq 1.60 Hz
Overturned: CH07 Ex7.3 currents are explicit hypotheticals at point of use (stem ask complete).
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
LOG = []
EDITS = [0]

def load(name):
    p = next(D.glob(name))
    return p, p.read_text(encoding="utf-8")

def rep_any(text, olds, new, label):
    if new in text:
        return text
    for old in olds:
        if old in text:
            EDITS[0] += 1
            return text.replace(old, new, 1)
    LOG.append(f"ANCHOR-MISS-ANY {label}")
    return text

def rep(text, old, new, label):
    if old not in text:
        if new == "" or new in text:
            return text
        LOG.append(f"ANCHOR-MISS {label}")
        return text
    n = text.count(old)
    if n != 1:
        LOG.append(f"ANCHOR-COUNT({n}) {label}")
        return text
    EDITS[0] += 1
    return text.replace(old, new, 1)

# ---------------------------------------------------------------- CH00
p, t = load("CH00*.md")
t = rep(t, "T (dx/dt) + x = x_final", "τ (dx/dt) + x = x_final", "CH00 0.8.1 template tau")
t = rep(t, "Engineers therefore say a transient is \"over\" after about `5T`.",
        "Engineers therefore say a transient is \"over\" after about `5τ`.", "CH00 0.10.1 5tau")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH04
p, t = load("CH04*.md")
t = rep(t, "Transients from switching AC are handled by phasor-plus-transient thinking in Chapter 5 notes.",
        "Transients from switching AC are handled by phasor-plus-transient thinking in Section 4.8.19 of this chapter (Worked Example 4.19).", "CH04 4.0 transient pointer")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH07
p, t = load("CH07*.md")
t = rep(t, "**Problem:** Coil drives `NI = 400 A-t` around a core path of length `l = 0.4 m`. Find H and B, and state whether the core saturates.",
        "**Problem:** Coil drives `NI = 400 A-t` around a core path of length `l = 0.4 m`, with `μr = 1000` (linear model; knee near 1.5–2 T). Find H and B, and state whether the core saturates.", "CH07 Ex7.8 stem mur/knee")
t = rep(t, "Chapter 8 core-loss separation (hysteresis vs eddy) reads directly off such loops.",
        "Chapter 8 measures only the sum `Pc` (hysteresis plus eddy) from the open-circuit test; separating the two mechanisms needs tests at varying frequency and flux, beyond a single loop reading.", "CH07 7.7.11 core-loss scope")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH08
p, t = load("CH08*.md")
t = rep(t, "Star-star needs three-limbed cores or 5-limb designs for zero-sequence flux paths.",
        "Star-star needs five-limb cores for an iron zero-sequence flux path; three-limbed units close zero-sequence flux only through air, tank and oil (high reluctance, stray heating — Section 7.7.15).", "CH08 8.8.11 zero-sequence path")
t = rep(t, "Find the VA handled magnetically (the autotransformer saving).",
        "Find the VA handled magnetically (the transformed VA).", "CH08 Ex8.7 parenthetical")
t = rep(t, "**Problem:** Unit: 100 kVA, 11 kV / 400 V, three-phase. Find the HV and LV full-load line currents.",
        "**Problem:** Unit: 100 kVA, 11 kV / 400 V, three-phase, 8 percent impedance. Find the HV and LV full-load line currents and the prospective LV short-circuit current.", "CH08 Ex8.10 stem impedance")
t = rep(t, "**Problem:** Unit: 50 kVA, 400/230 V single-phase. Find the primary and secondary full-load currents.",
        "**Problem:** Unit: 50 kVA, 400/230 V single-phase, 6 percent impedance. Find the primary and secondary full-load currents and the prospective short-circuit current.", "CH08 Ex8.15 stem impedance")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH09
p, t = load("CH09*.md")
t = rep(t, "why reluctance machines (Chapter 11) produce torque with no conductor force at all.",
        "why reluctance machines (Chapter 11) produce torque with no rotor-conductor force at all — the co-energy gradient acts on the salient iron itself.", "CH09 9.1 reluctance wording")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH10
p, t = load("CH10*.md")
t = rep(t, "**Problem:** Four-pole motor on a drive at 40 Hz (constant V/f). Find the synchronous speed at 40 Hz and the flux and torque there.",
        "**Problem:** Four-pole motor on a drive at 40 Hz (constant V/f), slip `s = 0.04`. Find the synchronous speed at 40 Hz and the flux and torque there.", "CH10 Ex10.14 stem slip")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH11
p, t = load("CH11*.md")
t = rep(t, "**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging). Find the generated emf phasor Ef.",
        "**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging), synchronous reactance `Xs = 5 Ω`. Find the generated emf phasor Ef.", "CH11 Ex11.4 stem Xs")
t = rep(t, "Reduced-voltage starting lengthens run-up but weakens pull-in torque (voltage-squared family, Chapter 10 star ratios).",
        "Reduced-voltage starting lengthens run-up but weakens pull-in torque (damper run-up torque follows the voltage-squared family, Chapter 10 star ratios; synchronising pull-in torque falls linearly with voltage at fixed field).", "CH11 11.4.26 voltage scaling")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- CH12
p, t = load("CH12*.md")
_dup = " A commonly applied design limit is 5 percent of nominal voltage for power circuits (3 percent for lighting), as used in Worked Example 1.18."
while _dup + _dup in t:
    t = t.replace(_dup + _dup, _dup)
    EDITS[0] += 1
t = rep_any(t, ["Voltage drop limits conductor length for a given size."],
        "Voltage drop limits conductor length for a given size." + _dup, "CH12 12.4.1 percent limit")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_A
p, t = load("APP_A*.md")
t = rep(t, "`gm = dIC/dVBE = IC/VT`, hence `re = 1/gm = VT/IE` — derived from the exponential, not quoted.",
        "`gm = dIC/dVBE = IC/VT`, so `1/gm = VT/IC`; the emitter resistance used below is `re' = VT/IE = α/gm` with `α = IC/IE` — derived from the exponential, not quoted (`re' = 1/gm` only under `IC ≈ IE`).", "APP_A A.1.1 gm chain")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_B
p, t = load("APP_B*.md")
t = rep(t, "resistor dissipation 3.82 W", "resistor dissipation 3.81 W", "APP_B L6 dissipation value")
t = rep(t, "**Apparatus.** DC supply, switch, resistor, capacitor, DSO or data logger, stopwatch.",
        "**Apparatus.** DC supply, changeover (SPDT) switch, resistor, capacitor, DSO or data logger, stopwatch.", "APP_B L5 apparatus SPDT")
t = rep(t, "**Circuit.** Supply → switch → R → C → ground; DSO across C. Close switch to charge (record rise), open to discharge through R (record fall).",
        "**Circuit.** Supply → changeover (SPDT) switch pole → R → C → ground; DSO across C. Pole to supply charges C through R (record rise); pole thrown to ground discharges C through R (record fall) — R must bridge C in both positions.", "APP_B L5 circuit SPDT")
t = rep(t, "Experimental `T` from the 63.2 percent crossing.", "Experimental `τ` from the 63.2 percent crossing.", "APP_B L5 calculations tau")
t = rep(t, "; ammeter 0–200 mA.", "; ammeter 0–200 mA with drive limited to ≤2 V rms at resonance (`I = V/10 ≤ 0.2 A`); for 10 V drive use a 0–1 A meter and expect ≈63 V across the coil.", "APP_B L7 drive level")
t = rep(t, "two-way switches ×2, three-way ×3 for the staircase sub-circuit.",
        "two-way switches ×2, intermediate (crossover) switch ×1 for the three-point staircase sub-circuit.", "APP_B L16 crossover switch")
p.write_text(t, encoding="utf-8")

# ---------------------------------------------------------------- APP_C
p, t = load("APP_C*.md")
t = rep(t, "- Stepper step angle: VR/unipolar `360/(m Nr)`; bipolar hybrid `360/(2 m Nr)`.",
        "- Stepper step angle: VR `360/(m Nr)`; hybrid (unipolar or bipolar) `360/(2 m Nr)`.", "APP_C C.1 stepper grouping")
p.write_text(t, encoding="utf-8")

print(f"TOTAL edits={EDITS[0]} failures={len(LOG)}")
for line in LOG:
    print(" ", line)
sys.exit(1 if LOG else 0)
