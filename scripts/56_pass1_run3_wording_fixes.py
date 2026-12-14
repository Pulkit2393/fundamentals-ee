#!/usr/bin/env python3
"""Pass-1 run-3 verified wording/citation fixes (10 reader findings).

Central checks before editing:
- CH02 Sec. 2.1.3 presents stacked nodal systems Gv=i and MNA; its mesh
  examples (WE 2.17/2.18, P2.20) are two-mesh only.
- d/dt[lambda_m cos(omega t)] gives -omega*lambda_m sin(omega t); the book
  states the winding law e1=-N1 dPhi/dt in CH08 Sec. 8.1.
- CH05 exact 100 Hz tank impedance recomputes to 394.784-j62.832 ohm,
  |Z|=399.7528 ohm and 0.5754 A; WE 5.11 step 4 supports only the
  ideal-frequency approximation caveat.
- Ex. 5.14: 1/R is 0.0519 A/V at R=19.2542 ohm and 0.1000 A/V at R=10 ohm,
  so lowering R does not raise passband insertion loss in the stated model;
  WE 5.13 gives VL=300.2113 V at R=10 ohm, evidencing component stress.
- CH06 neutral-current phasor sum is 3.4641 A; CH12 Secs. 12.4.1-12.4.2 give
  general circuit sizing/protection, not neutral-for-unbalance sizing.
- CH10 slip: (1500-1440)/1500 = 4.0000%.
- CH12 illuminance: 400/16 = 25 lux; 25 cos45 = 17.6777 lux. Spacing-to-height
  guidance is in WE 12.15 step 3 (Sec. 12.7.11), not Sec. 12.5.
No numerical answers change.
"""
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def one(pattern):
    hits = glob.glob(os.path.join(ROOT, "05_MANUSCRIPT_DRAFTS", pattern))
    assert len(hits) == 1, hits
    return hits[0]


def rep(path, old, new):
    text = open(path, encoding="utf-8").read()
    if old in text:
        assert text.count(old) == 1, (path, old[:70])
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print(f"edited {os.path.basename(path)}: {old[:64]!r}")
    elif new in text:
        assert text.count(new) == 1, (path, new[:70])
        print(f"skip (applied) {os.path.basename(path)}: {old[:64]!r}")
    else:
        raise AssertionError(f"anchor missing in {path}: {old[:90]!r}")


CH00 = one("CH00*.md")
CH04 = one("CH04*.md")
CH05 = one("CH05*.md")
CH06 = one("CH06*.md")
CH10 = one("CH10*.md")
CH12 = one("CH12*.md")

# QA1: Sec. 2.1.3 is about stacked nodal systems, not three-mesh circuits.
rep(
    CH00,
    "Chapter 2 writes three-mesh circuits exactly this way (and Modified Nodal Analysis generalises the stacking to whole networks).",
    "Chapter 2 (Section 2.1.3) writes stacked nodal systems exactly this way, as `Gv = i`, and Modified Nodal Analysis generalises the stacking to whole networks.",
)

# QA2: make the two-mesh/three-unknown status explicit.
rep(
    CH00,
    "Chapter 2 mesh analysis with three meshes needs a 3×3 solve.\nThe pattern extends directly.",
    "Chapter 2 mesh analysis applied to three meshes needs a 3×3 solve (Chapter 2 works the two-mesh pattern; Worked Example 0.16 below works three unknowns).\nThe pattern extends directly.",
)

# QA3: the winding form of Faraday's law is stated in CH08 Sec. 8.1.
rep(
    CH04,
    "Faraday's law (Chapter 7) then induces `e(t) = -dλ/dt = ω λ_m sin(ωt)`.",
    "Faraday's law (Chapter 8, Section 8.1) then induces `e(t) = -dλ/dt = ω λ_m sin(ωt)`.",
)

# QA4: Chapter 6 has no triplen-harmonic neutral material to point to.
rep(
    CH04,
    "Neutral conductors in three-phase systems carry triplen harmonics in phase from all three phases, so neutral current can exceed phase current in bad installations (Chapter 6 context).",
    "Neutral conductors in three-phase systems carry triplen harmonics in phase from all three phases, so neutral current can exceed phase current in bad installations.",
)

# QA5: spacing-to-height guidance lives in WE 12.15 (Sec. 12.7.11).
rep(
    CH12,
    "layout spacing rules (Section 12.5 illumination note) exist to bound this falloff.",
    "layout spacing rules (Section 12.7.11, Worked Example 12.15) exist to bound this falloff.",
)

# QB1: WE 5.11 step 4 supports the approximation caveat, not the exact values.
rep(
    CH05,
    "`0.5754 A` — Worked Example 5.11 step 4).",
    "`0.5754 A`; the ideal-frequency approximation caveat is Worked Example 5.11 step 4).",
)

# QB2: in the stated fixed-voltage model, lower R raises resonant current;
# the supported price is component voltage stress.
rep(
    CH05,
    "below it, selectivity improves at the price of insertion loss and component voltage stress (Worked Example 5.13's numbers).",
    "below it, selectivity improves at the price of increased component voltage stress (Worked Example 5.13's numbers).",
)

# QC1/QC2: Chapter 12 gives general sizing/protection, not neutral-specific sizing.
rep(
    CH06,
    "Chapter 12 covers neutral sizing and load balancing habits.",
    "General circuit sizing and protection are treated in Chapter 12, Sections 12.4.1–12.4.2; neutral sizing for unbalance and load-balancing practice are beyond this chapter's balanced scope.",
)
rep(
    CH06,
    "Neutral conductors are therefore sized and protected deliberately (Chapter 12).",
    "Neutral conductors are therefore sized and protected deliberately, as circuit conductors (Chapter 12, Sections 12.4.1–12.4.2).",
)

# QC3: label the Ex. 10.2 operating point so the Sec. 10.8.5 citation is exact.
rep(
    CH10,
    "**Problem:** 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.",
    "**Problem:** Full-load nameplate point on a 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.",
)

print("script56 done")
