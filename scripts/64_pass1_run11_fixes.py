#!/usr/bin/env python3
"""Pass-1 run-11 verified fixes (9 findings: QA 2 uncertain, QB 1 uncertain,
QC 1 confirmed + 1 uncertain, QD 2 confirmed + 2 uncertain).

Central recomputation before editing:
- CH07 flux: 400/1114084.6016 = 3.5903916e-4 Wb -> 3.5904e-4 (was 3.5908e-4);
  B = 0.3590392 T -> 0.3590 T as printed.
- App.C P10.13: I2' = 200/sqrt((0.5+13.3333)^2+2.2^2) = 14.278424 A ->
  14.2784 A (was 14.2778 A); T = 51.9157 N*m unchanged (exact I2' gives it).
- CH04 susceptance drill: 1/(30+j40)+1/(-j40) = 0.0120 + j0.0090 S (signed
  susceptances -0.0160/+0.0250 S); Sec. 4.6 B_C/B_L now defined as positive
  magnitudes. Peak-phasor S = (1/2)V.I* verified (100x5: 500 vs 250 W).
- CH09 F=Bil/e=Blv forms now carry the perpendicular precondition (sin90=1;
  general sin-theta forms stated). CH03 semilog slope -1/0.47 = -2.1277 s^-1
  qualified to the discharge fall.
- CH06 bench procedure is Appendix B L9 (Sec. B.9), not Chapter 12; lead-swap
  statement cited to Sec. 6.7.11. CH11 polarity clause restricted to bipolar.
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


CH03 = one("CH03*.md")
CH04 = one("CH04*.md")
CH06 = one("CH06*.md")
CH07 = one("CH07*.md")
CH09 = one("CH09*.md")
CH11 = one("CH11*.md")
APPC = one("APP_C*.md")

# QA1: peak vs RMS form of the conjugate product in Sec. 4.3.
rep(CH04,
    "That failure is exactly why average power needs the conjugate product `S = V·I*` (Chapter 5) and why instantaneous power pulsates at twice the frequency.",
    "That failure is exactly why average power needs the conjugate product — with the RMS phasors of this book's lock, `S = V·I*` (Chapter 5); with the peak phasors of this derivation, `S = (1/2)V·I*` — and why instantaneous power pulsates at twice the frequency.")

# QA2: B_C/B_L are positive magnitudes in Sec. 4.6.
rep(CH04,
    "Y = G + j(B_C - B_L)        branch currents add as phasors",
    "Y = G + j(B_C - B_L)        branch currents add as phasors  (B_C, B_L positive magnitudes; signed branch susceptances are +jB_C and −jB_L)")

# QB: perpendicular precondition for F = Bil / e = Blv (Sec. 9.1 + front matter).
rep(CH09,
    "One equation pair runs both directions of electromechanical conversion: force on a conductor, F = Bil, and motional emf, e = Blv.",
    "One equation pair runs both directions of electromechanical conversion: force on a mutually perpendicular conductor, F = Bil, and motional emf, e = Blv.")
rep(CH09,
    "A straight conductor carrying current `i`, length `l`, in field `B` experiences force:",
    "A straight conductor carrying current `i`, length `l`, in field `B`, mutually perpendicular, experiences force (in general `F = B·i·l·sinθ`, θ the angle between `i` and `B`):")
rep(CH09,
    "A conductor moving at velocity `v` across the field develops motional emf:",
    "A conductor moving at velocity `v` across the field, motion perpendicular to `B`, develops motional emf (in general `e = B·l·v·sinθ`, θ the angle between `v` and `B`):")

# QC1/QC2: bench procedure pointer and lead-swap pointer in CH06.
rep(CH06,
    "Chapter 12 turns this theory into bench procedure.",
    "Appendix B L9 turns this theory into bench procedure.")
rep(CH06,
    "Reversing any two leads reverses motor rotation (Chapter 10).",
    "Reversing any two leads reverses motor rotation (Section 6.7.11; Chapter 10, Section 10.1).")

# QD1/QD2: arithmetic corrections.
rep(CH07,
    "`Φ = 400/1114084.6016 = 3.5908×10^-4 Wb`",
    "`Φ = 400/1114084.6016 = 3.5904×10^-4 Wb`")
rep(APPC,
    "`I2' = 200/√((0.5 + 13.3333)² + 2.2²) = 14.2778 A`",
    "`I2' = 200/√((0.5 + 13.3333)² + 2.2²) = 14.2784 A`")

# QD3: semilog slope qualified to the discharge fall.
rep(CH03,
    "The semilog method plots ln(v) versus t; the straight-line slope is `−1/τ` (`−2.1277 s⁻¹` on the L5 bench network).",
    "On the discharge fall, the semilog method plots ln(v) versus t with straight-line slope `−1/τ` (`−2.1277 s⁻¹` on the L5 bench network; for the charging rise, ln(Vs − v) is the straight quantity).")

# QD4: polarity clause restricted to bipolar drive.
rep(CH11,
    "Hybrid steppers (unipolar or bipolar drive) energise each phase in both polarities in turn, doubling the steps per electrical cycle:",
    "Hybrid steppers (unipolar or bipolar drive) double the steps per electrical cycle — bipolar drive by energising each phase in both polarities in turn, unipolar drive by sequencing centre-tapped half-windings:")

print("script64 done")
