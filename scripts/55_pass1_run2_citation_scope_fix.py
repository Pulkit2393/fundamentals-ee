#!/usr/bin/env python3
"""Pass-1 run-2 QC finding: scope CH08 Sec. 8.8.4 percent-impedance citations.

Central recomputation:
- 40 V / 400 V * 100 = 10 percent impedance (Worked Example 8.20 in Sec. 8.8.8).
- Regulation: 5*0.8 + 8.6603*0.6 = 9.1962 percent (Example 8.8 in Sec. 8.8.9).
- Fault multiplier at 8 percent impedance: 1/0.08 = 12.5 (Example 8.10).

The old parentheticals could be read as attributing the test-voltage readout
to Sec. 8.8.17 and fault division to Sec. 8.8.9. This edit scopes each claim
to its actual section: readout -> 8.8.8; regulation -> 8.8.9; fault division
-> 8.8.14 and 8.8.17. No numerical values change.
"""
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = glob.glob(os.path.join(ROOT, "05_MANUSCRIPT_DRAFTS", "CH08*.md"))
assert len(path) == 1, path
path = path[0]

old = (
    "Percent impedance restated as voltage: the short-circuit test voltage "
    "(40.0000 V on 400 V base) IS the percent impedance readout "
    "(Sections 8.8.8 and 8.8.17). Regulation estimates (Example 8.8: 9.1962 "
    "percent lagging) and fault division (Sections 8.8.9 and 8.8.17 coupling) "
    "both consume this single number."
)
new = (
    "Percent impedance restated as voltage: the short-circuit test voltage "
    "(40.0000 V on 400 V base) IS the percent impedance readout "
    "(Section 8.8.8). Regulation estimates (Section 8.8.9; Example 8.8: 9.1962 "
    "percent lagging) and fault division (Sections 8.8.14 and 8.8.17) both "
    "consume this single number."
)

text = open(path, encoding="utf-8").read()
if old in text:
    assert text.count(old) == 1
    open(path, "w", encoding="utf-8").write(text.replace(old, new))
    print("edited CH08 Sec. 8.8.4 citation scope")
elif new in text:
    assert text.count(new) == 1
    print("skip (already applied) CH08 Sec. 8.8.4 citation scope")
else:
    raise AssertionError("CH08 Sec. 8.8.4 anchor not found")
