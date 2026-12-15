#!/usr/bin/env python3
"""79: repair references to sections deleted by script 78, then rebuild print."""
import pathlib

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")

def rep(name, old, new, count=1):
    p = D / name
    t = p.read_text()
    assert t.count(old) == count, (name, old[:70], t.count(old))
    p.write_text(t.replace(old, new))
    print("repaired", name, old[:50])

APPB = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"
rep(APPB, "Section 12.5.6", "Section 12.5.1", 5)

CH03 = "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md"
rep(CH03, "with the Section 3.6.9 component set `L = 0.1 H`, `C = 100 µF`",
    "with the source-free RLC component set `L = 0.1 H`, `C = 100 µF`")
rep(CH03, "For the Section 3.6.9 values (R = 2000 Ω)",
    "For these values (R = 2000 Ω)")

CH05 = "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md"
rep(CH05, "(Section 5.6.13 filter survey)", "(the filter survey of this section)")

CH08 = "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"
rep(CH08, "(high reluctance, stray heating — Section 7.7.15)",
    "(high reluctance, stray heating — see the Chapter 7 core-loss discussion)")

print("79 DONE")
