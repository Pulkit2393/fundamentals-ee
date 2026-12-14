#!/usr/bin/env python3
"""Pass-1 run-5 verified wording/citation fixes (9 findings: QA 6 uncertain,
QC 2 uncertain, QD 1 confirmed; QB clean).

Central checks before editing:
- CH12 TN-S boxed line is the lumped loop of WE 12.6 (2.0 ohm external lump,
  TT numbers 19.3261 A / 2.4755 A and TN-S contrast 92 A / 46 V recompute as
  printed); in a split TN-S loop the PE return is in parallel with the
  electrode branch (illustrative split: series 1.4998 ohm vs parallel
  0.4999 ohm). The caveat now states the lumped status explicitly.
- WE 1.18 supports only the 5% power-circuit drop limit; the 3% lighting
  figure is presented separately as customary.
- CH12 Sec. 12.4.2 states only the general load-vs-damage-current rule.
- App. B field-integrity rules live in L10 precautions and the machine care
  points, not Sec. B.0. kPhi: 63.3118/45 = 1.4069 N*m/A (WE 9.14).
- CH00 has no separation-of-variables integration (grep: no hits); Secs.
  0.8-0.9 give the standard solution shape.
- CH04 Ex. 4.23 sum = 11.1603 + j0.6699 = 11.1803<3.4349 deg (recomputed);
  Sec. 4.3 lock allows explicitly declared peak phasors.
- CH05 WE 5.3: currents 27.1739 -> 21.7391 A; squared ratio 0.6400 (no loss
  step in the example). CH08 has no kw/kp/kd (grep: no hits).
No worked-example answers change.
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
    # Check new first: append-style edits (QA1) contain old as a prefix.
    if new in text:
        assert text.count(new) == 1, (path, new[:70])
        print(f"skip (applied) {os.path.basename(path)}: {old[:64]!r}")
    elif old in text:
        assert text.count(old) == 1, (path, old[:70])
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print(f"edited {os.path.basename(path)}: {old[:64]!r}")
    else:
        raise AssertionError(f"anchor missing in {path}: {old[:90]!r}")


CH03 = one("CH03*.md")
CH04 = one("CH04*.md")
CH06 = one("CH06*.md")
CH09 = one("CH09*.md")
CH11 = one("CH11*.md")
CH12 = one("CH12*.md")

# QA1: state the lumped status of the boxed TN-S line explicitly.
rep(
    CH12,
    "Here `Rn` is the TN-S protective-earth return resistance and `RB` the source transformer's earth resistance in the TT loop (the TT fault returns through earth, electrode to electrode, never through a neutral conductor).",
    "Here `Rn` is the TN-S protective-earth return resistance and `RB` the source transformer's earth resistance in the TT loop (the TT fault returns through earth, electrode to electrode, never through a neutral conductor). "
    "Read the TN-S line as the lumped loop of Worked Example 12.6 (its 2.0 Ω external lump already contains the PE return): in a split TN-S loop the PE return stands in parallel with the electrode branch, and touch voltage is then taken across the PE-return portion.",
)

# QA2: WE 1.18 supports the 5% power limit only; separate the 3% clause.
rep(
    CH12,
    "A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in Worked Example 1.18 (the companion customary limit for lighting circuits is 3 percent).",
    "A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in Worked Example 1.18. The companion customary limit for lighting circuits is 3 percent.",
)

# QA3: claim only the general conductor rule Sec. 12.4.2 actually states.
rep(
    CH06,
    "Neutral conductors are therefore sized and protected deliberately, as circuit conductors (Chapter 12, Sections 12.4.1–12.4.2).",
    "Neutral conductors are therefore sized and protected deliberately under the general circuit-conductor rule (Chapter 12, Section 12.4.2): protection rating above load current and below conductor damage current.",
)

# QA4: field-integrity rules live in L10 precautions / machine care points.
rep(
    CH09,
    "Appendix B safety section repeats these at bench scale: verify field circuit integrity before energising any running shunt machine.",
    "Appendix B repeats this at bench scale in Experiment L10 precautions and the machine-experiments care points: verify field circuit integrity before energising any running shunt machine.",
)

# QA5: the numeric kPhi value comes from Sec. 9.7.15 alone.
rep(
    CH09,
    "constant `kΦ = 1.4069 N·m/A` (Sections 9.3 and 9.7.15)",
    "constant `kΦ = 1.4069 N·m/A` (Section 9.7.15)",
)

# QA6: separation of variables is this chapter's integration, not Ch. 0's.
rep(
    CH03,
    "separation of variables `dv_C/(Vs − v_C) = dt/(RC)` integrates to the exponential below — the Chapter 0 template is this integration, done once here in circuit dress.",
    "separation of variables `dv_C/(Vs − v_C) = dt/(RC)` — this chapter's own integration — gives the Chapter 0 standard shape `x_final + (x(0+) − x_final)e^(−t/τ)`, specialised below.",
)

# QC1: align Sec. 4.8.11 with the Sec. 4.3 explicit-declaration lock.
rep(
    CH04,
    "amplitude (peak) phasors appear only inside an explicitly written waveform equation `v(t) = Re{V e^(jωt)}`",
    "amplitude (peak) phasors appear only where peak amplitude is explicitly declared (for example inside a written waveform equation `v(t) = Re{V e^(jωt)}` or a labelled amplitude addition)",
)

# QC2: WE 5.3 completed the current step, not the loss step.
rep(
    CH04,
    "Worked Example 5.3 completed that chain.",
    "Worked Example 5.3 completed the current before/after step; the loss step then follows from the squared current ratio.",
)

# QD1: winding factor is a Chapter 11 extension of the Chapter 8 equation.
rep(
    CH11,
    "Armature emf follows the Chapter 8 EMF equation per phase, including the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd`.",
    "Armature emf follows the Chapter 8 EMF equation per phase, extended here by the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd` (`kw = 1` recovers the Chapter 8 form).",
)

print("script58 done")
