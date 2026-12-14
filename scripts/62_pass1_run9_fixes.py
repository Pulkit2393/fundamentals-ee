#!/usr/bin/env python3
"""Pass-1 run-9 verified fixes (4 findings: QA 2 uncertain, QC 1 uncertain,
QD 1 uncertain; QB clean).

Central recomputation before editing:
- CH05 Ex. 5.14: Q = 62.8319/19.2542 = 3.26328282 -> 3.2633 (was 3.2632);
  exact operands give 3.26328337. 1/Q = 30.644% -> 30.6% as printed.
- App.B WE B.6: alpha=235 rad/s, omega0=2*pi*316.2296 -> f1=281.03231 Hz,
  f2=355.83513 Hz (from L,C directly: 281.032308/355.835131) -> 281.0323 /
  355.8351 Hz (were 281.0322 / 355.8352). Bandwidth 74.8028 -> 74.803 Hz.
- CH04 Ex. 4.20: 311/sqrt(2) = 219.91020895 -> 219.91 V (was 219.90 V).
- CH12 TN-S lump: Rext = 2.0 ohm is now defined explicitly as the
  already-combined equivalent Rsource+Rline+(Rn // (RB+(RE//Rbody))), so
  Ifault = 230/2.0 = 115 A exactly under that definition; Ex. 12.6 stem
  wording aligned (TT lump remains source+line+RB in series with the pair).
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


CH04 = one("CH04*.md")
CH05 = one("CH05*.md")
CH12 = one("CH12*.md")
APPB = one("APP_B*.md")

rep(CH05,
    "`Q = ω0L/R = 62.8319/19.2542 = 3.2632`",
    "`Q = ω0L/R = 62.8319/19.2542 = 3.2633`")

rep(APPB,
    "`f1 = 281.0322 Hz`; `f2 = 355.8352 Hz`",
    "`f1 = 281.0323 Hz`; `f2 = 355.8351 Hz`")

rep(CH04,
    "Sine: RMS `= 311/√2 = 219.90 V`.",
    "Sine: RMS `= 311/√2 = 219.91 V`.")

rep(CH12,
    "(`Rext = 2.0 Ω` metallic loop, with the local electrode `RE = 0.5 Ω` in parallel with the PE return): `Ifault ≈ 230/2.0 = 115 A`",
    "(`Rext = 2.0 Ω` taken as the already-combined loop equivalent `Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))`, with local electrode `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A`")

rep(CH12,
    "Fault-loop resistance outside the body/earth parallel pair (source + line + return path — neutral/PE conductor in TN-S, source-transformer earth `RB` in TT, lumped here as 2.0 Ω) totals 2.0 Ω.",
    "Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`; the TN-S contrast in step 4 instead takes 2.0 Ω as the already-combined TN-S loop equivalent of Section 12.4.3).")

rep(CH12,
    "Contrast a TN-S system (metallic loop 2.0 Ω, local electrode in parallel with the PE return): `Ifault ≈ 230/2.0 = 115 A`",
    "Contrast a TN-S system (2.0 Ω as the already-combined loop equivalent above, with `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A`")

print("script62 done")
