"""67 — Q0 residuals: last quality-factor uses of bare Q renamed to Q0
(APP B L7 calculations, APP B extended study, CH03 deep dive, APP C P5.14).
Bare Q remains reactive power (var) everywhere; Q0 is quality factor."""
import pathlib

ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")

def rep(name, old, new):
    p = ROOT / name
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (name, old[:80], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8")
    print("patched", name)

rep("APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md",
    "**Calculations.** `Q = f0/BW`. Voltage magnification `V_L/V` at resonance.",
    "**Calculations.** `Q0 = f0/BW`. Voltage magnification `V_L/V` at resonance.")
rep("APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md",
    "Quality factor: Q = ω0L/R = (2π × 316.2296 × 0.1)/47 = 4.2275",
    "Quality factor: Q0 = ω0L/R = (2π × 316.2296 × 0.1)/47 = 4.2275")
rep("CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",
    "Quality factor `Q = ω0/(2α) = √(L/C)/R` summarises the same physics.",
    "Quality factor `Q0 = ω0/(2α) = √(L/C)/R` summarises the same physics.")
rep("APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md",
    "1. Formula: Bandwidth `Δf = f0/Q` using the P5.8 resonant frequency and quality factor.",
    "1. Formula: Bandwidth `Δf = f0/Q0` using the P5.8 resonant frequency and quality factor.")
print("67 DONE")
