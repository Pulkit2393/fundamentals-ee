#!/usr/bin/env python3
"""Pass-1 run-8 verified rounding fixes (3 findings; QB/QC/QD clean).

Central recomputation before editing:
- Ex. 9.17: omega = 158.10836 rad/s -> 1509.8236 rpm -> 1509.8 rpm
  (printed 1509.9 rpm).
- Ex. 6.15: P = 17107.4658 W, W2-W1 = 6121.2148 W, W2 = 11614.3403 W ->
  11614.3 W; W1 = 5493.1255 W -> 5493.1 W. Solve block now chains the
  unrounded intermediates so both displayed results follow.
- Ex. 6.16: Vph^2 = 415^2/3 = 57408.3333 -> 57408.33; Pph = 2296.3333 W ->
  2296.33 W; total 3*2296.33 = 6888.99 -> 6889 W (unchanged).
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


CH06 = one("CH06*.md")
CH09 = one("CH09*.md")

rep(CH09,
    "`ω = (230 − 7.1078)/1.40974 = 158.1084 rad/s` (1509.9 rpm)",
    "`ω = (230 − 7.1078)/1.40974 = 158.1084 rad/s` (1509.8 rpm)")

rep(CH06,
    "Solve: W2 = (17107.5 + 6121.2)/2 = 11614.4 W\nW1 = 17107.5 − 11614.4 = 5493.1 W",
    "Solve: W2 = (17107.4658 + 6121.2148)/2 = 11614.3 W\nW1 = 17107.4658 − 11614.3403 = 5493.1 W")

rep(CH06,
    "`239.6004² = 57408.35`; per-phase P = `57408.4 × 16/400 = 2296.34 W`.",
    "`Vph² = 415²/3 = 57408.33`; per-phase P = `57408.33 × 16/400 = 2296.33 W`.")

rep(CH06,
    "Total: `3 × 2296.34 = 6889 W` (exactly 6889 W with unrounded intermediates).",
    "Total: `3 × 2296.33 = 6889 W` (exactly 6889 W with unrounded intermediates).")

print("script61 done")
