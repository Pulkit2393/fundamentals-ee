#!/usr/bin/env python3
"""Pass-1 run-12 verified fixes (6 confirmed; 4 numbering-gap findings
overturned under the stable-ID doctrine — draft example labels are stable
IDs, gaps are retired duplicate numbers indexed truthfully in Appendix C,
and script13 renumbers sequentially for print).

Central recomputation before editing:
- CH01 parallel cells: E1=12 V/r1=0.5 // E2=10 V/r2=1.0 gives
  Vth = (E1/r1 + E2/r2)/(1/r1 + 1/r2) = 11.3333 V, req = 0.3333 ohm, plus
  1.3333 A circulating current unloaded. Identical cells: Eeq = E, req = r/n.
- CH06 open delta: S1 = 28.8675 + j16.6667 kVA (|S1| = 33.3333 kVA at +30 deg),
  S2 mirror at -30 deg; bank = 57.735 kVA. 28.8675 is kW per unit, not kVA;
  each winding carries its full rating, so nothing is "stranded" per unit.
  Consistent with App. C P6.12 (0.866 of the two surviving units' total).
- CH07 gap share: (lg)/(lg + le/mur) with le = 0.4 m, mur = 1000 gives
  71.4286 percent at lg = 1 mm and a 50 percent dominance threshold at
  lg = 0.4 mm = le/mur — a tiny gap cannot dominate.
- CH08: steady DC is not transformable by a passive transformer (the precise
  claim); the cantilever move at Sec. 8.4 neglects the drop across the
  primary series arm R1 + jwLl1, not across the shunt branch; a three-phase
  core-form core has three wound limbs, one winding pair per limb.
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
    if new in text:
        assert text.count(new) == 1, (path, new[:70])
        print(f"skip (applied) {os.path.basename(path)}: {old[:64]!r}")
    elif old in text:
        assert text.count(old) == 1, (path, old[:70])
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print(f"edited {os.path.basename(path)}: {old[:64]!r}")
    else:
        raise AssertionError(f"anchor missing in {path}: {old[:90]!r}")


CH01 = one("CH01*.md")
CH06 = one("CH06*.md")
CH07 = one("CH07*.md")
CH08 = one("CH08*.md")

# QA: parallel-cells statement qualified to identical cells; unequal cells get
# the conductance-weighted mean and the circulating-current warning.
rep(CH01,
    "Series cells add EMFs and internal resistances together; parallel cells average EMF but divide internal resistance.",
    "Series cells add EMFs and internal resistances together; parallel identical cells keep the EMF and divide the internal resistance by the number of cells. Unequal cells in parallel settle at the conductance-weighted mean EMF, `Eeq = (E1/r1 + E2/r2)/(1/r1 + 1/r2)` with `req = r1∥r2`, and circulate current between themselves even unloaded.")

# QB: open-delta per-unit kVA/kW confusion corrected (full phasor recompute).
rep(CH06,
    "In open-delta service each surviving unit delivers `57.735/2 = 28.8675 kVA`, i.e. 86.60 percent of its own rating. The bank therefore strands 13.4 percent of each transformer's capacity while losing 42.3 percent of bank output — the geometric price of the missing limb.",
    "In open-delta service each surviving winding still carries the full line voltage times the full line current — its whole 33.3333 kVA rating — but the two units' complex powers stand ±30° about the bank phasor, so each unit's real delivery is `33.3333 × cos30° = 28.8675 kW` (per-unit pf 0.866) while the pair vector-sum to the 57.735 kVA of step 1. No unit is stranded under-loaded; the bank nonetheless loses 42.3 percent of closed-delta output — the geometric price of the missing limb.")

# QC1: air-gap dominance qualified (dominates only past lg ~ le/mur).
rep(CH07,
    "which dominates the MMF however small",
    "which takes over most of the MMF once its length passes roughly `le/μr` (and is nearly negligible below that)")

# QC2: DC sentence narrowed to the passive-transformer claim.
rep(CH08,
    "while direct current cannot change voltage at all",
    "while direct current cannot be transformed at all")

# QC3: cantilever approximation neglects the primary series-arm drop.
rep(CH08,
    "(Moving the shunt branch to the primary terminals, neglecting the small drop across it, gives the cantilever approximate circuit of most hand calculations.)",
    "(Moving the shunt branch to the primary terminals, neglecting the small drop across the primary series arm `R1 + jωLl1` that the move bypasses, gives the cantilever approximate circuit of most hand calculations.)")

# QC4: three wound limbs, one winding pair per limb.
rep(CH08,
    "Three single-phase units, or one three-phase core with three limb pairs,",
    "Three single-phase units, or one three-phase core with three wound limbs (one HV/LV winding pair per limb),")

print("script65 done")
