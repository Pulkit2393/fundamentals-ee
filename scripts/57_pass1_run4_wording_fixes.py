#!/usr/bin/env python3
"""Pass-1 run-4 verified wording/citation fixes (9 reader findings, QA only;
QB/QC/QD clean).

Central checks before editing:
- App. B landmarks f0=316.2296 Hz, Q=4.2275, BW=74.803 Hz, exact half-power
  roots 281.0323/355.8351 Hz recompute correctly, but Appendix C contains
  none of them (C.2 keys Ch. 0-12 and App. A only).
- Class-1.0 meter on a 10 V range: 0.01*10 = 0.10 V full-scale (CH12 Sec.
  12.7.9 steps 3-4), not 0.05 V. Semilog slope: -1/0.47 = -2.1277 s^-1.
- Photograph guidance is in Extended study: writing the laboratory report,
  not Sec. B.0. CH03 Sec. 3.6.12 states landmarks/half-life, no semilog plot.
- CT never-open rule is in CH12 Sec. 12.7.3 clinic (and Sec. 12.7.17 check),
  not Sec. 12.7.18 CT secondary readings.
- CH00 Ex. 0.4: at i=0 only w_L vanishes; w_C = 0.5*100uF*100^2 = 0.5 J remains.
- CH05 per-harmonic power sum is treated in CH04 Secs. 4.8.12/4.8.5.
- Basic two-mesh pattern is CH01 Sec. 1.5.1 / WE 1.8 (Ch. 2 works supermesh).
- cos(theta)cos(omega t) = (1/2)[cos(theta-omega t)+cos(theta+omega t)]
  verified symbolically; Sec. 10.1 derives the 3-phase wave, Sec. 10.6 states
  the single-winding F/2 split.
No worked-example answers change (one prose uncertainty example corrected).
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


APPB = one("APP_B*.md")
CH00 = one("CH00*.md")
CH05 = one("CH05*.md")
CH10 = one("CH10*.md")

# 1: Appendix C does not carry App. B predicted landmarks (3 sites).
rep(APPB,
    "Appendix C answer keys provide the predicted values for bench comparison.",
    "Worked examples in this appendix provide the predicted values for bench comparison.")
rep(APPB,
    "2. Predict values with Appendix C before touching components.",
    "2. Predict values from the chapter theory and worked examples before touching components.")
rep(APPB,
    "Appendix C answer keys carry these predicted landmarks for the report's prediction column.",
    "Worked Examples B.5-B.6 carry these predicted landmarks for the report's prediction column.")

# 2: class-1 on 10 V full scale is +/-0.10 V.
rep(APPB,
    'Example phrasing: "4.79 V ± 0.05 V (class-1 meter, 10 V range, full-scale basis)".',
    'Example phrasing: "4.79 V ± 0.10 V (class-1 meter, 10 V range, full-scale basis)".')

# 3: photograph guidance lives in the report-writing extended study.
rep(APPB,
    "photograph final wiring (Section B.0 guidance) before energising.",
    "photograph final wiring (Extended study: writing the laboratory report) before energising.")

# 4: semilog method is taught in WE B.4 itself, not Sec. 3.6.12.
rep(APPB,
    "Semilog straightness (Section 3.6.12 discharge landmarks) is the report-grade version of the same check.",
    "Semilog straightness (Worked Example B.4) is the report-grade version of the same check.")
rep(APPB,
    "Discharge trace plotted as ln(v) versus t is straight with measured slope `−2.1277 s⁻¹` (Section 3.6.12 discharge landmarks; bench network R = 10 kΩ, C = 47 µF).",
    "Discharge trace plotted as ln(v) versus t is straight with measured slope `−2.1277 s⁻¹` (bench network R = 10 kΩ, C = 47 µF).")

# 5: never-open CT rule is stated in the Sec. 12.7.3 clinic.
rep(APPB,
    "Instrument transformers in use during machine labs obey the never-open CT rule (CT secondary-readings deep dive, Section 12.7).",
    "Instrument transformers in use during machine labs obey the never-open CT rule (Section 12.7.3 clinic).")

# 6: i=0 kills only the inductor energy; v=0 kills only the capacitor energy.
rep(CH00,
    "Limiting case: at i = 0 both stored energies vanish, and the unit chain henry·A² = (V·s/A)·A² = J confirms no hidden dimensionless factor ✓.",
    "Limiting cases: at i = 0 the inductor energy vanishes, and at v = 0 the capacitor energy vanishes; the unit chain henry·A² = (V·s/A)·A² = J confirms no hidden dimensionless factor ✓.")

# 7: per-harmonic treatment is Chapter 4, not Chapter 12.
rep(CH05,
    "Chapter 12 uses that rule for meter readings on distorted waves.",
    "Chapter 4 (Sections 4.8.12 and 4.8.5) treats that per-harmonic analysis and its meter consequences.")

# 8: basic two-mesh pattern is Chapter 1 Sec. 1.5.1.
rep(CH00,
    "Chapter 2 mesh analysis applied to three meshes needs a 3×3 solve (Chapter 2 works the two-mesh pattern; Worked Example 0.16 below works three unknowns).",
    "Mesh analysis applied to three meshes needs a 3×3 solve (Chapter 1, Section 1.5.1 works the basic two-mesh pattern; Worked Example 0.16 below works three unknowns).")

# 9: Sec. 10.6 states the F/2 split itself; drop the Sec. 10.1 pointer.
rep(CH10,
    "a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions (Section 10.1).",
    "a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions.")

print("script57 done")
