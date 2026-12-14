#!/usr/bin/env python3
"""Pass-1 run-7 verified fixes (2 uncertain findings; QB/QD clean).

Central recomputation before editing:
- CH04 Ex. 4.9: XC = 318.3098862 ohm, I = 0.7225663 A,
  Q = 230^2/XC = 166.190251 var -> 166.19 var (2-decimal form; gate 16 bans
  trailing-zero decimals such as 166.190 inside worked blocks). The printed
  166.198 var was the chained product of the rounded 0.7226 A.
- App.B L7 main set (R=10 ohm): Q=6.2832, I(2 V)=0.2 A, VL(10 V)=62.83 V.
  Alternative B.5 set (R=47 ohm): Q=4.2275, I(2 V)=0.0426 A (0.2 A at 9.4 V),
  VL(10 V)=42.28 V. Parts now labels main-set clauses and gives alt-set values.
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
APPB = one("APP_B*.md")

rep(CH04,
    "Reactive power: `230 × 0.7226 = 166.198 var` capacitive.",
    "Reactive power: `230²/318.3099 = 166.19 var` capacitive.")

rep(APPB,
    "ammeter 0–200 mA with drive limited to ≤2 V rms at resonance (`I = V/10 ≤ 0.2 A`); for 10 V drive use a 0–1 A meter and expect ≈63 V across the coil.",
    "ammeter 0–200 mA with drive limited to ≤2 V rms at resonance on the main set (`I = V/10 ≤ 0.2 A`; on the B.5 set `I = V/47`, so 0.2 A allows ≈9.4 V drive); for 10 V drive use a 0–1 A meter and expect ≈63 V across the coil on the main set (≈42 V on the B.5 set).")

print("script60 done")
