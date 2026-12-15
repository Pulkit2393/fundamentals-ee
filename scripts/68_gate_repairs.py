"""68 — Gate repairs for 66: drop dangling Section 1.5.3 ref (RC3a);
remove exam-cram wording (RC4)."""
import pathlib
ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")
def rep(name, old, new):
    p = ROOT / name; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (name, old[:80], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8"); print("patched", name)
rep("CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
    "Supermesh bookkeeping (Section 1.5.3) handles shared current sources, not crossings.",
    "Supermesh bookkeeping handles shared current sources, not crossings.")
rep("CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md",
    "quoting `0.16 pu` without it is the standard examination trap.",
    "quoting `0.16 pu` without it is the standard base-confusion trap.")
print("68 DONE")
