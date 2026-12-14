#!/usr/bin/env python3
"""Pass-1 run-10 verified fixes (2 uncertain findings; QC/QD clean).

Central checks before editing:
- Tangent-at-origin math verified (initial slope Vs/tau meets the Vs
  asymptote at t=tau), but Appendix B L5 prescribes the 63.2% crossing plus
  the semilog-slope method (WE B.4, slope -1/0.47 = -2.1277 s^-1); no tangent
  method appears in Appendix B (grep: tangent hits CH03 only). Sec. 3.6.10
  now names Appendix B's actual pair.
- Average-responding digital meters scale mean-rectified by 1.1107 (square
  wave counter-example: 100 V true RMS reads 111.07 V), as CH12 Sec. 12.7.21
  and CH04 Sec. 4.8.12 themselves state. Sec. 4.8.5 sentence qualified.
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

rep(CH03,
    "The tangent-at-origin method extrapolates the initial slope to the final-value asymptote; their intersection sits at exactly t = τ.",
    "The semilog method plots ln(v) versus t; the straight-line slope is `−1/τ` (`−2.1277 s⁻¹` on the L5 bench network).")

rep(CH04,
    "Digital meters sample and compute true RMS directly.",
    "True-RMS digital meters sample and compute true RMS directly; average-responding digital meters rectify, average and scale by 1.1107 like rectifier meters, and read distorted waves wrongly.")

print("script63 done")
