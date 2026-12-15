"""77 — Repair section refs dangling after 76 heading deletions:
§9.7.1 (droop/torque drills) -> §9.7.15 ladder / §9.7.17 balance;
§11.4.6 (unity-pf drill) -> §11.4.17 synchronising conditions."""
import pathlib

def rep(path, old, new):
    p = pathlib.Path(path); t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:80], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8"); print("patched", path)

rep("05_MANUSCRIPT_DRAFTS/CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
    "Shunt: droop (Section 9.7.1).", "Shunt: droop (Section 9.7.15 ladder).")
rep("05_MANUSCRIPT_DRAFTS/CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
    "Generator terminal droop (Section 9.7.1) deepens under reaction;",
    "Generator terminal droop (Section 9.7.17 balance) deepens under reaction;")
rep("05_MANUSCRIPT_DRAFTS/CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
    "sharing droop (Section 11.4.6).", "sharing droop (Section 11.4.17).")
print("77 DONE")
